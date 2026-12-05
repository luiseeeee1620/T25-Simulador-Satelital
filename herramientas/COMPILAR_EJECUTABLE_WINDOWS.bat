@echo off
setlocal
cd /d "%~dp0.."
where py >nul 2>&1
if not errorlevel 1 (
    set "PY=py"
) else (
    where python >nul 2>&1
    if errorlevel 1 (
        echo Python no esta instalado o no figura en PATH.
        echo Puedes abrir index.html sin Python ni conexion a Internet.
        pause
        exit /b 1
    )
    set "PY=python"
)
%PY% -m PyInstaller --version >nul 2>&1
if errorlevel 1 (
    echo Falta PyInstaller. Instalalo con: %PY% -m pip install pyinstaller
    pause
    exit /b 1
)
%PY% -m PyInstaller --onefile --windowed --clean --name "T25_Retardo_GEO_LEO" app.py
if errorlevel 1 (
    echo No se pudo compilar. Revisa los errores mostrados arriba.
    pause
    exit /b 1
)
echo Archivo creado: dist\T25_Retardo_GEO_LEO.exe
echo Ese archivo se puede ejecutar en Windows sin tener Python instalado.
pause
