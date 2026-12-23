@echo off
setlocal
set "PY=%~dp0.venv\Scripts\python.exe"
if not exist "%PY%" (
 echo Run setup.ps1 first.
 exit /b 1
)
if "%~1"=="" (
 "%PY%" "%~dp0runner.py" --clipboard
 pause
) else (
 "%PY%" "%~dp0runner.py" "%~1"
)
