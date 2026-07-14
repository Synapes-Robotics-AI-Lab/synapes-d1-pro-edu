# How to Deploy the SDK (AgiBot D1 Pro/Edu — zsl-1)

!!! tip "This document applies to"
    zsl-1 (legged) device: SDK version v0.2.6+, motion control version v0.2.6+ (robot body v0.2.0+)


**Environment Requirements**

- Ubuntu 22.04
- CMake 3.8+
- GCC 11+
- Eigen3
- boost 1.74
- python3


## 1. Network Communication
The device is equipped with both wireless and wired network interfaces. The wireless network info (SSID and password) is printed on the label on the right side of the device.

![image](../../third_party/agibot_D1_Edu-Ultra/docs/images/net-connection.png)

Default robot IP:

| Network Interface | IP Address | DHCP |
| --- | --- | --- |
| Wireless | 192.168.234.1 | Yes |
| Wired | 192.168.168.168 | No |


The wireless network has a DHCP service. After connecting to it, make sure the controlling device's wireless interface does not have a static IP configured — you can then communicate with the robot directly via 192.168.234.1.

The wired network has no DHCP service. After connecting via cable, you need to configure a static IP on the controlling device's wired interface, in the 168 subnet, in order to communicate with the robot.

If the robot's IP changes, you need to configure [SDK_CLIENT_IP](#23-sdk_client_ip).

---

## 2. Modifying SDK Communication Parameters on the Device
### 2.1 Log in to the device
The device supports SSH login. After connecting to it via WiFi or wireless, use:
```bash
ssh firefly@{IP}    # password: firefly
```
Replace `{IP}` with the appropriate address for wired/wireless connection. The username and password are both `firefly`.
### 2.2 Edit the SDK config file
Use vim to edit `/opt/export/config/sdk_config.yaml`:
```yaml
target_ip: "127.0.0.1"
target_port: 43988
```
Change `target_ip` to the IP address the controlling device gets after connecting to the robot. You generally don't need to change `target_port`.
By default the device only supports the WiFi network, i.e. `target_ip` will be an IP in the `192.168.234.X` range. If you need to communicate over Ethernet or another subnet, you also need to configure `SDK_CLIENT_IP` as described in section 2.3.
!!! warning "The device must be restarted after changing these parameters for them to take effect!"
### 2.3 Configure SDK_CLIENT_IP
If you need to control the device over Ethernet or an IP outside the 192.168.234.X subnet, use vim to edit `/opt/app_launch/start_motion_control.sh`:

```bash hl_lines="27"

#!/bin/bash

echo "start motion control"

# Shared memory file path
SHM_FILE="/dev/shm/spline_shm"

# Loop to check whether the file exists
while true; do
    if [ -e "$SHM_FILE" ]; then
        echo "Shared memory file $SHM_FILE already exists."
        break
    else
        echo "Shared memory file $SHM_FILE does not exist, retrying in 1 second..."
        sleep 1
    fi
done

# Command executed once the shared memory file is ready
echo "Shared memory file is ready, proceeding with next steps."

sudo ifconfig lo multicast
sudo route add -net 224.0.0.0 netmask 240.0.0.0 dev lo

export LD_LIBRARY_PATH=/opt/export/mc/bin
export ROBOT_TYPE=P2
export SDK_CLIENT_IP="new robot IP"

cd /opt/export/mc/bin && taskset -c 7 ./mc_ctrl r
```


On line 27 above, add the configuration: `export SDK_CLIENT_IP="new robot IP"`, and fill in the robot's IP address there. If using a wired network, set the new robot IP to 192.168.168.168; for any other IP, set it accordingly.

!!! danger "The IPs configured in [target_ip](#22-sdk) and [SDK_CLIENT_IP](#23-sdk_client_ip) must be on the same subnet!"

!!! warning "The device must be restarted after changing these parameters for them to take effect!"

!!! danger "This parameter change may cause the robot's remote control to stop working!"
    After configuring SDK_CLIENT_IP, if the network hasn't finished initializing by the time the device boots (i.e. the corresponding network interface hasn't been assigned an IP yet), the motion control program will fail to bind to the IP, which can leave the robot unable to be operated via remote control. [Solution](faq.md#2-ip)

---

## 3. Modifying the SDK Demo Configuration

### 3.1. Configure IP and port for C++

Edit CLIENT_IP and CLIENT_PORT in the code:

```C++
constexpr int CLIENT_PORT = 43988;      // local port
std::string CLIENT_IP = "192.168.234.15"; // local IP address
// The robot's default IP is 192.168.234.1; to use a different robot IP, pass it into init_robot()
```
### 3.2. Configure IP and port for Python
```python
app.initRobot("192.168.234.15",43988, "192.168.234.1") # (local IP, local port, robot IP)
```
!!! warning "The robot IP and local port configured here must match the target_ip and target_port parameters in [sdk_config](#22-sdk)."

!!! warning "Make sure the robot's IP and port match, otherwise communication cannot be established!"

!!! warning "Removing or commenting out the IP in sdk_config.yaml will prevent the robot's motion control service from starting automatically!"

!!! warning "The configuration file is reset whenever the device firmware or motion control program is updated — you will need to reconfigure it!"

## 4. Example Run Steps

### 4.1 Build the demo
```Shell
cd demo/zsl-1/cpp
mkdir build
cd build
cmake ..
make -j6
```

### 4.2 Run the C++ demo
```Shell
cd demo/zsl-1/cpp/build
./highlevel_demo
or
./lowlevel_demo
```

### 4.3 Run the Python demo
```Shell
cd demo/zsl-1/python/examples
python highlevel_demo.py
or
python lowlevel_demo.py
```

!!! danger "If you see a connect time out after running, see the solution at [connect time out](faq.md#1-connect-time-out)"

### 4.4 Using mc_sdk via CMake
```cmake
cmake_minimum_required(VERSION 3.16)

project(test)

set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_STANDARD 17)

# Define the architecture variable (defaults to unknown)
set(ARCH "unknown")

# Detect x86_64 architecture (handles different system return values)
if(CMAKE_HOST_SYSTEM_PROCESSOR MATCHES "x86_64|amd64")
    set(ARCH "x86_64")
# Detect arm64/aarch64 architecture
elseif(CMAKE_HOST_SYSTEM_PROCESSOR MATCHES "aarch64|arm64")
    set(ARCH "aarch64")
else()
    message(FATAL_ERROR "Unsupported architecture: ${CMAKE_HOST_SYSTEM_PROCESSOR}, please check whether a matching library exists under the lib directory")
endif()

message(STATUS "Detected system architecture: ${ARCH}")

# Library path: parent directory -> lib/zsl-1/architecture directory
set(LIB_PATH "${CMAKE_SOURCE_DIR}/../../../lib/zsl-1/${ARCH}")
message(STATUS "Library path to link: ${LIB_PATH}")

# Find the matching architecture's library (file name is libmc_sdk_zsl_1_${ARCH}.so)
find_library(MC_SDK_LIB 
    NAMES "mc_sdk_zsl_1_${ARCH}"  # library name (without lib prefix and .so suffix)
    PATHS ${LIB_PATH}
    NO_DEFAULT_PATH  # only search the specified path, to avoid picking up another version
    REQUIRED
)

# Verify the library was found
if(NOT MC_SDK_LIB)
    message(FATAL_ERROR "Could not find library file mc_sdk_zsl_1_${ARCH}.so in ${LIB_PATH}, please check that the library exists")
else()
    message(STATUS "Found library file: ${MC_SDK_LIB}")
endif()

# highlevel example
add_executable(highlevel_demo highlevel_demo.cpp)
target_link_libraries(highlevel_demo ${MC_SDK_LIB})
target_include_directories(highlevel_demo PRIVATE 
    ${CMAKE_SOURCE_DIR}/../../../include  # common headers
    ${CMAKE_SOURCE_DIR}/../../../include/zsl-1  # ZSL-1-specific headers
)

# lowlevel example
add_executable(lowlevel_demo lowlevel_demo.cpp)
target_link_libraries(lowlevel_demo ${MC_SDK_LIB})
target_include_directories(lowlevel_demo PRIVATE 
    ${CMAKE_SOURCE_DIR}/../../../include 
    ${CMAKE_SOURCE_DIR}/../../../include/zsl-1
)
```

### 4.5 Using mc_sdk via Python
```python
import os
import platform
import sys
arch = platform.machine().replace('amd64', 'x86_64').replace('arm64', 'aarch64')
lib_path = os.path.abspath(f'{os.path.dirname(__file__)}/../../../../lib/zsl-1/{arch}')
sys.path.insert(0, lib_path)

import mc_sdk_zsl_1_py
```
