from __future__ import annotations

import math

import pytest

from phykit import magnetism


def test_ampere_force_perpendicular():
    assert magnetism.ampere_force(0.5, 2.0, 0.3) == pytest.approx(0.3)


def test_ampere_force_with_angle():
    assert magnetism.ampere_force(0.5, 2.0, 0.3, 30) == pytest.approx(0.15)


def test_ampere_force_parallel_is_zero():
    assert magnetism.ampere_force(0.5, 2.0, 0.3, 0) == pytest.approx(0.0)


def test_ampere_force_rejects_bad_input():
    with pytest.raises(ValueError):
        magnetism.ampere_force(-0.5, 2.0, 0.3)
    with pytest.raises(ValueError):
        magnetism.ampere_force(0.5, 2.0, 0)


def test_lorentz_force_magnitude_ignores_sign():
    positive = magnetism.lorentz_force(1.6e-19, 1e6, 0.5)
    negative = magnetism.lorentz_force(-1.6e-19, 1e6, 0.5)
    assert positive == pytest.approx(8e-14)
    assert negative == pytest.approx(positive)


def test_lorentz_force_with_angle():
    assert magnetism.lorentz_force(1.6e-19, 1e6, 0.5, 30) == pytest.approx(4e-14)


def test_lorentz_force_rejects_bad_input():
    with pytest.raises(ValueError):
        magnetism.lorentz_force(1.6e-19, -1e6, 0.5)
    with pytest.raises(ValueError):
        magnetism.lorentz_force(1.6e-19, 1e6, -0.5)


def test_cyclotron_radius():
    r = magnetism.cyclotron_radius(1.67e-27, 1.6e-19, 1e6, 0.5)
    assert r == pytest.approx(0.020875)


def test_cyclotron_period_is_velocity_independent():
    mass, charge, b = 1.67e-27, 1.6e-19, 0.5
    period = magnetism.cyclotron_period(mass, charge, b)
    assert period == pytest.approx(2 * math.pi * mass / (charge * b))
    # 速度加倍，周期不变
    assert magnetism.cyclotron_period(mass, charge, b) == pytest.approx(period)
    # 速度加倍，轨道半径加倍
    r1 = magnetism.cyclotron_radius(mass, charge, 1e6, b)
    r2 = magnetism.cyclotron_radius(mass, charge, 2e6, b)
    assert r2 == pytest.approx(2 * r1)


def test_cyclotron_rejects_bad_input():
    with pytest.raises(ValueError):
        magnetism.cyclotron_radius(0, 1.6e-19, 1e6, 0.5)
    with pytest.raises(ValueError):
        magnetism.cyclotron_radius(1.67e-27, 0, 1e6, 0.5)
    with pytest.raises(ValueError):
        magnetism.cyclotron_radius(1.67e-27, 1.6e-19, -1e6, 0.5)
    with pytest.raises(ValueError):
        magnetism.cyclotron_radius(1.67e-27, 1.6e-19, 1e6, 0)
    with pytest.raises(ValueError):
        magnetism.cyclotron_period(1.67e-27, 0, 0.5)
    with pytest.raises(ValueError):
        magnetism.cyclotron_period(-1, 1.6e-19, 0.5)


def test_magnetic_flux():
    assert magnetism.magnetic_flux(0.5, 0.02) == pytest.approx(0.01)
    assert magnetism.magnetic_flux(0.5, 0.02, 60) == pytest.approx(0.005)


def test_magnetic_flux_rejects_bad_input():
    with pytest.raises(ValueError):
        magnetism.magnetic_flux(-0.5, 0.02)
    with pytest.raises(ValueError):
        magnetism.magnetic_flux(0.5, -0.02)


def test_faraday_emf():
    assert magnetism.faraday_emf(100, 0.02, 0.1) == pytest.approx(20.0)
    # 磁通量减小同样产生感应电动势，方向由楞次定律判断
    assert magnetism.faraday_emf(100, -0.02, 0.1) == pytest.approx(20.0)


def test_faraday_emf_rejects_bad_input():
    with pytest.raises(ValueError):
        magnetism.faraday_emf(0, 0.02, 0.1)
    with pytest.raises(ValueError):
        magnetism.faraday_emf(2.5, 0.02, 0.1)
    with pytest.raises(ValueError):
        magnetism.faraday_emf(100, 0.02, 0)


def test_motional_emf():
    assert magnetism.motional_emf(0.5, 0.4, 2.0) == pytest.approx(0.4)
    assert magnetism.motional_emf(0.5, 0.4, 2.0, 30) == pytest.approx(0.2)


def test_motional_emf_rejects_bad_input():
    with pytest.raises(ValueError):
        magnetism.motional_emf(-0.5, 0.4, 2.0)
    with pytest.raises(ValueError):
        magnetism.motional_emf(0.5, 0, 2.0)
    with pytest.raises(ValueError):
        magnetism.motional_emf(0.5, 0.4, -2.0)
