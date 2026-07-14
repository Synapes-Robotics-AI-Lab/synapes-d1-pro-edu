# LowLevel SDK API Definition

## 1. LowLevel Data Structures and Function Reference

The **lowlevel.h** file defines the robot's low-level motor control interface. It primarily uses shared memory (SHM) to manage motor control commands and robot state, and also shares data from the inertial measurement unit (IMU).

---

### 1.1 Data Structures

#### 1.1.1 Joint Control Parameters

**Struct Definition**
```cpp
typedef struct joint_control_def {
    float p_des; // Target position (unit: radians)
    float v_des; // Target velocity (unit: radians/second)
    float kp;    // Proportional gain
    float kd;    // Derivative gain
    float t_ff;  // Feed-forward torque (unit: N·m)
} joint_control_t;
```

**Field Descriptions**

| Field | Type | Description |
|--------|------|------|
| p_des  | float | Target position, in radians |
| v_des  | float | Target velocity, in radians/second |
| kp     | float | Proportional gain, used by the controller |
| kd     | float | Derivative gain, used by the controller |
| t_ff   | float | Feed-forward torque, in N·m |

---

#### 1.1.2 Leg Control Parameters

**Struct Definition**
```cpp
typedef struct leg_control_def {
    joint_control_t abad; // Hip abduction/adduction control
    joint_control_t hip;  // Hip pitch control
    joint_control_t knee; // Knee control
    joint_control_t foot; // Foot control
    int32_t flags;        // Flag bit, always set to 1
} leg_control_t;
```

**Field Descriptions**

| Field | Type | Description |
|--------|------|------|
| abad   | joint_control_t | Hip abduction/adduction control parameters |
| hip    | joint_control_t | Hip pitch control parameters |
| knee   | joint_control_t | Knee control parameters |
| foot   | joint_control_t | Foot control parameters |
| flags  | int32_t | Flag bit, always set to 1 |

---

#### 1.1.3 Joint State Parameters

**Struct Definition**
```cpp
typedef struct joint_state_def {
    int32_t flags; // Status flag bits
    float p;       // Current angle (unit: radians)
    float v;       // Current angular velocity (unit: radians/second)
    float t;       // Current torque (unit: N·m)
} joint_state_t;
```

**Field Descriptions**

| Field | Type | Description |
|--------|------|------|
| flags  | int32_t | Status flag bits, containing motor status information |
| p      | float | Current angle, in radians |
| v      | float | Current angular velocity, in radians/second |
| t      | float | Current torque, in N·m |

**Notes**

- Each bit of `flags` represents different status information, such as voltage, temperature, fault flags, etc.

---

#### 1.1.4 Leg State Parameters

**Struct Definition**
```cpp
typedef struct leg_state_def {
    joint_state_t abad; // Hip abduction/adduction state
    joint_state_t hip;  // Hip pitch state
    joint_state_t knee; // Knee state
    joint_state_t foot; // Foot state
} leg_state_t;
```

**Field Descriptions**

| Field | Type | Description |
|--------|------|------|
| abad   | joint_state_t | Hip abduction/adduction state parameters |
| hip    | joint_state_t | Hip pitch state parameters |
| knee   | joint_state_t | Knee state parameters |
| foot   | joint_state_t | Foot state parameters |

---

### 1.2 Function Interface

#### 1.2.1 Create Leg Control Shared Memory

**Function Signature**
```cpp
static inline spline_data_p create_spline_shm(void);
```

**Description**
Creates the shared memory used for leg control and state.

**Return Value**

| Return Value | Description |
|--------|------|
| spline_data_p | Pointer to the shared memory |

**Notes**

- The shared memory path is `/spline_shm`.
- The shared memory size is 10 KB.

---

#### 1.2.2 Destroy Leg Control Shared Memory

**Function Signature**
```cpp
static inline void destroy_spline_shm(spline_data_p ptr);
```

**Description**
Destroys the shared memory used for leg control and state.

**Parameters**

| Name | Type | Description |
|--------|------|------|
| ptr    | spline_data_p | Pointer to the shared memory |

**Notes**

- The current implementation does not require explicit unmapping or removal of the shared memory.

---

#### 1.2.3 Create IMU Data Shared Memory

**Function Signature**
```cpp
static inline nav_imu_p create_imu_shm(void);
```

**Description**
Creates the shared memory used for IMU data.

**Return Value**

| Return Value | Description |
|--------|------|
| nav_imu_p | Pointer to the shared memory |

**Notes**

- The shared memory path is `/imu_shm`.
- The shared memory size is 1 KB.

---

#### 1.2.4 Destroy IMU Data Shared Memory

**Function Signature**
```cpp
static inline void destroy_imu_shm(nav_imu_p ptr);
```

**Description**
Destroys the shared memory used for IMU data.

**Parameters**

| Name | Type | Description |
|--------|------|------|
| ptr    | nav_imu_p | Pointer to the shared memory |

**Notes**

- The current implementation does not require explicit unmapping or removal of the shared memory.

---

### 1.3 Precautions

#### Shared Memory Management
- Ensure the shared memory is properly destroyed when the program exits.
- Pay attention to synchronization issues when multiple processes access the shared memory concurrently.

#### Parameter Ranges
- Parameters in `joint_control_t` (such as `kp`, `kd`) must be set within a reasonable range based on the actual hardware characteristics.
- State values in `joint_state_t` (such as `p`, `v`, `t`) may be constrained by hardware limits.

#### Real-Time Requirements
- The shared memory is updated at a frequency of 1 ms, so the consumer must be able to process the data in a timely manner.

#### Data Read/Write
- `CONSUMER_CONTROL` is a status flag:
    - When issuing a control command, the consumer sets the flag to 1; the producer reads the data and then resets the flag to 0.
    - When reading data, the producer sets the flag to 1; the consumer reads the data and then resets the flag to 0.

---
