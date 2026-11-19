@echo off
REM ComfyUI Face Swap UI Launcher
REM Secure, sandboxed execution with venv isolation
REM Author: System Administrator
REM Version: 1.0.0
REM Requirements: ComfyUI setup completed via setup_safe.ps1

setlocal enabledelayedexpansion

REM ========================================================================
REM Configuration
REM ========================================================================

REM Installation path (optional 1st argument; defaults to setup_safe.ps1 default)
REM Pass --lan as 1st or 2nd argument to bind 0.0.0.0 instead of 127.0.0.1
set "INSTALL_PATH=%~1"
set "UI_HOST=127.0.0.1"
if /I "%~1"=="--lan" set "INSTALL_PATH=C:\ComfyUI-Setup"
if /I "%~1"=="--lan" set "UI_HOST=0.0.0.0"
if /I "%~2"=="--lan" set "UI_HOST=0.0.0.0"
if "%INSTALL_PATH%"=="" set "INSTALL_PATH=C:\ComfyUI-Setup"
set "COMFYUI_PATH=%INSTALL_PATH%\ComfyUI"
set "VENV_PATH=%COMFYUI_PATH%\venv"
set "ACTIVATE_SCRIPT=%VENV_PATH%\Scripts\activate.bat"

REM UI Server configuration
set UI_PORT=8188
set UI_URL=http://%UI_HOST%:%UI_PORT%

REM ========================================================================
REM Validation
REM ========================================================================

echo.
echo ========================================================================
echo ComfyUI Face Swap UI Launcher
echo ========================================================================
echo.

REM Check if installation path exists
if not exist "%COMFYUI_PATH%" (
    echo ERROR: ComfyUI installation not found at: %COMFYUI_PATH%
    echo Please run setup_safe.ps1 first to set up the environment.
    echo.
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "%VENV_PATH%" (
    echo ERROR: Virtual environment not found at: %VENV_PATH%
    echo Please run setup_safe.ps1 first to set up the environment.
    echo.
    pause
    exit /b 1
)

REM Check if activate script exists
if not exist "%ACTIVATE_SCRIPT%" (
    echo ERROR: Virtual environment activation script not found: %ACTIVATE_SCRIPT%
    echo The virtual environment may be corrupted.
    echo.
    pause
    exit /b 1
)

REM Check if main.py exists
if not exist "%COMFYUI_PATH%\main.py" (
    echo ERROR: ComfyUI main.py not found at: %COMFYUI_PATH%\main.py
    echo The ComfyUI installation may be incomplete.
    echo.
    pause
    exit /b 1
)

echo Installation path: %COMFYUI_PATH%
echo Virtual environment: %VENV_PATH%
echo UI Server: %UI_URL%
echo.

REM ========================================================================
REM Activate Virtual Environment
REM ========================================================================

echo Activating virtual environment...
call "%ACTIVATE_SCRIPT%"

if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    echo Check that the virtual environment is properly configured.
    echo.
    pause
    exit /b 1
)

echo Virtual environment activated successfully.
echo.

REM ========================================================================
REM Launch ComfyUI UI Server
REM ========================================================================

echo Starting ComfyUI UI Server...
echo.
echo Server will be available at: %UI_URL%
echo Press Ctrl+C to stop the server.
echo.

REM Change to ComfyUI directory
cd /d "%COMFYUI_PATH%"

if errorlevel 1 (
    echo ERROR: Failed to change to ComfyUI directory
    echo.
    pause
    exit /b 1
)

REM Launch ComfyUI with UI
REM Arguments:
REM   --listen %UI_HOST%    : Bind address (127.0.0.1 localhost by default; pass --lan for 0.0.0.0)
REM   --port %UI_PORT%      : Port number (default 8188)
REM   --preview-method auto : Automatically select best preview method
python main.py --listen %UI_HOST% --port %UI_PORT% --preview-method auto

if errorlevel 1 (
    echo.
    echo ERROR: ComfyUI failed to start
    echo Check the error messages above for details.
    echo Common issues:
    echo   - Missing dependencies (run setup_safe.ps1 again)
    echo   - Port %UI_PORT% already in use
    echo   - Corrupted virtual environment
    echo.
    pause
    exit /b 1
)

REM ========================================================================
REM Cleanup
REM ========================================================================

echo.
echo ComfyUI UI Server stopped.
pause
