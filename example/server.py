#!/usr/bin/env python3
"""
MCP Tutorial 08 — Production MCP
Server with env-based config and logging.
  MCP_PORT=8000 LOG_LEVEL=INFO python server.py
"""
from __future__ import annotations

import argparse
import logging
import os
from mcp.server.fastmcp import FastMCP

# Env-based config
MCP_PORT = int(os.environ.get("MCP_PORT", "8000"))
LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()

logging.basicConfig(level=getattr(logging, LOG_LEVEL, logging.INFO))
logger = logging.getLogger("mcp-server")

mcp = FastMCP("Production Demo", json_response=True)


@mcp.tool()
def health_check() -> str:
    """Return server health status (for monitoring)."""
    return "ok"


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    logger.info("Tool called: add")
    return a + b


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--stdio", action="store_true")
    args = parser.parse_args()
    if args.stdio:
        mcp.run(transport="stdio")
    else:
        logger.info("Starting MCP server (Streamable HTTP, default port 8000). Set MCP_PORT if needed.")
        mcp.run(transport="streamable-http")
