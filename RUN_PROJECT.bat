@echo off
setlocal
cd /d "%~dp0"

echo ================================================
echo      DIABETES PROGRESSION METRICS PROJECT
echo ================================================
echo.

set "PY=py"
where py >nul 2>nul
if errorlevel 1 (
    set "PY=python"
    where python >nul 2>nul
    if errorlevel 1 goto no_python
)

echo Checking Python...
%PY% --version
if errorlevel 1 goto python_error

echo.
echo Checking required libraries...
%PY% -c "import pandas, matplotlib, seaborn" >nul 2>nul
if errorlevel 1 (
    echo Required libraries are missing.
    if exist "%~dp0wheelhouse\*.whl" (
        echo Installing from the offline wheelhouse...
        %PY% -m pip install --no-index --find-links "%~dp0wheelhouse" -r requirements.txt
    ) else (
        echo Installing from the official Python Package Index (internet required)...
        %PY% -m pip install --index-url https://pypi.org/simple -r requirements.txt
    )
    if errorlevel 1 goto install_error
) else (
    echo All required libraries are ready.
)

echo.
echo Starting the project...
echo Close the chart window to finish the program.
echo.
%PY% main.py
if errorlevel 1 goto run_error

echo.
echo Project run finished.
pause
exit /b 0

:no_python
echo ERROR: Python was not found.
echo Install Python and make sure 'py' or 'python' works in the terminal.
goto end_error

:python_error
echo ERROR: Python could not be started.
goto end_error

:install_error
echo.
echo ERROR: Library installation failed.
echo Check Python compatibility, internet access, or the offline wheelhouse.
echo See README.txt for setup instructions.
goto end_error

:run_error
echo.
echo ERROR: The project did not finish successfully.
echo Check the error message above.
goto end_error

:end_error
pause
exit /b 1
