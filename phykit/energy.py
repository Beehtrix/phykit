"""能量与动量：动能、势能、机械能守恒、动量守恒与一维碰撞。

约定：质量 kg，速度 m/s，高度 m，劲度系数 N/m，形变量 m，能量 J。
"""

from __future__ import annotations

from .kinematics import G


def kinetic_energy(mass: float, velocity: float) -> float:
    """动能 Ek = ½·m·v²。"""
    if mass < 0:
        raise ValueError("质量不能为负")
    return 0.5 * mass * velocity * velocity


def gravitational_potential_energy(mass: float, height: float, g: float = G) -> float:
    """重力势能 Ep = m·g·h（以所选零势能面为参考）。"""
    if mass < 0:
        raise ValueError("质量不能为负")
    return mass * g * height


def elastic_potential_energy(k: float, x: float) -> float:
    """弹性势能 Ep = ½·k·x²。"""
    if k < 0:
        raise ValueError("劲度系数 k 不能为负")
    return 0.5 * k * x * x


def speed_from_energy_conservation(
    mass: float, height: float, v_initial: float = 0.0, g: float = G
) -> float:
    """机械能守恒：物体下降 ``height`` 后的速度大小。

    v = √(v0² + 2·g·h)
    """
    if mass <= 0:
        raise ValueError("质量必须大于 0")
    if height < 0:
        raise ValueError("下降高度不能为负")
    return (v_initial * v_initial + 2 * g * height) ** 0.5


def momentum(mass: float, velocity: float) -> float:
    """动量 p = m·v。"""
    if mass < 0:
        raise ValueError("质量不能为负")
    return mass * velocity


def elastic_collision_1d(
    m1: float, v1: float, m2: float, v2: float
) -> tuple[float, float]:
    """一维弹性碰撞后的速度 (v1', v2')。

    动量与动能同时守恒。
    """
    if m1 <= 0 or m2 <= 0:
        raise ValueError("质量必须大于 0")
    total = m1 + m2
    v1_after = ((m1 - m2) * v1 + 2 * m2 * v2) / total
    v2_after = (2 * m1 * v1 + (m2 - m1) * v2) / total
    return v1_after, v2_after


def inelastic_collision_1d(m1: float, v1: float, m2: float, v2: float) -> float:
    """一维完全非弹性碰撞（碰后共速）的共同速度。"""
    if m1 <= 0 or m2 <= 0:
        raise ValueError("质量必须大于 0")
    return (m1 * v1 + m2 * v2) / (m1 + m2)


def energy_lost_in_inelastic_collision(
    m1: float, v1: float, m2: float, v2: float
) -> float:
    """完全非弹性碰撞中损失的机械能（恒为非负）。"""
    v = inelastic_collision_1d(m1, v1, m2, v2)
    before = kinetic_energy(m1, v1) + kinetic_energy(m2, v2)
    after = kinetic_energy(m1 + m2, v)
    return before - after
