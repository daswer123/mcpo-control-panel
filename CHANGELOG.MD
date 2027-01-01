# Changelog

## 0.2.0
- Fixed Starlette 1.0+ compatibility (`TypeError: unhashable type: 'dict'`) across all UI and API `TemplateResponse` calls (#6).
- Completed air-gapped Docker and offline health-check support: pre-installed `echo-mcp-server-for-testing` in package dependencies and Docker image, and switched health-check config generation to use the local binary instead of `uvx` (#2).
- Added configurable health-check startup grace period (`health_check_startup_grace_period_seconds`, default 60s, overridable via `MCPO_STARTUP_GRACE_PERIOD_SECONDS` or Settings UI) to prevent premature `SIGTERM` / `generator didn't yield` during slow multi-server MCPO startups (#4).
- Fixed `settings_routes.py` (`HTMLResponse` class, preserving `root_path` on save) and missing `json` import in `mcpo_service.py`.
- Removed legacy unused modules (`config_service_old.py`, `routes_old.py`), disabled SQL echo spam by default, added `mcpo-control-panel` console entry point, `.env.example`, and automated test suite.
- Refreshed English and Russian documentation with new interface screenshots.

## 0.1.6
- Bundled frontend assets (Materialize CSS/JS, Material Icons, HTMX) for offline / air-gapped deployments.
- Added reverse proxy support (`ProxyHeadersMiddleware` and `root_path`).

## 0.1.5
- Added Manual Configuration Mode for direct JSON editing of `mcp_generated_config.json`.
