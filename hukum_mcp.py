"""
Hukum tool bridge (a tiny MCP server over stdin/stdout).

You never run this yourself. When Hukum uses your Claude or ChatGPT subscription, it starts the
official Claude Code or Codex app, and that app starts this file to reach Hukum's tools
(read the screen, click, type, ...). This file only passes those tool calls to the Hukum app that
is already running on this PC, over a local connection locked with a random key, and passes the
answers back. It reads no files, stores nothing and talks to nothing else.
"""
from __future__ import annotations

import json
import os
import sys
from multiprocessing.connection import Client

DEFAULT_PROTOCOL = "2025-06-18"


def std_streams():
    """stdin/stdout as bytes. Under pythonw.exe (no console) Python may not set them up, so open the
    handles we were given directly."""
    if sys.stdin is not None and sys.stdout is not None:
        return sys.stdin.buffer, sys.stdout.buffer
    import ctypes
    import msvcrt

    k32 = ctypes.windll.kernel32
    k32.GetStdHandle.restype = ctypes.c_void_p
    fin = os.fdopen(msvcrt.open_osfhandle(k32.GetStdHandle(-10), os.O_RDONLY), "rb", buffering=0)
    fout = os.fdopen(msvcrt.open_osfhandle(k32.GetStdHandle(-11), 0), "wb", buffering=0)
    return fin, fout


class Hukum:
    """The connection to the running Hukum app, opened on first use."""

    def __init__(self):
        self.conn = None

    def ask(self, req: dict) -> dict:
        if self.conn is None:
            host, port = os.environ["HUKUM_BRIDGE"].rsplit(":", 1)
            self.conn = Client((host, int(port)), authkey=bytes.fromhex(os.environ["HUKUM_BRIDGE_KEY"]))
        self.conn.send_bytes(json.dumps(req).encode("utf-8"))
        return json.loads(self.conn.recv_bytes())


def main() -> None:
    fin, fout = std_streams()
    hukum = Hukum()

    def send(obj: dict) -> None:
        fout.write((json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8"))
        fout.flush()

    def error(mid, code: int, message: str) -> None:
        send({"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": message}})

    for raw in fin:
        raw = raw.strip()
        if not raw:
            continue
        try:
            msg = json.loads(raw)
        except ValueError:
            error(None, -32700, "Parse error")
            continue
        if not isinstance(msg, dict):
            error(None, -32600, "Invalid request")
            continue
        mid, method = msg.get("id"), msg.get("method")
        if mid is None:  # a notification (e.g. notifications/initialized): nothing to answer
            continue
        params = msg.get("params") or {}
        try:
            if method == "initialize":
                version = params.get("protocolVersion")
                result = {
                    "protocolVersion": version if isinstance(version, str) else DEFAULT_PROTOCOL,
                    "capabilities": {"tools": {"listChanged": False}},
                    "serverInfo": {"name": "hukum", "version": "1.0"},
                    "instructions": "Hukum's tools for operating this Windows PC. Use them for everything; finish with done.",
                }
            elif method == "ping":
                result = {}
            elif method == "tools/list":
                result = {"tools": hukum.ask({"op": "tools"})["tools"]}
            elif method == "tools/call":
                result = hukum.ask({"op": "call", "name": params.get("name"), "args": params.get("arguments") or {}})
            elif method == "resources/list":
                result = {"resources": []}
            elif method == "prompts/list":
                result = {"prompts": []}
            else:
                error(mid, -32601, f"Method not found: {method}")
                continue
        except (OSError, EOFError, KeyError, ValueError) as e:
            error(mid, -32603, f"Hukum isn't reachable ({type(e).__name__}). Is the Hukum app running?")
            continue
        send({"jsonrpc": "2.0", "id": mid, "result": result})


if __name__ == "__main__":
    main()
