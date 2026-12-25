
from src.simulator.elm327 import ELM327Simulator


def test_identification():
    elm = ELM327Simulator()

    assert elm.send_command("ATI") == "ELM327 v1.5"


def test_reset():
    elm = ELM327Simulator()

    elm.send_command("ATE0")

    response = elm.send_command("ATZ")

    assert response == "ELM327 v1.5"
    assert elm.echo is True


def test_echo_configuration():
    elm = ELM327Simulator()

    elm.send_command("ATE0")
    assert elm.echo is False

    elm.send_command("ATE1")
    assert elm.echo is True


def test_protocol():
    elm = ELM327Simulator()

    assert elm.send_command("ATDP") == "ISO 15765-4 (CAN 11/500)"
    assert elm.send_command("ATDPN") == "A6"


def test_obd2_rpm():
    elm = ELM327Simulator()

    assert elm.send_command("010C") == "41 0C 1A F8"


def test_unknown_command():
    elm = ELM327Simulator()

    assert elm.send_command("ATXYZ") == "?"


def test_empty_command():
    elm = ELM327Simulator()

    assert elm.send_command("") == ""
