# Architecture and Directory Structure

> This section describes only the directory structure and module relationships of the **publicly released version**, and does **not** cover the internal implementation of `/src`.

## Top-Level Directory Structure (Summary)

```
├─ demo/
│  ├─ zsl-1/
│  │  ├─ cpp/
│  │  └─ python/
│  └─ zsl-1w/
│     ├─ cpp/
│     └─ python/
├─ include/
│  ├─ zsl-1/
│  │  ├─ highlevel.h
│  │  └─ lowlevel.h
│  ├─ zsl-1w/
│  │  └─ highlevel.h
│  ├─ zsm-1w/
│  │  └─ highlevel.h
│  ├─ lowlevel/
│  │  └─ lowlevel.h
├─ lib/
│  ├─ zsl-1/
│  │  ├─ aarch64/
│  │  └─ x86_64/
│  ├─ zsl-1w/
│  │  ├─ aarch64/
│  │  └─ x86_64/
│  └─ zsm-1w/
│     ├─ aarch64/
│     └─ x86_64/

```

Key directory descriptions:

- `include/`: header files (common headers and model-specific headers)
    - `include/zsl-1/highlevel.h`, `include/zsl-1/lowlevel.h`
    - `include/zsl-1w/highlevel.h`
    - `include/zsm-1w/highlevel.h`

- `lib/`: compiled runtime libraries (organized by model and architecture)
    - `lib/<model>/<arch>/libmc_sdk_<model>_<arch>.so`
    - `lib/<model>/<arch>/mc_sdk_<model>_py.*.so` (Python extension)

- `demo/`: example programs (C++ / Python)
    - `demo/zsl-1/cpp`, `demo/zsl-1/python/examples`
    - `demo/zsl-1w/cpp`, `demo/zsl-1w/python/examples`
    - **Note**: this repository does not currently provide a `zsm-1w` demo; you can port it by referencing the `zsl-1w` examples
- Other: `CMakeLists.txt`, `build.sh`, `README.md`, etc.

## AgiBot System Architecture

![image](../../third_party/agibot_D1_Edu-Ultra/docs/images/archtecture.png)


## SDK Software Block Diagram
> The following motion-control-related SDK interfaces are currently available: high-level motion control interface, low-level motor control interface, IMU inertial navigation data interface, and motor state data interface.

![image](../../third_party/agibot_D1_Edu-Ultra/docs/images/SDK-Modules.png)

## SDK Software Interface

![image](../../third_party/agibot_D1_Edu-Ultra/docs/images/sdk-interface.png)


## Motion Control State Machine

Commands must be issued following the state transition logic below; otherwise the robot may fall, malfunction, or become unresponsive.

![image](../../third_party/agibot_D1_Edu-Ultra/docs/images/MC-State-Machine.png)

## Joint Control Command Reference

**📌 Command Order**

- FR (front-right)
- FL (front-left)
- RR (rear-right)
- RL (rear-left)

### 🔄 Joint Direction Convention

Coordinate frame for A, H, K joints: X forward, Y left, Z up.
![alt text](../../third_party/agibot_D1_Edu-Ultra/docs/images/joint_orient.jpg)

### 🔧 Control Parameters

```c++
Joint angle commands
float q_des_abad[4] // A joint angle command
float q_des_hip[4]  // H joint angle command
float q_des_knee[4] // K joint angle command

Joint angular velocity commands
float qd_des_abad[4]  // A joint angular velocity command
float qd_des_hip[4]  // H joint angular velocity command
float qd_des_knee[4] // K joint angular velocity command

Joint PID parameters
float kp_abad[4]  // A joint Kp
float kp_hip[4]   // H joint Kp
float kp_knee[4] // K joint Kp

float kd_abad[4]  // A joint Kd
float kd_hip[4]   // H joint Kd
float kd_knee[4]  // K joint Kd

Joint torque commands
float tau_abad_ff[4]  // A joint torque command
float tau_hip_ff[4]   // H joint torque command
float tau_knee_ff[4]  // K joint torque command
```
