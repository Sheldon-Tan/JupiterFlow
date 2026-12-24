@echo off
setlocal
cd /d "%~dp0.."
python -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>&1
if not errorlevel 1 goto python
py -3 -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>&1
if not errorlevel 1 goto launcher
echo Install Python 3.10 or newer from https://www.python.org/downloads/windows/
echo Enable the Python launcher or add Python to PATH, then try again.
exit /b 1
:python
python %*
exit /b %errorlevel%
:launcher
py -3 %*
exit /b %errorlevel%
