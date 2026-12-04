@echo off
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\recursos.ps1"
start "" http://localhost:8765/
python -m http.server 8765
pause
