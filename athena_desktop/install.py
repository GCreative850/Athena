"""Copy just the Athena runtime into the current user's home."""
from pathlib import Path
import os
import shutil
import sys
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MODULES = ['__init__', 'core/__init__', 'core/registry', 'core/types',
           'core/utils', 'core/paths','core/events','security/__init__','security/file_utils', 'server/__init__',
           'server/session_store', 'server/ultron_safety']
FILES = ['src/ultron/'+x+'.py' for x in MODULES]+[
    'LICENSE','NOTICE','athena_desktop/app.py','athena_desktop/app.html']


def install(dest):
    for name in FILES:
        target = dest/name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT/name,target)
    for optional in ['personal.json','Pocket.html']:
        src = ROOT/'athena_desktop'/optional
        target = dest/'athena_desktop'/optional
        if src.exists() and (not target.exists() or optional=='Pocket.html'):
            shutil.copy2(src,target)
    return dest/'athena_desktop/app.py'


if __name__ == '__main__':
    if os.name == 'posix':
        os.umask(0o077)
    entry = install(Path.home()/'.athena-local/runtime')
    print('Installed',entry,flush=True)
    if '--install-only' not in sys.argv:
        sys.exit(subprocess.call([sys.executable,str(entry)]))
