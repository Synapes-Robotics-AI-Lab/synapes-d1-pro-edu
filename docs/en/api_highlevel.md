# AgiBot Pro/Edu SDK API

## 1. HighLevel Function Overview

**class HighLevel**

This class contains methods for controlling the high-level functions of the quadruped robot. Users can use these methods for high-level control and to retrieve data from the robot.

---

### 1.1 Initialization

**Function Signature**

```cpp
initRobot(const std::string& local_ip, const int local_port, const std::string& dog_ip = "192.168.234.1")
```

**Description**
Establishes communication with the robot. The robot's default IP is "192.168.234.1"; if the robot's IP has been changed, pass the new IP through this parameter.

**Parameters**

| Name | Type | Description | Required | Notes |
|--------|------|------|---------|----------|
| local_ip | string& | IP address of the user's host machine | Required | - |
| local_port | int | Port of the user's host machine | Required | - |
| dog_ip | string& | Robot IP address | Optional | Defaults to "192.168.234.1" |

**Return Value**
None

**Notes**
If the communication cannot be established, a failure log is printed to the terminal.

---

### 1.2 Check Connection Status

**Function Signature**

```cpp
checkConnection()
```

**Description**
Checks the robot's communication status.

**Parameters**

None

**Return Type: bool**

| Return Value | Description |
|------|------|
| true | Connection is normal |
| false | Connection failed |

**Notes**
Can be used as a heartbeat check.

---

### 1.3 Stand Up

**Function Signature**

```cpp
standUP()
```

**Description**
Commands the robot to stand up.

**Parameters**

None

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Entered state successfully |
| 0x3012 | Motor data lost |
| 0x3010 | Motor disabled |
| 0x3011 | Motor fault |
| 0x3009 | Motor angle out of range |
| 0x3007 | State machine transition failed |
| 0x3013 | Velocity command too large |

**Notes**
Used while the robot is standing normally; do not switch into this state directly while the robot is moving.

---

### 1.4 Lie Down

**Function Signature**

```cpp
lieDown()
```

**Description**
Commands the robot to lower into a crouched position.

**Parameters**

None

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Entered state successfully |
| 0x3012 | Motor data lost |
| 0x3010 | Motor disabled |
| 0x3011 | Motor fault |
| 0x3009 | Motor angle out of range |
| 0x3007 | State machine transition failed |
| 0x3013 | Velocity command too large |

**Notes**
The robot crouches low and the joints lock; do not switch into this state directly while the robot is moving.

---

### 1.5 Passive (Damping)

**Function Signature**

```cpp
passive()
```

**Description**
Commands the robot to perform an emergency crouch.

**Parameters**

None

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Entered state successfully |
| 0x3012 | Motor data lost |
| 0x3010 | Motor disabled |
| 0x3011 | Motor fault |
| 0x3009 | Motor angle out of range |
| 0x3007 | State machine transition failed |
| 0x3013 | Velocity command too large |

**Notes**
The robot enters a damping (passive) state and crouches down.

---

### 1.6 Move

**Function Signature**

```cpp
move(float vx, float vy, float yaw_rate)
```

**Description**
Controls the robot's locomotion.

**Parameters**

| Name | Type | Description | Required | Notes |
|--------|------|------|---------|-----------|
| vx | float | Forward velocity | Required | Pass 0 when not moving; range (-3m/s ~ -0.05m/s; 0.05m/s ~ 3m/s) |
| vy | float | Lateral velocity | Required | Pass 0 when not moving; range (-1.0m/s ~ -0.1m/s; 0.1m/s ~ 1.0m/s) |
| yaw_rate | float | Angular velocity about the Z axis | Required | Pass 0 when not moving; range (-3.0rad/s ~ -0.02rad/s; 0.02rad/s ~ 3.0rad/s) |

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Entered state successfully |
| 0x3012 | Motor data lost |
| 0x3010 | Motor disabled |
| 0x3011 | Motor fault |
| 0x3009 | Motor angle out of range |
| 0x3007 | State machine transition failed |
| 0x3013 | Velocity command too large |

**Notes**
Only applicable while the robot is standing; controls the robot to move at the specified velocity.

---

### 1.7 Jump in Place

**Function Signature**

```cpp
jump()
```

**Description**
Commands the robot to jump vertically.

**Parameters**

None

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Entered state successfully |
| 0x3012 | Motor data lost |
| 0x3010 | Motor disabled |
| 0x3011 | Motor fault |
| 0x3009 | Motor angle out of range |
| 0x3007 | State machine transition failed |
| 0x3013 | Velocity command too large |

**Notes**
Only applicable while standing; do not switch states while moving.

---

### 1.8 Jump Forward

**Function Signature**

```cpp
frontJump()
```

**Description**
Commands the robot to jump forward.

**Parameters**

None

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Entered state successfully |
| 0x3012 | Motor data lost |
| 0x3010 | Motor disabled |
| 0x3011 | Motor fault |
| 0x3009 | Motor angle out of range |
| 0x3007 | State machine transition failed |
| 0x3013 | Velocity command too large |

**Notes**
Only applicable while standing; do not switch states while moving.

---

### 1.9 Backflip

**Function Signature**

```cpp
backflip()
```

**Description**
Commands the robot to perform a backflip.

**Parameters**

None

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Entered state successfully |
| 0x3012 | Motor data lost |
| 0x3010 | Motor disabled |
| 0x3011 | Motor fault |
| 0x3009 | Motor angle out of range |
| 0x3007 | State machine transition failed |
| 0x3013 | Velocity command too large |

**Notes**
Only applicable while standing; do not switch states while moving.
This trick is designed specifically for media demonstrations, product showcases, and similar special occasions.
**Frequent use of this function will significantly accelerate wear on the motors, joints, and other core components, which may degrade product performance or shorten its service life.**
Use with extreme caution.

---

### 1.10 Shake Hand

**Function Signature**

```cpp
shakeHand()
```

**Description**
Commands the robot to perform a greeting gesture.

**Parameters**

None

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Entered state successfully |
| 0x3012 | Motor data lost |
| 0x3010 | Motor disabled |
| 0x3011 | Motor fault |
| 0x3009 | Motor angle out of range |
| 0x3007 | State machine transition failed |
| 0x3013 | Velocity command too large |

**Notes**
Only applicable while standing; do not switch states while moving.
This trick is designed specifically for media demonstrations, product showcases, and similar special occasions.
**Frequent use of this function will significantly accelerate wear on the motors, joints, and other core components, which may degrade product performance or shorten its service life.**
Use with extreme caution.

---

### 1.11 Two-Leg Stand

**Function Signature**

```cpp
twoLegStand(float vx, float yaw_rate)
```

**Description**
Commands the robot to stand on two legs.

**Parameters**

| Name | Type | Description | Required | Notes |
|--------|------|------|---------|---------|
| vx | float | Forward velocity | Required | Pass 0 when not moving; range (-0.5~-0.2 / 0.2~0.5 m/s) |
| yaw_rate | float | Angular velocity about the Z axis | Required | Pass 0 when not moving; range (-1~-0.2 / 0.2~1.0 rad/s) |

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Entered state successfully |
| 0x3012 | Motor data lost |
| 0x3010 | Motor disabled |
| 0x3011 | Motor fault |
| 0x3009 | Motor angle out of range |
| 0x3007 | State machine transition failed |
| 0x3013 | Velocity command too large |

**Notes**
Only applicable while standing; do not switch into this state while moving.
You must call cancelTwoLegStand() to exit the two-leg stand state; the robot will not respond to other commands while in this state.
Movement speed can be controlled via the parameters.
This trick is designed specifically for media demonstrations, product showcases, and similar special occasions.
**Frequent use of this function will significantly accelerate wear on the motors, joints, and other core components, which may degrade product performance or shorten its service life.**
Use with extreme caution.

---

### 1.12 Exit Two-Leg Stand

**Function Signature**

```cpp
cancelTwoLegStand()
```

**Description**
Commands the robot to exit the two-leg stand state.

**Parameters**

None

**Return Value**
None

**Notes**
Used while the robot is in the two-leg stand state, to exit that state.

---

### 1.13 Attitude Control

**Function Signature**

```cpp
attitudeControl(float roll_vel, float pitch_vel, float yaw_vel, float height_vel)
```

**Description**
Controls the robot to twist in place and change its body height.

**Parameters**

| Name | Type | Description | Required | Notes |
|--------|------|------|---------|---------|
| roll_vel | float | Angular velocity about the X axis | Required | Pass 0 for no control; range (-0.5rad/s~0.5rad/s) |
| pitch_vel | float | Angular velocity about the Y axis | Required | Pass 0 for no control; range (-0.5rad/s~0.5rad/s) |
| yaw_vel | float | Angular velocity about the Z axis | Required | Pass 0 for no control; range (-0.5rad/s~0.5rad/s) |
| height_vel | float | Vertical height change rate | Required | Pass 0 for no control; range (-0.5m/s~0.5m/s) |

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Entered state successfully |
| 0x3012 | Motor data lost |
| 0x3010 | Motor disabled |
| 0x3011 | Motor fault |
| 0x3009 | Motor angle out of range |
| 0x3007 | State machine transition failed |
| 0x3013 | Velocity command too large |

**Notes**
Used while the robot is standing, to make it twist in place and change its body height at the specified rates.

---

### 1.14 Get Attitude Quaternion

**Function Signature**

```cpp
getQuaternion()
```

**Description**
Retrieves the robot's current attitude as a quaternion.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [w, x, y, z] | A 4-element vector representing the four components of the quaternion |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 1.15 Get Attitude Euler Angles

**Function Signature**

```cpp
getRPY()
```

**Description**
Retrieves the robot's current attitude as Euler angles (roll, pitch, yaw).

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [roll, pitch, yaw] | A 3-element vector in radians (rad), representing the rotation about the X, Y, Z axes respectively |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 1.16 Get Acceleration

**Function Signature**

```cpp
getBodyAcc()
```

**Description**
Retrieves the robot body's acceleration data (in the body coordinate frame).

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [ax, ay, az] | A 3-element vector in m/s², representing acceleration along the X, Y, Z axes respectively |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 1.17 Get Angular Velocity

**Function Signature**

```cpp
getBodyGyro()
```

**Description**
Retrieves the robot body's angular velocity data (in the body coordinate frame).

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [gx, gy, gz] | A 3-element vector in rad/s, representing angular velocity along the X, Y, Z axes respectively |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 1.18 Get Position in the Origin Coordinate Frame

**Function Signature**

```cpp
getPosition()
```

**Description**
Retrieves the robot's position in the power-on origin coordinate frame.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [x, y, z] | A 3-element vector in meters (m), representing the current position |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 1.19 Get Velocity in the Origin Coordinate Frame

**Function Signature**

```cpp
getWorldVelocity()
```

**Description**
Retrieves the robot's velocity in the power-on origin coordinate frame.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [vx, vy, vz] | A 3-element vector in meters/second (m/s), representing velocity along the X, Y, Z axes of the origin coordinate frame |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 1.20 Get the Robot's Own Body Velocity

**Function Signature**

```cpp
getBodyVelocity()
```

**Description**
Retrieves the robot's velocity in the body coordinate frame.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [vx, vy, vz] | A 3-element vector in m/s, representing velocity along the X, Y, Z axes of the body coordinate frame |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 1.21 Get Battery Level

**Function Signature**

```cpp
getBatteryPower()
```

**Description**
Retrieves the robot's battery level.

**Parameters**

None

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0-100 | Range: 0-100 |

**Notes**
Return value ranges from 0-100, where 0 means empty and 100 means fully charged.

---

### 1.22 Get Current Control Mode

**Function Signature**

```cpp
getCurrentCtrlmode()
```

**Description**
Retrieves the robot's current control mode.

**Parameters**

None

**Return Type: uint32_t**

| Return Value | Description |
|------|------|
| 0 | Robot crouched, motors in damping state |
| 1 | Standing state / greeting state |
| 10 | Robot crouched, motors will soon enter free state |
| 18 | Moving state |
| 21 | Trick state (attitude control mode, jump mode, two-leg stand, etc.) |
| 51 | Crouched state |

**Notes**
The returned state reflects the last state the device executed. If a trick was executed and no subsequent move command has been received, the returned state will remain the trick state indefinitely.

---

### 1.23 Get Abad Joint Angles

**Function Signature**

```cpp
getLegAbadJoint()
```

**Description**
Retrieves the current angle of each leg's hip abduction/adduction joint (Abad Joint).

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [FR, FL, RR, RL] | A 4-element vector representing the Abad joint angles for front-right, front-left, rear-right, and rear-left legs respectively (unit: rad) |

**Notes**
Unit is radians. X points forward, Y points left, Z points vertically up.

---

### 1.24 Get Hip Joint Angles

**Function Signature**

```cpp
getLegHipJoint()
```

**Description**
Retrieves the current angle of each leg's hip pitch joint (Hip Joint).

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [FR, FL, RR, RL] | A 4-element vector representing the Hip joint angles for front-right, front-left, rear-right, and rear-left legs respectively (unit: rad) |

**Notes**
Unit is radians. X points forward, Y points left, Z points vertically up.

---

### 1.25 Get Knee Joint Angles

**Function Signature**

```cpp
getLegKneeJoint()
```

**Description**
Retrieves the current angle of each leg's knee joint (Knee Joint).

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [FR, FL, RR, RL] | A 4-element vector representing the Knee joint angles for front-right, front-left, rear-right, and rear-left legs respectively (unit: rad) |

**Notes**
Unit is radians. X points forward, Y points left, Z points vertically up.

---

### 1.26 Get Abad Joint Angular Velocity

**Function Signature**

```cpp
getLegAbadJointVel()
```

**Description**
Retrieves the current angular velocity of each leg's Abad joint.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [FR, FL, RR, RL] | A 4-element vector in rad/s, representing the joint angular velocity for front-right, front-left, rear-right, and rear-left legs respectively |

**Notes**
Unit is rad/s. X points forward, Y points left, Z points vertically up.

---

### 1.27 Get Hip Joint Angular Velocity

**Function Signature**

```cpp
getLegHipJointVel()
```

**Description**
Retrieves the current angular velocity of each leg's Hip joint.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [FR, FL, RR, RL] | A 4-element vector in rad/s, representing the joint angular velocity for front-right, front-left, rear-right, and rear-left legs respectively |

**Notes**
Unit is rad/s. X points forward, Y points left, Z points vertically up.

---

### 1.28 Get Knee Joint Angular Velocity

**Function Signature**

```cpp
getLegKneeJointVel()
```

**Description**
Retrieves the current angular velocity of each leg's Knee joint.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [FR, FL, RR, RL] | A 4-element vector in rad/s, representing the joint angular velocity for front-right, front-left, rear-right, and rear-left legs respectively |

**Notes**
Unit is rad/s. X points forward, Y points left, Z points vertically up.

---

### 1.29 Get Abad Joint Torque

**Function Signature**

```cpp
getLegAbadJointTorque()
```

**Description**
Retrieves the current output torque of each leg's Abad joint.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [FR, FL, RR, RL] | A 4-element vector, typically in N·m, in the same order as the joint torques |

**Notes**
Typically in N·m, representing the Abad joint torque for front-right, front-left, rear-right, and rear-left legs respectively.

---

### 1.30 Get Hip Joint Torque

**Function Signature**

```cpp
getLegHipJointTorque()
```

**Description**
Retrieves the current output torque of each leg's Hip joint.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [FR, FL, RR, RL] | A 4-element vector, typically in N·m, in the same order as the joint torques |

**Notes**
Typically in N·m, representing the Hip joint torque for front-right, front-left, rear-right, and rear-left legs respectively.

---

### 1.31 Get Knee Joint Torque

**Function Signature**

```cpp
getLegKneeJointTorque()
```

**Description**
Retrieves the current output torque of each leg's Knee joint.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [FR, FL, RR, RL] | A 4-element vector, typically in N·m, in the same order as the joint torques |

**Notes**
Typically in N·m, representing the Knee joint torque for front-right, front-left, rear-right, and rear-left legs respectively.

---

## 2. LowLevel Function Overview

**class lowlevel**

This class is used for direct interaction with the motors, including sending motor commands and retrieving motor state.

---

### 2.1 Create Connection

**Function Signature**

```cpp
initRobot(const std::string &local_ip, const int local_port, const std::string &dog_ip = "192.168.234.1")
```

**Description**
Establishes communication with the robot. The robot's default IP is "192.168.234.1"; if the robot's IP has been changed, pass the new IP through this parameter.

**Parameters**

| Name | Type | Description | Required | Notes |
|--------|------|------|---------|---------|
| local_ip | string& | IP address of the user's host machine | Required | - |
| local_port | int | Port of the user's host machine | Required | - |
| dog_ip | string& | Robot IP address | Optional | Defaults to "192.168.234.1" |

**Return Value**
None

**Notes**
If the communication cannot be established, a failure log is printed to the terminal.

---

### 2.2 Check Connection Status

**Function Signature**

```cpp
checkConnection()
```

**Description**
Checks the robot's communication status.

**Parameters**

None

**Return Type: bool**

| Return Value | Description |
|------|------|
| true | Connection is normal |
| false | Connection failed |

**Notes**
Can be used as a heartbeat check.

---

### 2.3 Send Motor Command

**Function Signature**

```cpp
sendMotorCmd(motorCmd& cmd)
```

**Description**
Publishes a motor control command.

**Parameters**

| Name | Type | Description | Required | Notes |
|--------|------|------|---------|-------|
| cmd | motorCmd | Motor control command structure | Required | - |

**Return Type: int**

| Return Value | Description |
|------|------|
| 0 | Sent successfully |
| -1 | Send failed |

**Notes**
Leg order: front-right is leg 1, front-left is leg 2, rear-right is leg 3, rear-left is leg 4. Control command coordinate frame: X points forward, Y points left, Z points vertically up.

**Cmd Data Protocol**

```C++
struct alignas(4) motorCmd  {

  float q_des_abad[4] = {0.0, 0.0, 0.0, 0.0}; // A (Abad) joint angle command
  float q_des_hip[4] = {0.0, 0.0, 0.0, 0.0};  // H (Hip) joint angle command
  float q_des_knee[4] = {0.0, 0.0, 0.0, 0.0}; // K (Knee) joint angle command

  float qd_des_abad[4] = {0.0, 0.0, 0.0, 0.0}; // A joint angular velocity command
  float qd_des_hip[4] = {0.0, 0.0, 0.0, 0.0};  // H joint angular velocity command
  float qd_des_knee[4] = {0.0, 0.0, 0.0, 0.0}; // K joint angular velocity command

  float kp_abad[4] = {0.0, 0.0, 0.0, 0.0}; // A joint Kp value
  float kp_hip[4] = {0.0, 0.0, 0.0, 0.0};  // H joint Kp value
  float kp_knee[4] = {0.0, 0.0, 0.0, 0.0}; // K joint Kp value

  float kd_abad[4] = {0.0, 0.0, 0.0, 0.0}; // A joint Kd value
  float kd_hip[4] = {0.0, 0.0, 0.0, 0.0};  // H joint Kd value
  float kd_knee[4] = {0.0, 0.0, 0.0, 0.0}; // K joint Kd value

  float tau_abad_ff[4] = {0.0, 0.0, 0.0, 0.0}; // A joint torque command
  float tau_hip_ff[4] = {0.0, 0.0, 0.0, 0.0};  // H joint torque command
  float tau_knee_ff[4] = {0.0, 0.0, 0.0, 0.0}; // K joint torque command

};
```

---

### 2.4 Get Attitude Quaternion

**Function Signature**

```cpp
getQuaternion()
```

**Description**
Retrieves the robot's current attitude as a quaternion.

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [w, x, y, z] | A 4-element vector representing the four components of the quaternion |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 2.5 Get Attitude Euler Angles

**Function Signature**

```cpp
getRPY()
```

**Description**
Retrieves the robot's current attitude as Euler angles (roll, pitch, yaw).

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [roll, pitch, yaw] | A 3-element vector in radians (rad), representing the rotation about the X, Y, Z axes respectively |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 2.6 Get Acceleration

**Function Signature**

```cpp
getBodyAcc()
```

**Description**
Retrieves the robot body's acceleration data (in the body coordinate frame).

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [ax, ay, az] | A 3-element vector in m/s², representing acceleration along the X, Y, Z axes respectively |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 2.7 Get Angular Velocity

**Function Signature**

```cpp
getBodyGyro()
```

**Description**
Retrieves the robot body's angular velocity data (in the body coordinate frame).

**Parameters**

None

**Return Type: vector**

| Return Value | Description |
|------|------|
| [gx, gy, gz] | A 3-element vector in rad/s, representing angular velocity along the X, Y, Z axes respectively |

**Notes**
X points forward, Y points left, Z points vertically up.

---

### 2.8 Get Motor Data

**Function Signature**

```cpp
getMotorState()
```

**Description**
Retrieves the robot's motor data.

**Parameters**

None

**Return Type: motorState**

| Return Value | Description |
|------|------|
| motorState | Returns data for each motor |

**Notes**
Unit is radians.

**MotorState Data Protocol**

```C++
struct alignas(4) motorState {
  // Joint order: FR, FL, RR, RL
  float q_abad[4] = {0.0, 0.0, 0.0, 0.0}; // A joint angle
  float q_hip[4] = {0.0, 0.0, 0.0, 0.0};  // H joint angle
  float q_knee[4] = {0.0, 0.0, 0.0, 0.0}; // K joint angle

  float qd_abad[4] = {0.0, 0.0, 0.0, 0.0}; // A joint angular velocity
  float qd_hip[4] = {0.0, 0.0, 0.0, 0.0};  // H joint angular velocity
  float qd_knee[4] = {0.0, 0.0, 0.0, 0.0}; // K joint angular velocity

  float tau_abad_fb[4] = {0.0, 0.0, 0.0, 0.0};// A joint torque feedback
  float tau_hip_fb[4] = {0.0, 0.0, 0.0, 0.0};  // H joint torque feedback
  float tau_knee_fb[4] = {0.0, 0.0, 0.0, 0.0}; // K joint torque feedback
};
```

---

### 2.9 Check Whether Motor Data Is Available

**Function Signature**

```cpp
haveMotorData()
```

**Description**
Checks whether motor data has been received.

**Parameters**

None

**Return Type: bool**

| Return Value | Description |
|------|------|
| true | Motor data is available |
| false | Motor data is not available |

**Notes**

Check whether motor data has been received before sending any motor command.
