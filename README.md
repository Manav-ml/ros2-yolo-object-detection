# ROS2 YOLO Object Detection using YOLOv8

<div align="center">

![ROS2](https://img.shields.io/badge/ROS2-Humble-blue)
![Ubuntu](https://img.shields.io/badge/Ubuntu-22.04-E95420)
![Python](https://img.shields.io/badge/Python-3.10-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

**A real-time ROS2 perception pipeline using YOLOv8, OpenCV and cv_bridge for object detection from a live USB camera.**

</div>

---

# Project Overview

This project demonstrates how to integrate a deep-learning object detector into a ROS2 perception pipeline.

A live USB camera publishes image frames to ROS2. A custom ROS2 node subscribes to the camera stream, converts ROS Image messages into OpenCV format using `cv_bridge`, performs inference using the Ultralytics YOLOv8 model, draws detection bounding boxes with confidence scores, and republishes the annotated image for visualization.

This project was developed to learn how perception systems are built for robotics applications such as:

- Autonomous Mobile Robots (AMRs)
- Warehouse Robots
- Service Robots
- Industrial Inspection
- Human Detection Systems
- Smart Factory Automation

---

# Features

✔ Real-time object detection

✔ ROS2 Publisher/Subscriber communication

✔ USB Camera integration

✔ OpenCV image processing

✔ cv_bridge image conversion

✔ YOLOv8 inference

✔ Bounding box visualization

✔ Confidence score display

✔ rqt_image_view visualization

✔ Modular ROS2 package structure

---
---

# 📸 Project Gallery

## 🖥️ YOLOv8 Object Detection

> Real-time object detection running through ROS2 using a USB webcam.

<p align="center">
  <img src="images/yolo_detection.png" width="800">
</p>

---

## 🎥 Live Camera Feed

> Webcam image published using the ROS2 `v4l2_camera` package.

<p align="center">
  <img src="images/webcam_feed.png" width="800">
</p>

---

## 🧠 YOLO Detection Node

> Terminal showing the YOLO detector node successfully running.

<p align="center">
  <img src="images/terminal_output.png" width="800">
</p>

---

## 🔗 ROS2 Communication Graph

> Communication between ROS2 nodes and topics.

<p align="center">
  <img src="images/ros2_graph.png" width="800">
</p>

---

# Workspace Structure

```text
yolo_ws/

├── src/
│   └── yolo_detector/
│       ├── package.xml
│       ├── setup.py
│       ├── setup.cfg
│       ├── resource/
│       └── yolo_detector/
│           ├── __init__.py
│           ├── yolo_node.py
│           └── emotion_node.py
│
├── build/
├── install/
├── log/
│
├── README.md
└── .gitignore
```

---

# ROS2 Perception Pipeline

```
USB Camera
      │
      ▼
v4l2_camera_node
      │
      ▼
/image_raw
      │
      ▼
YOLO Detector Node
      │
      ▼
cv_bridge
      │
      ▼
OpenCV Image (NumPy Array)
      │
      ▼
YOLOv8 Model
      │
      ▼
Bounding Boxes
      │
      ▼
/yolo_image
      │
      ▼
rqt_image_view
```

---

# Technologies Used

- ROS2 Humble
- Ubuntu 22.04
- Python 3.10
- OpenCV
- Ultralytics YOLOv8
- NumPy
- cv_bridge
- rclpy
- sensor_msgs
- v4l2_camera
- rqt_image_view

---

# ROS2 Nodes

## 1. v4l2_camera_node

Captures frames from the USB webcam.

Publishes

```
/image_raw
```

---

## 2. yolo_node

Custom ROS2 node developed for this project.

Responsibilities:

- Subscribe to camera images
- Convert ROS Image to OpenCV image
- Run YOLOv8 inference
- Draw bounding boxes
- Publish processed image

Publishes

```
/yolo_image
```

---

## 3. emotion_node (Work in Progress)

Currently added to the package for future development.

Goal:

- Detect faces
- Perform facial expression recognition
- Publish detected emotions

---

# ROS2 Topics

### Subscribed

```
/image_raw
```

### Published

```
/yolo_image
```

---

# Object Detection Pipeline

### Step 1

USB Camera captures frames.

↓

### Step 2

v4l2_camera publishes ROS Image messages.

↓

### Step 3

YOLO node subscribes to `/image_raw`.

↓

### Step 4

cv_bridge converts

```
sensor_msgs/Image
```

↓

into

```
OpenCV Image (NumPy Array)
```

↓

### Step 5

YOLOv8 performs object detection.

↓

### Step 6

Bounding boxes and confidence scores are drawn.

↓

### Step 7

Processed image is published on

```
/yolo_image
```

↓

### Step 8

Visualization using

```
rqt_image_view
```

---

# Objects Successfully Tested

The system has successfully detected objects from the COCO dataset including:

- Person
- Bottle
- Cup
- Chair
- Cell Phone
- Keyboard
- Mouse
- Toothbrush
- Laptop
- Remote

---

# Installation

Clone repository

```bash
git clone https://github.com/Manav-ml/ros2-yolo-object-detection.git
```

Go to workspace

```bash
cd ros2-yolo-object-detection
```

Install dependencies

```bash
pip install ultralytics
```

Build workspace

```bash
colcon build
```

Source workspace

```bash
source install/setup.bash
```

---

# Running the Project

### Terminal 1

Start USB Camera

```bash
ros2 run v4l2_camera v4l2_camera_node
```

---

### Terminal 2

Run YOLO Node

```bash
ros2 run yolo_detector yolo_node
```

---

### Terminal 3

Visualize Detection

```bash
rqt_image_view
```

Select

```
/yolo_image
```

---

# Challenges Solved

During development, several integration issues were encountered and resolved.

- NumPy 2.x compatibility with ROS2 packages
- cv_bridge `_ARRAY_API` error
- OpenCV compatibility
- Python dependency conflicts
- Ultralytics installation
- ROS2 package configuration
- GitHub repository setup and version control

---

# Learning Outcomes

Through this project, I gained practical experience with:

- ROS2 package creation
- ROS2 publishers and subscribers
- Image transport in ROS2
- cv_bridge
- OpenCV
- NumPy arrays
- Deep learning inference
- YOLOv8 integration
- ROS2 workspace management
- Git and GitHub workflow
- Debugging Python package dependencies

---

# Future Roadmap

Planned improvements include:

- Multi-camera warehouse perception
- Gazebo warehouse simulation
- Human tracking
- Face recognition
- Emotion recognition
- Object tracking (DeepSORT / ByteTrack)
- QR and Barcode detection
- PPE detection
- Custom YOLO model training
- Pick and Place using MoveIt2
- Warehouse inventory monitoring
- Industrial inspection robots

---

# Applications

- Warehouse Automation
- Autonomous Mobile Robots (AMRs)
- Human Detection
- Smart Factory
- Robotics Vision
- Industrial Inspection
- Inventory Monitoring
- Security Robots
- Logistics Automation

---

# Repository

```
ros2-yolo-object-detection
```

GitHub:

**https://github.com/Manav-ml/ros2-yolo-object-detection**

---

# Author

**Manav Lamture**

Bachelor of Engineering (Robotics & Automation)

JSS Academy of Technical Education, Bengaluru

Interested in:

- Robotics
- Autonomous Mobile Robots
- Computer Vision
- ROS2
- AI for Robotics
- Industrial Automation

GitHub:

https://github.com/Manav-ml

---

# License

This project is licensed under the MIT License.
