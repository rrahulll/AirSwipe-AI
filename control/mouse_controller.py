import pyautogui

pyautogui.FAILSAFE = False

screen_w, screen_h = pyautogui.size()

def move_mouse(x, y, cam_w, cam_h):
    screen_x = int((x / cam_w) * screen_w)
    screen_y = int((y / cam_h) * screen_h)
    pyautogui.moveTo(screen_x, screen_y, duration=0)

def left_click():
    pyautogui.click()

def right_click():
    pyautogui.rightClick()

def scroll_up():
    pyautogui.scroll(100)

def scroll_down():
    pyautogui.scroll(-100)