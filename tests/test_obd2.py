
import pytest

from src.interpreter.obd2 import OBD2Interpreter


def test_interpret_rpm():
    result = OBD2Interpreter.interpret_rpm("41 0C 1A F8")

    assert result == 1726


def test_interpret_speed():
    result = OBD2Interpreter.interpret_speed("41 0D 50")

    assert result == 80


def test_interpret_temperature():
    result = OBD2Interpreter.interpret_temperature("41 05 5A")

    assert result == 50


def test_interpret_engine_load():
    result = OBD2Interpreter.interpret_engine_load("41 04 80")

    assert result == pytest.approx(50.196078, abs=0.001)


def test_invalid_rpm_response():
    with pytest.raises(ValueError):
        OBD2Interpreter.interpret_rpm("41 0D 50")


def test_invalid_speed_response():
    with pytest.raises(ValueError):
        OBD2Interpreter.interpret_speed("INVALID")


def test_invalid_temperature_response():
    with pytest.raises(ValueError):
        OBD2Interpreter.interpret_temperature("41 05")


def test_invalid_engine_load_response():
    with pytest.raises(ValueError):
        OBD2Interpreter.interpret_engine_load("INVALID")
