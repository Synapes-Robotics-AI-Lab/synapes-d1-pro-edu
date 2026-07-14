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

# All vectors are ordered [FR, FL, RR, RL] (front-right, front-left, rear-right, rear-left)
while True:
    abad_pos = app.getLegAbadJoint()   # rad
    hip_pos = app.getLegHipJoint()     # rad
    knee_pos = app.getLegKneeJoint()   # rad

    abad_vel = app.getLegAbadJointVel()  # rad/s
    hip_vel = app.getLegHipJointVel()    # rad/s
    knee_vel = app.getLegKneeJointVel()  # rad/s

    abad_torque = app.getLegAbadJointTorque()  # N.m
    hip_torque = app.getLegHipJointTorque()    # N.m
    knee_torque = app.getLegKneeJointTorque()  # N.m

    print(f"abad pos  [FR,FL,RR,RL]: {abad_pos}")
    print(f"hip pos   [FR,FL,RR,RL]: {hip_pos}")
    print(f"knee pos  [FR,FL,RR,RL]: {knee_pos}")
    print(f"abad vel  [FR,FL,RR,RL]: {abad_vel}")
    print(f"hip vel   [FR,FL,RR,RL]: {hip_vel}")
    print(f"knee vel  [FR,FL,RR,RL]: {knee_vel}")
    print(f"abad torque [FR,FL,RR,RL]: {abad_torque}")
    print(f"hip torque  [FR,FL,RR,RL]: {hip_torque}")
    print(f"knee torque [FR,FL,RR,RL]: {knee_torque}")
    print("-" * 40)
    time.sleep(1)
