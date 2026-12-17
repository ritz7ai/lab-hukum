@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  echo Run setup.bat first.
  pause
  exit /b 1
)
title Hukum

:loop
rem Install packages again only when requirements.txt has changed.
fc /b requirements.txt .venv\requirements.installed >nul 2>nul
if errorlevel 1 (
  echo Updating packages...
  .venv\Scripts\python -m pip install -r requirements.txt -q --disable-pip-version-check
  copy /y requirements.txt .venv\requirements.installed >nul
)
.venv\Scripts\python hukum.py %*
if %errorlevel%==3 (
  echo.
  echo === Updated. Restarting Hukum ===
  echo.
  goto loop
)
rem 4 = it switched to the floating orb (no console needed), so close this window.
if %errorlevel%==4 exit
pause
