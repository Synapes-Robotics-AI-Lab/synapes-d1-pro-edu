# สถาปัตยกรรมและโครงสร้างไดเรกทอรี

> เนื้อหาส่วนนี้อธิบายเฉพาะโครงสร้างไดเรกทอรีและความสัมพันธ์ของโมดูล **ในเวอร์ชันที่เผยแพร่สู่ภายนอก** เท่านั้น **ไม่รวมถึงการทำงานภายในของ `/src`**

## โครงสร้างไดเรกทอรีระดับบนสุด (สรุป)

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

คำอธิบายไดเรกทอรีสำคัญ:

- `include/`: เฮดเดอร์ไฟล์ (เฮดเดอร์ส่วนกลางและเฮดเดอร์เฉพาะรุ่นหุ่นยนต์)
    - `include/zsl-1/highlevel.h`, `include/zsl-1/lowlevel.h`
    - `include/zsl-1w/highlevel.h`
    - `include/zsm-1w/highlevel.h`

- `lib/`: ไลบรารีที่คอมไพล์แล้ว (แยกตามรุ่นหุ่นยนต์และสถาปัตยกรรม)
    - `lib/<model>/<arch>/libmc_sdk_<model>_<arch>.so`
    - `lib/<model>/<arch>/mc_sdk_<model>_py.*.so` (ส่วนขยาย Python)

- `demo/`: ตัวอย่างโปรแกรม (C++ / Python)
    - `demo/zsl-1/cpp`, `demo/zsl-1/python/examples`
    - `demo/zsl-1w/cpp`, `demo/zsl-1w/python/examples`
    - **หมายเหตุ**: repository นี้ยังไม่มี demo สำหรับ `zsm-1w` สามารถอ้างอิงตัวอย่างของ `zsl-1w` เพื่อปรับใช้ได้
- อื่นๆ: `CMakeLists.txt`, `build.sh`, `README.md` ฯลฯ

## สถาปัตยกรรมระบบ AgiBot

![รูปภาพ](../../third_party/agibot_D1_Edu-Ultra/docs/images/archtecture.png)


## แผนภาพซอฟต์แวร์ SDK
> ปัจจุบันได้เปิดให้ใช้งานอินเทอร์เฟซ SDK ที่เกี่ยวข้องกับการควบคุมการเคลื่อนไหว ได้แก่ อินเทอร์เฟซควบคุมการเคลื่อนไหวระดับสูง อินเทอร์เฟซควบคุมมอเตอร์ระดับล่าง อินเทอร์เฟซข้อมูลนำทางเฉื่อย (IMU) และอินเทอร์เฟซข้อมูลสถานะมอเตอร์

![รูปภาพ](../../third_party/agibot_D1_Edu-Ultra/docs/images/SDK-Modules.png)

## อินเทอร์เฟซซอฟต์แวร์ SDK

![รูปภาพ](../../third_party/agibot_D1_Edu-Ultra/docs/images/sdk-interface.png)


## สเตทแมชชีนของการควบคุมการเคลื่อนไหว

การส่งคำสั่งต้องเป็นไปตามลำดับการเปลี่ยนสถานะดังต่อไปนี้ มิฉะนั้นอาจทำให้หุ่นยนต์ล้ม/ขัดข้อง/ไม่ตอบสนอง

![รูปภาพ](../../third_party/agibot_D1_Edu-Ultra/docs/images/MC-State-Machine.png)

## คำอธิบายคำสั่งควบคุมข้อต่อ

**📌 ลำดับคำสั่ง**

- FR (หน้าขวา)
- FL (หน้าซ้าย)
- RR (หลังขวา)
- RL (หลังซ้าย)

### 🔄 คำจำกัดความทิศทางข้อต่อ

ระบบพิกัดของข้อต่อ A, H, K: แกน X ทิศหน้า, แกน Y ด้านซ้าย, แกน Z แนวดิ่งขึ้น
![alt text](../../third_party/agibot_D1_Edu-Ultra/docs/images/joint_orient.jpg)

### 🔧 พารามิเตอร์ควบคุม

```c++
คำสั่งมุมข้อต่อ
float q_des_abad[4] // คำสั่งมุมข้อต่อ A
float q_des_hip[4]  // คำสั่งมุมข้อต่อ H
float q_des_knee[4] // คำสั่งมุมข้อต่อ K

คำสั่งความเร็วเชิงมุมข้อต่อ
float qd_des_abad[4]  // คำสั่งความเร็วเชิงมุมข้อต่อ A
float qd_des_hip[4]  // คำสั่งความเร็วเชิงมุมข้อต่อ H
float qd_des_knee[4] // คำสั่งความเร็วเชิงมุมข้อต่อ K

พารามิเตอร์ PID ของข้อต่อ
float kp_abad[4]  // Kp ของข้อต่อ A
float kp_hip[4]   // Kp ของข้อต่อ H
float kp_knee[4] // Kp ของข้อต่อ K

float kd_abad[4]  // Kd ของข้อต่อ A
float kd_hip[4]   // Kd ของข้อต่อ H
float kd_knee[4]  // Kd ของข้อต่อ K

คำสั่งแรงบิดข้อต่อ
float tau_abad_ff[4]  // คำสั่งแรงบิดข้อต่อ A
float tau_hip_ff[4]   // คำสั่งแรงบิดข้อต่อ H
float tau_knee_ff[4]  // คำสั่งแรงบิดข้อต่อ K
```
