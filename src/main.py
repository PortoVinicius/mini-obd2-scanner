from src.simulator.elm327 import ELM327Simulator
from src.interpreter.obd2 import OBD2Interpreter


elm = ELM327Simulator()
obd = OBD2Interpreter()

rpm_response = elm.send_command("010C")
speed_response = elm.send_command("010D")
temperature_response = elm.send_command("0105")

rpm = obd.interpret_rpm(rpm_response)
speed = obd.interpret_speed(speed_response)
temperature = obd.interpret_temperature(temperature_response)

print("\n===== OPEN OBD2 SCANNER =====")

print(f"RPM: {rpm:.0f}")
print(f"Velocidade: {speed} km/h")
print(f"Temperatura: {temperature} °C")
