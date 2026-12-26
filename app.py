import streamlit as st
import time

from src.simulator.elm327 import ELM327Simulator
from src.interpreter.obd2 import OBD2Interpreter

st.set_page_config(
    page_title="Mini OBD2 Scanner",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Mini OBD2 Scanner")
st.caption("Monitoramento automotivo - Modo simulador")

if "elm" not in st.session_state:
    st.session_state.elm = ELM327Simulator()

elm = st.session_state.elm
obd = OBD2Interpreter()

if st.button("Atualizar leituras"):
    st.rerun()

rpm = obd.interpret_rpm(elm.send_command("010C"))
speed = obd.interpret_speed(elm.send_command("010D"))
temperature = obd.interpret_temperature(elm.send_command("0105"))
load = obd.interpret_engine_load(elm.send_command("0104"))

col1, col2, col3, col4 = st.columns(4)

col1.metric("RPM", f"{rpm:.0f}")
col2.metric("Velocidade", f"{speed} km/h")
col3.metric("Temperatura", f"{temperature} °C")
col4.metric("Carga do motor", f"{load:.1f}%")

st.info("Conectado ao simulador virtual ELM327")
