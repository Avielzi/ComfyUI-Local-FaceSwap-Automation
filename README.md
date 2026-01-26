# 🎭 ComfyUI Local Face Swap Automation

**[עברית](README.he.md) | English**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/downloads/)
[![Platform: Windows](https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows)](https://www.microsoft.com/windows)
[![GPU: NVIDIA](https://img.shields.io/badge/GPU-NVIDIA-76B900?logo=nvidia)](https://www.nvidia.com)
[![Status: Stable](https://img.shields.io/badge/Status-Stable-brightgreen)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation/releases)
[![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-blue)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation/releases/tag/v1.0.0)
[![Local Execution](https://img.shields.io/badge/Execution-Local%20%28Privacy%20First%29-green)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation)

---

## 🌟 Overview

**ComfyUI Local Face Swap Automation** is a production-ready, secure automation solution for deploying a **sandboxed, local ComfyUI environment** on Windows with integrated Face Swap (ReActor) and Video Processing (VHS) capabilities.

### 🚀 Key Features

| Feature | Description |
| :--- | :--- |
| **🔒 Zero-Cost Local** | All processing happens on your machine—no cloud dependencies, no API costs. |
| **🛡️ Sandboxed** | Isolated Python virtual environment (venv) prevents system-wide pollution. |
| **⚡ One-Click Setup** | PowerShell automation script handles all prerequisites and configuration. |
| **🎭 Face Swap Ready** | Pre-configured ReActor node with automatic model download. |
| **🎬 Video Support** | ComfyUI-VideoHelperSuite (VHS) for advanced video processing. |
| **🚀 NVIDIA Optimized** | Leverages CUDA for accelerated inference (RTX/GTX series). |

---

## 🛡️ Why a Sandboxed Environment?

This project is built with a **Security-First** approach using a sandboxed Python environment.

> ### 💡 What does "Sandboxed" mean?
> It means the entire installation is **contained within its own folder**. It does not touch your system's global Python settings, does not install registry keys, and can be completely removed by simply deleting the folder.

| Benefit | Why it matters |
| :--- | :--- |
| **No System Pollution** | Your main Windows Python installation remains untouched and clean. |
| **Zero Conflicts** | Prevents issues with other AI tools or Python projects on your machine. |
| **Easy Cleanup** | To uninstall, just delete the folder. No "leftovers" in your system. |
| **Stability** | Uses fixed versions of libraries to ensure it works every time. |

---

## 🎬 Advanced Video Processing

The system comes pre-integrated with **VideoHelperSuite (VHS)**, allowing you to perform high-quality face swaps on entire video files.

*   **Frame-by-Frame Processing**: Seamlessly swap faces across thousands of frames.
*   **Audio Preservation**: Keeps the original audio from your source video.
*   **High Performance**: Optimized for NVIDIA GPUs to handle video rendering efficiently.

---

## ⚡ Quick Start

### 📋 Prerequisites

*   **Git** (v2.0+) — [Download](https://git-scm.com/download/win)
*   **Python 3.10+** — [Download](https://www.python.org/downloads/)
*   **NVIDIA GPU** (Recommended) — For accelerated processing.

### 🛠️ Installation

1.  **Clone this repository**:
    ```powershell
    git clone https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation.git
    cd ComfyUI-Local-FaceSwap-Automation
    ```

2.  **Run the setup script** (as Administrator):
    ```powershell
    # Right-click PowerShell → Run as Administrator
    .\setup_safe.ps1
    ```

3.  **Launch ComfyUI**:
    ```powershell
    .\run_ui.bat
    ```

---

## 📂 Workflows & Examples

Find pre-configured workflows in the `workflows/` directory:

*   🖼️ **[Basic Face Swap](workflows/basic_faceswap.json)**: Simple image-to-image workflow.
*   🎞️ **[Video Face Swap](workflows/video_faceswap.json)**: Advanced video processing workflow.

### 🎨 Interactive Workflow Visualizer

Explore and edit ComfyUI workflows interactively with our **live visualizer**:

[![ComfyUI Workflow Visualizer](docs/visualizer-preview.png)](https://avielzi.github.io/ComfyUI-Local-FaceSwap-Automation/)

**Features:**
- 🔍 **Zoom & Pan**: Explore complex workflows with smooth navigation
- ✏️ **Edit JSON**: Modify workflow configurations in real-time
- 🔄 **Multiple Workflows**: Switch between basic and video processing examples
- 🎯 **Visual Flow**: See data connections between nodes with color-coded types
- 📋 **Node Details**: Inspect parameters and configurations for each node

**[👉 Open Visualizer](https://avielzi.github.io/ComfyUI-Local-FaceSwap-Automation/)**

---

## 🔗 Resources

*   📚 [ComfyUI Documentation](https://github.com/comfyanonymous/ComfyUI)
*   🎭 [ReActor Face Swap](https://github.com/Gourieff/comfyui-reactor-node)
*   🎬 [VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)
*   🎨 [Workflow Visualizer](https://avielzi.github.io/ComfyUI-Local-FaceSwap-Automation/)

---

**Built by Aviel.AI ❤️ for local AI enthusiasts and privacy advocates.**

Last updated: January 2026
