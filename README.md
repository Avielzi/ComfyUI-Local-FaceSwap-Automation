# ComfyUI Local Face Swap Automation

**[עברית](README.he.md) | English**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/downloads/)
[![Platform: Windows](https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows)](https://www.microsoft.com/windows)
[![GPU: NVIDIA](https://img.shields.io/badge/GPU-NVIDIA-76B900?logo=nvidia)](https://www.nvidia.com)
[![Status: Stable](https://img.shields.io/badge/Status-Stable-brightgreen)](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation/releases)
[![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-blue)](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation/releases/tag/v1.0.0)
[![Local Execution](https://img.shields.io/badge/Execution-Local%20%28Privacy%20First%29-green)](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation)

---

## Overview

**ComfyUI Local Face Swap Automation** is a production-ready, secure automation solution for deploying a **sandboxed, local ComfyUI environment** on Windows with integrated Face Swap (ReActor) and Video Processing (VHS) capabilities.

### Key Features

- **🔒 Zero-Cost Local Execution**: All processing happens on your machine—no cloud dependencies, no API costs
- **🛡️ Sandboxed Environment**: Isolated Python virtual environment (venv) prevents system-wide pollution
- **⚡ One-Click Setup**: PowerShell automation script handles all prerequisites, dependencies, and configuration
- **🎭 Face Swap Ready**: Pre-configured ReActor node with automatic `inswapper_128.onnx` model download
- **🎬 Video Support**: ComfyUI-VideoHelperSuite (VHS) for advanced video processing workflows
- **🔍 Transparent & Auditable**: All scripts are clean, well-commented, and designed for system administrators
- **📋 Production-Grade Error Handling**: Comprehensive validation, status reporting, and troubleshooting guidance
- **🚀 NVIDIA GPU Optimized**: Leverages CUDA for accelerated inference (RTX/GTX series)

---

## Quick Start

### Prerequisites

Before running the setup script, ensure your Windows machine has:

- **Git** (v2.0+) — [Download](https://git-scm.com/download/win)
- **Python 3.10+** — [Download](https://www.python.org/downloads/)
- **Administrator Privileges** — Required for virtual environment setup
- **NVIDIA GPU** (optional but recommended) — For accelerated face swap processing

### Installation

1. **Download the setup script**:
   - Visit the [Releases](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation/releases) page
   - Download `setup_safe.ps1` and `run_ui.bat`
   - Or clone this repository:
     ```powershell
     git clone https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation.git
     cd ComfyUI-Local-FaceSwap-Automation
     ```

2. **Run the setup script** (as Administrator):
   ```powershell
   # Right-click PowerShell → Run as Administrator
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   .\setup_safe.ps1
   ```

3. **Wait for installation** (~10-15 minutes depending on internet speed):
   - Git clones ComfyUI, ReActor, and VHS repositories
   - Creates isolated Python virtual environment
   - Installs all dependencies
   - Downloads the `inswapper_128.onnx` face swap model

4. **Launch ComfyUI**:
   ```powershell
   .\run_ui.bat
   ```
   - Browser opens automatically to `http://127.0.0.1:8188`
   - ComfyUI web interface is ready for use

---

## File Structure

```
ComfyUI-Local-FaceSwap-Automation/
├── setup_safe.ps1              # Main installation script (PowerShell)
├── run_ui.bat                  # UI launcher script (Batch)
├── README.md                   # English documentation
├── README.he.md                # Hebrew documentation
├── LICENSE                     # MIT License
├── CONTRIBUTING.md             # Contribution guidelines
├── CHANGELOG.md                # Version history
├── docs/
│   ├── TROUBLESHOOTING.md      # Common issues & solutions
│   ├── ADVANCED_CONFIG.md      # Custom configurations
│   └── ARCHITECTURE.md         # Technical deep dive
└── scripts/
    ├── setup_safe.ps1          # Source script
    └── run_ui.bat              # Source script
```

---

## Script Details

### `setup_safe.ps1` — Installation Script

**Purpose**: Automates the complete setup of a local, sandboxed ComfyUI environment.

**What it does**:
1. Validates Administrator privileges
2. Checks for Git and Python 3.10+ installation
3. Clones the official ComfyUI repository
4. Creates an isolated Python virtual environment (`venv`)
5. Installs ComfyUI base dependencies
6. Clones and configures ReActor (face swap node)
7. Clones and configures VideoHelperSuite (video processing)
8. Downloads the `inswapper_128.onnx` model from HuggingFace
9. Creates a batch launcher script for easy UI startup

**Parameters**:
```powershell
.\setup_safe.ps1 `
  -InstallPath "C:\ComfyUI-Setup" `
  -PythonVersion "3.10" `
  -EnableVideoSupport $true `
  -EnableFaceSwap $true `
  -ModelSource "https://huggingface.co/facefusion/models/resolve/main" `
  -CustomModelUrl ""
```

**Error Handling**:
- Stops on any critical error with clear messaging
- Validates prerequisites before proceeding
- Provides troubleshooting suggestions on failure

### `run_ui.bat` — UI Launcher Script

**Purpose**: Safely activates the virtual environment and launches ComfyUI with optimal settings.

**What it does**:
1. Validates installation integrity
2. Activates the Python virtual environment
3. Launches ComfyUI with `--listen` and `--preview-method auto` flags
4. Opens the web browser to `http://127.0.0.1:8188`

**Usage**:
```batch
run_ui.bat
```

---

## Configuration Options

### Custom Installation Path

By default, ComfyUI is installed to `C:\ComfyUI-Setup`. To use a different location:

```powershell
.\setup_safe.ps1 -InstallPath "D:\MyComfyUI"
```

### Disable Optional Features

To install ComfyUI without video support or face swap:

```powershell
.\setup_safe.ps1 -EnableVideoSupport $false -EnableFaceSwap $false
```

### Custom Model Source

To use a different model repository:

```powershell
.\setup_safe.ps1 -CustomModelUrl "https://your-cdn.com/inswapper_128.onnx"
```

---

## Troubleshooting

### Common Issues

**Q: "Administrator privileges required" error**
- **Solution**: Right-click PowerShell → "Run as Administrator"

**Q: "Git is not installed or not in PATH"**
- **Solution**: Install Git from [git-scm.com](https://git-scm.com/download/win) and restart PowerShell

**Q: "Python 3.10+ is required"**
- **Solution**: Install Python 3.10+ from [python.org](https://www.python.org/downloads/). During installation, check "Add Python to PATH"

**Q: Port 8188 already in use**
- **Solution**: Close the other application using port 8188, or modify `run_ui.bat` to use a different port

**Q: Model download fails**
- **Solution**: Check internet connection. If HuggingFace is slow, use `--CustomModelUrl` with an alternative CDN

For more troubleshooting, see [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).

---

## Architecture & Security

### Sandboxing

All dependencies are installed in an isolated Python virtual environment (`venv`). This ensures:
- **No system-wide pollution** — Your Windows Python installation remains untouched
- **Easy cleanup** — Simply delete the installation folder to remove everything
- **Version isolation** — Different projects can use different Python versions

### Privacy & Local Execution

- **Zero cloud dependencies** — All processing happens locally on your GPU
- **No API keys required** — No external services, no data transmission
- **Auditable code** — All scripts are plain PowerShell/Batch with clear logic
- **NVIDIA GPU support** — Accelerated inference using CUDA (if available)

### Error Handling & Validation

The scripts include:
- Pre-flight checks for Git, Python, and Administrator privileges
- Comprehensive error messages with remediation steps
- Status reporting at each installation phase
- Rollback guidance if issues occur

For technical details, see [ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

## Usage Examples

### Basic Face Swap Workflow

1. Launch ComfyUI: `.\run_ui.bat`
2. In the web interface:
   - Load an image (source face)
   - Load a target image or video
   - Use the ReActor node to perform face swap
   - Save the output

### Video Processing with VHS

1. Load a video file using the VHS nodes
2. Apply face swap using ReActor
3. Export the processed video

For detailed workflows, see [docs/](docs/).

---

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Areas for Contribution

- Bug reports and fixes
- Documentation improvements
- Performance optimizations
- Additional model support
- Community workflows and examples

---

## License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

### Third-Party Licenses

- **ComfyUI**: GPL-3.0
- **ReActor**: MIT
- **VideoHelperSuite**: MIT
- **inswapper_128.onnx**: Custom (see model repository)

---

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and updates.

### Latest Release: v1.0.0

- Initial stable release
- Full PowerShell automation for Windows
- ReActor and VHS integration
- Comprehensive error handling and documentation

---

## Support & Community

- **Issues**: [GitHub Issues](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation/discussions)
- **Documentation**: [docs/](docs/)

---

## Disclaimer

This tool is provided for **legitimate, non-commercial use only**. Users are responsible for:
- Complying with local laws regarding synthetic media
- Obtaining proper consent before using face swap on others' images
- Respecting copyright and privacy rights
- Not using this tool for deepfakes, fraud, or harassment

---

## Acknowledgments

- **ComfyUI** — [comfyanonymous/ComfyUI](https://github.com/comfyanonymous/ComfyUI)
- **ReActor** — [Gourieff/comfyui-reactor-node](https://github.com/Gourieff/comfyui-reactor-node)
- **VideoHelperSuite** — [Kosinkadink/ComfyUI-VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)

---

**Made with ❤️ for local AI enthusiasts and privacy advocates.**

Last updated: January 2026
