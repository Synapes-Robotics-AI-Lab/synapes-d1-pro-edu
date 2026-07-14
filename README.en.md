# Synapes D1 Pro/Edu

**🌐 Language: [ภาษาไทย](README.md) | English**

This repository contains scripts, examples, and documentation for controlling the AgiBot D1 Pro/Edu quadruped robot (zsl-1) using the official SDK, which is vendored as a git submodule at [third_party/agibot_D1_Edu-Ultra](third_party/agibot_D1_Edu-Ultra).

## Table of Contents

- [1. Prerequisites](#1-prerequisites)
- [2. Clone the Repo with Submodules](#2-clone-the-repo-with-submodules)
- [3. Set Up the Python Environment with uv](#3-set-up-the-python-environment-with-uv)
- [4. Configure config.yaml](#4-configure-configyaml)
- [5. Connect to the Robot](#5-connect-to-the-robot)
- [6. Run the Example Scripts](#6-run-the-example-scripts)
- [7. Project Structure](#7-project-structure)
- [8. Further Documentation](#8-further-documentation)

---

## 1. Prerequisites

- Ubuntu 22.04
- Python 3.10 (the SDK is compiled specifically for `cpython-310`)
- [uv](https://docs.astral.sh/uv/) — Python package/environment manager
- Git
- An AgiBot D1 Pro/Edu (zsl-1) robot, powered on and connected to the network (see [network setup](docs/en/deploy.md#1-network-communication))

## 2. Clone the Repo with Submodules

The AgiBot SDK is vendored as a git submodule. You must clone with `--recurse-submodules`, otherwise `third_party/agibot_D1_Edu-Ultra` will be empty.

Using SSH (requires an SSH key already set up with GitHub):

```bash
git clone --recurse-submodules git@github.com:Synapes-Robotics-AI-Lab/synapes-d1-pro-edu.git
cd synapes-d1-pro-edu
```

Or using HTTPS (no SSH key required, but you'll need to authenticate with a username/personal access token when pushing):

```bash
git clone --recurse-submodules https://github.com/Synapes-Robotics-AI-Lab/synapes-d1-pro-edu.git
cd synapes-d1-pro-edu
```

If you already cloned without `--recurse-submodules`, fetch the submodule afterwards with:

```bash
git submodule update --init --recursive
```

## 3. Set Up the Python Environment with uv

This repo pins the Python version to 3.10 (see `.python-version`), because the SDK's `.so` libraries are compiled specifically for `cpython-310`. Install all dependencies with a single command:

```bash
uv sync
```

This downloads Python 3.10 (if not already available), creates a virtual environment at `.venv/`, and installs the libraries listed in `pyproject.toml`/`uv.lock` (numpy, opencv-python, pyyaml) automatically. No manual venv setup needed.

## 4. Configure config.yaml

Edit [config.yaml](config.yaml) at the repo root to match your robot's and controller's actual IP addresses:

```yaml
robot:
  ip: "192.168.234.1"
  port: 43988

local:
  ip: "192.168.234.10"
```

- `robot.ip` / `robot.port`: the robot's IP address and port
- `local.ip`: the IP address of the machine running the control scripts

All scripts under [scripts/](scripts/) read from this file via `scripts/config.py`, so you only need to change the IP in one place.

## 5. Connect to the Robot

Before running any control script, make sure communication between the controlling machine and the robot is set up correctly. For detailed steps (network connection, on-device SDK configuration, IP/port setup), see [docs/en/deploy.md](docs/en/deploy.md).

## 6. Run the Example Scripts

Once `uv sync` has completed and `config.yaml` is set up, run the example scripts with `uv run`:

```bash
uv run scripts/highlevel_demo.py              # canned tricks (stand, jump, backflip, etc.)
uv run scripts/highlevel_demo_interactive.py  # interactive menu for issuing commands
uv run scripts/lowlevel_demo.py               # direct joint-angle control (lift the legs off the ground first!)
uv run scripts/test_command.py                # basic command test (stand / lie down / passive)
uv run scripts/test_image.py                  # display the RTSP camera feed with opencv
uv run scripts/read_battery.py                # read battery level and control mode
uv run scripts/read_imu.py                    # read IMU data (quaternion, rpy, acc, gyro)
uv run scripts/read_joints.py                 # read joint angle/velocity/torque for all 4 legs
```

> ⚠️ **`lowlevel_demo.py` controls joint angles directly with no safety limits.** Always lift the robot so its legs are off the ground before running it, and be ready to press Ctrl+C at any time.

## 7. Project Structure

```
.
├── config.yaml                # robot/controller IP & port config (the single place to edit)
├── scripts/                   # example scripts and helpers (share scripts/config.py)
├── docs/
│   ├── th/                    # Thai documentation (deploy, api_highlevel, api_lowlevel, architecture)
│   └── en/                    # English documentation
└── third_party/
    └── agibot_D1_Edu-Ultra/   # vendored SDK (git submodule, do not edit files here directly)
```

## 8. Further Documentation

- [SDK deployment guide](docs/en/deploy.md)
- [SDK architecture and directory structure](docs/en/architecture.md)
- [API Reference — HighLevel](docs/en/api_highlevel.md)
- [API Reference — LowLevel](docs/en/api_lowlevel.md)
