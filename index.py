import tkinter as tk
from tkinter import ttk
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

root = tk.Tk()
game = tk.StringVar(value="")
directory = tk.StringVar(value="")
frame = ttk.Frame(root, padding=10, width=800, height=600)
frame.grid()
ttk.Label(frame, text="Discord quest completer", font=("comic sans ms", 28)).grid(column=0, row=0)
ttk.Button(frame, text="where winds meet", command=lambda:(game.set("wwm.exe"), create_window(), print(game.get())), width=100).grid(column=0, row=1)
ttk.Button(frame, text="eve online", command=lambda:(game.set("exefile.exe"), create_window(), print(game.get())), width=100).grid(column=0, row=2)
ttk.Button(frame, text="Arknights: Endfield", command=lambda:(game.set("endfield.exe"), create_window(), print(game.get())), width=100).grid(column=0, row=3)
ttk.Button(frame, text="Roblox", command=lambda:(game.set("RobloxPlayerBeta.exe"), create_window(), print(game.get())), width=100).grid(column=0, row=4)
ttk.Button(frame, text="Arkheron", command=lambda:(game.set("arkheron.exe"), create_window(), print(game.get())), width=100).grid(column=0, row=5)
ttk.Button(frame, text="Zenless zone zero", command=lambda:(game.set("zenlesszonezero.exe"), directory.set("ZenlessZoneZero Game"), create_window(), print(game.get())), width=100).grid(column=0, row=6)
ttk.Button(frame, text="Petit Planet", command=lambda:(game.set("PetitPlanet.exe"), directory.set(""), create_window(), print(game.get())), width=100).grid(column=0, row=7)
ttk.Button(frame, text="Fortnite", command=lambda:(game.set("FortniteClient-Win64-Shipping.exe"), directory.set(""), create_window(), print(game.get())), width=100).grid(column=0, row=8)
ttk.Button(frame, text="Marvel Rivals", command=lambda:(game.set("Marvel-Win64-Shipping.exe "), directory.set("Win64"), create_window(), print(game.get())), width=100).grid(column=0, row=9)
ttk.Button(frame, text="Aniimo", command=lambda:(game.set("Aniimo.exe"), directory.set(""), create_window(), print(game.get())), width=100).grid(column=0, row=10)
ttk.Button(frame, text="Silver palace", command=lambda:(game.set("Silver Palace.exe"), directory.set(""), create_window(), print(game.get())), width=100).grid(column=0, row=11)
root.mainloop()
