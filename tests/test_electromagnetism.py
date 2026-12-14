from __future__ import annotations

import pytest

from phykit import electromagnetism as em


def test_coulomb_force_magnitude():
    # 两个 1 μC 电荷相距 1 m：F = k·q²/r²
    f = em.coulomb_force(1e-6, 1e-6, 1.0)
    assert f == pytest.approx(8.99e-3, rel=1e-9)
    # 异号电荷同样返回大小
    assert em.coulomb_force(1e-6, -1e-6, 1.0) == pytest.approx(f)


def test_coulomb_force_invalid_distance():
    with pytest.raises(ValueError):
        em.coulomb_force(1e-6, 1e-6, 0.0)
    with pytest.raises(ValueError):
        em.coulomb_force(1e-6, 1e-6, -1.0)


def test_point_charge_field_and_potential():
    q, r = 2e-6, 0.5
    assert em.electric_field_point_charge(q, r) == pytest.approx(8.99e9 * q / 0.25)
    assert em.electric_potential_point_charge(q, r) == pytest.approx(8.99e9 * q / 0.5)
    # 负电荷产生的电场方向相反
    assert em.electric_field_point_charge(-q, r) == pytest.approx(-8.99e9 * q / 0.25)


def test_force_and_work_in_field():
    assert em.force_on_charge_in_field(2e-6, 500.0) == pytest.approx(1e-3)
    assert em.work_in_uniform_field(2e-6, 500.0, 0.4) == pytest.approx(4e-4)
    assert em.work_across_potential(3e-6, 12.0) == pytest.approx(3.6e-5)
    with pytest.raises(ValueError):
        em.work_in_uniform_field(1.0, 1.0, -0.1)


def test_field_between_plates():
    assert em.field_between_plates(12.0, 0.02) == pytest.approx(600.0)
    with pytest.raises(ValueError):
        em.field_between_plates(12.0, 0.0)


def test_capacitance_definition():
    assert em.capacitance(2e-6, 10.0) == pytest.approx(2e-7)
    with pytest.raises(ValueError):
        em.capacitance(2e-6, 0.0)


def test_capacitor_energy():
    assert em.capacitor_energy(2e-6, 10.0) == pytest.approx(1e-4)
    # 两种算法一致：½CU² = Q²/(2C)
    c, u = 2e-6, 10.0
    q = c * u
    assert em.capacitor_energy(c, u) == pytest.approx(em.capacitor_energy_from_charge(q, c))
    with pytest.raises(ValueError):
        em.capacitor_energy_from_charge(1e-6, 0.0)


def test_parallel_plate_capacitance():
    c = em.parallel_plate_capacitance(0.01, 1e-3)
    assert c == pytest.approx(8.854e-12 * 0.01 / 1e-3, rel=1e-9)
    # 插入介质后电容增大
    assert em.parallel_plate_capacitance(0.01, 1e-3, epsilon_r=4.0) == pytest.approx(4 * c)
    with pytest.raises(ValueError):
        em.parallel_plate_capacitance(0.0, 1e-3)
    with pytest.raises(ValueError):
        em.parallel_plate_capacitance(0.01, 1e-3, epsilon_r=0.0)


def test_equivalent_capacitance():
    assert em.equivalent_capacitance_parallel(2e-6, 3e-6) == pytest.approx(5e-6)
    assert em.equivalent_capacitance_series(2e-6, 2e-6) == pytest.approx(1e-6)
    with pytest.raises(ValueError):
        em.equivalent_capacitance_series()
    with pytest.raises(ValueError):
        em.equivalent_capacitance_parallel(2e-6, -1e-6)
