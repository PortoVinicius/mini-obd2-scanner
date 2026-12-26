
import tkinter as tk
from tkinter import ttk

from src.simulator.elm327 import ELM327Simulator
from src.interpreter.obd2 import OBD2Interpreter
from src.interpreter.dtc import DTCInterpreter


elm = ELM327Simulator()
obd = OBD2Interpreter()
dtc = DTCInterpreter()

root = tk.Tk()
root.title("Mini OBD2 Scanner")
root.geometry("650x550")
root.configure(bg="#20252b")

title = tk.Label(
    root,
    text="MINI OBD2 SCANNER",
    font=("Arial", 22, "bold"),
    bg="#20252b",
    fg="white"
)
title.pack(pady=20)

# Painel de informações
labels = {}

for name in ["RPM", "Velocidade", "Temperatura", "Carga do motor"]:
    label = tk.Label(
        root,
        text=f"{name}: --",
        font=("Arial", 15),
        bg="#303841",
        fg="#00e676",
        width=40,
        pady=10
    )
    label.pack(pady=4)
    labels[name] = label


def update_dashboard():
    try:
        rpm = obd.interpret_rpm(elm.send_command("010C"))
        speed = obd.interpret_speed(elm.send_command("010D"))
        temperature = obd.interpret_temperature(elm.send_command("0105"))
        load = obd.interpret_engine_load(elm.send_command("0104"))

        labels["RPM"].config(text=f"RPM: {rpm:.0f}")
        labels["Velocidade"].config(text=f"Velocidade: {speed} km/h")
        labels["Temperatura"].config(text=f"Temperatura: {temperature} °C")
        labels["Carga do motor"].config(
            text=f"Carga do motor: {load:.1f}%"
        )

    except (ValueError, KeyError) as error:
        status.config(text=f"Erro de leitura: {error}", fg="#ff5252")

    root.after(1000, update_dashboard)


# Área de códigos de falha
dtc_title = tk.Label(
    root,
    text="DIAGNÓSTICO DE FALHAS",
    font=("Arial", 16, "bold"),
    bg="#20252b",
    fg="white"
)
dtc_title.pack(pady=(20, 8))

dtc_result = tk.Label(
    root,
    text="Clique para consultar os códigos",
    font=("Arial", 12),
    bg="#303841",
    fg="white",
    width=50,
    pady=12
)
dtc_result.pack(pady=5)


def read_dtc():
    response = elm.send_command("03")

    print("Resposta do simulador:", repr(response))

    try:
        codes = dtc.interpret(response)
        print("Códigos encontrados:", codes)

        if codes:
            result = "Códigos encontrados: " + ", ".join(codes)
        else:
            result = "Nenhum código de falha encontrado."

        dtc_result.config(text=result, fg="#ffb74d")

    except Exception as error:
        print("ERRO DTC:", repr(error))
        dtc_result.config(text=f"Erro: {error}", fg="#ff5252")


dtc_button = tk.Button(
    root,
    text="LER CÓDIGOS DE FALHA",
    command=read_dtc,
    font=("Arial", 11, "bold"),
    bg="#1565c0",
    fg="white",
    padx=15,
    pady=10
)
dtc_button.pack(pady=10)

status = tk.Label(
    root,
    text="Conectado ao simulador ELM327",
    font=("Arial", 10),
    bg="#20252b",
    fg="#00e676"
)
status.pack(pady=10)

update_dashboard()

root.mainloop()
