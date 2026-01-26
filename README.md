# ComfyUI Local Face Swap Automation

**[עברית](README.he.md) | English**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/downloads/)
[![Platform: Windows](https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows)](https://www.microsoft.com/windows)
[![GPU: NVIDIA](https://img.shields.io/badge/GPU-NVIDIA-76B900?logo=nvidia)](https://www.nvidia.com)
[![Status: Stable](https://img.shields.io/badge/Status-Stable-brightgreen)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation/releases)
[![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-blue)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation/releases/tag/v1.0.0)
[![Local Execution](https://img.shields.io/badge/Execution-Local%20%28Privacy%20First%29-green)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation)

---

## Overview

**ComfyUI Local Face Swap Automation** is a production-ready, secure automation solution for deploying a **sandboxed, local ComfyUI environment** on Windows with integrated Face Swap (ReActor) and Video Processing (VHS) capabilities.

### Key Features

- **🔒 Zero-Cost Local Execution**: All processing happens on your machine—no cloud dependencies, no API costs.
- **🛡️ Sandboxed Environment**: Isolated Python virtual environment (venv) prevents system-wide pollution.
- **⚡ One-Click Setup**: PowerShell automation script handles all prerequisites, dependencies, and configuration.
- **🎭 Face Swap Ready**: Pre-configured ReActor node with automatic `inswapper_128.onnx` model download.
- **🎬 Video Support**: ComfyUI-VideoHelperSuite (VHS) for advanced video processing workflows.
- **🔍 Transparent & Auditable**: All scripts are clean, well-commented, and designed for system administrators.
- **📋 Production-Grade Error Handling**: Comprehensive validation, status reporting, and troubleshooting guidance.
- **🚀 NVIDIA GPU Optimized**: Leverages CUDA for accelerated inference (RTX/GTX series).

---

## Video Demonstration

Watch this short video for a complete walkthrough of the installation process and a demonstration of the basic face swap workflow in ComfyUI.

> **NOTE**: Please replace the placeholder link below with your actual video link and thumbnail image.

[![Video Thumbnail Placeholder](https://img.youtube.com/vi/YOUR_VIDEO_ID/0.jpg)](YOUR_VIDEO_LINK)

---

## Why a Sandboxed Environment?

This project uses a sandboxed environment (Python Virtual Environment - `venv`) to ensure a clean, stable, and secure setup:

- **No System Pollution**: All dependencies (including large AI libraries) are installed only within the project folder, leaving your main Windows Python installation untouched.
- **Easy Cleanup**: To uninstall, simply delete the project folder. No registry entries or system files are affected.
- **Version Isolation**: Prevents conflicts with other Python projects on your machine.

---

## Quick Start

### Prerequisites

Before running the setup script, ensure your Windows machine has:

- **Git** (v2.0+) — [Download](https://git-scm.com/download/win)
- **Python 3.10+** — [Download](https://www.python.org/downloads/)
- **Administrator Privileges** — Required for virtual environment setup.
- **NVIDIA GPU** (optional but recommended) — For accelerated face swap processing.

### Installation

1. **Clone this repository**:
   ```powershell
   git clone https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation.git
   cd ComfyUI-Local-FaceSwap-Automation
   ```

2. **Run the setup script** (as Administrator):
   ```powershell
   # Right-click PowerShell → Run as Administrator
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   .\setup_safe.ps1
   ```

3. **Wait for installation** (~10-15 minutes depending on internet speed):
   - Git clones ComfyUI, ReActor, and VHS repositories.
   - Creates isolated Python virtual environment.
   - Installs all dependencies.
   - Downloads the `inswapper_128.onnx` face swap model.

4. **Launch ComfyUI**:
   ```powershell
   .\run_ui.bat
   ```
   - Browser opens automatically to `http://127.0.0.1:8188`.

---

## Workflows & Examples

We have included pre-configured workflows to get you started quickly. You can find them in the `workflows/` directory:

- **[Basic Face Swap](workflows/basic_faceswap.json)**: A simple image-to-image face swap workflow.
- **[Video Face Swap](workflows/video_faceswap.json)**: Advanced workflow for swapping faces in video files using VHS.

### How to use:
1. Open ComfyUI.
2. Drag and drop the JSON file from the `workflows/` folder into the ComfyUI interface.
3. Upload your source face and target image/video.
4. Click **Queue Prompt**.

---

## File Structure

```
ComfyUI-Local-FaceSwap-Automation/
├── setup_safe.ps1              # Main installation script (PowerShell)
├── run_ui.bat                  # UI launcher script (Batch)
├── README.md                   # English documentation
├── README.he.md                # Hebrew documentation
├── LICENSE                     # MIT License
├── workflows/                  # Pre-configured ComfyUI workflows
│   ├── basic_faceswap.json     # Image-to-image workflow
│   └── video_faceswap.json     # Video processing workflow
└── scripts/
    ├── setup_safe.ps1          # Source script
    └── run_ui.bat              # Source script
```

---

## Troubleshooting

### Common Issues

**Q: "Administrator privileges required" error**
- **Solution**: Right-click PowerShell → "Run as Administrator".

**Q: "Git is not installed or not in PATH"**
- **Solution**: Install Git from [git-scm.com](https://git-scm.com/download/win) and restart PowerShell.

**Q: "Python 3.10+ is required"**
- **Solution**: Install Python 3.10+ from [python.org](https://www.python.org/downloads/). During installation, check "Add Python to PATH".

---

## License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

**Built by Aviel.AI ❤️ for local AI enthusiasts and privacy advocates.**

Last updated: January 2026
