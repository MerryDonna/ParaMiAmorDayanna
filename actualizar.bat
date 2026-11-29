@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py generar.py
) else (
  where python >nul 2>nul
  if %errorlevel%==0 (
    python generar.py
  ) else (
    echo No se encontro Python. Instalalo desde https://www.python.org/downloads/
    echo o edita config.js a mano (ver LEEME.txt).
  )
)
echo.
pause
