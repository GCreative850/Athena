#!/bin/bash
cd "$(dirname "$0")" || exit 1
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
for py in python3.13 python3.12 python3.11 python3; do
  if command -v "$py" >/dev/null && "$py" -c 'import sys;sys.exit(sys.version_info<(3,11))' 2>/dev/null; then
    "$py" athena_desktop/install.py && exit 0
    break
  fi
done
echo 'Desktop mode needs Python 3.11+. See README for setup.'
if [ -f athena_desktop/Pocket.html ]; then open athena_desktop/Pocket.html; fi
read -r -p 'Press Return to close.'
