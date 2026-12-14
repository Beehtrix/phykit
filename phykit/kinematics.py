"""运动学：匀变速直线运动、自由落体、平抛与斜抛。

约定：长度单位 m，时间 s，速度 m/s，加速度 m/s^2，角度用「度」输入。
"""

from __future__ import annotations

import math

#: 重力加速度，单位 m/s^2
G = 9.8


def final_velocity(v0: float, a: float, t: float) -> float:
    """匀变速直线运动的末速度 v = v0 + a·t。"""
    if t < 0:
        raise ValueError("时间 t 不能为负")
    return v0 + a * t


def displacement(v0: float, a: float, t: float) -> float:
    """匀变速直线运动的位移 x = v0·t + ½·a·t²。"""
    if t < 0:
        raise ValueError("时间 t 不能为负")
    return v0 * t + 0.5 * a * t * t


def velocity_from_displacement(v0: float, a: float, x: float) -> float:
    """由位移求末速度大小 v = √(v0² + 2·a·x)。

    根号内为负时说明该位移在给定加速度下不可达，抛出 ``ValueError``。
    """
    value = v0 * v0 + 2 * a * x
    if value < 0:
        raise ValueError("v0² + 2·a·x < 0，该位移在给定条件下不可达")
    return math.sqrt(value)


def time_to_velocity(v0: float, v: float, a: float) -> float:
    """速度由 v0 变化到 v 所需时间 t = (v - v0) / a。"""
    if a == 0:
        raise ValueError("加速度 a 为 0 时速度不会变化")
    return (v - v0) / a


def free_fall_time(height: float, g: float = G) -> float:
    """自由落体（初速度为 0）下落 ``height`` 所需时间 t = √(2h/g)。"""
    if height < 0:
        raise ValueError("高度不能为负")
    return math.sqrt(2 * height / g)


def free_fall_speed(height: float, g: float = G) -> float:
    """自由落体下落 ``height`` 后的速度大小 v = √(2gh)。"""
    if height < 0:
        raise ValueError("高度不能为负")
    return math.sqrt(2 * g * height)


def projectile_range(v0: float, theta_deg: float, g: float = G) -> float:
    """斜抛（落回同一高度）的水平射程 x = v0²·sin2θ / g。"""
    if v0 < 0:
        raise ValueError("初速度大小不能为负")
    theta = math.radians(theta_deg)
    return v0 * v0 * math.sin(2 * theta) / g


def projectile_max_height(v0: float, theta_deg: float, g: float = G) -> float:
    """斜抛的最大高度 H = (v0·sinθ)² / (2g)。"""
    theta = math.radians(theta_deg)
    vy = v0 * math.sin(theta)
    return vy * vy / (2 * g)


def projectile_flight_time(v0: float, theta_deg: float, g: float = G) -> float:
    """斜抛（落回同一高度）的飞行时间 T = 2·v0·sinθ / g。"""
    theta = math.radians(theta_deg)
    return 2 * v0 * math.sin(theta) / g


def projectile_position(
    v0: float, theta_deg: float, t: float, g: float = G
) -> tuple[float, float]:
    """抛出后 ``t`` 时刻的坐标 (x, y)。"""
    if t < 0:
        raise ValueError("时间 t 不能为负")
    theta = math.radians(theta_deg)
    x = v0 * math.cos(theta) * t
    y = v0 * math.sin(theta) * t - 0.5 * g * t * t
    return x, y


def projectile_velocity(
    v0: float, theta_deg: float, t: float, g: float = G
) -> tuple[float, float]:
    """抛出后 ``t`` 时刻的速度分量 (vx, vy)。"""
    if t < 0:
        raise ValueError("时间 t 不能为负")
    theta = math.radians(theta_deg)
    return v0 * math.cos(theta), v0 * math.sin(theta) - g * t
