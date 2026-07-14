# Synapes D1 Pro/Edu

**🌐 ภาษา: ภาษาไทย | [English](README.en.md)**

Repository นี้รวมสคริปต์ ตัวอย่าง และเอกสารสำหรับควบคุมหุ่นยนต์สี่ขา AgiBot D1 Pro/Edu (zsl-1) โดยใช้ SDK อย่างเป็นทางการซึ่งผูกไว้เป็น git submodule ใน [third_party/agibot_D1_Edu-Ultra](third_party/agibot_D1_Edu-Ultra)

## สารบัญ

- [1. สิ่งที่ต้องมีก่อนเริ่ม](#1-สิ่งที่ต้องมีก่อนเริ่ม)
- [2. Clone repo พร้อม submodule](#2-clone-repo-พร้อม-submodule)
- [3. ติดตั้งสภาพแวดล้อม Python ด้วย uv](#3-ติดตั้งสภาพแวดล้อม-python-ด้วย-uv)
- [4. ตั้งค่า config.yaml](#4-ตั้งค่า-configyaml)
- [5. เชื่อมต่อกับหุ่นยนต์](#5-เชื่อมต่อกับหุ่นยนต์)
- [6. รันสคริปต์ตัวอย่าง](#6-รันสคริปต์ตัวอย่าง)
- [7. โครงสร้างโปรเจกต์](#7-โครงสร้างโปรเจกต์)
- [8. เอกสารเพิ่มเติม](#8-เอกสารเพิ่มเติม)

---

## 1. สิ่งที่ต้องมีก่อนเริ่ม

- Ubuntu 22.04
- Python 3.10 (SDK คอมไพล์มาสำหรับ `cpython-310` เท่านั้น)
- [uv](https://docs.astral.sh/uv/) — ตัวจัดการแพ็กเกจ/environment ของ Python
- Git
- หุ่นยนต์ AgiBot D1 Pro/Edu (zsl-1) ที่เปิดเครื่องและเชื่อมต่อเครือข่ายแล้ว (ดู [วิธีเชื่อมต่อเครือข่าย](docs/th/deploy.md#1-การสื่อสารเครือข่าย))

## 2. Clone repo พร้อม submodule

SDK ของ AgiBot ถูกผูกไว้เป็น git submodule ต้อง clone แบบ `--recurse-submodules` ไม่เช่นนั้นโฟลเดอร์ `third_party/agibot_D1_Edu-Ultra` จะว่างเปล่า

ใช้ SSH (ต้องตั้งค่า SSH key กับ GitHub ไว้ก่อน):

```bash
git clone --recurse-submodules git@github.com:Synapes-Robotics-AI-Lab/synapes-d1-pro-edu.git
cd synapes-d1-pro-edu
```

หรือใช้ HTTPS (ไม่ต้องตั้งค่า SSH key แต่ต้อง login ด้วย username/personal access token เมื่อ push):

```bash
git clone --recurse-submodules https://github.com/Synapes-Robotics-AI-Lab/synapes-d1-pro-edu.git
cd synapes-d1-pro-edu
```

หาก clone ธรรมดาไปแล้ว (ไม่ได้ใส่ `--recurse-submodules`) ให้ดึง submodule ภายหลังด้วย:

```bash
git submodule update --init --recursive
```

## 3. ติดตั้งสภาพแวดล้อม Python ด้วย uv

repo นี้ pin เวอร์ชัน Python ไว้ที่ 3.10 (ดูไฟล์ `.python-version`) เพราะไลบรารี `.so` ของ SDK คอมไพล์มาสำหรับ `cpython-310` เท่านั้น ติดตั้ง dependency ทั้งหมดด้วยคำสั่งเดียว:

```bash
uv sync
```

คำสั่งนี้จะดาวน์โหลด Python 3.10 (ถ้ายังไม่มีในเครื่อง), สร้าง virtual environment ที่ `.venv/`, และติดตั้งไลบรารีตาม `pyproject.toml`/`uv.lock` (numpy, opencv-python, pyyaml) ให้อัตโนมัติ ไม่ต้องสร้าง venv เอง

## 4. ตั้งค่า config.yaml

แก้ไขไฟล์ [config.yaml](config.yaml) ที่ root ของ repo ให้ตรงกับ IP จริงของหุ่นยนต์และเครื่องควบคุม:

```yaml
robot:
  ip: "192.168.234.1"
  port: 43988

local:
  ip: "192.168.234.10"
```

- `robot.ip` / `robot.port`: IP และพอร์ตของหุ่นยนต์
- `local.ip`: IP ของเครื่องที่ใช้รันสคริปต์ควบคุม

สคริปต์ทั้งหมดใน [scripts/](scripts/) อ่านค่าจากไฟล์นี้ผ่าน `scripts/config.py` ดังนั้นแก้ IP ที่นี่ที่เดียว ไม่ต้องแก้ทีละสคริปต์

## 5. เชื่อมต่อกับหุ่นยนต์

ก่อนรันสคริปต์ควบคุม ต้องตั้งค่าการสื่อสารระหว่างเครื่องควบคุมกับหุ่นยนต์ให้เรียบร้อยก่อน ดูขั้นตอนละเอียด (การเชื่อมต่อเครือข่าย, การตั้งค่า SDK บนอุปกรณ์, IP/พอร์ต) ได้ที่ [docs/th/deploy.md](docs/th/deploy.md)

## 6. รันสคริปต์ตัวอย่าง

หลังจาก `uv sync` และตั้งค่า `config.yaml` เรียบร้อยแล้ว รันสคริปต์ตัวอย่างด้วย `uv run`:

```bash
uv run scripts/highlevel_demo.py              # ท่าทางสำเร็จรูป (ยืน, กระโดด, ตีลังกา ฯลฯ)
uv run scripts/highlevel_demo_interactive.py  # เมนูโต้ตอบสั่งท่าทางเอง
uv run scripts/lowlevel_demo.py               # ควบคุมมุมข้อต่อโดยตรง (ต้องยกขาลอยพ้นพื้นก่อนรัน)
uv run scripts/test_command.py                # ทดสอบคำสั่งพื้นฐาน (ยืน/หมอบ/หน่วงแรง)
uv run scripts/test_image.py                  # แสดงภาพจากกล้อง RTSP ด้วย opencv
uv run scripts/read_battery.py                # อ่านระดับแบตเตอรี่และโหมดควบคุม
uv run scripts/read_imu.py                    # อ่านข้อมูล IMU (quaternion, rpy, acc, gyro)
uv run scripts/read_joints.py                 # อ่านมุม/ความเร็ว/แรงบิดของข้อต่อทั้ง 4 ขา
```

> ⚠️ **`lowlevel_demo.py` ควบคุมมุมข้อต่อโดยตรงโดยไม่มี safety limit** ต้องยกหุ่นยนต์ให้ขาลอยพ้นพื้นก่อนรันเสมอ และเตรียมกด Ctrl+C ได้ตลอดเวลา

## 7. โครงสร้างโปรเจกต์

```
.
├── config.yaml                # ตั้งค่า IP/พอร์ตของหุ่นยนต์และเครื่องควบคุม (จุดเดียวที่ต้องแก้)
├── scripts/                   # สคริปต์ตัวอย่างและ helper (ใช้ scripts/config.py ร่วมกัน)
├── docs/
│   ├── th/                    # เอกสารภาษาไทย (deploy, api_highlevel, api_lowlevel, architecture)
│   └── en/                    # เอกสารภาษาอังกฤษ
└── third_party/
    └── agibot_D1_Edu-Ultra/   # SDK ต้นฉบับ (git submodule, ไม่แก้ไขไฟล์ในนี้โดยตรง)
```

## 8. เอกสารเพิ่มเติม

- [วิธีติดตั้งใช้งาน SDK บนตัวอุปกรณ์ (deploy)](docs/th/deploy.md)
- [สถาปัตยกรรมและโครงสร้างไดเรกทอรีของ SDK](docs/th/architecture.md)
- [API Reference — HighLevel](docs/th/api_highlevel.md)
- [API Reference — LowLevel](docs/th/api_lowlevel.md)
