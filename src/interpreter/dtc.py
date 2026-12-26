class DTCInterpreter:

    @staticmethod
    def interpret(response):
        data = response.split()

        if not data or data[0] != "43":
            raise ValueError("Invalid DTC response")

        data = data[1:]

        if len(data) % 2 != 0:
            raise ValueError("Incomplete DTC response")

        codes = []

        for i in range(0, len(data), 2):
            A = int(data[i], 16)
            B = int(data[i + 1], 16)

            if A == 0 and B == 0:
                continue

            first = ["P", "C", "B", "U"][(A >> 6) & 0x03]
            second = str((A >> 4) & 0x03)
            third = f"{A & 0x0F:X}"
            fourth = f"{(B >> 4) & 0x0F:X}"
            fifth = f"{B & 0x0F:X}"

            codes.append(first + second + third + fourth + fifth)

        return codes
