@echo off
cd /d "%~dp0.."
call scripts\run_python.cmd "python\autostart.py" uninstall
echo.
pause
