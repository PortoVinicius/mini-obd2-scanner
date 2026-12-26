
def __init__(self):
    self.name = "Open OBD2 Simulator"
    self.version = "1.5"
    self.echo = True
    self.line_feed = True
    self.protocol = "6"

    self.engine = VirtualEngine()
