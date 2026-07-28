import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.geometry("1000x600")
app.title("AirSwipe AI Pro")

title = ctk.CTkLabel(
    app,
    text="🤖 AirSwipe AI Pro",
    font=("Arial",30,"bold")
)
title.pack(pady=20)

camera = ctk.CTkButton(app,text="📷 Start Camera")
camera.pack(pady=10)

mouse = ctk.CTkButton(app,text="🖱 Mouse Control")
mouse.pack(pady=10)

voice = ctk.CTkButton(app,text="🎤 Voice Assistant")
voice.pack(pady=10)

mobile = ctk.CTkButton(app,text="📱 Connect Mobile")
mobile.pack(pady=10)

exitbtn = ctk.CTkButton(app,text="❌ Exit",command=app.destroy)
exitbtn.pack(pady=30)

app.mainloop()