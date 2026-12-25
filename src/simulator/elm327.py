

class ELM327Simulator:
    """
    Simulates basic ELM327 adapter responses.
    """

    def __init__(self):
        self.name = "Open OBD2 Simulator"
        self.version = "1.0"

    def send_command(self, command):
        command = command.strip().upper()

        responses = {
            "ATZ": "ELM327 v1.5",
            "ATI": "ELM327 v1.5",
            "010C": "41 0C 1A F8",
            "010D": "41 0D 50",
            "0105": "41 05 5A",
            "0104": "41 04 80"
        }

        return responses.get(command, "NO DATA")


if __name__ == "__main__":
    elm = ELM327Simulator()

    print("=== OPEN OBD2 ===")

    command = input("Enter OBD2 command: ")

    response = elm.send_command(command)

    print(f"Command: {command}")
    print(f"Response: {response}")
