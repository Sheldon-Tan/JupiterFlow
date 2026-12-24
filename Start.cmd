@echo off
setlocal
cd /d "%~dp0"
call scripts\run_python.cmd "python\first_run.py" %*
if errorlevel 1 (
    echo JupiterFlow could not start. See the message above.
    if /i not "%~1"=="--prepare-only" if /i not "%~2"=="--prepare-only" pause
    exit /b 1
)
