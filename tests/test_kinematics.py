from __future__ import annotations

import math

import pytest

from phykit import kinematics


def test_final_velocity_and_displacement():
    assert kinematics.final_velocity(0, 2.0, 3.0) == pytest.approx(6.0)
    assert kinematics.displacement(0, 2.0, 3.0) == pytest.approx(9.0)
    assert kinematics.displacement(5.0, 0.0, 2.0) == pytest.approx(10.0)


def test_velocity_from_displacement():
    assert kinematics.velocity_from_displacement(0, 2.0, 9.0) == pytest.approx(6.0)
    with pytest.raises(ValueError):
        kinematics.velocity_from_displacement(0, -1.0, 1.0)


def test_negative_time_rejected():
    with pytest.raises(ValueError):
        kinematics.final_velocity(0, 1.0, -1.0)


def test_free_fall():
    # h = 4.9 m 时 t = 1 s（g = 9.8）
    assert kinematics.free_fall_time(4.9) == pytest.approx(1.0)
    assert kinematics.free_fall_speed(4.9) == pytest.approx(9.8)


def test_time_to_velocity():
    assert kinematics.time_to_velocity(2.0, 10.0, 4.0) == pytest.approx(2.0)
    with pytest.raises(ValueError):
        kinematics.time_to_velocity(2.0, 10.0, 0.0)


def test_projectile_45_degrees():
    v0 = 20.0
    r = kinematics.projectile_range(v0, 45)
    t = kinematics.projectile_flight_time(v0, 45)
    h = kinematics.projectile_max_height(v0, 45)
    assert r == pytest.approx(v0 * v0 / 9.8)
    assert t == pytest.approx(2 * v0 * math.sin(math.radians(45)) / 9.8)
    assert h == pytest.approx((v0 * math.sin(math.radians(45))) ** 2 / (2 * 9.8))


def test_projectile_position_and_velocity_at_apex():
    v0, angle = 20.0, 60
    t_apex = kinematics.projectile_flight_time(v0, angle) / 2
    _, y = kinematics.projectile_position(v0, angle, t_apex)
    assert y == pytest.approx(kinematics.projectile_max_height(v0, angle), rel=1e-6)
    _, vy = kinematics.projectile_velocity(v0, angle, t_apex)
    assert vy == pytest.approx(0.0, abs=1e-9)


def test_projectile_lands_at_origin_height():
    v0, angle = 15.0, 30
    t_total = kinematics.projectile_flight_time(v0, angle)
    x, y = kinematics.projectile_position(v0, angle, t_total)
    assert y == pytest.approx(0.0, abs=1e-9)
    assert x == pytest.approx(kinematics.projectile_range(v0, angle))
