import tkinter as tk
import subprocess
import os
import sys
import pygame
import time
import threading

pygame.mixer.init()

BASE_DIR = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.path.dirname(__file__)
IMG_WARNING = os.path.join(BASE_DIR, "PLEASECLICK.png")
IMG_THANKS = os.path.join(BASE_DIR, "thx.png")
SOUND_WARNING = os.path.join(BASE_DIR, "SAVEME.mp3")
SOUND_THANKS = os.path.join(BASE_DIR, "yay.mp3")

root = tk.Tk()
window_width = 529
window_height = 531
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)
root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.configure(bg='black')
root.overrideredirect(True)

warning_img = tk.PhotoImage(file=IMG_WARNING)
thanks_img = tk.PhotoImage(file=IMG_THANKS)

label = tk.Label(root, image=warning_img, bg='black')
label.pack(expand=True)

clicked = False
warning_sound_length = 0

def play_warning_sound():
    global warning_sound_length
    pygame.mixer.music.load(SOUND_WARNING)
    warning_sound_length = pygame.mixer.Sound(SOUND_WARNING).get_length()
    pygame.mixer.music.play()
    root.after(int(warning_sound_length * 1000), lambda: shutdown() if not clicked else None)

def stop_sound():
    pygame.mixer.music.stop()

def restore_shell_and_close():
    subprocess.Popen("taskkill /f /im explorer.exe", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(0.5)
    subprocess.Popen("explorer.exe", shell=True)
    root.quit()
    root.destroy()
    exit()

def play_thanks_sound_and_restore():
    pygame.mixer.music.load(SOUND_THANKS)
    pygame.mixer.music.play()
    sound_length = pygame.mixer.Sound(SOUND_THANKS).get_length()
    root.after(int(sound_length * 1000), restore_shell_and_close)

def shutdown():
    stop_sound()
    root.quit()
    root.destroy()
    exit()

def on_click(event):
    global clicked
    if not clicked:
        clicked = True
        stop_sound()
        label.config(image=thanks_img)
        play_thanks_sound_and_restore()

label.bind('<Button-1>', on_click)

play_warning_sound()

root.mainloop()
