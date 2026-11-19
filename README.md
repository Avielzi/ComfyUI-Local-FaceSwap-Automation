<div align="center">

<img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Performing%20Arts.png" alt="🎭" width="100" height="100" />

# 🎭 ComfyUI Local Face Swap Automation

### **Secure • One-Click • Sandboxed • Local AI Face Swap & Video Processing**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D4?style=for-the-badge&logo=windows)](https://www.microsoft.com/windows)
[![GPU](https://img.shields.io/badge/GPU-NVIDIA-76B900?style=for-the-badge&logo=nvidia)](https://www.nvidia.com)
[![Stars](https://img.shields.io/github/stars/Avielzi/ComfyUI-Local-FaceSwap-Automation?style=for-the-badge&color=yellow)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation/stargazers)

**Deploy a production-ready, private ComfyUI environment with ReActor and VHS support in one click.**

[Overview](#-overview) • [Key Features](#-key-features) • [Why Sandboxed?](#-why-a-sandboxed-environment) • [Quick Start](#-quick-start) • [Visualizer](#-interactive-workflow-visualizer)
&nbsp;|&nbsp;
[🇮🇱 עברית](README.he.md)

---

</div>

## 🌟 Overview

**ComfyUI Local Face Swap Automation** is a high-performance, security-focused solution for deploying a fully isolated ComfyUI environment on Windows. It comes pre-configured with **ReActor** for seamless face swapping and **VideoHelperSuite (VHS)** for advanced video processing, all running locally with **zero cloud costs** and **maximum privacy**.

---

## 🚀 Key Features

| Feature | Description |
| :--- | :--- |
| 🔒 **Privacy First** | 100% local execution. Your data never leaves your machine. |
| 🛡️ **Fully Sandboxed** | Isolated Python venv prevents system pollution and dependency conflicts. |
| ⚡ **One-Click Setup** | Automated PowerShell script handles all installations and configurations. |
| 🎭 **Pro Face Swap** | Pre-integrated ReActor node with automatic model management. |
| 🎬 **Video Mastery** | Advanced video-to-video face swapping with VHS support. |
| 🏎️ **NVIDIA Optimized** | Full CUDA acceleration for lightning-fast inference. |

---

## 🛡️ Why a Sandboxed Environment?

We prioritize your system's stability. By using a **sandboxed Python environment**, we ensure:
- **Zero System Pollution**: Your global Python installation remains untouched.
- **No Conflicts**: Prevents issues with other AI tools or development projects.
- **Easy Uninstallation**: Simply delete the folder to remove everything—no leftovers.

---

## ⚡ Quick Start

### Prerequisites
- **OS**: Windows 10/11
- **Hardware**: NVIDIA GPU (Recommended for performance)
- **Tools**: Git and Python 3.10+

### Installation

```powershell
# 1. Clone the repository
git clone https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation.git
cd ComfyUI-Local-FaceSwap-Automation

# 2. Run the secure setup (Administrator recommended; binds localhost 127.0.0.1:8188 by default; pass -BindLan only if you want LAN access)
.\scripts\setup_safe.ps1

# 3. Launch ComfyUI (optional args: [InstallPath] [--lan])
.\scripts\run_ui.bat
```

---

## 📂 Workflows & Examples

Find pre-configured workflows in the `workflows/` directory:

*   🖼️ **[Basic Face Swap](workflows/basic_faceswap.json)**: Simple image-to-image workflow.
*   🎞️ **[Video Face Swap](workflows/video_faceswap.json)**: Advanced video processing workflow.

## 🎨 Interactive Workflow Visualizer

Explore, inspect, and edit your ComfyUI workflows with our built-in interactive visualizer.
- **Zoom & Pan**: Navigate complex node graphs with ease.
- **Real-time Editing**: Modify JSON configurations in real-time.
- **Visual Flow**: Color-coded data connections for intuitive understanding.

👉 **[Open Visualizer](https://avielzi.github.io/ComfyUI-Local-FaceSwap-Automation/)**

---

## 🔗 Resources

*   📚 [ComfyUI Documentation](https://github.com/comfyanonymous/ComfyUI)
*   🎭 [ReActor Face Swap](https://github.com/Gourieff/comfyui-reactor-node)
*   🎬 [VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)
*   🎨 [Workflow Visualizer](https://avielzi.github.io/ComfyUI-Local-FaceSwap-Automation/)

---

## ⚖️ Responsible Use

This project is intended for local, consent-based creative and research use. Only process images and video of yourself or of people who gave you explicit permission. Do not use it to impersonate anyone, mislead others, harass, or create sexual or defamatory content. Label synthetic media clearly when you share it, and follow the laws and platform rules that apply to you. The author is not responsible for misuse.

## ⭐ Show Your Support

If this automation makes your AI workflow easier, please consider giving us a star! It helps us keep the project maintained and updated. 🌟

[![Star on GitHub](https://img.shields.io/github/stars/Avielzi/ComfyUI-Local-FaceSwap-Automation?style=social)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation/stargazers)

---

<div align="center">

Developed with ❤️ for the AI Community by **[Aviel.AI](https://aviel.ai)** · Israel 🇮🇱

</div>
