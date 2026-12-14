"""可视化：把物理过程画成 SVG 图（纯标准库，零第三方依赖）。

所有绘图函数都返回一段完整的 SVG 文本（以 ``<svg`` 开头、``</svg`` 结尾），
用 :func:`write_svg` 存成 ``.svg`` 文件后，双击即可在浏览器里打开。

坐标系：横轴向右为正，纵轴向上为正，原点 (0, 0) 一定落在图内。
"""

from __future__ import annotations

import math
from pathlib import Path

from . import kinematics

#: 默认画布宽度（像素）
DEFAULT_WIDTH = 640
#: 默认画布高度（像素）
DEFAULT_HEIGHT = 400
#: 画布四周留白（像素）
MARGIN = 60

_FONT = "system-ui, -apple-system, 'Segoe UI', 'Microsoft YaHei', sans-serif"


def _fmt(value: float) -> str:
    """把数值格式化成最多 3 位有效数字的短字符串。"""
    return f"{value:.3g}"


def _escape(text: str) -> str:
    """转义 XML 文本节点里的特殊字符。"""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _check_canvas(width: int, height: int, samples: int) -> None:
    if width <= 0 or height <= 0:
        raise ValueError("画布宽高必须大于 0")
    if samples < 2:
        raise ValueError("采样点数 samples 至少为 2")


def _range_with_zero(lo: float, hi: float) -> tuple[float, float]:
    """把数据范围扩展到包含 0，并留 5% 余量。"""
    lo = min(lo, 0.0)
    hi = max(hi, 0.0)
    if hi - lo < 1e-12:
        hi = lo + 1.0
    pad = (hi - lo) * 0.05
    return lo - pad, hi + pad


def _render(
    points: list[tuple[float, float]],
    *,
    title: str,
    x_label: str,
    y_label: str,
    width: int = DEFAULT_WIDTH,
    height: int = DEFAULT_HEIGHT,
    markers: list[tuple[float, float, str]] | None = None,
) -> str:
    """把一串 (x, y) 数据点渲染成 SVG 文本。"""
    if not points:
        raise ValueError("没有可绘制的数据点")

    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    x_lo, x_hi = _range_with_zero(min(xs), max(xs))
    y_lo, y_hi = _range_with_zero(min(ys), max(ys))

    plot_w = width - 2 * MARGIN
    plot_h = height - 2 * MARGIN
    if plot_w <= 0 or plot_h <= 0:
        raise ValueError("画布太小，放不下坐标轴")

    def sx(x: float) -> float:
        return MARGIN + (x - x_lo) / (x_hi - x_lo) * plot_w

    def sy(y: float) -> float:
        return MARGIN + plot_h - (y - y_lo) / (y_hi - y_lo) * plot_h

    ticks = 5
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="{_FONT}">',
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>',
        f'<text x="{width / 2:.1f}" y="30" text-anchor="middle" font-size="16" '
        f'fill="#222">{_escape(title)}</text>',
    ]

    for i in range(ticks + 1):
        xv = x_lo + (x_hi - x_lo) * i / ticks
        px = sx(xv)
        parts.append(
            f'<line x1="{px:.2f}" y1="{MARGIN}" x2="{px:.2f}" y2="{MARGIN + plot_h}" '
            f'stroke="#e6e6e6" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="{px:.2f}" y="{MARGIN + plot_h + 20}" text-anchor="middle" '
            f'font-size="12" fill="#555">{_escape(_fmt(xv))}</text>'
        )

    for i in range(ticks + 1):
        yv = y_lo + (y_hi - y_lo) * i / ticks
        py = sy(yv)
        parts.append(
            f'<line x1="{MARGIN}" y1="{py:.2f}" x2="{MARGIN + plot_w}" y2="{py:.2f}" '
            f'stroke="#e6e6e6" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="{MARGIN - 8}" y="{py + 4:.2f}" text-anchor="end" '
            f'font-size="12" fill="#555">{_escape(_fmt(yv))}</text>'
        )

    parts.append(
        f'<rect x="{MARGIN}" y="{MARGIN}" width="{plot_w}" height="{plot_h}" '
        f'fill="none" stroke="#333" stroke-width="1.5"/>'
    )
    parts.append(
        f'<text x="{MARGIN + plot_w / 2:.1f}" y="{height - 14}" text-anchor="middle" '
        f'font-size="13" fill="#222">{_escape(x_label)}</text>'
    )
    cy = MARGIN + plot_h / 2
    parts.append(
        f'<text x="20" y="{cy:.1f}" text-anchor="middle" font-size="13" fill="#222" '
        f'transform="rotate(-90 20 {cy:.1f})">{_escape(y_label)}</text>'
    )

    polyline = " ".join(f"{sx(x):.2f},{sy(y):.2f}" for x, y in points)
    parts.append(
        f'<polyline points="{polyline}" fill="none" stroke="#1f77b4" '
        f'stroke-width="2.5" stroke-linejoin="round"/>'
    )

    for mx, my, label in markers or []:
        px, py = sx(mx), sy(my)
        parts.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="4" fill="#d62728"/>')
        ly = py - 8
        if ly < MARGIN + 14:  # 贴近上边框时把标注挪到点的下方，避免压住标题
            ly = py + 18
        parts.append(
            f'<text x="{px + 8:.2f}" y="{ly:.2f}" font-size="12" '
            f'fill="#d62728">{_escape(label)}</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts)


def velocity_time_svg(
    v0: float,
    a: float,
    t: float,
    *,
    width: int = DEFAULT_WIDTH,
    height: int = DEFAULT_HEIGHT,
    samples: int = 100,
) -> str:
    """匀变速直线运动的 v-t 图。

    :param v0: 初速度，单位 m/s
    :param a: 加速度，单位 m/s^2
    :param t: 时间范围（必须大于 0），单位 s
    :param width: 画布宽度，单位像素
    :param height: 画布高度，单位像素
    :param samples: 采样段数（至少 2），越大曲线越平滑
    :returns: SVG 文本
    """
    if t <= 0:
        raise ValueError("时间 t 必须大于 0")
    _check_canvas(width, height, samples)
    points = [
        (t * i / samples, kinematics.final_velocity(v0, a, t * i / samples))
        for i in range(samples + 1)
    ]
    return _render(
        points,
        title=f"v-t 图：v0 = {_fmt(v0)} m/s，a = {_fmt(a)} m/s²",
        x_label="t / s",
        y_label="v / (m·s⁻¹)",
        width=width,
        height=height,
    )


def displacement_time_svg(
    v0: float,
    a: float,
    t: float,
    *,
    width: int = DEFAULT_WIDTH,
    height: int = DEFAULT_HEIGHT,
    samples: int = 100,
) -> str:
    """匀变速直线运动的 x-t 图。

    :param v0: 初速度，单位 m/s
    :param a: 加速度，单位 m/s^2
    :param t: 时间范围（必须大于 0），单位 s
    :param width: 画布宽度，单位像素
    :param height: 画布高度，单位像素
    :param samples: 采样段数（至少 2）
    :returns: SVG 文本
    """
    if t <= 0:
        raise ValueError("时间 t 必须大于 0")
    _check_canvas(width, height, samples)
    points = [
        (t * i / samples, kinematics.displacement(v0, a, t * i / samples))
        for i in range(samples + 1)
    ]
    return _render(
        points,
        title=f"x-t 图：v0 = {_fmt(v0)} m/s，a = {_fmt(a)} m/s²",
        x_label="t / s",
        y_label="x / m",
        width=width,
        height=height,
    )


def projectile_svg(
    v0: float,
    theta_deg: float,
    *,
    g: float = kinematics.G,
    width: int = DEFAULT_WIDTH,
    height: int = DEFAULT_HEIGHT,
    samples: int = 120,
) -> str:
    """斜抛运动的轨迹图（落回同一高度），并标出最高点。

    :param v0: 初速度大小（必须大于 0），单位 m/s
    :param theta_deg: 抛射角，需在 (0, 90) 度之间
    :param g: 重力加速度，单位 m/s^2
    :param width: 画布宽度，单位像素
    :param height: 画布高度，单位像素
    :param samples: 采样段数（至少 2）
    :returns: SVG 文本
    """
    if v0 <= 0:
        raise ValueError("初速度大小必须大于 0")
    if not 0 < theta_deg < 90:
        raise ValueError("抛射角需在 (0, 90) 度之间")
    _check_canvas(width, height, samples)
    total = kinematics.projectile_flight_time(v0, theta_deg, g)
    points = [
        kinematics.projectile_position(v0, theta_deg, total * i / samples, g)
        for i in range(samples + 1)
    ]
    peak_t = total / 2
    peak_x, peak_y = kinematics.projectile_position(v0, theta_deg, peak_t, g)
    return _render(
        points,
        title=f"斜抛轨迹：v0 = {_fmt(v0)} m/s，θ = {_fmt(theta_deg)}°",
        x_label="x / m",
        y_label="y / m",
        width=width,
        height=height,
        markers=[(peak_x, peak_y, f"最高点 H = {_fmt(peak_y)} m")],
    )


def sine_wave_svg(
    amplitude: float,
    frequency: float,
    *,
    phase_deg: float = 0.0,
    t_end: float | None = None,
    width: int = DEFAULT_WIDTH,
    height: int = DEFAULT_HEIGHT,
    samples: int = 200,
) -> str:
    """简谐振动 / 正弦交流电的 y-t 图：y = A·sin(2π·f·t + φ)。

    :param amplitude: 振幅 A（必须大于 0），单位与纵轴相同
    :param frequency: 频率 f（必须大于 0），单位 Hz
    :param phase_deg: 初相位 φ，单位度
    :param t_end: 时间范围，缺省画两个周期，单位 s
    :param width: 画布宽度，单位像素
    :param height: 画布高度，单位像素
    :param samples: 采样段数（至少 2）
    :returns: SVG 文本
    """
    if amplitude <= 0:
        raise ValueError("振幅必须大于 0")
    if frequency <= 0:
        raise ValueError("频率必须大于 0")
    if t_end is None:
        t_end = 2 / frequency
    if t_end <= 0:
        raise ValueError("时间范围 t_end 必须大于 0")
    _check_canvas(width, height, samples)
    phase = math.radians(phase_deg)
    points = [
        (
            t_end * i / samples,
            amplitude * math.sin(2 * math.pi * frequency * (t_end * i / samples) + phase),
        )
        for i in range(samples + 1)
    ]
    return _render(
        points,
        title=f"正弦图像：A = {_fmt(amplitude)}，f = {_fmt(frequency)} Hz，φ = {_fmt(phase_deg)}°",
        x_label="t / s",
        y_label="y",
        width=width,
        height=height,
    )


def capacitor_discharge_svg(
    u0: float,
    resistance: float,
    capacitance: float,
    *,
    t_end: float | None = None,
    width: int = DEFAULT_WIDTH,
    height: int = DEFAULT_HEIGHT,
    samples: int = 200,
) -> str:
    """电容器经电阻放电的 u-t 图：u = U0·e^(-t/(R·C))。

    :param u0: 初始电压（不能为负），单位 V
    :param resistance: 放电电阻 R（必须大于 0），单位 Ω
    :param capacitance: 电容 C（必须大于 0），单位 F
    :param t_end: 时间范围，缺省画 5 个时间常数，单位 s
    :param width: 画布宽度，单位像素
    :param height: 画布高度，单位像素
    :param samples: 采样段数（至少 2）
    :returns: SVG 文本
    """
    if u0 < 0:
        raise ValueError("初始电压不能为负")
    if resistance <= 0:
        raise ValueError("电阻必须大于 0")
    if capacitance <= 0:
        raise ValueError("电容必须大于 0")
    tau = resistance * capacitance
    if t_end is None:
        t_end = 5 * tau
    if t_end <= 0:
        raise ValueError("时间范围 t_end 必须大于 0")
    _check_canvas(width, height, samples)
    points = [
        (t_end * i / samples, u0 * math.exp(-(t_end * i / samples) / tau))
        for i in range(samples + 1)
    ]
    return _render(
        points,
        title=f"电容器放电：U0 = {_fmt(u0)} V，τ = R·C = {_fmt(tau)} s",
        x_label="t / s",
        y_label="u / V",
        width=width,
        height=height,
        markers=[(tau, u0 * math.exp(-1), f"t = τ 时 u ≈ {_fmt(u0 * math.exp(-1))} V")],
    )


def write_svg(path: str | Path, svg: str) -> Path:
    """把 SVG 文本写入文件，返回写入的路径。

    :param path: 目标文件路径
    :param svg: :mod:`phykit.plot` 中任一绘图函数返回的 SVG 文本
    :raises ValueError: 传入的文本不是 SVG
    """
    if not svg.lstrip().startswith("<svg"):
        raise ValueError("传入的文本不是合法的 SVG")
    target = Path(path)
    target.write_text(svg, encoding="utf-8")
    return target
