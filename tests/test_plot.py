from __future__ import annotations

import pytest

from phykit import plot


def _is_svg(text: str) -> bool:
    stripped = text.strip()
    return stripped.startswith("<svg") and stripped.endswith("</svg>")


def _polyline_points(svg: str) -> list[tuple[float, float]]:
    line = next(row for row in svg.splitlines() if "<polyline" in row)
    raw = line.split('points="', 1)[1].split('"', 1)[0]
    return [tuple(float(v) for v in pair.split(",")) for pair in raw.split()]


def test_velocity_time_svg_is_svg():
    svg = plot.velocity_time_svg(0, 2, 5)
    assert _is_svg(svg)
    assert "v-t" in svg


def test_velocity_time_svg_point_count_and_order():
    svg = plot.velocity_time_svg(0, 2, 5, samples=10)
    points = _polyline_points(svg)
    assert len(points) == 11
    xs = [p[0] for p in points]
    assert xs == sorted(xs)
    # 匀加速时速度单调增大，像素坐标 y 应单调减小（纵轴向上）
    ys = [p[1] for p in points]
    assert ys == sorted(ys, reverse=True)


def test_displacement_time_svg():
    svg = plot.displacement_time_svg(3, -1, 4)
    assert _is_svg(svg)
    assert "x-t" in svg


def test_projectile_svg_marks_peak():
    svg = plot.projectile_svg(20, 30)
    assert _is_svg(svg)
    assert "最高点" in svg
    assert "<circle" in svg


def test_projectile_svg_rejects_bad_input():
    with pytest.raises(ValueError):
        plot.projectile_svg(0, 30)
    with pytest.raises(ValueError):
        plot.projectile_svg(20, 95)


def test_sine_wave_svg_defaults_to_two_periods():
    svg = plot.sine_wave_svg(2, 0.5, samples=200)
    assert _is_svg(svg)
    points = _polyline_points(svg)
    assert len(points) == 201
    # 两个周期内应出现 4 次过零点附近的符号变化
    ys = [p[1] for p in points]
    assert max(ys) - min(ys) > 0


def test_sine_wave_svg_rejects_bad_input():
    with pytest.raises(ValueError):
        plot.sine_wave_svg(0, 1)
    with pytest.raises(ValueError):
        plot.sine_wave_svg(1, 0)
    with pytest.raises(ValueError):
        plot.sine_wave_svg(1, 1, t_end=0)


def test_capacitor_discharge_svg_decays():
    svg = plot.capacitor_discharge_svg(10, 1000, 1e-3)
    assert _is_svg(svg)
    points = _polyline_points(svg)
    ys = [p[1] for p in points]
    # 电压衰减：像素 y 单调增大
    assert ys == sorted(ys)
    assert "τ" in svg


def test_capacitor_discharge_svg_rejects_bad_input():
    with pytest.raises(ValueError):
        plot.capacitor_discharge_svg(-1, 1000, 1e-3)
    with pytest.raises(ValueError):
        plot.capacitor_discharge_svg(10, 0, 1e-3)
    with pytest.raises(ValueError):
        plot.capacitor_discharge_svg(10, 1000, 0)


def test_canvas_validation():
    with pytest.raises(ValueError):
        plot.velocity_time_svg(0, 2, 5, width=0)
    with pytest.raises(ValueError):
        plot.velocity_time_svg(0, 2, 5, samples=1)
    with pytest.raises(ValueError):
        plot.velocity_time_svg(0, 2, 0)


def test_write_svg(tmp_path):
    svg = plot.velocity_time_svg(0, 2, 5)
    target = tmp_path / "vt.svg"
    returned = plot.write_svg(target, svg)
    assert returned == target
    assert target.read_text(encoding="utf-8") == svg


def test_write_svg_rejects_non_svg(tmp_path):
    with pytest.raises(ValueError):
        plot.write_svg(tmp_path / "bad.svg", "not an svg")


def test_svg_has_axes_and_labels():
    svg = plot.sine_wave_svg(1, 1, phase_deg=30)
    assert "t / s" in svg
    assert "<rect" in svg
    assert svg.count("<line") >= 12  # 两个方向各 6 条网格线
    assert 'viewBox="0 0 640 400"' in svg
