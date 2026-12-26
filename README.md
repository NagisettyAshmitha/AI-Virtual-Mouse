# AI Virtual Mouse Using Hand Gestures

## 1. Project Overview

The AI Virtual Mouse is a Python-based application that allows users to control their computer mouse using hand gestures.

It uses a webcam and computer vision technology to detect hand movements and perform mouse operations without a physical mouse.

## 2. Objectives

- Control the mouse cursor using hand gestures.
- Perform left-click and right-click operations.
- Implement scrolling using finger movements.
- Explore real-time hand tracking using computer vision.
- Reduce the need for a physical mouse.

## 3. Technologies Used

- Python 3.11
- OpenCV
- MediaPipe
- NumPy
- PyAutoGUI

## 4. Features

- Real-time hand detection.
- Cursor movement using the index finger.
- Left click using thumb and index finger.
- Right click using thumb and middle finger.
- Scrolling using index and middle fingers.
- Drag-and-drop support using pinch gestures.

## 5. Project Structure

```text
AI-Virtual-Mouse/
│
├── main.py
├── requirements.txt
├── README.md
└── .venv/
```

**Note:** The `.venv` folder is created automatically during setup. It should not be uploaded to GitHub.

## 6. Installation and Setup

### Step 1: Install Python

Install Python 3.11 from:

https://www.python.org/downloads/

### Step 2: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 3: Open the Project Folder

```bash
cd AI-Virtual-Mouse
```

### Step 4: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 5: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 6: Install Required Libraries

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Step 7: Run the Application

```bash
python main.py
```

The webcam will open, and the AI Virtual Mouse will start detecting hand gestures.

Press **Q** in the camera window to exit.

## 7. How to Use

| Hand Gesture | Mouse Operation |
|---|---|
| Raise index finger | Move cursor |
| Thumb and index finger pinch | Left click |
| Thumb and middle finger pinch | Right click |
| Raise index and middle fingers | Scroll mode |
| Hold thumb and index finger pinch | Drag and drop |

## 8. Requirements

The project requires:

- A Windows computer
- Python 3.11
- A working webcam
- Internet connection for installing libraries

## 9. Future Enhancements

- Improve scrolling accuracy.
- Add more hand gestures.
- Improve cursor movement stability.
- Add voice commands.
- Improve gesture recognition performance.

## 10. Conclusion

The AI Virtual Mouse demonstrates how computer vision and hand gesture recognition can be used to control a computer without a traditional mouse.

This project provides practical experience with Python, OpenCV, MediaPipe and automation technologies.

---

**Project:** AI Virtual Mouse Using Hand Gestures  
**Programming Language:** Python  
**Domain:** Artificial Intelligence and Computer Vision
