@echo off
setlocal
cd /d "%~dp0"
title T25 - Comunicaciones Satelitales

rem Primero probar el lanzador oficial de Python para Windows.
where py >nul 2>&1
if not errorlevel 1 (
    py -3 -c "import tkinter" >nul 2>&1
    if not errorlevel 1 (
        py -3 app.py
        if errorlevel 1 goto fallo
        exit /b 0
    )
)

rem Si no existe py, probar python directamente.
where python >nul 2>&1
if not errorlevel 1 (
    python -c "import tkinter" >nul 2>&1
    if not errorlevel 1 (
        python app.py
        if errorlevel 1 goto fallo
        exit /b 0
    )
)

echo.
echo No se pudo iniciar el simulador.
echo.
echo Este programa requiere Python 3 con el componente Tkinter instalado.
echo Python puede no estar instalado, no estar en el PATH o no incluir Tkinter.
echo.
echo Para solucionarlo:
echo   1. Instala Python 3 desde https://www.python.org/downloads/
echo   2. Durante la instalacion, activa "Add python.exe to PATH" si aparece.
echo   3. Asegurate de instalar el componente "tcl/tk and IDLE".
echo   4. Cierra esta ventana y vuelve a abrir ABRIR_SIMULADOR.bat.
echo.
echo Si no puedes instalar Python, abre index.html como alternativa
echo independiente en un navegador. No es la version de escritorio Python.
echo.
pause
exit /b 1

:fallo
echo.
echo El simulador no pudo ejecutarse correctamente.
echo Revisa el error que aparece arriba y verifica la instalacion de Python 3.
echo.
pause
exit /b 1
