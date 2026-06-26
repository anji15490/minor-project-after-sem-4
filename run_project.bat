@echo off
setlocal
cd /d "%~dp0"

echo Checking Python availability...
where python >nul 2>nul
if errorlevel 1 (
    where py >nul 2>nul
    if errorlevel 1 (
        echo Python was not found. Install Python 3.10+ and add it to PATH.
        pause
        exit /b 1
    )
    set "PYEXEC=py"
) else (
    set "PYEXEC=python"
)

echo Installing dependencies...
%PYEXEC% -m pip install -r requirements.txt
if errorlevel 1 (
    echo Failed to install dependencies.
    pause
    exit /b 1
)

echo Running traffic pattern analysis...
%PYEXEC% .\Source_Code\main.py
if errorlevel 1 (
    echo The script exited with an error.
    pause
    exit /b 1
)

echo Completed successfully.
pause
