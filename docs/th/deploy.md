# วิธีการติดตั้งใช้งาน SDK (AgiBot D1 Pro/Edu)

!!! tip "เอกสารนี้ใช้ได้กับ"
    zsl-1 (แบบขา) SDK เวอร์ชัน v0.2.6 ขึ้นไป, เวอร์ชันระบบควบคุมการเคลื่อนไหว v0.2.6 ขึ้นไป (ตัวหุ่นยนต์เวอร์ชัน 0.2.0 ขึ้นไป)


**สภาพแวดล้อมที่ต้องมี**

- Ubuntu 22.04
- CMake 3.8+
- GCC 11+
- Eigen3
- boost 1.74
- python3.10


## 1. การสื่อสารเครือข่าย
ตัวอุปกรณ์มีทั้งอินเทอร์เฟซเครือข่ายไร้สายและแบบมีสาย โดยข้อมูลเครือข่ายไร้สายจะอยู่บนป้ายด้านข้างขวาของอุปกรณ์ ซึ่งระบุ SSID และรหัสผ่านของอุปกรณ์ไว้

![รูปภาพ](../../third_party/agibot_D1_Edu-Ultra/docs/images/net-connection.png)

IP เริ่มต้นของหุ่นยนต์:

| อินเทอร์เฟซเครือข่าย | ที่อยู่ IP | DHCP |
| --- | --- | --- |
| เครือข่ายไร้สาย | 192.168.234.1 | มี |
| เครือข่ายแบบมีสาย | 192.168.168.168 | ไม่มี |


เครือข่ายไร้สายมีบริการ DHCP หลังจากเชื่อมต่อเครือข่ายไร้สายแล้ว ให้ตรวจสอบว่าอุปกรณ์ที่ใช้ควบคุมไม่ได้ตั้งค่า IP แบบตายตัวบนเครือข่ายไร้สาย จากนั้นสามารถสื่อสารกับหุ่นยนต์ผ่าน 192.168.234.1 ได้โดยตรง

เครือข่ายแบบมีสายไม่มีบริการ DHCP หลังจากเชื่อมต่อแบบมีสายแล้ว จำเป็นต้องตั้งค่า IP แบบตายตัวบนเครือข่ายมีสายของอุปกรณ์ควบคุม โดย IP ต้องอยู่ในเครือข่าย 168 จึงจะสื่อสารกับหุ่นยนต์ได้

หาก IP ของหุ่นยนต์มีการเปลี่ยนแปลง จำเป็นต้องตั้งค่า [SDK_CLIENT_IP](#23-sdk_client_ip)

---

## 2. การแก้ไขพารามิเตอร์ที่เกี่ยวข้องกับการสื่อสาร SDK ภายในอุปกรณ์
### 2.1 เข้าสู่ระบบอุปกรณ์
อุปกรณ์รองรับการเข้าสู่ระบบผ่าน ssh หลังจากเชื่อมต่อกับอุปกรณ์ผ่าน WiFi หรือแบบไร้สายแล้ว สามารถใช้คำสั่ง:
```bash
ssh firefly@{IP}    #รหัสผ่าน: firefly
```
แก้ไข `{IP}` ให้ตรงกับการเชื่อมต่อแบบมีสาย/ไร้สาย โดยรหัสผ่านและชื่อผู้ใช้คือ firefly เหมือนกัน
### 2.2 แก้ไขไฟล์การตั้งค่า SDK
ใช้คำสั่ง vim แก้ไขไฟล์ `/opt/export/config/sdk_config.yaml`:
```yaml
target_ip: "127.0.0.1"
target_port: 43988
```
เปลี่ยน `target_ip` เป็น IP ของอุปกรณ์ควบคุมหลังจากเชื่อมต่อกับหุ่นยนต์แล้ว ส่วน `target_port` หากไม่จำเป็นก็ไม่ต้องเปลี่ยน
โดยค่าเริ่มต้นอุปกรณ์รองรับเฉพาะเครือข่าย WiFi เท่านั้น กล่าวคือ `target_ip` จะเป็น IP ในช่วง `192.168.234.X` หากต้องการสื่อสารผ่านสายแลนหรือ IP ช่วงอื่น จำเป็นต้องตั้งค่า `SDK_CLIENT_IP` ตามขั้นตอนที่ 2.3 ร่วมด้วย
!!! warning "หลังจากตั้งค่าพารามิเตอร์แล้วต้องรีสตาร์ทอุปกรณ์เพื่อให้มีผล!"
### 2.3 ตั้งค่า SDK_CLIENT_IP
หากต้องการใช้สายแลนหรือ IP นอกช่วง 192.168.234.X ในการควบคุมอุปกรณ์ จำเป็นต้องใช้คำสั่ง vim แก้ไขไฟล์ `/opt/app_launch/start_motion_control.sh`:

```bash hl_lines="27"

#!/bin/bash

echo "start motion control"

# เส้นทางไฟล์หน่วยความจำที่ใช้ร่วมกัน
SHM_FILE="/dev/shm/spline_shm"

# วนตรวจสอบว่าไฟล์มีอยู่หรือไม่
while true; do
    if [ -e "$SHM_FILE" ]; then
        echo "ไฟล์หน่วยความจำร่วม $SHM_FILE มีอยู่แล้ว"
        break
    else
        echo "ไฟล์หน่วยความจำร่วม $SHM_FILE ยังไม่มี รอ 1 วินาทีแล้วลองใหม่..."
        sleep 1
    fi
done

# คำสั่งที่รันหลังจากไฟล์หน่วยความจำร่วมพร้อมแล้ว
echo "ไฟล์หน่วยความจำร่วมพร้อมแล้ว สามารถดำเนินการขั้นตอนต่อไปได้"

sudo ifconfig lo multicast
sudo route add -net 224.0.0.0 netmask 240.0.0.0 dev lo

export LD_LIBRARY_PATH=/opt/export/mc/bin
export ROBOT_TYPE=P2
export SDK_CLIENT_IP="IP ใหม่ของหุ่นยนต์"

cd /opt/export/mc/bin && taskset -c 7 ./mc_ctrl r
```


ในโค้ดบรรทัดที่ 27 ด้านบน ให้เพิ่มการตั้งค่า: `export SDK_CLIENT_IP="IP ใหม่ของหุ่นยนต์"` แล้วกรอก IP ของหุ่นยนต์ลงในพารามิเตอร์นั้น หากใช้เครือข่ายแบบมีสาย ให้เปลี่ยน IP ใหม่ของหุ่นยนต์เป็น 192.168.168.168 หากเป็น IP อื่นก็แก้ไขให้ตรงกับ IP นั้น

!!! danger "IP ที่ตั้งค่าใน [target_ip](#22-sdk) และ [SDK_CLIENT_IP](#23-sdk_client_ip) ต้องอยู่ในเครือข่ายเดียวกัน!"

!!! warning "หลังจากตั้งค่าพารามิเตอร์แล้วต้องรีสตาร์ทอุปกรณ์เพื่อให้มีผล!"

!!! danger "การตั้งค่าพารามิเตอร์นี้มีโอกาสทำให้หุ่นยนต์ใช้งานรีโมทควบคุมไม่ได้!"
    หลังจากตั้งค่า SDK_CLIENT_IP แล้ว หากเปิดเครื่องแล้วเครือข่ายยังตั้งค่าไม่เสร็จ การ์ดเครือข่ายที่เกี่ยวข้องยังไม่ได้รับ IP ทำให้โปรแกรมควบคุมการเคลื่อนไหวผูก IP ไม่สำเร็จ จะส่งผลให้หุ่นยนต์ใช้รีโมทควบคุมไม่ได้ [แนวทางแก้ไข](faq.md#2-ip)

---

## 3. การแก้ไขการตั้งค่า SDK Demo

### 3.1. ตั้งค่า IP และพอร์ตสำหรับ C++

แก้ไข CLIENT_IP และ CLIENT_PORT ในโค้ด:

```C++
constexpr int CLIENT_PORT = 43988;      // พอร์ตฝั่งควบคุม
std::string CLIENT_IP = "192.168.234.15"; // IP ฝั่งควบคุม
// IP เริ่มต้นของหุ่นยนต์คือ 192.168.234.1 หากต้องการเปลี่ยน IP ของหุ่นยนต์ สามารถส่งค่าผ่านฟังก์ชัน init_robot()
```
### 3.2. ตั้งค่า IP และพอร์ตสำหรับ Python
```python
app.initRobot("192.168.234.15",43988, "192.168.234.1") # (IP ฝั่งควบคุม, พอร์ตฝั่งควบคุม, IP ของหุ่นยนต์)
```
!!! warning "IP ของหุ่นยนต์และพอร์ตฝั่งควบคุมในการตั้งค่านี้ต้องตรงกับพารามิเตอร์ target_ip และ target_port ใน [sdk_config](#22-sdk)"

!!! warning "โปรดตรวจสอบให้แน่ใจว่า IP และพอร์ตของหุ่นยนต์ตรงกัน มิฉะนั้นจะไม่สามารถสื่อสารได้!"

!!! warning "หากลบหรือคอมเมนต์ IP ในไฟล์ sdk_config.yaml ออก จะทำให้บริการควบคุมการเคลื่อนไหวของหุ่นยนต์ไม่สามารถเริ่มทำงานเองได้!"

!!! warning "เมื่อโปรแกรมของอุปกรณ์หรือโปรแกรมควบคุมการเคลื่อนไหวได้รับการอัปเดต ไฟล์การตั้งค่าจะถูกรีเซ็ต จำเป็นต้องตั้งค่าใหม่อีกครั้ง!"

## 4. ขั้นตอนการรันตัวอย่าง

### 4.1 คอมไพล์ demo
```Shell
cd demo/zsl-1/cpp
mkdir build
cd build
cmake ..
make -j6
```

### 4.2 รัน demo ภาษา C++
```Shell
cd demo/zsl-1/cpp/build
./highlevel_demo
or
./lowlevel_demo
```

### 4.3 รัน demo ภาษา python
```Shell
cd demo/zsl-1/python/examples
python highlevel_demo.py
or
python lowlevel_demo.py
```

!!! danger "หากรันแล้วเจอ connect time out ให้ดูแนวทางแก้ไขที่ [connect time out](faq.md#1-connect-time-out)"

### 4.4 การใช้งาน mc_sdk ผ่าน cmake
```cmake
cmake_minimum_required(VERSION 3.16)

project(test)

set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_STANDARD 17)

# กำหนดตัวแปรสถาปัตยกรรม (เริ่มต้นเป็น unknown)
set(ARCH "unknown")

# ตรวจสอบสถาปัตยกรรม x86_64 (รองรับค่าที่คืนจากระบบต่างกัน)
if(CMAKE_HOST_SYSTEM_PROCESSOR MATCHES "x86_64|amd64")
    set(ARCH "x86_64")
# ตรวจสอบสถาปัตยกรรม arm64/aarch64
elseif(CMAKE_HOST_SYSTEM_PROCESSOR MATCHES "aarch64|arm64")
    set(ARCH "aarch64")
else()
    message(FATAL_ERROR "ไม่รองรับสถาปัตยกรรมนี้: ${CMAKE_HOST_SYSTEM_PROCESSOR} โปรดตรวจสอบว่ามีไลบรารีของสถาปัตยกรรมนี้ในไดเรกทอรี lib หรือไม่")
endif()

message(STATUS "ตรวจพบสถาปัตยกรรมระบบ: ${ARCH}")

# เส้นทางไฟล์ไลบรารี: ไดเรกทอรีระดับบน -> lib/zsl-1/ไดเรกทอรีสถาปัตยกรรม
set(LIB_PATH "${CMAKE_SOURCE_DIR}/../../../lib/zsl-1/${ARCH}")
message(STATUS "เส้นทางไลบรารีที่จะลิงก์: ${LIB_PATH}")

# ค้นหาไลบรารีของสถาปัตยกรรมที่ตรงกัน (ชื่อไฟล์ไลบรารีคือ libmc_sdk_zsl_1_${ARCH}.so)
find_library(MC_SDK_LIB 
    NAMES "mc_sdk_zsl_1_${ARCH}"  # ชื่อไลบรารี (ไม่รวม prefix lib และ suffix .so)
    PATHS ${LIB_PATH}
    NO_DEFAULT_PATH  # ค้นหาเฉพาะในเส้นทางที่กำหนด เพื่อไม่ให้เจอไลบรารีเวอร์ชันอื่น
    REQUIRED
)

# ตรวจสอบว่าพบไลบรารีหรือไม่
if(NOT MC_SDK_LIB)
    message(FATAL_ERROR "ไม่พบไฟล์ไลบรารี mc_sdk_zsl_1_${ARCH}.so ใน ${LIB_PATH} โปรดตรวจสอบว่าไลบรารีมีอยู่จริง")
else()
    message(STATUS "พบไฟล์ไลบรารี: ${MC_SDK_LIB}")
endif()

# ตัวอย่าง highlevel
add_executable(highlevel_demo highlevel_demo.cpp)
target_link_libraries(highlevel_demo ${MC_SDK_LIB})
target_include_directories(highlevel_demo PRIVATE 
    ${CMAKE_SOURCE_DIR}/../../../include  # เฮดเดอร์ไฟล์ส่วนกลาง
    ${CMAKE_SOURCE_DIR}/../../../include/zsl-1  # เฮดเดอร์ไฟล์เฉพาะของ ZSL-1
)

# ตัวอย่าง lowlevel
add_executable(lowlevel_demo lowlevel_demo.cpp)
target_link_libraries(lowlevel_demo ${MC_SDK_LIB})
target_include_directories(lowlevel_demo PRIVATE 
    ${CMAKE_SOURCE_DIR}/../../../include 
    ${CMAKE_SOURCE_DIR}/../../../include/zsl-1
)
```

### 4.5 การใช้งาน mc_sdk ผ่าน python
```python
import os
import platform
import sys
arch = platform.machine().replace('amd64', 'x86_64').replace('arm64', 'aarch64')
lib_path = os.path.abspath(f'{os.path.dirname(__file__)}/../../../../lib/zsl-1/{arch}')
sys.path.insert(0, lib_path)

import mc_sdk_zsl_1_py
```
