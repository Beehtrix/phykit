"""气体实验定律与理想气体状态方程。

约定：压强 p 单位 Pa，体积 V 单位 m^3，温度 T 单位 K（开尔文），
物质的量 n 单位 mol。温度一律用开尔文，摄氏温度请先用
:func:`celsius_to_kelvin` 转换。
"""

from __future__ import annotations

#: 普适气体常量 R，单位 J/(mol·K)
R = 8.314


def _positive(name: str, value: float, unit: str) -> float:
    """校验物理量必须为正，否则抛 ``ValueError``。"""
    if value <= 0:
        raise ValueError(f"{name} 必须大于 0（单位 {unit}）")
    return value


def celsius_to_kelvin(celsius: float) -> float:
    """摄氏温度转开尔文：T = t + 273.15。

    :param celsius: 摄氏温度 t，单位 °C
    :returns: 热力学温度 T，单位 K
    :raises ValueError: 换算结果低于绝对零度
    """
    kelvin = celsius + 273.15
    if kelvin <= 0:
        raise ValueError("温度不能低于绝对零度（-273.15 °C）")
    return kelvin


def kelvin_to_celsius(kelvin: float) -> float:
    """开尔文转摄氏温度：t = T - 273.15。

    :param kelvin: 热力学温度 T（必须大于 0），单位 K
    :returns: 摄氏温度 t，单位 °C
    """
    return _positive("热力学温度 T", kelvin, "K") - 273.15


def boyle_pressure(p1: float, v1: float, v2: float) -> float:
    """玻意耳定律（等温过程）：p1·V1 = p2·V2，求末态压强 p2 = p1·V1 / V2。

    :param p1: 初态压强（必须大于 0），单位 Pa
    :param v1: 初态体积（必须大于 0），单位 m^3
    :param v2: 末态体积（必须大于 0），单位 m^3
    :returns: 末态压强 p2，单位 Pa
    """
    _positive("初态压强 p1", p1, "Pa")
    _positive("初态体积 V1", v1, "m^3")
    _positive("末态体积 V2", v2, "m^3")
    return p1 * v1 / v2


def boyle_volume(p1: float, v1: float, p2: float) -> float:
    """玻意耳定律（等温过程）：p1·V1 = p2·V2，求末态体积 V2 = p1·V1 / p2。

    :param p1: 初态压强（必须大于 0），单位 Pa
    :param v1: 初态体积（必须大于 0），单位 m^3
    :param p2: 末态压强（必须大于 0），单位 Pa
    :returns: 末态体积 V2，单位 m^3
    """
    _positive("初态压强 p1", p1, "Pa")
    _positive("初态体积 V1", v1, "m^3")
    _positive("末态压强 p2", p2, "Pa")
    return p1 * v1 / p2


def charles_pressure(p1: float, t1: float, t2: float) -> float:
    """查理定律（等容过程）：p1/T1 = p2/T2，求末态压强 p2 = p1·T2 / T1。

    :param p1: 初态压强（必须大于 0），单位 Pa
    :param t1: 初态温度（必须大于 0），单位 K
    :param t2: 末态温度（必须大于 0），单位 K
    :returns: 末态压强 p2，单位 Pa
    """
    _positive("初态压强 p1", p1, "Pa")
    _positive("初态温度 T1", t1, "K")
    _positive("末态温度 T2", t2, "K")
    return p1 * t2 / t1


def charles_temperature(p1: float, t1: float, p2: float) -> float:
    """查理定律（等容过程）：p1/T1 = p2/T2，求末态温度 T2 = T1·p2 / p1。

    :param p1: 初态压强（必须大于 0），单位 Pa
    :param t1: 初态温度（必须大于 0），单位 K
    :param p2: 末态压强（必须大于 0），单位 Pa
    :returns: 末态温度 T2，单位 K
    """
    _positive("初态压强 p1", p1, "Pa")
    _positive("初态温度 T1", t1, "K")
    _positive("末态压强 p2", p2, "Pa")
    return t1 * p2 / p1


def gay_lussac_volume(v1: float, t1: float, t2: float) -> float:
    """盖-吕萨克定律（等压过程）：V1/T1 = V2/T2，求末态体积 V2 = V1·T2 / T1。

    :param v1: 初态体积（必须大于 0），单位 m^3
    :param t1: 初态温度（必须大于 0），单位 K
    :param t2: 末态温度（必须大于 0），单位 K
    :returns: 末态体积 V2，单位 m^3
    """
    _positive("初态体积 V1", v1, "m^3")
    _positive("初态温度 T1", t1, "K")
    _positive("末态温度 T2", t2, "K")
    return v1 * t2 / t1


def gay_lussac_temperature(v1: float, t1: float, v2: float) -> float:
    """盖-吕萨克定律（等压过程）：V1/T1 = V2/T2，求末态温度 T2 = T1·V2 / V1。

    :param v1: 初态体积（必须大于 0），单位 m^3
    :param t1: 初态温度（必须大于 0），单位 K
    :param v2: 末态体积（必须大于 0），单位 m^3
    :returns: 末态温度 T2，单位 K
    """
    _positive("初态体积 V1", v1, "m^3")
    _positive("初态温度 T1", t1, "K")
    _positive("末态体积 V2", v2, "m^3")
    return t1 * v2 / v1


def ideal_gas_moles(p: float, v: float, t: float) -> float:
    """理想气体状态方程 pV = nRT，求物质的量 n = pV / (R·T)。

    :param p: 压强（必须大于 0），单位 Pa
    :param v: 体积（必须大于 0），单位 m^3
    :param t: 温度（必须大于 0），单位 K
    :returns: 物质的量 n，单位 mol
    """
    _positive("压强 p", p, "Pa")
    _positive("体积 V", v, "m^3")
    _positive("温度 T", t, "K")
    return p * v / (R * t)


def ideal_gas_pressure(n: float, v: float, t: float) -> float:
    """理想气体状态方程 pV = nRT，求压强 p = nRT / V。

    :param n: 物质的量（必须大于 0），单位 mol
    :param v: 体积（必须大于 0），单位 m^3
    :param t: 温度（必须大于 0），单位 K
    :returns: 压强 p，单位 Pa
    """
    _positive("物质的量 n", n, "mol")
    _positive("体积 V", v, "m^3")
    _positive("温度 T", t, "K")
    return n * R * t / v


def ideal_gas_volume(n: float, p: float, t: float) -> float:
    """理想气体状态方程 pV = nRT，求体积 V = nRT / p。

    :param n: 物质的量（必须大于 0），单位 mol
    :param p: 压强（必须大于 0），单位 Pa
    :param t: 温度（必须大于 0），单位 K
    :returns: 体积 V，单位 m^3
    """
    _positive("物质的量 n", n, "mol")
    _positive("压强 p", p, "Pa")
    _positive("温度 T", t, "K")
    return n * R * t / p


def ideal_gas_temperature(p: float, v: float, n: float) -> float:
    """理想气体状态方程 pV = nRT，求温度 T = pV / (n·R)。

    :param p: 压强（必须大于 0），单位 Pa
    :param v: 体积（必须大于 0），单位 m^3
    :param n: 物质的量（必须大于 0），单位 mol
    :returns: 温度 T，单位 K
    """
    _positive("压强 p", p, "Pa")
    _positive("体积 V", v, "m^3")
    _positive("物质的量 n", n, "mol")
    return p * v / (n * R)


def combined_gas_pressure(p1: float, v1: float, t1: float, v2: float, t2: float) -> float:
    """克拉珀龙方程（一定质量的理想气体）：p1·V1/T1 = p2·V2/T2，求 p2。

    :param p1: 初态压强（必须大于 0），单位 Pa
    :param v1: 初态体积（必须大于 0），单位 m^3
    :param t1: 初态温度（必须大于 0），单位 K
    :param v2: 末态体积（必须大于 0），单位 m^3
    :param t2: 末态温度（必须大于 0），单位 K
    :returns: 末态压强 p2，单位 Pa
    """
    _positive("初态压强 p1", p1, "Pa")
    _positive("初态体积 V1", v1, "m^3")
    _positive("初态温度 T1", t1, "K")
    _positive("末态体积 V2", v2, "m^3")
    _positive("末态温度 T2", t2, "K")
    return p1 * v1 * t2 / (t1 * v2)


def combined_gas_volume(p1: float, v1: float, t1: float, p2: float, t2: float) -> float:
    """克拉珀龙方程：p1·V1/T1 = p2·V2/T2，求 V2。

    :param p1: 初态压强（必须大于 0），单位 Pa
    :param v1: 初态体积（必须大于 0），单位 m^3
    :param t1: 初态温度（必须大于 0），单位 K
    :param p2: 末态压强（必须大于 0），单位 Pa
    :param t2: 末态温度（必须大于 0），单位 K
    :returns: 末态体积 V2，单位 m^3
    """
    _positive("初态压强 p1", p1, "Pa")
    _positive("初态体积 V1", v1, "m^3")
    _positive("初态温度 T1", t1, "K")
    _positive("末态压强 p2", p2, "Pa")
    _positive("末态温度 T2", t2, "K")
    return p1 * v1 * t2 / (t1 * p2)
