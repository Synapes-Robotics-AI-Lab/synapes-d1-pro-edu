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
    quat = app.getQuaternion()  # [w, x, y, z]
    rpy = app.getRPY()          # [roll, pitch, yaw] (rad)
    acc = app.getBodyAcc()      # [ax, ay, az] (m/s^2), body frame
    gyro = app.getBodyGyro()    # [gx, gy, gz] (rad/s), body frame

    print(f"quaternion [w,x,y,z]: {quat}")
    print(f"rpy [roll,pitch,yaw]: {rpy}")
    print(f"body acc [ax,ay,az]: {acc}")
    print(f"body gyro [gx,gy,gz]: {gyro}")
    print("-" * 40)
    time.sleep(1)
