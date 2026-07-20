# OpenCV Multi Color Detection Task

## Task Implementation:
This project uses OpenCV to perform real time multi color detection through the laptop webcam.

## How it Works:
1. Camera Access: The program initializes the webcam using cv2.VideoCapture.
2. Color Space Conversion: Each frame is converted from BGR to HSV to make color detection more robust against lighting changes.
3. Color Range Definition: Defined specific HSV ranges for six colors: Red, Blue, Green, Yellow, Black, and White.
4. Masking and Processing:
   - Applied color masks to isolate specific colors.
   - Handled the Red color separately as it occupies two ranges in the HSV spectrum.
5. Detection and Visualization: 
   - Used findContours to identify objects.
   - Applied a size filter (`area > 1000`) to ignore noise.
   - Drew bounding boxes around detected objects and labeled them with their respective color names.

## Requirements:
- Python
- OpenCV (`cv2`)
- NumPy

## How to Run:
1. Ensure Python and OpenCV are installed.
2. Run the script: python your_script_name.py
3. The camera window will open. Press the 'q' key to terminate the program.
