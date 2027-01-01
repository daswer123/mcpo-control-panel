import asyncio
import importlib
import json
import os
import time
from pathlib import Path

import pytest
from fastapi.testclient import TestClient


@pytest.fixture()
def app_client(tmp_path, monkeypatch):
    monkeypatch.setenv("MCPO_MANAGER_DATA_DIR_EFFECTIVE", str(tmp_path))
    monkeypatch.setenv("MCPO_STARTUP_GRACE_PERIOD_SECONDS", "45")

    # Reload DB and main modules so engine points to the isolated tmp_path
    import mcpo_control_panel.db.database as db_mod
    import mcpo_control_panel.main as main_mod
    import mcpo_control_panel.services.mcpo_service as mcpo_svc

    importlib.reload(db_mod)
    importlib.reload(mcpo_svc)
    importlib.reload(main_mod)
    db_mod.create_db_and_tables()

    client = TestClient(main_mod.app)
    yield client, tmp_path, db_mod, mcpo_svc


def test_ui_pages_render_on_starlette_1(app_client):
    """Regression test for #6: TemplateResponse must work on Starlette 1.0+."""
    client, _, _, _ = app_client
    for path in ["/ui/", "/ui/settings", "/ui/tools", "/ui/logs", "/ui/servers/add", "/api/mcpo/status"]:
        resp = client.get(path)
        assert resp.status_code == 200, f"{path} returned {resp.status_code}: {resp.text[:300]}"


def test_server_crud_and_offline_echo_config(app_client):
    """Regression test for #2: generated config uses pre-installed local echo binary without uvx."""
    client, tmp_path, db_mod, _ = app_client

    # Add a server through the UI form
    resp = client.post(
        "/ui/servers/add_single",
        data={
            "name": "filesystem",
            "server_type": "stdio",
            "is_enabled": "true",
            "command": "npx",
            "arg_item[]": ["-y", "@modelcontextprotocol/server-filesystem", "/workspace"],
            "env_key[]": [],
            "env_value[]": [],
        },
        follow_redirects=False,
    )
    assert resp.status_code == 303

    # Verify index shows the server and edit page renders 200
    index_html = client.get("/ui/").text
    assert "filesystem" in index_html

    from sqlmodel import Session
    from mcpo_control_panel.services import config_service

    with Session(db_mod.engine) as session:
        servers = config_service.get_server_definitions(session)
        assert len(servers) == 1
        server_id = servers[0].id

        edit_resp = client.get(f"/ui/servers/{server_id}/edit")
        assert edit_resp.status_code == 200

        # Toggle via HTMX API (checks server_crud TemplateResponse)
        toggle_resp = client.post(f"/api/servers/{server_id}/toggle")
        assert toggle_resp.status_code == 200
        # Toggle back on
        toggle_resp2 = client.post(f"/api/servers/{server_id}/toggle")
        assert toggle_resp2.status_code == 200

        # Generate config and verify local echo server binary (no uvx network call)
        settings = config_service.load_mcpo_settings()
        assert config_service.generate_mcpo_config_file(session, settings)
        cfg = json.loads(Path(settings.config_file_path).read_text(encoding="utf-8"))
        assert "filesystem" in cfg["mcpServers"]
        echo_cfg = cfg["mcpServers"][settings.INTERNAL_ECHO_SERVER_NAME]
        assert echo_cfg["command"].endswith("echo-mcp-server-for-testing")
        assert echo_cfg["args"] == []


def test_settings_form_saves_grace_period_and_preserves_root_path(app_client):
    """Regression test for #4: startup grace period is configurable via env and Settings UI."""
    client, _, _, _ = app_client
    from mcpo_control_panel.services import config_service

    initial = config_service.load_mcpo_settings()
    assert initial.health_check_startup_grace_period_seconds == 45

    # Set a custom root_path first and ensure saving UI settings preserves it
    initial.root_path = "/mcpmanager"
    config_service.save_mcpo_settings(initial)

    resp = client.post(
        "/ui/settings",
        data={
            "port": "8000",
            "public_base_url": "",
            "api_key": "",
            "use_api_key": "false",
            "config_file_path": initial.config_file_path,
            "log_file_path": initial.log_file_path or "",
            "log_auto_refresh_enabled": "true",
            "log_auto_refresh_interval_seconds": "5",
            "health_check_enabled": "true",
            "health_check_interval_seconds": "10",
            "health_check_failure_attempts": "3",
            "health_check_failure_retry_delay_seconds": "5",
            "health_check_startup_grace_period_seconds": "120",
            "auto_restart_on_failure": "true",
        },
    )
    assert resp.status_code == 200
    assert "successfully updated" in resp.text

    updated = config_service.load_mcpo_settings()
    assert updated.health_check_startup_grace_period_seconds == 120
    assert updated.root_path == "/mcpmanager"


def test_health_check_respects_startup_grace_period(app_client, monkeypatch):
    """Regression test for #4: health check must not probe or kill MCPO during startup grace period."""
    _, _, _, mcpo_svc = app_client

    class FakeProcess:
        pid = 99999
        returncode = None

    mcpo_svc._mcpo_process = FakeProcess()
    mcpo_svc._mcpo_started_at = time.monotonic()
    mcpo_svc._health_check_failure_counter = 0

    probe_called = False

    class ForbiddenClient:
        def __init__(self, *args, **kwargs):
            nonlocal probe_called
            probe_called = True
            raise AssertionError("Health check should not probe during startup grace period")

    monkeypatch.setattr(mcpo_svc.httpx, "AsyncClient", ForbiddenClient)

    sleep_calls = 0

    async def fake_sleep(seconds):
        nonlocal sleep_calls
        sleep_calls += 1
        if sleep_calls >= 3:
            raise asyncio.CancelledError()

    monkeypatch.setattr(mcpo_svc.asyncio, "sleep", fake_sleep)

    with pytest.raises(asyncio.CancelledError):
        asyncio.run(mcpo_svc.run_health_check_loop_async(lambda: None))

    assert not probe_called
    assert mcpo_svc._health_check_failure_counter == 0
    mcpo_svc._mcpo_process = None
    mcpo_svc._mcpo_started_at = None
