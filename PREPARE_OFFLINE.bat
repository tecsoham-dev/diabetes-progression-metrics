@echo off
setlocal
cd /d "%~dp0"

set "PY=py"
where py >nul 2>nul
if errorlevel 1 (
    set "PY=python"
    where python >nul 2>nul
    if errorlevel 1 goto no_python
)

echo This downloads Windows-compatible Python wheels for the Python
%PY% --version
echo interpreter shown above. Ideally, use the same Python version and
 echo architecture as the computer where you will present.
echo.
if not exist wheelhouse mkdir wheelhouse
%PY% -m pip download --only-binary=:all: --index-url https://pypi.org/simple --dest wheelhouse -r requirements.txt
if errorlevel 1 goto download_error

echo.
echo Offline packages downloaded into the wheelhouse folder.
echo Keep the entire wheelhouse folder when creating or sharing the ZIP.
pause
exit /b 0

:no_python
echo ERROR: Python was not found. Install Python first.
goto end_error

:download_error
echo ERROR: Could not download all wheels. Check the internet connection
 echo and confirm this Python version has compatible Windows wheels.
goto end_error

:end_error
pause
exit /b 1
