"""磁场与电磁感应：安培力、洛伦兹力、带电粒子在磁场中的圆周运动、磁通量、法拉第定律。

约定：磁感应强度 B 单位 T，电流 I 单位 A，长度 L 单位 m，
电荷量 q 单位 C，速度 v 单位 m/s，质量 m 单位 kg，磁通量 Φ 单位 Wb，
感应电动势 E 单位 V，角度用「度」输入。
"""

from __future__ import annotations

import math


def ampere_force(b: float, current: float, length: float, theta_deg: float = 90.0) -> float:
    """安培力 F = B·I·L·sinθ。

    :param b: 磁感应强度大小（不能为负），单位 T
    :param current: 导线中的电流，单位 A（正负表示方向）
    :param length: 导线在磁场中的有效长度（必须大于 0），单位 m
    :param theta_deg: 电流方向与磁场方向的夹角，单位度
    :returns: 安培力大小，单位 N
    """
    if b < 0:
        raise ValueError("磁感应强度大小不能为负")
    if length <= 0:
        raise ValueError("导线长度必须大于 0")
    return abs(b * current * length * math.sin(math.radians(theta_deg)))


def lorentz_force(charge: float, velocity: float, b: float, theta_deg: float = 90.0) -> float:
    """洛伦兹力大小 F = |q|·v·B·sinθ。

    :param charge: 电荷量，单位 C（正负只影响受力方向）
    :param velocity: 速度大小（不能为负），单位 m/s
    :param b: 磁感应强度大小（不能为负），单位 T
    :param theta_deg: 速度方向与磁场方向的夹角，单位度
    :returns: 洛伦兹力大小，单位 N
    """
    if velocity < 0:
        raise ValueError("速度大小不能为负")
    if b < 0:
        raise ValueError("磁感应强度大小不能为负")
    return abs(charge) * velocity * b * abs(math.sin(math.radians(theta_deg)))


def cyclotron_radius(mass: float, charge: float, velocity: float, b: float) -> float:
    """带电粒子垂直进入匀强磁场后做圆周运动的半径 r = m·v / (|q|·B)。

    :param mass: 粒子质量（必须大于 0），单位 kg
    :param charge: 电荷量（不能为 0），单位 C
    :param velocity: 速度大小（不能为负），单位 m/s
    :param b: 磁感应强度大小（必须大于 0），单位 T
    :returns: 轨道半径，单位 m
    """
    if mass <= 0:
        raise ValueError("质量必须大于 0")
    if charge == 0:
        raise ValueError("电荷量不能为 0")
    if velocity < 0:
        raise ValueError("速度大小不能为负")
    if b <= 0:
        raise ValueError("磁感应强度必须大于 0")
    return mass * velocity / (abs(charge) * b)


def cyclotron_period(mass: float, charge: float, b: float) -> float:
    """带电粒子在匀强磁场中做圆周运动的周期 T = 2π·m / (|q|·B)。

    周期与粒子速度无关，这是回旋加速器的原理。

    :param mass: 粒子质量（必须大于 0），单位 kg
    :param charge: 电荷量（不能为 0），单位 C
    :param b: 磁感应强度大小（必须大于 0），单位 T
    :returns: 周期，单位 s
    """
    if mass <= 0:
        raise ValueError("质量必须大于 0")
    if charge == 0:
        raise ValueError("电荷量不能为 0")
    if b <= 0:
        raise ValueError("磁感应强度必须大于 0")
    return 2 * math.pi * mass / (abs(charge) * b)


def magnetic_flux(b: float, area: float, theta_deg: float = 0.0) -> float:
    """磁通量 Φ = B·S·cosθ。

    :param b: 磁感应强度大小（不能为负），单位 T
    :param area: 垂直于磁场方向的有效面积（不能为负），单位 m^2
    :param theta_deg: 磁场方向与面积法线方向的夹角，单位度
    :returns: 磁通量，单位 Wb
    """
    if b < 0:
        raise ValueError("磁感应强度大小不能为负")
    if area < 0:
        raise ValueError("面积不能为负")
    return b * area * math.cos(math.radians(theta_deg))


def faraday_emf(turns: int, delta_flux: float, delta_t: float) -> float:
    """法拉第电磁感应定律 E = n·|ΔΦ| / Δt。

    :param turns: 线圈匝数（必须为正整数）
    :param delta_flux: 磁通量变化量 ΔΦ，单位 Wb
    :param delta_t: 变化所用时间（必须大于 0），单位 s
    :returns: 感应电动势大小，单位 V
    """
    if turns <= 0 or int(turns) != turns:
        raise ValueError("线圈匝数必须为正整数")
    if delta_t <= 0:
        raise ValueError("时间变化量必须大于 0")
    return turns * abs(delta_flux) / delta_t


def motional_emf(b: float, length: float, velocity: float, theta_deg: float = 90.0) -> float:
    """导体棒切割磁感线产生的感应电动势 E = B·L·v·sinθ。

    :param b: 磁感应强度大小（不能为负），单位 T
    :param length: 导体棒有效长度（必须大于 0），单位 m
    :param velocity: 切割速度大小（不能为负），单位 m/s
    :param theta_deg: 速度方向与磁场方向的夹角，单位度
    :returns: 感应电动势大小，单位 V
    """
    if b < 0:
        raise ValueError("磁感应强度大小不能为负")
    if length <= 0:
        raise ValueError("导体棒长度必须大于 0")
    if velocity < 0:
        raise ValueError("速度大小不能为负")
    return b * length * velocity * abs(math.sin(math.radians(theta_deg)))
