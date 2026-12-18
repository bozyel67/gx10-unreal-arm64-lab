#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Linux ARM64 için salt okunur önkontrol / Read-only Linux ARM64 preflight."""
import argparse, json, platform, shutil, subprocess
from pathlib import Path
GIB=2**30
def parent(path):
    path=Path(path).resolve()
    while not path.exists():path=path.parent
    return path
def command(args):
    if not shutil.which(args[0]):return False
    try:return subprocess.run(args,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=20).returncode==0
    except (OSError,subprocess.TimeoutExpired):return False
def inspect(root,budget):
    free=shutil.disk_usage(parent(root)).free
    checks={"linux_arm64":platform.system()=="Linux" and platform.machine() in ("aarch64","arm64"),
            "disk":budget>=1 and free>=(50+budget)*GIB,
            "git":command(["git","--version"]),"gcc":command(["gcc","--version"]),
            "make":command(["make","--version"]),"cmake":command(["cmake","--version"]),"nvidia":command(["nvidia-smi","-L"]),
            "vulkan":command(["vulkaninfo","--summary"])}
    return {"checks":checks,"free_gib":round(free/GIB,3),"reserve_gib":50,
            "budget_gib":budget,"ready":all(checks.values())}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,required=True)
    p.add_argument("--budget-gib",type=int,default=100)
    a=p.parse_args();r=inspect(a.root,a.budget_gib)
    print(json.dumps(r,indent=2));return 0 if r["ready"] else 2
if __name__=="__main__":raise SystemExit(main())
