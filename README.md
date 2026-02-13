# 🏭 MCP Tutorial 08 — Production MCP

<p align="center">
  <a href="https://github.com/kishore2797/mastering-mcp"><img src="https://img.shields.io/badge/Series-Mastering_MCP-blue?style=for-the-badge" /></a>
  <img src="https://img.shields.io/badge/Part-8_of_8-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Difficulty-Intermediate-yellow?style=for-the-badge" />
</p>

> **Part of the [Mastering MCP](https://github.com/kishore2797/mastering-mcp) tutorial series**  
> Previous: [07 — MCP Client](https://github.com/kishore2797/mcp-07-mcp-client) | Next: — (Series Complete)

---

## 🌍 Real-World Scenario

> You're putting your MCP server in front of real users or internal tools. You need **security** (who can call what), **config** (env-based URLs and keys), **logging**, and a **deployment** story (Docker, process manager). This tutorial ties together trust, config, and ops so your server is production-ready.

---

## 🏗️ What You'll Build

- **Security checklist** — User consent, tool safety, data privacy (as recommended by the MCP spec).
- **Environment-based config** — Server reads settings from env (e.g. `MCP_PORT`, `LOG_LEVEL`) so you can run dev vs. prod without code changes.
- **Structured logging** — Log requests and tool calls (without leaking secrets) for debugging and auditing.
- **Deployment** — Run the server as a long-lived process (e.g. with Docker or systemd) and optionally behind a reverse proxy.

```
Production
  ┌─────────────┐     HTTPS      ┌─────────────┐     ┌─────────────┐
  │  Client     │ ─────────────► │  Reverse    │ ──► │  MCP server │
  │  (host)     │                │  proxy      │     │  (your app) │
  └─────────────┘                └─────────────┘     └─────────────┘
                                       │  auth, TLS      │  env config
                                       │  rate limit     │  logging
```

## 🔑 Key Concepts

- **User consent** — Hosts should get explicit user approval before exposing data to servers or running tools.
- **Tool safety** — Tools can run arbitrary code; document them and let users approve invocations.
- **Data privacy** — Don’t send resource data elsewhere without consent.
- **Config** — Use environment variables for port, transport, API keys, feature flags.
- **Logging** — Log at INFO level (request IDs, tool names); avoid logging full arguments if they contain PII.

## 🛠 Tech Stack

| Layer | Technology |
|-------|------------|
| Config | Environment variables |
| Logging | Python logging (or structlog) |
| Deployment | Docker, systemd, or process manager |

## 📁 Project Structure

```
mcp-08-production-mcp/
├── example/
│   ├── server.py         # Server with env config and logging
│   ├── requirements.txt
│   └── (optional) Dockerfile or run script
└── README.md
```

## 🚀 Quick Start

```bash
cd example
pip install -r requirements.txt
# Optional: set MCP_PORT=8000, LOG_LEVEL=INFO
python server.py
```

Server reads port and log level from the environment and logs incoming requests.

## 📦 Example

The example server:

- Reads **MCP_PORT** (default 8000) and **LOG_LEVEL** (default INFO) from the environment.
- Logs server startup and tool calls (tool name only, not arguments).
- Exposes one tool so you can verify it still works with config and logging in place.

```bash
cd example
pip install -r requirements.txt
export MCP_PORT=8000 LOG_LEVEL=INFO
python server.py
# Connect with Inspector to http://localhost:8000/mcp
```

## 📖 What You'll Learn

1. MCP security principles (consent, tool safety, data privacy)
2. How to use environment variables for config
3. How to add logging without leaking secrets
4. Deployment options (Docker, systemd, reverse proxy)
5. Health checks and operational tips

## 📋 Prerequisites

- Python 3.10+
- Tutorials 01–07 (you’ve built and run servers and a client)

## 🔗 Next Step

You’ve completed the series. Use the [mastering-mcp](https://github.com/kishore2797/mastering-mcp) root README as a reference and extend your servers with more tools, resources, and prompts.
