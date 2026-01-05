import time
import random
import pyautogui

while True:
    # Get the current cursor position
    x, y = pyautogui.position()

    # Wait for 30 seconds for the cursor to become idle
    time.sleep(40)

    # Check if the cursor has moved in the last 30 seconds
    if pyautogui.position() == (x, y):
        # If the cursor is idle, keep moving it randomly until it's no longer idle
        while pyautogui.position() == (x, y):
            pyautogui.moveTo(random.randint(0, pyautogui.size().width), 
                              random.randint(0, pyautogui.size().height))
            time.sleep(5)
