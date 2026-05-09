
# Advanced Thresholding and Color Slicing Techniques

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![DIP](https://img.shields.io/badge/Digital-Image%20Processing-orange)
![Status](https://img.shields.io/badge/Project-Completed-success)

</div>

---

## 📖 Introduction

This repository presents practical implementations of important **Image Segmentation** and **Thresholding Techniques** using **Python** and **OpenCV**.

The project focuses on:
- isolating colors from images,
- converting grayscale images into binary representations,
- and performing multi-level intensity segmentation.

These techniques form the foundation of many real-world computer vision systems such as:
- object detection,
- medical image segmentation,
- traffic monitoring,
- industrial inspection,
- and intelligent vision systems.

---

# 🧪 Implemented Experiments

| Experiment | Description |
|---|---|
| 🎨 Color Slicing | Detects and isolates a specific color range from an image |
| ⚫ Thresholding | Converts grayscale image into binary image |
| 🌈 Multi Thresholding | Segments image into multiple intensity levels |

---

# 🛠️ Tools & Libraries

| Technology | Purpose |
|---|---|
| Python | Core Programming Language |
| OpenCV | Image Processing Operations |
| NumPy | Numerical Computation |

---

# 📂 Repository Structure

```bash
Advanced-Thresholding-and-Color-Slicing/
│
├── Color-Slicing/
│   ├── color_slicing.py
│   └── input.jpg
│
├── Thresholding/
│   ├── thresholding.py
│   └── input.jpg
│
├── Multi-Thresholding/
│   ├── multi_thresholding.py
│   └── input.jpg
│
└── README.md
````

---

# 🎨 1. Color Slicing

## 🔍 Overview

Color slicing isolates a particular color range from an image while suppressing all other colors.

## ⚙️ Workflow

✔ Read image
✔ Define lower & upper color ranges
✔ Create binary mask
✔ Extract desired color region

## 🚀 Applications

* Traffic sign recognition
* Fruit detection systems
* Object tracking
* Industrial automation

---

# ⚫ 2. Thresholding

## 🔍 Overview

Thresholding converts grayscale images into binary images using a fixed intensity value.

## ⚙️ Workflow

✔ Read grayscale image
✔ Apply threshold value
✔ Convert pixels into black & white regions

## 🚀 Applications

* OCR systems
* Shape analysis
* Document scanning
* Edge preprocessing

---

# 🌈 3. Multi-Level Thresholding

## 🔍 Overview

Multi-thresholding divides image intensities into multiple regions instead of only black and white.

## ⚙️ Workflow

✔ Define multiple threshold ranges
✔ Segment image into intensity groups
✔ Assign different output values

## 🚀 Applications

* Medical image analysis
* Satellite imaging
* Texture segmentation
* Region-based analysis

---

# ▶️ Execution Guide

## 1️⃣ Clone Repository

```bash id="b2r8vf"
git clone https://github.com/your-username/Advanced-Thresholding-and-Color-Slicing.git
```

---

## 2️⃣ Install Dependencies

```bash id="7r2qmn"
pip install opencv-python numpy
```

---

## 3️⃣ Run Individual Programs

### 🎨 Color Slicing

```bash id="l4g0hx"
python color_slicing.py
```

### ⚫ Thresholding

```bash id="t9n3qe"
python thresholding.py
```

### 🌈 Multi Thresholding

```bash id="p1s6ak"
python multi_thresholding.py
```

---

# 📊 Expected Outputs

The programs generate:

* segmented images,
* binary masks,
* thresholded outputs,
* and highlighted color regions

through OpenCV display windows.

---

# 🧠 Skills Demonstrated

✔ Image segmentation
✔ Pixel intensity analysis
✔ Binary image generation
✔ Color range masking
✔ Practical OpenCV programming
✔ Digital image preprocessing

---

# 🎯 Academic Importance

This repository demonstrates practical understanding of:

* image segmentation techniques,
* thresholding concepts,
* and computer vision preprocessing methods

which are fundamental topics in:

* Digital Image Processing
* Artificial Intelligence
* Machine Learning
* Computer Vision

---

# 🔮 Future Enhancements

* Adaptive thresholding
* Otsu thresholding
* HSV-based color slicing
* Real-time webcam segmentation
* GUI-based image processing application

---

# 👨‍💻 Developer

### Ghayoor Khan

Computer Science Student
Passionate about Computer Vision, AI, and Digital Image Processing

---

# 📌 Repository Goal

This project was created to strengthen practical knowledge of segmentation and thresholding techniques as part of academic learning in **Digital Image Processing (DIP)**.

---

<div align="center">

### ⭐ If you found this repository useful, consider giving it a star!

</div>
