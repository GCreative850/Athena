@echo off
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (
  python athena_desktop\install.py
) else (
  py -3 athena_desktop\install.py
)
if errorlevel 1 (
  echo Desktop mode requires Python 3.11 or newer.
  if exist athena_desktop\Pocket.html start "" athena_desktop\Pocket.html
  pause
)
