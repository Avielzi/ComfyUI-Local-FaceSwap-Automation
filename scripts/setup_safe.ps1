# ComfyUI Face Swap Setup Script (PowerShell)
# Secure, sandboxed installation with venv isolation
# Author: System Administrator
# Version: 1.0.0
# Requirements: Git, Python 3.10+, Administrator privileges

param(
    [string]$InstallPath = "C:\ComfyUI-Setup",
    [string]$PythonVersion = "3.10",
    [bool]$EnableVideoSupport = $true,
    [bool]$EnableFaceSwap = $true,
    [string]$ModelSource = "https://huggingface.co/facefusion/models/resolve/main",
    [string]$CustomModelUrl = "",
    [switch]$BindLan = $false
)

# ============================================================================
# Configuration
# ============================================================================

$ErrorActionPreference = "Stop"
$WarningPreference = "Continue"
$listenAddress = if ($BindLan) { "0.0.0.0" } else { "127.0.0.1" }

# Color output for better readability
function Write-Status {
    param([string]$Message, [string]$Type = "Info")
    $timestamp = Get-Date -Format "HH:mm:ss"
    switch ($Type) {
        "Success" { Write-Host "[$timestamp] ✓ $Message" -ForegroundColor Green }
        "Error"   { Write-Host "[$timestamp] ✗ $Message" -ForegroundColor Red }
        "Warning" { Write-Host "[$timestamp] ⚠ $Message" -ForegroundColor Yellow }
        "Info"    { Write-Host "[$timestamp] ℹ $Message" -ForegroundColor Cyan }
        default   { Write-Host "[$timestamp] $Message" }
    }
}

# ============================================================================
# Prerequisite Checks
# ============================================================================

Write-Status "ComfyUI Face Swap Setup - Starting Installation" "Info"
Write-Status "Installation Path: $InstallPath" "Info"
Write-Status "Video Support: $EnableVideoSupport" "Info"
Write-Status "Face Swap (ReActor): $EnableFaceSwap" "Info"
Write-Status "Model Source: $(if ($CustomModelUrl) { $CustomModelUrl } else { $ModelSource })" "Info"
Write-Status "UI Bind Address: ${listenAddress}:8188 $(if ($BindLan) { '(LAN opt-in enabled)' } else { '(localhost only - safe default)' })" "Info"
Write-Status "" "Info"

# Check if running as Administrator
Write-Status "Checking Administrator privileges..." "Info"
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    Write-Status "ERROR: This script must be run as Administrator" "Error"
    Write-Status "Please right-click PowerShell and select 'Run as Administrator'" "Warning"
    exit 1
}
Write-Status "Administrator privileges confirmed" "Success"

# Check if Git is installed
Write-Status "Checking Git installation..." "Info"
try {
    $gitVersion = git --version 2>&1
    Write-Status "Git found: $gitVersion" "Success"
} catch {
    Write-Status "ERROR: Git is not installed or not in PATH" "Error"
    Write-Status "Please install Git from https://git-scm.com/download/win" "Warning"
    exit 1
}

# Check if Python is installed
Write-Status "Checking Python installation..." "Info"
try {
    $pythonVersion = python --version 2>&1
    Write-Status "Python found: $pythonVersion" "Success"
    
    # Verify Python version is 3.10+
    if ($pythonVersion -match "Python (\d+\.\d+)") {
        $version = [version]$matches[1]
        $requiredVersion = [version]"3.10"
        if ($version -lt $requiredVersion) {
            Write-Status "ERROR: Python $requiredVersion or higher is required (found $version)" "Error"
            exit 1
        }
    }
} catch {
    Write-Status "ERROR: Python is not installed or not in PATH" "Error"
    Write-Status "Please install Python 3.10+ from https://www.python.org/downloads/" "Warning"
    exit 1
}

# ============================================================================
# Create Installation Directory
# ============================================================================

Write-Status "Setting up installation directory..." "Info"
if (Test-Path $InstallPath) {
    Write-Status "Directory already exists: $InstallPath" "Warning"
} else {
    try {
        New-Item -ItemType Directory -Path $InstallPath -Force | Out-Null
        Write-Status "Created directory: $InstallPath" "Success"
    } catch {
        Write-Status "ERROR: Failed to create directory: $_" "Error"
        exit 1
    }
}

# ============================================================================
# Clone ComfyUI Repository
# ============================================================================

Write-Status "Cloning ComfyUI repository..." "Info"
$comfyuiPath = Join-Path $InstallPath "ComfyUI"

if (Test-Path $comfyuiPath) {
    Write-Status "ComfyUI directory already exists, skipping clone" "Warning"
} else {
    try {
        Push-Location $InstallPath
        git clone https://github.com/comfyanonymous/ComfyUI.git
        Write-Status "ComfyUI repository cloned successfully" "Success"
        Pop-Location
    } catch {
        Write-Status "ERROR: Failed to clone ComfyUI: $_" "Error"
        exit 1
    }
}

# ============================================================================
# Create Virtual Environment
# ============================================================================

Write-Status "Creating Python virtual environment..." "Info"
$venvPath = Join-Path $comfyuiPath "venv"

try {
    Push-Location $comfyuiPath
    if (Test-Path $venvPath) {
        Write-Status "Virtual environment already exists, skipping creation" "Warning"
    } else {
        python -m venv venv
        Write-Status "Virtual environment created successfully" "Success"
    }
} catch {
    Write-Status "ERROR: Failed to create virtual environment: $_" "Error"
    exit 1
} finally {
    Pop-Location
}

# ============================================================================
# Activate Virtual Environment & Install Dependencies
# ============================================================================

Write-Status "Activating virtual environment..." "Info"
$activateScript = Join-Path $venvPath "Scripts\Activate.ps1"

try {
    & $activateScript
    Write-Status "Virtual environment activated" "Success"
} catch {
    Write-Status "ERROR: Failed to activate virtual environment: $_" "Error"
    exit 1
}

# Install ComfyUI base requirements
Write-Status "Installing ComfyUI base requirements..." "Info"
try {
    Push-Location $comfyuiPath
    pip install --upgrade pip setuptools wheel
    pip install -r requirements.txt
    Write-Status "ComfyUI base requirements installed successfully" "Success"
} catch {
    Write-Status "ERROR: Failed to install base requirements: $_" "Error"
    exit 1
} finally {
    Pop-Location
}

# ============================================================================
# Clone Custom Nodes
# ============================================================================

Write-Status "Setting up custom nodes..." "Info"
$customNodesPath = Join-Path $comfyuiPath "custom_nodes"

# Create custom_nodes directory if it doesn't exist
if (-not (Test-Path $customNodesPath)) {
    New-Item -ItemType Directory -Path $customNodesPath -Force | Out-Null
}

# Clone ComfyUI-ReActor (Face Swap)
if ($EnableFaceSwap) {
    Write-Status "Cloning ComfyUI-ReActor..." "Info"
    $reactorPath = Join-Path $customNodesPath "ComfyUI-ReActor"
    
    if (Test-Path $reactorPath) {
        Write-Status "ComfyUI-ReActor already exists, skipping clone" "Warning"
    } else {
        try {
            Push-Location $customNodesPath
            git clone https://github.com/Gourieff/comfyui-reactor-node.git ComfyUI-ReActor
            Write-Status "ComfyUI-ReActor cloned successfully" "Success"
            Pop-Location
        } catch {
            Write-Status "ERROR: Failed to clone ComfyUI-ReActor: $_" "Error"
            exit 1
        }
    }
    
    # Install ReActor requirements
    Write-Status "Installing ComfyUI-ReActor requirements..." "Info"
    $reactorRequirements = Join-Path $reactorPath "requirements.txt"
    if (Test-Path $reactorRequirements) {
        try {
            pip install -r $reactorRequirements
            Write-Status "ComfyUI-ReActor requirements installed successfully" "Success"
        } catch {
            Write-Status "ERROR: Failed to install ReActor requirements: $_" "Error"
            exit 1
        }
    }
}

# Clone ComfyUI-VideoHelperSuite (Video Support)
if ($EnableVideoSupport) {
    Write-Status "Cloning ComfyUI-VideoHelperSuite..." "Info"
    $vhsPath = Join-Path $customNodesPath "ComfyUI-VideoHelperSuite"
    
    if (Test-Path $vhsPath) {
        Write-Status "ComfyUI-VideoHelperSuite already exists, skipping clone" "Warning"
    } else {
        try {
            Push-Location $customNodesPath
            git clone https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite.git
            Write-Status "ComfyUI-VideoHelperSuite cloned successfully" "Success"
            Pop-Location
        } catch {
            Write-Status "ERROR: Failed to clone ComfyUI-VideoHelperSuite: $_" "Error"
            exit 1
        }
    }
    
    # Install VHS requirements
    Write-Status "Installing ComfyUI-VideoHelperSuite requirements..." "Info"
    $vhsRequirements = Join-Path $vhsPath "requirements.txt"
    if (Test-Path $vhsRequirements) {
        try {
            pip install -r $vhsRequirements
            Write-Status "ComfyUI-VideoHelperSuite requirements installed successfully" "Success"
        } catch {
            Write-Status "ERROR: Failed to install VHS requirements: $_" "Error"
            exit 1
        }
    }
}

# ============================================================================
# Download Models
# ============================================================================

if ($EnableFaceSwap) {
    Write-Status "Setting up Face Swap models..." "Info"
    
    $modelsPath = Join-Path $comfyuiPath "models\insightface"
    if (-not (Test-Path $modelsPath)) {
        New-Item -ItemType Directory -Path $modelsPath -Force | Out-Null
        Write-Status "Created models directory: $modelsPath" "Success"
    }
    
    # Determine model URL
    $modelUrl = if ($CustomModelUrl) { $CustomModelUrl } else { "$ModelSource/inswapper_128.onnx" }
    $modelPath = Join-Path $modelsPath "inswapper_128.onnx"
    
    if (Test-Path $modelPath) {
        Write-Status "Model already exists: $modelPath" "Warning"
    } else {
        Write-Status "Downloading inswapper_128.onnx model..." "Info"
        Write-Status "Source: $modelUrl" "Info"
        
        try {
            $progressPreference = 'SilentlyContinue'
            Invoke-WebRequest -Uri $modelUrl -OutFile $modelPath -UseBasicParsing
            $fileSize = (Get-Item $modelPath).Length / 1MB
            Write-Status "Model downloaded successfully (${fileSize:F2} MB)" "Success"
        } catch {
            Write-Status "ERROR: Failed to download model: $_" "Error"
            Write-Status "Please download manually from: $modelUrl" "Warning"
            Write-Status "Save to: $modelPath" "Warning"
        }
    }
}

# ============================================================================
# Create Batch Runner Script
# ============================================================================

Write-Status "Creating batch runner script..." "Info"
$batchScriptPath = Join-Path $InstallPath "run_ui.bat"

$batchContent = @"
@echo off
REM ComfyUI Face Swap UI Launcher
REM Activates venv and launches ComfyUI with UI

setlocal enabledelayedexpansion

cd /d "$comfyuiPath"

REM Activate virtual environment
call venv\Scripts\activate.bat

if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo.
echo Starting ComfyUI UI Server...
echo.

REM Launch ComfyUI with safe localhost default (0.0.0.0 only if -BindLan was passed)
python main.py --listen $listenAddress --port 8188 --preview-method auto

if errorlevel 1 (
    echo.
    echo ERROR: ComfyUI failed to start
    pause
    exit /b 1
)

pause
"@

try {
    Set-Content -Path $batchScriptPath -Value $batchContent -Encoding ASCII
    Write-Status "Batch runner script created: $batchScriptPath" "Success"
} catch {
    Write-Status "ERROR: Failed to create batch script: $_" "Error"
    exit 1
}

# ============================================================================
# Completion Summary
# ============================================================================

Write-Status "" "Info"
Write-Status "========================================" "Info"
Write-Status "Installation Complete!" "Success"
Write-Status "========================================" "Info"
Write-Status "" "Info"

Write-Status "Installation Summary:" "Info"
Write-Status "  Location: $InstallPath" "Info"
Write-Status "  ComfyUI: $comfyuiPath" "Info"
Write-Status "  Virtual Environment: $venvPath" "Info"
Write-Status "  Custom Nodes: $customNodesPath" "Info"

if ($EnableFaceSwap) {
    Write-Status "  Face Swap (ReActor): Enabled" "Info"
    Write-Status "  Model Path: $(Join-Path $comfyuiPath 'models\insightface')" "Info"
}

if ($EnableVideoSupport) {
    Write-Status "  Video Support (VHS): Enabled" "Info"
}

Write-Status "" "Info"
Write-Status "Next Steps:" "Info"
Write-Status "  1. Navigate to: $InstallPath" "Info"
Write-Status "  2. Run: run_ui.bat" "Info"
Write-Status "  3. Open browser to: http://127.0.0.1:8188" "Info"
Write-Status "" "Info"

Write-Status "For more information, visit:" "Info"
Write-Status "  ComfyUI: https://github.com/comfyanonymous/ComfyUI" "Info"
Write-Status "  ReActor: https://github.com/Gourieff/comfyui-reactor-node" "Info"
Write-Status "  VHS: https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite" "Info"

Write-Status "" "Info"
Write-Status "Setup script completed successfully!" "Success"
