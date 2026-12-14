"""静电场：库仑定律、电场强度、电势、电容。

约定：电荷量 C，距离 m，电场强度 N/C（或 V/m），电势 V，
电容 F，功/能量 J，面积为 m^2。
"""

from __future__ import annotations

#: 库仑常量 k，单位 N·m^2/C^2
K = 8.99e9

#: 真空介电常量 ε0，单位 F/m
EPSILON_0 = 8.854e-12


def _check_distance(distance: float) -> None:
    if distance <= 0:
        raise ValueError("距离必须大于 0")


def coulomb_force(q1: float, q2: float, distance: float, k: float = K) -> float:
    """真空中两个点电荷之间的库仑力大小 F = k·|q1·q2| / r²。

    返回值为大小（恒为非负），方向沿两电荷连线：同号相斥，异号相吸。
    """
    _check_distance(distance)
    return k * abs(q1 * q2) / (distance * distance)


def electric_field_point_charge(q: float, distance: float, k: float = K) -> float:
    """点电荷产生的电场强度 E = k·q / r²。

    带符号：q > 0 时方向背离电荷，q < 0 时指向电荷。
    """
    _check_distance(distance)
    return k * q / (distance * distance)


def electric_potential_point_charge(q: float, distance: float, k: float = K) -> float:
    """点电荷产生的电势 φ = k·q / r（以无穷远处为零势能面）。"""
    _check_distance(distance)
    return k * q / distance


def force_on_charge_in_field(q: float, field: float) -> float:
    """电荷在电场中受到的电场力 F = q·E（带符号）。"""
    return q * field


def work_in_uniform_field(q: float, field: float, distance: float) -> float:
    """电荷沿电场方向移动 ``distance`` 时电场力做的功 W = q·E·d。"""
    if distance < 0:
        raise ValueError("位移大小不能为负")
    return q * field * distance


def work_across_potential(q: float, potential_difference: float) -> float:
    """电荷通过电势差时电场力做的功 W = q·U。"""
    return q * potential_difference


def field_between_plates(potential_difference: float, distance: float) -> float:
    """平行板电容器两板间的匀强电场强度 E = U / d。"""
    _check_distance(distance)
    return potential_difference / distance


def capacitance(charge: float, potential_difference: float) -> float:
    """电容定义式 C = Q / U。"""
    if potential_difference == 0:
        raise ValueError("电势差为 0 时电容无意义")
    return charge / potential_difference


def capacitor_energy(capacitance_: float, potential_difference: float) -> float:
    """电容器储存的电能 W = ½·C·U²。"""
    if capacitance_ < 0:
        raise ValueError("电容不能为负")
    return 0.5 * capacitance_ * potential_difference * potential_difference


def capacitor_energy_from_charge(charge: float, capacitance_: float) -> float:
    """由电荷量求电容器储能 W = Q² / (2C)。"""
    if capacitance_ <= 0:
        raise ValueError("电容必须大于 0")
    return charge * charge / (2 * capacitance_)


def parallel_plate_capacitance(
    area: float, distance: float, epsilon_r: float = 1.0
) -> float:
    """平行板电容器电容 C = ε0·εr·S / d。

    ``epsilon_r`` 为相对介电常数（真空/空气取 1）。
    """
    _check_distance(distance)
    if area <= 0:
        raise ValueError("极板面积必须大于 0")
    if epsilon_r <= 0:
        raise ValueError("相对介电常数必须大于 0")
    return EPSILON_0 * epsilon_r * area / distance


def equivalent_capacitance_series(*capacitances: float) -> float:
    """串联电容的等效电容 1/C = 1/C1 + 1/C2 + …"""
    if not capacitances:
        raise ValueError("至少需要一个电容")
    for c in capacitances:
        if c <= 0:
            raise ValueError("电容必须大于 0")
    return 1 / sum(1 / c for c in capacitances)


def equivalent_capacitance_parallel(*capacitances: float) -> float:
    """并联电容的等效电容 C = C1 + C2 + …"""
    if not capacitances:
        raise ValueError("至少需要一个电容")
    for c in capacitances:
        if c <= 0:
            raise ValueError("电容必须大于 0")
    return sum(capacitances)
