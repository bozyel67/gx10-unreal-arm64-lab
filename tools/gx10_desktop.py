#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""GX10 Editor için tutarlı bir XDG masaüstü girdisi üretir."""
import argparse,os,tempfile
from pathlib import Path

def render(root,icon):
 launcher=root/'gx10_launch.py'
 if not launcher.is_file() or not os.access(launcher,os.X_OK):
  raise ValueError('Çalıştırılabilir Editor başlatıcısı bulunamadı.')
 def quote(s):
  return '"'+str(s).replace('\\','\\\\').replace('"','\\"').replace('`','\\`').replace('$','\\$').replace('%','%%')+'"'
 return ('[Desktop Entry]\nVersion=1.0\nType=Application\nName=Unreal Engine 5.9\n'
         'Comment=GX10 Native ARM64 Unreal Editor\n'
         f'Exec={quote(launcher)} %f\nPath={root}\nTryExec={launcher}\n'
         f'Icon={icon}\nTerminal=false\nStartupNotify=false\n'
         'StartupWMClass=UnrealEditor\nDBusActivatable=false\nCategories=Development;IDE;\n')

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--root',type=Path,required=True)
 p.add_argument('--output',type=Path,required=True)
 p.add_argument('--icon',default='gx10-unreal-editor')
 p.add_argument('--shortcut',action='store_true')
 p.add_argument('--replace',action='store_true')
 a=p.parse_args()
 try:content=render(a.root.resolve(),a.icon)
 except ValueError as e:p.error(str(e))
 if a.output.exists() and not a.replace:p.error('Çıktı zaten var. Üzerine yazılmadı.')
 a.output.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=a.output.parent,delete=False) as f:
  temp=Path(f.name);f.write(content)
 temp.chmod(0o755 if a.shortcut else 0o644)
 os.replace(temp,a.output)
if __name__=='__main__':main()
