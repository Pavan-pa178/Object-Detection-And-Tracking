# Real-Time Object Detection and Tracking

## Overview

This project implements a real-time object detection system using the
YOLOv8 (You Only Look Once) deep learning model. It processes video
frames, detects multiple objects, and displays bounding boxes with class
labels and confidence scores in real time.

## Features

-   Real-time object detection using YOLOv8
-   Detects multiple object classes in a video
-   Displays bounding boxes with confidence scores
-   Simple and lightweight implementation using Python
-   User-friendly OpenCV interface

## Technologies Used

-   Python
-   OpenCV
-   YOLOv8 (Ultralytics)
-   PyTorch

## Project Structure

``` text
├── OBJECT_TRACKING.py
├── car_race.mp4
├── README.md
```

## Installation

1.  Clone the repository:

``` bash
git clone https://github.com/your-username/object-detection-tracking.git
cd object-detection-tracking
```

2.  Install the required libraries:

``` bash
pip install ultralytics opencv-python torch
```

## Usage

Run the application:

``` bash
python OBJECT_TRACKING.py
```

Press **Q** to exit the video window.

## How It Works

1.  Loads the YOLOv8 Nano model.
2.  Reads video frames using OpenCV.
3.  Performs object detection on each frame.
4.  Draws bounding boxes and confidence scores.
5.  Displays the processed video in real time.

## Applications

-   Traffic monitoring
-   Video surveillance
-   Smart transportation
-   Security systems
-   Autonomous vehicle research

## Future Enhancements

-   Object tracking with persistent IDs (ByteTrack or DeepSORT)
-   Webcam support
-   Object counting
-   Speed estimation
-   ROI detection
-   Export results to CSV

## Author

**Pavan Kumar**
