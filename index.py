import customtkinter as tk
#from tkinter import ttk
import sys
import os
import tempfile
import shutil
import subprocess

def create_window():
    if getattr(sys, "frozen", False):
        source = os.path.join(sys._MEIPASS, "create.exe")
    else:
        source = os.path.join(os.path.dirname(__file__), "create.exe")

# Extract temporarily

    temp_dir = tempfile.mkdtemp()
    helper_path = os.path.join(temp_dir, directory.get(), game.get())
    os.makedirs(os.path.dirname(helper_path), exist_ok=True)
    shutil.copy2(source, helper_path)

    subprocess.Popen([helper_path])

root = tk.CTk()
game = tk.StringVar(value="")
directory = tk.StringVar(value="")
frame = tk.CTkFrame(root, width=800, height=600)
frame.grid()
tk.CTkLabel(frame, text="Discord quest completer", font=("comic sans ms", 28)).grid(column=0, row=0)
tk.CTkButton(frame, text="where winds meet", command=lambda:(game.set("wwm.exe"), create_window(), print(game.get())), width=600).grid(column=0, row=1)
tk.CTkButton(frame, text="eve online", command=lambda:(game.set("exefile.exe"), create_window(), print(game.get())), width=600).grid(column=0, row=2)
tk.CTkButton(frame, text="Arknights: Endfield", command=lambda:(game.set("endfield.exe"), create_window(), print(game.get())), width=600).grid(column=0, row=3)
tk.CTkButton(frame, text="Roblox", command=lambda:(game.set("RobloxPlayerBeta.exe"), create_window(), print(game.get())), width=600).grid(column=0, row=4)
tk.CTkButton(frame, text="Arkheron", command=lambda:(game.set("arkheron.exe"), create_window(), print(game.get())), width=600).grid(column=0, row=5)
tk.CTkButton(frame, text="Zenless zone zero", command=lambda:(game.set("zenlesszonezero.exe"), directory.set("ZenlessZoneZero Game"), create_window(), print(game.get())), width=600).grid(column=0, row=6)
tk.CTkButton(frame, text="Petit Planet", command=lambda:(game.set("PetitPlanet.exe"), directory.set(""), create_window(), print(game.get())), width=600).grid(column=0, row=7)
tk.CTkButton(frame, text="Fortnite", command=lambda:(game.set("FortniteClient-Win64-Shipping.exe"), directory.set(""), create_window(), print(game.get())), width=600).grid(column=0, row=8)
tk.CTkButton(frame, text="Marvel Rivals", command=lambda:(game.set("Marvel-Win64-Shipping.exe "), directory.set("Win64"), create_window(), print(game.get())), width=600).grid(column=0, row=9)
tk.CTkButton(frame, text="Aniimo", command=lambda:(game.set("Aniimo.exe"), directory.set(""), create_window(), print(game.get())), width=600).grid(column=0, row=10)
tk.CTkButton(frame, text="Silver palace", command=lambda:(game.set("Silver Palace.exe"), directory.set(""), create_window(), print(game.get())), width=600).grid(column=0, row=11)
tk.CTkButton(frame, text="Wuthering waves", command=lambda:(game.set("Wuthering Waves.exe"), directory.set("Wuthering Waves"), create_window(), print(game.get())), width=600).grid(column=0, row=12)
root.mainloop()
