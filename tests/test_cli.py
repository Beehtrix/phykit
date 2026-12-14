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
