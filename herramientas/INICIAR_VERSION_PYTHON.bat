@echo off
setlocal
cd /d "%~dp0.."
where py >nul 2>&1
if not errorlevel 1 (
  py app.py
  exit /b %errorlevel%
)
where python >nul 2>&1
if not errorlevel 1 (
  python app.py
  exit /b %errorlevel%
)
echo No se encontro Python en este equipo.
echo Para usar el simulador sin instalar Python, abre index.html.
pause
exit /b 1
