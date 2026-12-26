
import pytest

from src.calculations import CableInput, CableCalculator


def test_dc_calculation():

    calculator = CableCalculator()

    data = CableInput(
        power=1000,
        voltage=100,
        length=20,
        area=4,
        system="DC"
    )

    result = calculator.calculate(data)

    assert result.current == 10
    assert result.voltage_drop == pytest.approx(1.75)
    assert result.is_acceptable is True


def test_ac_single_phase_calculation():

    calculator = CableCalculator()

    data = CableInput(
        power=1000,
        voltage=230,
        length=20,
        area=4,
        system="AC Single Phase",
        power_factor=0.8
    )

    result = calculator.calculate(data)

    assert result.current == pytest.approx(5.4347826)
    assert result.voltage_drop == pytest.approx(0.7608695652)

def test_ac_three_phase_calculation():

    calculator = CableCalculator()

    data = CableInput(
        power=10000,
        voltage=400,
        length=30,
        area=6,
        system="AC Three Phase",
        power_factor=0.8
    )

    result = calculator.calculate(data)

    assert result.current == pytest.approx(18.0422)
    assert result.voltage_drop == pytest.approx(2.1875)

def test_zero_voltage():

    calculator = CableCalculator()

    data = CableInput(
        power=1000,
        voltage=0,
        length=20,
        area=4,
        system="DC"
    )

    with pytest.raises(ValueError, match="Voltage must be greater than zero"):
        calculator.calculate(data)


def test_negative_power():

    calculator = CableCalculator()

    data = CableInput(
        power=-1000,
        voltage=230,
        length=20,
        area=4,
        system="DC"
    )

    with pytest.raises(ValueError, match="Power must be greater than zero"):
        calculator.calculate(data)


def test_multiple_invalid_inputs():

    calculator = CableCalculator()

    data = CableInput(
        power=-1000,
        voltage=0,
        length=-20,
        area=0,
        system="DC"
    )

    with pytest.raises(ValueError) as error:

        calculator.calculate(data)

    error_message = str(error.value)

    assert "Power must be greater than zero." in error_message
    assert "Voltage must be greater than zero." in error_message
    assert "Length must be greater than zero." in error_message
    assert "Cable area must be greater than zero." in error_message
