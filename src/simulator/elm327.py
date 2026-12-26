
from src.vehicle.engine import VirtualEngine


class ELM327Simulator:
    """
    Simulates basic ELM327 AT and OBD2 commands.
    """

    def __init__(self):
        self.name = "Open OBD2 Simulator"
        self.version = "1.5"
        self.echo = True
        self.line_feed = True
        self.protocol = "6"

        # Initialize virtual engine
        self.engine = VirtualEngine()

    def reset(self):
        """Reset simulator configuration."""
        self.echo = True
        self.line_feed = True
        self.protocol = "6"

        return f"ELM327 v{self.version}"

    def encode_rpm(self, rpm):
        value = int(rpm * 4)

        A = (value >> 8) & 0xFF
        B = value & 0xFF

        return f"41 0C {A:02X} {B:02X}"

    def encode_speed(self, speed):
        return f"41 0D {speed:02X}"

    def encode_temperature(self, temperature):
        value = temperature + 40

        return f"41 05 {value:02X}"

    def encode_load(self, load):
        value = round(load * 255 / 100)

        return f"41 04 {value:02X}"

    def send_command(self, command):
        command = command.strip().upper().replace(" ", "")

        if not command:
            return ""

        # AT Commands
        at_commands = {
            "ATI": f"ELM327 v{self.version}",
            "ATDP": "ISO 15765-4 (CAN 11/500)",
            "ATDPN": "A6",
            "ATE0": "OK",
            "ATE1": "OK",
            "ATL0": "OK",
            "ATL1": "OK",
        }

        if command == "ATZ":
            return self.reset()

        if command == "ATE0":
            self.echo = False
            return "OK"

        if command == "ATE1":
            self.echo = True
            return "OK"

        if command == "ATL0":
            self.line_feed = False
            return "OK"

        if command == "ATL1":
            self.line_feed = True
            return "OK"

        if command in at_commands:
            return at_commands[command]

        # OBD2 Commands
        obd_commands = {
            "010C": self.encode_rpm,
            "010D": self.encode_speed,
            "0105": self.encode_temperature,
            "0104": self.encode_load,
        }

        if command in obd_commands:
            self.engine.update()

            data = self.engine.get_data()

            values = {
                "010C": data["rpm"],
                "010D": data["speed"],
                "0105": data["temperature"],
                "0104": data["load"],
            }

            return obd_commands[command](values[command])

        if command == "03":
            return "43 03 01 03 00 00 00 00"

        return "?"


if __name__ == "__main__":
    elm = ELM327Simulator()

    print("=== OPEN OBD2 SIMULATOR ===")
    print("Type EXIT to close.")

    while True:
        command = input("\nELM327 > ")

        if command.strip().upper() == "EXIT":
            break

        response = elm.send_command(command)

        print(response)
