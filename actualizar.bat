@echo off
cd /d "%~dp0"
set "ARCHIVO=%~1"
if not defined ARCHIVO set /p ARCHIVO=Ruta del Excel historico: 
python tools\actualizar.py "%ARCHIVO%"
pause
