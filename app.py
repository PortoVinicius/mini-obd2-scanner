import tkinter as tk
from tkinter import ttk

from src.simulator.elm327 import ELM327Simulator
from src.interpreter.obd2 import OBD2Interpreter


elm = ELM327Simulator()
obd = OBD2Interpreter()

root = tk.Tk()
root.title("Mini OBD2 Scanner")
root.geometry("600x400")
root.configure(bg="#20252b")

title = tk.Label(
    root,
    text="MINI OBD2 SCANNER",
    font=("Arial", 20, "bold"),
    bg="#20252b",
    fg="white"
)
title.pack(pady=25)

labels = {}

for name in ["RPM", "Velocidade", "Temperatura", "Carga do motor"]:
    label = tk.Label(
        root,
        text=f"{name}: --",
        font=("Arial", 16),
        bg="#303841",
        fg="#00e676",
        width=35,
        pady=12
    )
    label.pack(pady=6)
    labels[name] = label


def update_dashboard():
    rpm = obd.interpret_rpm(elm.send_command("010C"))
    speed = obd.interpret_speed(elm.send_command("010D"))
    temperature = obd.interpret_temperature(elm.send_command("0105"))
    load = obd.interpret_engine_load(elm.send_command("0104"))

    labels["RPM"].config(text=f"RPM: {rpm:.0f}")
    labels["Velocidade"].config(text=f"Velocidade: {speed} km/h")
    labels["Temperatura"].config(text=f"Temperatura: {temperature} °C")
    labels["Carga do motor"].config(text=f"Carga do motor: {load:.1f}%")

    root.after(1000, update_dashboard)


update_dashboard()

root.mainloop()
