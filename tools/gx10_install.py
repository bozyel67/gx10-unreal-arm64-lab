#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Public kurulum planı / Public installation plan."""
import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from gx10_preflight import inspect

COMMIT = "3eff67728f3af055923319b71972e86b39cc77bd"
STAGES = ("source", "toolchain", "gitdependencies", "python", "native_inputs",
          "bootstrap_tools", "editor", "cef_desktop", "validate")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--budget-gib", type=int, default=100)
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--approve-build", action="store_true")
    args = parser.parse_args()
    if args.budget_gib < 1:
        parser.error("Budget must be positive")
    if args.execute or args.approve_build:
        parser.error("INSTALLER_NOT_READY: portable build hooks are incomplete; execution is disabled.")
    check = inspect(args.root.resolve(), args.budget_gib)
    print(json.dumps({"mode": "DRY_RUN", "installer": "INSTALLER_NOT_READY",
                      "engine_commit": COMMIT, "stages": STAGES, "preflight": check}, indent=2))
    return 0 if check["ready"] else 2

if __name__ == "__main__":
    raise SystemExit(main())
