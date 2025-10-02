# Turtle Control (ROS 2 Foxy + turtlesim)

สคริปต์/แพ็กเกจสาธิตการควบคุม **turtlesim** ให้ “เดินทาง” ไปยังพิกัด (x, y) แบบเคลื่อนจริง โดยอ่านตำแหน่งจาก `/turtle1/pose` แล้วส่งความเร็วไปที่ `/turtle1/cmd_vel` (เหมือนหุ่นยนต์จริง)

## คุณสมบัติ
- ไปยังพิกัดเป้าหมาย (x, y) ด้วยการหมุนหันหน้า → เดินหน้า จนถึงระยะที่กำหนด
- เรียกใช้งานง่ายด้วย `ros2 run` และส่งพิกัดจาก command line ได้
- โครงสร้างแพ็กเกจ ROS 2 (ament_python) พร้อมสอนนักเรียนต่อยอด

---

## สิ่งที่ต้องมี (ทดสอบบน Ubuntu 20.04)
- ROS 2 **Foxy** (`ros-foxy-desktop`)
- `turtlesim`
- เครื่องมือ build: `python3-colcon-common-extensions`

ติดตั้งของจำเป็น (ครั้งแรกเท่านั้น):
```bash
sudo apt update
sudo apt -y install ros-foxy-desktop ros-foxy-turtlesim python3-colcon-common-extensions
echo "source /opt/ros/foxy/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

---

## วิธีติดตั้ง/ใช้งานอย่างย่อ (แนะนำให้นักเรียนทำตาม)
```bash
# 1) เตรียม workspace (ครั้งแรก)
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src

# 2) โคลนแพ็กเกจจาก GitHub
git clone https://github.com/Nattanan-Nestle/turtle_control.git

# 3) build และ source
cd ~/ros2_ws
colcon build
source install/setup.bash
```

รันตัวอย่าง:
```bash
# เทอร์มินัล A: เปิดโลกเต่า
ros2 run turtlesim turtlesim_node
```

```bash
# เทอร์มินัล B: รันตัวควบคุม ให้ไปพิกัด (x, y)
source ~/ros2_ws/install/setup.bash
ros2 run turtle_control turtle_go_to_goal 8.0 3.0

# ไม่ใส่พิกัด = ไป (5.0, 5.0) ค่าเริ่มต้น
# ros2 run turtle_control turtle_go_to_goal
```

> ทางเลือกแบบ SSH (ถ้าตั้ง SSH key แล้ว):  
> `git clone git@github.com:Nattanan-Nestle/turtle_control.git`

---

## โครงสร้างแพ็กเกจ (สำหรับผู้สอน/ผู้พัฒนาต่อยอด)
```
turtle_control/
├─ package.xml
├─ setup.cfg
├─ setup.py
├─ README.md
└─ turtle_control/
   ├─ __init__.py
   └─ turtle_go_to_goal.py  ← โค้ดหลัก (entry point: main)
```

- `setup.py` → ประกาศ `entry_points` เพื่อให้ `ros2 run turtle_control turtle_go_to_goal` เรียก `main()` ได้
- `setup.cfg` → กำหนดพาธติดตั้งสคริปต์ ไปที่ `lib/turtle_control` เพื่อให้ ROS หาเจอ
- `package.xml` → ประกาศ dependency (`rclpy`, `geometry_msgs`, `turtlesim`) ให้ build/รันได้บนเครื่องอื่น

---

## อธิบายการทำงาน (สรุปสั้น)
1. Subscribe `/turtle1/pose` เพื่ออ่านตำแหน่งและมุมปัจจุบัน  
2. คำนวณระยะและมุมไปยังเป้าหมาย (x, y)  
3. ถ้ายังหันไม่ตรง → หมุนก่อน (`angular.z ∝ angle_diff`)  
4. พอหันตรงพอ → เดินหน้า (`linear.x ∝ distance`)  
5. ถึงเป้าหมาย (ระยะ ≤ threshold) → หยุดและพิมพ์ “Goal reached”

---

## คำสั่งตรวจสอบ/ดีบัก
```bash
# ดู executable ในแพ็กเกจนี้
ros2 pkg executables turtle_control

# ดู topic หลัก ๆ
ros2 topic list

# ดูตำแหน่งเต่าแบบสด
ros2 topic echo /turtle1/pose
```

---

## ปัญหาที่พบบ่อย
- **No executable found**
  - ลืม `source install/setup.bash` หลัง build
  - `setup.py`/`entry_points` ไม่ถูก หรือ build ไม่ผ่าน → `colcon build` ใหม่และอ่าน error
- **เต่าไม่เคลื่อน**
  - ลืมเปิด `turtlesim_node` ในเทอร์มินัล A
  - ค่า goal อยู่นอกขอบเขต (พื้นที่ turtlesim โดยประมาณ 0–11 ทั้งแกน)
- **เปลี่ยนพิกัดเป้าหมาย**
  - ใส่ค่าท้ายคำสั่ง `ros2 run turtle_control turtle_go_to_goal x y`

---

## ใบอนุญาต
MIT License © 2025 Nattanan-Nestle

---

## เครดิต
- ROS 2 Foxy
- turtlesim
- ผู้พัฒนา: Nattanan-Nestle
