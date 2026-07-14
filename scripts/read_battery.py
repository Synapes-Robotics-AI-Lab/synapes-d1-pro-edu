import os
import platform
import sys
import time

from config import load_config

cfg = load_config()
robot_ip = cfg["robot"]["ip"]
robot_port = cfg["robot"]["port"]
local_ip = cfg["local"]["ip"]

arch = platform.machine().replace('amd64', 'x86_64').replace('arm64', 'aarch64')
lib_path = os.path.abspath(f'{os.path.dirname(__file__)}/../third_party/agibot_D1_Edu-Ultra/lib/zsl-1/{arch}')
sys.path.insert(0, lib_path)

import mc_sdk_zsl_1_py

app = mc_sdk_zsl_1_py.HighLevel()
app.initRobot(local_ip, robot_port, robot_ip)
assert app.checkConnect(), "Robot connection failed"
print("Robot connected")

while True:
    battery = app.getBatteryPower()      # 0-100, 0=empty, 100=full
    ctrl_mode = app.getCurrentCtrlmode()  # current control state

    print(f"battery: {battery}%  ctrl_mode: {ctrl_mode}")
    time.sleep(1)
