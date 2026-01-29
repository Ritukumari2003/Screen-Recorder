import cv2
import pyautogui
from win32api import GetSystemMetrics
import numpy as np
import time

width = GetSystemMetrics(0)
height = GetSystemMetrics(1)

dim = (width, height)

f = cv2.VideoWriter_fourcc(*"XVID")
output = cv2.VideoWriter("test.mp4",f,30.0,dim)

dur = int(input("Enter duration of screen recording in seconds: "))

start_time = time.time()
end_time = start_time + dur

while True:
    image = pyautogui.screenshot()
    frames = np.array(image)
    frames = cv2.cvtColor(frames, cv2.COLOR_BGR2RGB)

    output.write(frames)
    curr_time = time.time()
    if curr_time > end_time:
        break

output.release()
print("- - - - - - -Screen Recording Ended- - - - - - - - ")