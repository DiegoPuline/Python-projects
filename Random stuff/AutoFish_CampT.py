import pyautogui
import time

#X = 850
#Y = 708
#cast = 0 0 255
#waiting = 255 255 0
#reel = 0 255 0 to 76 255 76

while 1:
    r,g,b = pyautogui.pixel(850, 708)
    if(b == 255):
        pyautogui.moveTo(850, 708)
        pyautogui.press('F8')
        time.sleep(0.02)
        pyautogui.press('F8')
        print("blue")
    while(g == 255):
        r,g,b = pyautogui.pixel(850, 708)
        if(r != 255):
            pyautogui.moveTo(850, 708)
            pyautogui.press('F8')
            time.sleep(0.02)
            pyautogui.press('F8')
            print("green")
        else:
            print("yellow")