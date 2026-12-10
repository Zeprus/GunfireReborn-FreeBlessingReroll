#!/usr/bin/env python3
"""Compile py/freeblessingreroll.py into payload/freeblessingreroll.bin - a raw
m1logic4 marshal code-object blob for cl_interface.UpdateLogicScriptByteCode.

Must run under the stock py36 interpreter:
  game/py-source/work/gfrcomp/python.exe build_payload.py
"""
import os
import sys

PROJECT = os.path.dirname(os.path.abspath(__file__))
PYSRC = os.path.normpath(os.path.join(PROJECT, r"..\..\game\py-source\lib"))
sys.path.insert(0, PYSRC)

import emit  # noqa: E402


def main():
    src_path = os.path.join(PROJECT, "py", "freeblessingreroll.py")
    out_dir = os.path.join(PROJECT, "payload")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir)

    src = open(src_path, "r", encoding="utf8").read()
    co = compile(src, "freeblessingreroll.py", "exec")
    blob = emit.emit_code(co)

    assert blob and (blob[0] & 0x7F) == 0x63, "not a marshalled code object"
    assert len(blob) <= 47104, "exceeds the CallPyFunc packet size limit"

    out_path = os.path.join(out_dir, "freeblessingreroll.bin")
    open(out_path, "wb").write(blob)
    print("[payload] wrote", out_path, len(blob), "bytes")


if __name__ == "__main__":
    main()
