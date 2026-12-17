@echo off
setlocal
cd /d "%~dp0"
echo.
echo === Hukum setup ===
echo.

set "PY="
py -3 -c "import sys; assert sys.version_info >= (3, 10)" >nul 2>nul && set "PY=py -3"
if not defined PY python -c "import sys; assert sys.version_info >= (3, 10)" >nul 2>nul && set "PY=python"
if not defined PY goto nopython

echo Using: %PY%
%PY% -m venv .venv || goto fail
.venv\Scripts\python -m pip install --upgrade pip -q
echo Installing packages (1-2 minutes)...
.venv\Scripts\python -m pip install -r requirements.txt -q || goto fail
if not exist .env copy .env.example .env >nul

echo.
echo Setup done. Now double-click run.bat
echo It asks which AI to use (your Claude or ChatGPT subscription, or an API key)
echo and helps you sign in.
echo.
pause
exit /b 0

:nopython
echo Python 3.10 or newer was not found. Installing Python 3.12 with winget...
winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
echo.
echo Close this window and double-click setup.bat again.
pause
exit /b 1

:fail
echo.
echo Setup failed. Scroll up to see the error.
pause
exit /b 1
