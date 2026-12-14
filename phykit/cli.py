"""命令行入口：``python -m phykit <子命令>`` 或 ``phykit <子命令>``。"""

from __future__ import annotations

import argparse
import sys

from . import circuits, electromagnetism, energy, kinematics


def _fmt(value: float, unit: str = "") -> str:
    return f"{value:.4g}{(' ' + unit) if unit else ''}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="phykit",
        description="高中物理常用计算工具箱（运动学 / 电路 / 能量与动量）",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("free-fall", help="自由落体：落地时间与末速度")
    p.add_argument("--height", type=float, required=True, help="下落高度 h (m)")

    p = sub.add_parser("uniform", help="匀变速直线运动：末速度与位移")
    p.add_argument("--v0", type=float, required=True, help="初速度 v0 (m/s)")
    p.add_argument("--a", type=float, required=True, help="加速度 a (m/s^2)")
    p.add_argument("--t", type=float, required=True, help="时间 t (s)")

    p = sub.add_parser("projectile", help="斜抛：射程、最大高度、飞行时间")
    p.add_argument("--v0", type=float, required=True, help="初速度 v0 (m/s)")
    p.add_argument("--angle", type=float, required=True, help="抛射角 θ (度)")

    p = sub.add_parser("ohm", help="欧姆定律：I = U / R")
    p.add_argument("--voltage", type=float, required=True, help="电压 U (V)")
    p.add_argument("--resistance", type=float, required=True, help="电阻 R (Ω)")

    p = sub.add_parser("power", help="电功率 P = U² / R")
    p.add_argument("--voltage", type=float, required=True, help="电压 U (V)")
    p.add_argument("--resistance", type=float, required=True, help="电阻 R (Ω)")

    p = sub.add_parser("resistors", help="串/并联等效电阻")
    p.add_argument("--mode", choices=["series", "parallel"], default="series")
    p.add_argument("values", type=float, nargs="+", help="各电阻阻值 (Ω)")

    p = sub.add_parser("coulomb", help="库仑定律 F = k·|q1·q2|/r²")
    p.add_argument("--q1", type=float, required=True, help="电荷 1 电荷量 q1 (C)")
    p.add_argument("--q2", type=float, required=True, help="电荷 2 电荷量 q2 (C)")
    p.add_argument("--distance", type=float, required=True, help="两电荷间距 r (m)")

    p = sub.add_parser("efield", help="点电荷电场强度 E = k·q/r²")
    p.add_argument("--charge", type=float, required=True, help="电荷量 q (C)")
    p.add_argument("--distance", type=float, required=True, help="到电荷的距离 r (m)")

    p = sub.add_parser("capacitor", help="平行板电容器电容 C = ε0·εr·S/d")
    p.add_argument("--area", type=float, required=True, help="极板面积 S (m^2)")
    p.add_argument("--distance", type=float, required=True, help="板间距 d (m)")
    p.add_argument("--epsilon-r", type=float, default=1.0, help="相对介电常数 εr（默认 1）")

    p = sub.add_parser("ke", help="动能 Ek = ½mv²")
    p.add_argument("--mass", type=float, required=True, help="质量 m (kg)")
    p.add_argument("--velocity", type=float, required=True, help="速度 v (m/s)")

    p = sub.add_parser("pe", help="重力势能 Ep = mgh")
    p.add_argument("--mass", type=float, required=True, help="质量 m (kg)")
    p.add_argument("--height", type=float, required=True, help="高度 h (m)")

    p = sub.add_parser("collision", help="一维碰撞后的速度")
    p.add_argument("--m1", type=float, required=True, help="物体 1 质量 (kg)")
    p.add_argument("--v1", type=float, required=True, help="物体 1 初速度 (m/s)")
    p.add_argument("--m2", type=float, required=True, help="物体 2 质量 (kg)")
    p.add_argument("--v2", type=float, required=True, help="物体 2 初速度 (m/s)")
    p.add_argument(
        "--type",
        choices=["elastic", "inelastic"],
        default="elastic",
        help="弹性碰撞 / 完全非弹性碰撞",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    cmd = args.command

    if cmd == "free-fall":
        print("落地时间 t =", _fmt(kinematics.free_fall_time(args.height), "s"))
        print("落地速度 v =", _fmt(kinematics.free_fall_speed(args.height), "m/s"))
    elif cmd == "uniform":
        print("末速度 v =", _fmt(kinematics.final_velocity(args.v0, args.a, args.t), "m/s"))
        print("位移   x =", _fmt(kinematics.displacement(args.v0, args.a, args.t), "m"))
    elif cmd == "projectile":
        print("射程   x =", _fmt(kinematics.projectile_range(args.v0, args.angle), "m"))
        print("最大高度 H =", _fmt(kinematics.projectile_max_height(args.v0, args.angle), "m"))
        print("飞行时间 T =", _fmt(kinematics.projectile_flight_time(args.v0, args.angle), "s"))
    elif cmd == "ohm":
        print("电流 I =", _fmt(circuits.current(args.voltage, args.resistance), "A"))
    elif cmd == "power":
        print("功率 P =", _fmt(circuits.power(voltage=args.voltage, resistance_=args.resistance), "W"))
    elif cmd == "resistors":
        if args.mode == "series":
            print("串联等效电阻 R =", _fmt(circuits.series_resistance(*args.values), "Ω"))
        else:
            print("并联等效电阻 R =", _fmt(circuits.parallel_resistance(*args.values), "Ω"))
    elif cmd == "coulomb":
        print(
            "库仑力 F =",
            _fmt(electromagnetism.coulomb_force(args.q1, args.q2, args.distance), "N"),
        )
    elif cmd == "efield":
        print(
            "电场强度 E =",
            _fmt(electromagnetism.electric_field_point_charge(args.charge, args.distance), "N/C"),
        )
    elif cmd == "capacitor":
        c = electromagnetism.parallel_plate_capacitance(
            args.area, args.distance, args.epsilon_r
        )
        print("电容 C =", _fmt(c, "F"))
    elif cmd == "ke":
        print("动能 Ek =", _fmt(energy.kinetic_energy(args.mass, args.velocity), "J"))
    elif cmd == "pe":
        print("重力势能 Ep =", _fmt(energy.gravitational_potential_energy(args.mass, args.height), "J"))
    elif cmd == "collision":
        if args.type == "elastic":
            v1, v2 = energy.elastic_collision_1d(args.m1, args.v1, args.m2, args.v2)
            print("碰后 v1' =", _fmt(v1, "m/s"))
            print("碰后 v2' =", _fmt(v2, "m/s"))
        else:
            v = energy.inelastic_collision_1d(args.m1, args.v1, args.m2, args.v2)
            lost = energy.energy_lost_in_inelastic_collision(args.m1, args.v1, args.m2, args.v2)
            print("共同速度 v =", _fmt(v, "m/s"))
            print("损失机械能 ΔE =", _fmt(lost, "J"))
    else:  # pragma: no cover - argparse 已保证子命令有效
        print(f"未知子命令：{cmd}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
