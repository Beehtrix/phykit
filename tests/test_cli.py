from __future__ import annotations

import pytest

from phykit.cli import main


def test_free_fall_cli(capsys):
    assert main(["free-fall", "--height", "4.9"]) == 0
    out = capsys.readouterr().out
    assert "t = 1 s" in out


def test_ohm_cli(capsys):
    assert main(["ohm", "--voltage", "12", "--resistance", "4"]) == 0
    assert "I = 3 A" in capsys.readouterr().out


def test_resistors_cli(capsys):
    assert main(["resistors", "--mode", "parallel", "6", "3"]) == 0
    assert "R = 2 Ω" in capsys.readouterr().out


def test_collision_cli(capsys):
    code = main(["collision", "--m1", "1", "--v1", "4", "--m2", "1", "--v2", "0"])
    assert code == 0
    out = capsys.readouterr().out
    assert "v1' = 0 m/s" in out
    assert "v2' = 4 m/s" in out


def test_missing_required_argument_exits():
    with pytest.raises(SystemExit):
        main(["ohm", "--voltage", "12"])


def test_coulomb_cli(capsys):
    assert main(["coulomb", "--q1", "1e-6", "--q2", "1e-6", "--distance", "1"]) == 0
    assert "F = 0.00899 N" in capsys.readouterr().out


def test_efield_cli(capsys):
    assert main(["efield", "--charge", "2e-6", "--distance", "0.5"]) == 0
    assert "E =" in capsys.readouterr().out


def test_capacitor_cli(capsys):
    code = main(["capacitor", "--area", "0.01", "--distance", "0.001", "--epsilon-r", "4"])
    assert code == 0
    assert "C =" in capsys.readouterr().out


def test_plot_cli_writes_file(tmp_path, capsys):
    out = tmp_path / "vt.svg"
    code = main(
        ["plot", "--kind", "vt", "--v0", "0", "--a", "2", "--t", "5", "--out", str(out)]
    )
    assert code == 0
    assert out.exists()
    assert out.read_text(encoding="utf-8").startswith("<svg")
    assert "已写入" in capsys.readouterr().out


def test_plot_cli_prints_svg(capsys):
    assert main(["plot", "--kind", "sine", "--amplitude", "2", "--frequency", "1"]) == 0
    assert "<svg" in capsys.readouterr().out


def test_plot_cli_missing_argument(capsys):
    assert main(["plot", "--kind", "vt", "--v0", "0"]) == 2
    assert "缺少参数" in capsys.readouterr().err


def test_plot_cli_invalid_value(capsys):
    assert main(["plot", "--kind", "projectile", "--v0", "20", "--angle", "120"]) == 2
    assert "参数错误" in capsys.readouterr().err


def test_ampere_cli(capsys):
    assert main(["ampere", "--b", "0.5", "--current", "2", "--length", "0.3"]) == 0
    assert "F = 0.3 N" in capsys.readouterr().out


def test_lorentz_cli(capsys):
    code = main(["lorentz", "--charge", "1.6e-19", "--velocity", "1e6", "--b", "0.5"])
    assert code == 0
    assert "F = 8e-14 N" in capsys.readouterr().out


def test_faraday_cli(capsys):
    code = main(["faraday", "--turns", "100", "--delta-flux", "0.02", "--delta-t", "0.1"])
    assert code == 0
    assert "E = 20 V" in capsys.readouterr().out


def test_boyle_cli(capsys):
    code = main(["boyle", "--p1", "1e5", "--v1", "2", "--v2", "1"])
    assert code == 0
    assert "p2 = 2e+05 Pa" in capsys.readouterr().out


def test_ideal_gas_cli(capsys):
    code = main(
        ["ideal-gas", "--pressure", "101325", "--volume", "0.0224", "--temperature", "273.15"]
    )
    assert code == 0
    assert "n = 0.9994 mol" in capsys.readouterr().out


def test_ideal_gas_cli_missing_argument():
    with pytest.raises(SystemExit):
        main(["ideal-gas", "--pressure", "101325"])
