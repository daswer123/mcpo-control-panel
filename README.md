<p align="center">
  <strong>English</strong> | <a href="README.ru.md">Русский</a>
</p>

<h1 align="center">MCPO Control Panel</h1>

<p align="center">
  <strong>Visual cockpit for <a href="https://github.com/open-webui/mcpo">mcpo</a> (MCP-to-OpenAPI Proxy) — manage servers, inspect live tools, and keep your proxy alive without touching JSON by hand.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-0.2.0-2563eb?style=flat-square" alt="Version 0.2.0">
  <img src="https://img.shields.io/badge/python-3.11%2B-3776ab?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/docker-ready-2496ed?style=flat-square&logo=docker&logoColor=white" alt="Docker Ready">
  <img src="https://img.shields.io/badge/air--gapped-offline%20ready-10b981?style=flat-square" alt="Air-gapped Ready">
  <img src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" alt="MIT License">
  <a href="https://deepwiki.com/daswer123/mcpo-control-panel"><img src="https://img.shields.io/badge/DeepWiki-docs-0ea5e9?style=flat-square" alt="DeepWiki"></a>
</p>

<p align="center">
  <img src="docs/assets/dashboard.png" alt="MCPO Control Panel Dashboard" width="100%">
</p>

---

| | | |
| :--- | :--- | :--- |
| **[One-Click Fleet Control](#one-click-fleet-control)**<br>Toggle MCP servers on/off, regenerate config, and restart `mcpo` in one click. | **[Smart Bulk JSON Import](#smart-bulk-json-import)**<br>Paste any Claude/Cursor/MCP JSON — preview valid, duplicate, and broken entries first. | **[Dual Mode: UI or Raw JSON](#dual-mode-ui-or-raw-json)**<br>Let the database drive your config or flip to Manual Mode for full raw JSON control. |
| **[100% Air-Gapped Ready](#100-air-gapped-ready)**<br>Zero external CDNs, bundled fonts/JS, and pre-installed offline health-check server. | **[Self-Healing Health Checks](#self-healing-health-checks)**<br>Grace-period-aware probes that wait for slow MCP servers before restarting anything. | **[Quick Start](#quick-start)**<br>Up and running in 30 seconds via Docker Compose, `uv`, or `pip`. |

---

## One-Click Fleet Control

Running `mcpo` by hand means editing a fragile JSON file, restarting the daemon in a terminal, hunting down why one server broke startup, and repeating every time you want to test a single tool.

MCPO Control Panel turns that loop into a single screen:

| Before (hand-edited `mcpo`) | With MCPO Control Panel |
| :--- | :--- |
| Edit JSON by hand, hope no trailing comma breaks startup | Toggle any `stdio`, `sse`, or `streamable_http` server with a switch |
| Kill and restart `mcpo` from SSH after every tweak | Hit **Apply & Restart** — config is rebuilt and `mcpo` reloads cleanly |
| Copy-paste `cmd /c npx ...` hacks between Windows and Linux | Auto-strips Windows wrappers on import and exports Windows-ready configs on demand |
| Guess which OpenAPI endpoints are actually live | Open **Available Tools** to inspect live methods and copy base URLs in one click |

---

## Smart Bulk JSON Import

Already have a `claude_desktop_config.json` or a pile of MCP snippets? Paste them straight into **Add Servers**.

The importer accepts `{"mcpServers": {...}}`, direct name-to-config maps, single objects, or lists — then runs a **two-step safety preview** before touching your database:

1. **Analyze** — separates valid new servers, already-existing names, and malformed entries with clear error messages.
2. **Confirm** — adds only the clean, validated servers and automatically de-adapts Windows commands (`cmd /c npx -y ...` → `npx ...`).

<p align="center">
  <img src="docs/assets/add-servers.png" alt="Add Servers and Bulk JSON Import" width="100%">
</p>

---

## Dual Mode: UI or Raw JSON

Need custom fields that standard forms don't expose (like `alwaysAllow`, `autoApprove`, or experimental keys)?

Flip **Manual Configuration Mode** right on the dashboard. The panel switches into an in-browser JSON editor with validation, reload, copy, reset, and download — and never overwrites your file on restart. Switch back to **Automated Mode** whenever you want database-driven management again.

---

## 100% Air-Gapped Ready

Built for internal networks and isolated corporate environments where outbound internet access is blocked:

* **Zero external CDNs** — Materialize CSS/JS, Material Icons font, and HTMX are bundled locally.
* **Offline health checks** — `echo-mcp-server-for-testing` is pre-installed in the package and Docker image and invoked directly without `uvx` network lookups.
* **Reverse proxy friendly** — honors `X-Forwarded-Proto` and `X-Forwarded-Host` via `ProxyHeadersMiddleware`, with configurable `root_path` for subpath deployments (e.g. `https://example.com/mcpmanager/`).

---

## Everything Else You Expect (Yes, It's Built In)

No filler paragraphs — just the daily essentials already wired up:

| | | | |
| :--- | :--- | :--- | :--- |
| Live `mcpo` log viewer | Configurable auto-refresh | One-click OpenAPI Swagger links | Bearer API key toggle |
| Public Base URL override | Windows config export (`cmd /c`) | SQLite persistence (zero setup) | Mobile-responsive UI |

---

## Self-Healing Health Checks

Background monitoring verifies that `mcpo` is actually responding — not just sitting as a zombie process.

* **Startup Grace Period** (default `60s`, configurable in Settings or via `MCPO_STARTUP_GRACE_PERIOD_SECONDS`): gives slow-starting MCP servers plenty of time to connect before the first probe fires, preventing premature `SIGTERM` restart loops.
* **Tunable thresholds**: configure check interval, consecutive failure attempts, retry delay, and optional auto-restart directly from **MCPO Settings**.

<p align="center">
  <img src="docs/assets/settings.png" alt="MCPO Settings and Health Check Configuration" width="100%">
</p>

---

## Quick Start

### Option 1: Docker Compose (Recommended)

```bash
git clone https://github.com/daswer123/mcpo-control-panel.git
cd mcpo-control-panel
docker compose up -d --build
```

Open **`http://localhost:8083/ui`** in your browser. Data (SQLite DB, settings, generated config, logs) persists in `./data`.

Or pull the published image:

```bash
docker pull daswer123/mcpo-control-panel:latest
```

### Option 2: `uv` or `pip` (Python 3.11+)

```bash
# With uv (fastest)
uv pip install mcpo-control-panel

# Or with pip
pip install mcpo-control-panel
```

Run the panel:

```bash
mcpo-control-panel --host 0.0.0.0 --port 8083 --config-dir ./data
# or
python -m mcpo_control_panel --host 0.0.0.0 --port 8083 --config-dir ./data
```

### Option 3: Zero-Install Tryout with `uvx`

```bash
uvx --with mcpo-control-panel python -m mcpo_control_panel --host 127.0.0.1 --port 8083
```

---

## CLI Options & Environment Variables

| CLI Flag | Environment Variable | Default | Description |
| :--- | :--- | :--- | :--- |
| `--host` | `MCPO_MANAGER_HOST` | `127.0.0.1` | Bind address (`0.0.0.0` in Docker) |
| `--port` | `MCPO_MANAGER_PORT` | `8083` | Control Panel UI & API port |
| `--workers` | `MCPO_MANAGER_WORKERS` | `1` | Uvicorn worker count |
| `--config-dir` | `MCPO_MANAGER_DATA_DIR` | `~/.mcpo_manager_data` | Directory for SQLite DB, settings, configs, and logs |
| `--reload` | — | `false` | Auto-reload for local development |
| — | `MCPO_STARTUP_GRACE_PERIOD_SECONDS` | `60` | Seconds to wait after `mcpo` starts before health checks probe |
| — | `MCPO_MANAGER_DB_ECHO` | `false` | Enable SQLAlchemy SQL query logging |

See [`.env.example`](.env.example) for a ready-to-copy template.

### Reverse Proxy Notes

When running behind Nginx, Traefik, or Caddy with HTTPS:
1. Forward `X-Forwarded-Proto` (`https`) and `X-Forwarded-Host`.
2. If serving under a subpath (e.g. `/mcpmanager`), set `root_path` in `mcpo_manager_settings.json` to `/mcpmanager`.

---

## License

Released under the [MIT License](LICENSE).
