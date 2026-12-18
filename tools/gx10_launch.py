#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Kurulu Editor başlatıcısı / Installed Editor launcher."""
import argparse, os
from pathlib import Path
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parent)
    p.add_argument("project_file",type=Path,nargs="?",help="Desktop girdisinden gelen proje yolu")
    p.add_argument("--project",type=Path,help="İsteğe bağlı proje yolu")
    p.add_argument("--dry-run",action="store_true")
    a=p.parse_args();root=a.root.resolve()
    if a.project and a.project_file:p.error("Proje yolu yalnızca bir kez verilebilir")
    project=a.project or a.project_file
    launcher=root/"scripts/launch_editor_desktop.sh"
    if not launcher.is_file() or not os.access(launcher,os.X_OK):p.error("Launcher missing")
    if project and not project.is_file():p.error("Proje bulunamadı")
    cmd=[str(launcher)]+([str(project.resolve())] if project else [])
    if a.dry_run:print("Launcher found. Editor not started.");return
    print("GX10 Unreal Engine Lab — independently maintained Unreal Engine fork.",flush=True)
    os.execv(cmd[0],cmd)
if __name__=="__main__":main()
