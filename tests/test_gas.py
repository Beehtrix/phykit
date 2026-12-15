from __future__ import annotations

import pytest

from phykit import gas


def test_celsius_kelvin_roundtrip():
    assert gas.celsius_to_kelvin(0) == pytest.approx(273.15)
    assert gas.kelvin_to_celsius(273.15) == pytest.approx(0.0)
    assert gas.celsius_to_kelvin(27) == pytest.approx(300.15)


def test_temperature_below_absolute_zero_rejected():
    with pytest.raises(ValueError):
        gas.celsius_to_kelvin(-300)
    with pytest.raises(ValueError):
        gas.kelvin_to_celsius(0)
    with pytest.raises(ValueError):
        gas.kelvin_to_celsius(-10)


def test_boyle_law():
    assert gas.boyle_pressure(1e5, 2.0, 1.0) == pytest.approx(2e5)
    assert gas.boyle_volume(1e5, 2.0, 2e5) == pytest.approx(1.0)


def test_boyle_roundtrip():
    p2 = gas.boyle_pressure(1e5, 2.0, 0.5)
    assert gas.boyle_volume(1e5, 2.0, p2) == pytest.approx(0.5)


def test_charles_law():
    assert gas.charles_pressure(1e5, 300, 600) == pytest.approx(2e5)
    assert gas.charles_temperature(1e5, 300, 2e5) == pytest.approx(600)


def test_gay_lussac_law():
    assert gas.gay_lussac_volume(1.0, 300, 600) == pytest.approx(2.0)
    assert gas.gay_lussac_temperature(1.0, 300, 2.0) == pytest.approx(600)


def test_ideal_gas_at_stp():
    # 标准状况：1 mol 理想气体约占 22.4 L
    assert gas.ideal_gas_volume(1.0, 101325, 273.15) == pytest.approx(0.0224, rel=1e-3)
    assert gas.ideal_gas_pressure(1.0, 0.0224, 273.15) == pytest.approx(101325, rel=1e-3)
    assert gas.ideal_gas_moles(101325, 0.0224, 273.15) == pytest.approx(1.0, rel=1e-3)
    assert gas.ideal_gas_temperature(101325, 0.0224, 1.0) == pytest.approx(273.15, rel=1e-3)


def test_ideal_gas_consistency():
    n, v, t = 2.0, 0.05, 350.0
    p = gas.ideal_gas_pressure(n, v, t)
    assert gas.ideal_gas_moles(p, v, t) == pytest.approx(n)
    assert gas.ideal_gas_volume(n, p, t) == pytest.approx(v)
    assert gas.ideal_gas_temperature(p, v, n) == pytest.approx(t)


def test_combined_gas_law():
    assert gas.combined_gas_pressure(1e5, 1.0, 300, 2.0, 600) == pytest.approx(1e5)
    assert gas.combined_gas_volume(1e5, 1.0, 300, 2e5, 600) == pytest.approx(1.0)


def test_combined_gas_law_reduces_to_special_cases():
    # 等温时退化为玻意耳定律
    assert gas.combined_gas_pressure(1e5, 2.0, 300, 1.0, 300) == pytest.approx(
        gas.boyle_pressure(1e5, 2.0, 1.0)
    )
    # 等容时退化为查理定律
    assert gas.combined_gas_pressure(1e5, 1.0, 300, 1.0, 600) == pytest.approx(
        gas.charles_pressure(1e5, 300, 600)
    )
    # 等压时退化为盖-吕萨克定律
    assert gas.combined_gas_volume(1e5, 1.0, 300, 1e5, 600) == pytest.approx(
        gas.gay_lussac_volume(1.0, 300, 600)
    )


@pytest.mark.parametrize(
    "call",
    [
        lambda: gas.boyle_pressure(0, 2.0, 1.0),
        lambda: gas.boyle_pressure(1e5, 0, 1.0),
        lambda: gas.boyle_pressure(1e5, 2.0, 0),
        lambda: gas.boyle_volume(1e5, 2.0, 0),
        lambda: gas.charles_pressure(1e5, 0, 600),
        lambda: gas.charles_pressure(1e5, 300, -600),
        lambda: gas.charles_temperature(1e5, 300, 0),
        lambda: gas.gay_lussac_volume(0, 300, 600),
        lambda: gas.gay_lussac_temperature(1.0, 0, 2.0),
        lambda: gas.ideal_gas_moles(101325, 0.0224, 0),
        lambda: gas.ideal_gas_pressure(0, 0.0224, 273.15),
        lambda: gas.ideal_gas_volume(1.0, 0, 273.15),
        lambda: gas.ideal_gas_temperature(101325, 0.0224, 0),
        lambda: gas.combined_gas_pressure(1e5, 1.0, 0, 2.0, 600),
        lambda: gas.combined_gas_volume(1e5, 1.0, 300, 0, 600),
    ],
)
def test_non_positive_input_rejected(call):
    with pytest.raises(ValueError):
        call()
