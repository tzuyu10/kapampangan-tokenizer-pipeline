@echo off
setlocal
for %%I in ("%~dp0..") do set "PIPELINE_ROOT=%%~fI"
cd /d "%PIPELINE_ROOT%"
set "PIP_CACHE_DIR=%PIPELINE_ROOT%\.cache\pip"
set "HF_HOME=%PIPELINE_ROOT%\.cache\huggingface"
set "PYTHONNOUSERSITE=1"
set "PYTHONPATH="
if exist "%PIPELINE_ROOT%\.venv-translation\Scripts\python.exe" goto install
py -3.12 -c "import sys" >nul 2>&1
if errorlevel 1 goto python311
py -3.12 -m venv "%PIPELINE_ROOT%\.venv-translation"
if errorlevel 1 goto failed
goto install
:python311
py -3.11 -c "import sys" >nul 2>&1
if errorlevel 1 goto python313
py -3.11 -m venv "%PIPELINE_ROOT%\.venv-translation"
if errorlevel 1 goto failed
goto install
:python313
py -3.13 -c "import sys" >nul 2>&1
if errorlevel 1 goto pythonpath
py -3.13 -m venv "%PIPELINE_ROOT%\.venv-translation"
if errorlevel 1 goto failed
goto install
:pythonpath
python -c "import sys; sys.exit(0 if sys.version_info[:2] in ((3,11),(3,12),(3,13)) else 1)" >nul 2>&1
if errorlevel 1 (
  echo Install Python 3.11, 3.12, or 3.13 with the Windows launcher or add it to PATH.
  goto failed
)
python -m venv "%PIPELINE_ROOT%\.venv-translation"
if errorlevel 1 goto failed
:install
"%PIPELINE_ROOT%\.venv-translation\Scripts\python.exe" -c "import sys, struct, sysconfig; sys.exit(0 if sys.version_info[:2] in ((3,11),(3,12),(3,13)) and struct.calcsize('P') == 8 and not sysconfig.get_config_var('Py_GIL_DISABLED') else 1)"
if errorlevel 1 (
  echo The translation environment requires standard 64-bit Python 3.11, 3.12, or 3.13.
  echo Rename .venv-translation to keep it as a backup, then rerun setup with a supported Python.
  goto failed
)
"%PIPELINE_ROOT%\.venv-translation\Scripts\python.exe" --version
"%PIPELINE_ROOT%\.venv-translation\Scripts\python.exe" -m pip install -r "%PIPELINE_ROOT%\webapp\backend\requirements-translation.txt"
if errorlevel 1 goto failed
echo Setup complete. Run webapp\start-translation-backend.cmd.
exit /b 0
:failed
echo Setup failed. Resolve the error above before starting the backend.
pause
exit /b 1
