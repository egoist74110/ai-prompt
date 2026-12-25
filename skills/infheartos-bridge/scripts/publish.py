"""Blender startup module. Publish only the built-in server for this logon."""
import ctypes as ct
from ctypes import wintypes as w
import json
import os
import sys

TARGET = "InfHeartOS/LocalScene/v1"
_last = None


class Credential(ct.Structure):
    _fields_ = [
        ("Flags", w.DWORD), ("Type", w.DWORD), ("TargetName", w.LPWSTR),
        ("Comment", w.LPWSTR), ("LastWritten", w.FILETIME),
        ("CredentialBlobSize", w.DWORD), ("CredentialBlob", ct.c_void_p),
        ("Persist", w.DWORD), ("AttributeCount", w.DWORD),
        ("Attributes", ct.c_void_p), ("TargetAlias", w.LPWSTR), ("UserName", w.LPWSTR)
    ]


def publish(snapshot):
    global _last
    if snapshot["status"] != "ready" or snapshot["host"] != "127.0.0.1":
        return
    state = (snapshot["port"], snapshot["token"])
    if not state[1] or state == _last:
        return
    data = json.dumps([os.getpid(), *state]).encode("ascii")
    buf = ct.create_string_buffer(data)
    cred = Credential(Type=1, TargetName=TARGET, CredentialBlobSize=len(data),
                      CredentialBlob=ct.addressof(buf), Persist=1, UserName="Blender")
    write = ct.WinDLL("Advapi32", use_last_error=True).CredWriteW
    write.argtypes = [ct.POINTER(Credential), w.DWORD]
    write.restype = w.BOOL
    if not write(ct.byref(cred), 0):
        raise ct.WinError(ct.get_last_error())
    _last = state


def tick():
    global _last
    try:
        module = sys.modules.get("InfHeartOS.src.studio.agent")
        if module and hasattr(module, "get_builtin_mcp_server"):
            publish(module.get_builtin_mcp_server().snapshot())
    except Exception as e:
        print("InfHeartOS bridge unavailable:", type(e).__name__)
        return 10.0
    return 1.0


def register():
    import bpy
    if sys.platform == "win32" and not bpy.app.background and not bpy.app.factory_startup:
        if not bpy.app.timers.is_registered(tick):
            bpy.app.timers.register(tick, first_interval=2.0, persistent=True)


def unregister():
    import bpy
    if bpy.app.timers.is_registered(tick):
        bpy.app.timers.unregister(tick)

