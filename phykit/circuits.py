"""恒定电流：欧姆定律、电功率、串并联等效电阻、焦耳定律。

约定：电压 V，电流 A，电阻 Ω，功率 W，能量/热量 J，时间 s。
"""

from __future__ import annotations


def _check_resistance(resistance: float) -> None:
    if resistance <= 0:
        raise ValueError("电阻必须大于 0")


def current(voltage: float, resistance: float) -> float:
    """欧姆定律 I = U / R。"""
    _check_resistance(resistance)
    return voltage / resistance


def voltage(current_: float, resistance: float) -> float:
    """欧姆定律 U = I·R。"""
    _check_resistance(resistance)
    return current_ * resistance


def resistance(voltage: float, current_: float) -> float:
    """欧姆定律 R = U / I。"""
    if current_ == 0:
        raise ValueError("电流为 0 时电阻无意义")
    return voltage / current_


def power(
    voltage: float | None = None,
    current_: float | None = None,
    resistance_: float | None = None,
) -> float:
    """电功率 P = U·I = I²·R = U²/R。

    三种写法任选其一，传入其中两个量即可。
    """
    if voltage is not None and current_ is not None:
        return voltage * current_
    if current_ is not None and resistance_ is not None:
        _check_resistance(resistance_)
        return current_ * current_ * resistance_
    if voltage is not None and resistance_ is not None:
        _check_resistance(resistance_)
        return voltage * voltage / resistance_
    raise ValueError("需要提供 (U, I)、(I, R) 或 (U, R) 中的任意一组")


def series_resistance(*resistances: float) -> float:
    """串联等效电阻 R = R1 + R2 + …"""
    if not resistances:
        raise ValueError("至少需要一个电阻")
    for r in resistances:
        _check_resistance(r)
    return sum(resistances)


def parallel_resistance(*resistances: float) -> float:
    """并联等效电阻 1/R = 1/R1 + 1/R2 + …"""
    if not resistances:
        raise ValueError("至少需要一个电阻")
    for r in resistances:
        _check_resistance(r)
    return 1 / sum(1 / r for r in resistances)


def electric_energy(voltage: float, current_: float, time: float) -> float:
    """电功 W = U·I·t。"""
    if time < 0:
        raise ValueError("时间 t 不能为负")
    return voltage * current_ * time


def joule_heat(current_: float, resistance: float, time: float) -> float:
    """焦耳定律 Q = I²·R·t。"""
    _check_resistance(resistance)
    if time < 0:
        raise ValueError("时间 t 不能为负")
    return current_ * current_ * resistance * time


def voltage_divider(v_in: float, r_top: float, r_bottom: float) -> float:
    """串联分压：下电阻两端电压 U_out = U_in · R_bottom / (R_top + R_bottom)。"""
    _check_resistance(r_top)
    _check_resistance(r_bottom)
    return v_in * r_bottom / (r_top + r_bottom)
