from __future__ import annotations

import pytest

from phykit import energy


def test_kinetic_and_potential_energy():
    assert energy.kinetic_energy(2.0, 3.0) == pytest.approx(9.0)
    assert energy.gravitational_potential_energy(2.0, 5.0) == pytest.approx(98.0)
    assert energy.elastic_potential_energy(200.0, 0.1) == pytest.approx(1.0)


def test_energy_conservation_speed():
    assert energy.speed_from_energy_conservation(1.0, 4.9) == pytest.approx(9.8)
    assert energy.speed_from_energy_conservation(2.0, 0.0, v_initial=3.0) == pytest.approx(3.0)


def test_momentum():
    assert energy.momentum(2.0, -3.0) == pytest.approx(-6.0)


def test_elastic_collision_conserves_momentum_and_energy():
    m1, v1, m2, v2 = 2.0, 3.0, 1.0, 0.0
    v1_after, v2_after = energy.elastic_collision_1d(m1, v1, m2, v2)
    assert m1 * v1_after + m2 * v2_after == pytest.approx(m1 * v1 + m2 * v2)
    assert energy.kinetic_energy(m1, v1_after) + energy.kinetic_energy(m2, v2_after) == pytest.approx(
        energy.kinetic_energy(m1, v1) + energy.kinetic_energy(m2, v2)
    )


def test_equal_mass_elastic_collision_exchanges_velocity():
    v1_after, v2_after = energy.elastic_collision_1d(1.0, 4.0, 1.0, 0.0)
    assert v1_after == pytest.approx(0.0)
    assert v2_after == pytest.approx(4.0)


def test_inelastic_collision():
    v = energy.inelastic_collision_1d(2.0, 3.0, 1.0, 0.0)
    assert v == pytest.approx(2.0)
    lost = energy.energy_lost_in_inelastic_collision(2.0, 3.0, 1.0, 0.0)
    assert lost == pytest.approx(9.0 - 0.5 * 3 * 2.0 * 2.0)
    assert lost >= 0


def test_invalid_mass():
    with pytest.raises(ValueError):
        energy.kinetic_energy(-1.0, 1.0)
    with pytest.raises(ValueError):
        energy.elastic_collision_1d(0.0, 1.0, 1.0, 1.0)
