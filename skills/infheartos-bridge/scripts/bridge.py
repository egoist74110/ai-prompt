"""Local stdio adapter for InfHeartOS. Never retry a tool call."""
import http.client
import json
import os
from pathlib import Path
import sys
import time

import psutil
import win32cred

TARGET = "InfHeartOS/LocalScene/v1"
VERSION = "2025-06-18"
HOST = "127.0.0.1"
ROOT = Path(__file__).resolve().parents[3]
CACHE = ROOT / ".local" / "skills" / "infheartos-bridge"


def read_target():
    data = win32cred.CredRead(TARGET, 1)["CredentialBlob"]
    pid, port, token = json.loads(data)
    if type(pid) != int or type(port) != int or not 0 < port < 65536:
        raise ValueError("invalid target")
    return pid, port, token


def verify_socket(conn, pid, port):
    # Connect before checking ownership, send no authorization until verified.
    expected = json.loads((CACHE / "host.json").read_text(encoding="utf-8-sig"))
    proc = psutil.Process(pid)
    if not os.path.samefile(proc.exe(), expected["blender"]):
        raise PermissionError("unexpected executable")
    peer = conn.sock.getsockname()
    for _ in range(4):
        if any(c.laddr == (HOST, port) and c.raddr == peer
               for c in proc.net_connections(kind="tcp4")):
            return
        time.sleep(0.025)
    raise PermissionError("socket owner mismatch")


def rpc(method, params=None, request_id=1):
    msg = dict(jsonrpc="2.0", method=method, params=params or {})
    if request_id is not None:
        msg["id"] = request_id
    return msg


class Bridge:
    def __init__(self):
        self.target = self.session = None
        self.protocol = VERSION

    def post(self, frame):
        pid, port, token = self.target
        conn = http.client.HTTPConnection(HOST, port, timeout=135)
        try:
            conn.connect()
            verify_socket(conn, pid, port)
            headers = {"Authorization": "Bearer " + token, "Content-Type": "application/json",
                       "Accept": "application/json, text/event-stream"}
            if self.session:
                headers.update({"Mcp-Session-Id": self.session, "MCP-Protocol-Version": self.protocol})
            conn.request("DELETE" if frame is None else "POST", "/mcp",
                         None if frame is None else json.dumps(frame).encode(), headers)
            res = conn.getresponse()
            raw = res.read()
            if res.status not in (200, 202, 204):
                raise ConnectionError("MCP unavailable")
            if frame and frame["method"] == "initialize":
                self.session = res.getheader("Mcp-Session-Id")
                if not self.session:
                    raise ConnectionError("missing session")
            return json.loads(raw) if raw else {}
        finally:
            conn.close()

    def connect(self):
        target = read_target()
        if self.session and target == self.target:
            return
        self.session = None
        self.target = target
        info = self.post(rpc("initialize", dict(protocolVersion=VERSION, capabilities={},
                             clientInfo=dict(name="local-scene-bridge", version="1.0"))))["result"]
        self.protocol = info["protocolVersion"]
        self.post(rpc("notifications/initialized", request_id=None))

    def close(self):
        try:
            if self.session and self.target == read_target():
                self.post(None)
        except Exception:
            pass
        self.session = None

    def forward(self, frame):
        method = frame["method"]
        if "id" not in frame:
            return None
        envelope = dict(jsonrpc="2.0", id=frame["id"])
        if method == "initialize":
            return dict(envelope, result=dict(protocolVersion=VERSION,
                capabilities={"tools": {"listChanged": False}},
                serverInfo={"name": "infheartos-local", "version": "1.0"}))
        if method == "ping":
            return dict(envelope, result={})
        if method not in ("tools/list", "tools/call"):
            return dict(envelope, error=dict(code=-32601, message="Method not found"))
        try:
            self.connect()
            reply = self.post(frame)
            if "result" not in reply and "error" not in reply:
                raise ConnectionError()
            if method == "tools/list" and "result" in reply:
                # Cache schemas only so a client started before Blender can discover tools.
                try:
                    f = CACHE / ("tools-%d.tmp" % os.getpid())
                    f.write_text(json.dumps(reply["result"]["tools"]), encoding="utf-8")
                    f.replace(CACHE / "tools.json")
                except OSError:
                    pass
            return reply
        except Exception as exc:
            self.session = None
            if method == "tools/list":
                try:
                    tools = json.loads((CACHE / "tools.json").read_text(encoding="utf-8"))
                    return dict(envelope, result=dict(tools=tools))
                except (OSError, ValueError):
                    pass
            msg = "Blender connection unavailable (%s). Check InfHeartOS Ready. Verify state before retrying." % type(exc).__name__
            return dict(envelope, error=dict(code=-32000, message=msg))


def main():
    bridge = Bridge()
    try:
        if sys.argv[1:] == ["--check"]:
            bridge.connect()
            tools = bridge.forward(rpc("tools/list"))["result"]["tools"]
            if not bridge.session:
                raise ConnectionError("cached tools only")
            print("Live tools:", len(tools))
            return
        for line in sys.stdin.buffer:
            try:
                reply = bridge.forward(json.loads(line))
            except Exception:
                reply = dict(jsonrpc="2.0", id=None, error=dict(code=-32600, message="Invalid request"))
            if reply is not None:
                print(json.dumps(reply, ensure_ascii=True), flush=True)
    finally:
        bridge.close()


if __name__ == "__main__":
    main()

