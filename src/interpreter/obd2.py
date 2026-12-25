
class OBD2Interpreter:
    """
    Interprets hexadecimal OBD2 responses.
    """

    @staticmethod
    def interpret_rpm(response):
        data = response.split()

        if len(data) != 4 or data[:2] != ["41", "0C"]:
            raise ValueError("Invalid RPM response")

        A = int(data[2], 16)
        B = int(data[3], 16)

        return ((A * 256) + B) / 4

    @staticmethod
    def interpret_speed(response):
        data = response.split()

        if len(data) != 3 or data[:2] != ["41", "0D"]:
            raise ValueError("Invalid speed response")

        return int(data[2], 16)

    @staticmethod
    def interpret_temperature(response):
        data = response.split()

        if len(data) != 3 or data[:2] != ["41", "05"]:
            raise ValueError("Invalid temperature response")

        return int(data[2], 16) - 40

    @staticmethod
    def interpret_engine_load(response):
        data = response.split()

        if len(data) != 3 or data[:2] != ["41", "04"]:
            raise ValueError("Invalid engine load response")

        A = int(data[2], 16)

        return (A * 100) / 255
