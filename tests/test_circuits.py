from __future__ import annotations

import pytest

from phykit import circuits


def test_ohm_law():
    assert circuits.current(12.0, 4.0) == pytest.approx(3.0)
    assert circuits.voltage(3.0, 4.0) == pytest.approx(12.0)
    assert circuits.resistance(12.0, 3.0) == pytest.approx(4.0)


def test_ohm_invalid_inputs():
    with pytest.raises(ValueError):
        circuits.current(12.0, 0.0)
    with pytest.raises(ValueError):
        circuits.resistance(12.0, 0.0)


def test_power_three_forms():
    assert circuits.power(voltage=12.0, current_=2.0) == pytest.approx(24.0)
    assert circuits.power(current_=2.0, resistance_=6.0) == pytest.approx(24.0)
    assert circuits.power(voltage=12.0, resistance_=6.0) == pytest.approx(24.0)
    with pytest.raises(ValueError):
        circuits.power(voltage=12.0)


def test_series_and_parallel():
    assert circuits.series_resistance(2, 3, 5) == pytest.approx(10.0)
    assert circuits.parallel_resistance(6, 3) == pytest.approx(2.0)
    assert circuits.parallel_resistance(4, 4) == pytest.approx(2.0)
    with pytest.raises(ValueError):
        circuits.parallel_resistance()
    with pytest.raises(ValueError):
        circuits.series_resistance(2, -1)


def test_electric_energy_and_joule_heat():
    assert circuits.electric_energy(220.0, 2.0, 10.0) == pytest.approx(4400.0)
    assert circuits.joule_heat(2.0, 5.0, 10.0) == pytest.approx(200.0)
    with pytest.raises(ValueError):
        circuits.joule_heat(2.0, 5.0, -1.0)


def test_voltage_divider():
    assert circuits.voltage_divider(12.0, 1.0, 3.0) == pytest.approx(9.0)
