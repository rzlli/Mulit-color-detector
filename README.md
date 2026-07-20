# Multi Color Detection using OpenCV

An interactive computer vision project built with Python and OpenCV that detects and tracks multiple colors in real-time using a webcam stream. The program converts color spaces to HSV to isolate specific color ranges and draws bounding boxes around detected objects.

---

##  Features

- Multi-Color Detection: Recognizes 6 distinct colors simultaneously:
  -  Blue
  -  Green
  -  Yellow
  -  Red *(configured with dual HSV ranges for accurate detection across the spectrum boundary)*
  -  Black
  -  White
- Real-Time Bounding Boxes: Dynamic bounding rectangles are drawn around detected colored objects using their corresponding color accents.
- Color Labeling: Displays the detected color name directly above each bounding box.
- Noise Reduction: Filters out minor background noise and shadows by applying contour area thresholds (`contourArea > 1000`).

---

## Tech Stack & Requirements

- Language: Python 3.x
- Libraries:
  - opencv-python (OpenCV)
  - numpy

---


