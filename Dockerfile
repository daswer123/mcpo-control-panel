# Use Python 3.11 slim as base image
FROM python:3.11-slim

# Install Node.js 22.x (needed for npx-based MCP servers)
RUN apt-get update && apt-get install -y --no-install-recommends curl gnupg ca-certificates && \
    mkdir -p /etc/apt/keyrings && \
    curl -fsSL https://deb.nodesource.com/gpgkey/nodesource-repo.gpg.key | gpg --dearmor -o /etc/apt/keyrings/nodesource.gpg && \
    echo "deb [signed-by=/etc/apt/keyrings/nodesource.gpg] https://deb.nodesource.com/node_22.x nodistro main" | tee /etc/apt/sources.list.d/nodesource.list && \
    apt-get update && apt-get install -y --no-install-recommends nodejs && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Install uv for fast dependency installation and uvx-based MCP servers
RUN pip install --no-cache-dir uv

WORKDIR /app

# Create isolated virtual environment inside /app/.venv
RUN uv venv /app/.venv
ENV PATH="/app/.venv/bin:$PATH"

# Copy project files and install mcpo-control-panel together with echo-mcp-server-for-testing
# so health checks work fully offline in air-gapped environments
COPY pyproject.toml MANIFEST.in README.md ./
COPY mcpo_control_panel ./mcpo_control_panel
RUN uv pip install --no-cache --python /app/.venv/bin/python .

# Expose Control Panel UI port (8083) and MCPO proxy port (8000)
EXPOSE 8083
EXPOSE 8000

# Default runtime configuration
ENV MCPO_MANAGER_HOST=0.0.0.0
ENV MCPO_MANAGER_PORT=8083
ENV MCPO_MANAGER_DATA_DIR=/data
ENV MCPO_STARTUP_GRACE_PERIOD_SECONDS=60

# Create persistent data directory
RUN mkdir -p /data

# Run directly from the pre-built venv (no network calls at startup)
CMD ["sh", "-c", "exec python -m mcpo_control_panel --host \"${MCPO_MANAGER_HOST}\" --port \"${MCPO_MANAGER_PORT}\" --config-dir \"${MCPO_MANAGER_DATA_DIR}\""]
