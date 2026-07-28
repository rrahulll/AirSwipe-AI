import customtkinter as ctk
import cv2
from PIL import Image, ImageTk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("AirSwipe AI Dashboard")
app.geometry("1100x700")

title = ctk.CTkLabel(
    app,
    text="🤖 AirSwipe AI Dashboard",
    font=("Arial", 28, "bold")
)
title.pack(pady=10)

camera_label = ctk.CTkLabel(app, text="")
camera_label.pack(pady=10)

cap = cv2.VideoCapture(0)

def update_camera():
    ret, frame = cap.read()

    if ret:
        frame = cv2.flip(frame, 1)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        img = Image.fromarray(frame)
        img = img.resize((800, 500))

        imgtk = ImageTk.PhotoImage(img)

        camera_label.imgtk = imgtk
        camera_label.configure(image=imgtk, text="")

    app.after(10, update_camera)

update_camera()

def close():
    cap.release()
    app.destroy()

exit_btn = ctk.CTkButton(app, text="Exit", command=close)
exit_btn.pack(pady=20)

app.protocol("WM_DELETE_WINDOW", close)

app.mainloop()