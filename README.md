# phykit

高中物理常用计算工具箱（零依赖 Python 库 + 命令行）。

A tiny, dependency-free Python toolkit for the calculations that show up
again and again in high-school physics: kinematics, circuits and energy.

## 为什么做这个 / Why

教材里的公式只有符号，练习和备课却总要反复按计算器。
`phykit` 把最常查的一批公式做成**有单位、有校验、可测试**的函数，
既能直接在 Python 里 `import`，也能在命令行里一行算完。

- 零第三方依赖，纯标准库
- 每个函数都做了量纲/取值校验，非法输入直接报错而不是返回 `nan`
- 附带完整单元测试与 CI

## 安装 / Install

```bash
pip install -e .
```

需要 Python 3.10 及以上。

## 用作库 / Library

```python
from phykit import kinematics, circuits, energy, electromagnetism

kinematics.displacement(v0=0, a=2.0, t=3.0)        # 9.0 m
kinematics.projectile_range(v0=20, theta_deg=45)   # 40.82 m
circuits.parallel_resistance(6, 3)                  # 2.0 Ω
energy.kinetic_energy(2.0, 3.0)                    # 9.0 J
electromagnetism.coulomb_force(1e-6, 1e-6, 1.0)    # 8.99e-3 N
```

## 命令行 / CLI

```bash
python -m phykit free-fall --height 45      # 自由落体：落地时间与末速度
python -m phykit projectile --v0 20 --angle 45
python -m phykit ohm --voltage 12 --resistance 4
python -m phykit power --voltage 220 --resistance 110
python -m phykit ke --mass 2 --velocity 3
python -m phykit collision --m1 2 --v1 3 --m2 1 --v2 0
python -m phykit coulomb --q1 1e-6 --q2 1e-6 --distance 1
python -m phykit efield --charge 2e-6 --distance 0.5
python -m phykit capacitor --area 0.01 --distance 0.001 --epsilon-r 4
```

## 模块 / Modules

| 模块 | 内容 |
| --- | --- |
| `phykit.kinematics` | 匀变速直线运动、自由落体、平抛/斜抛 |
| `phykit.circuits` | 欧姆定律、电功率、串并联等效电阻、焦耳定律 |
| `phykit.energy` | 动能、重力势能、弹性势能、动量、弹性/完全非弹性碰撞 |
| `phykit.electromagnetism` | 库仑定律、点电荷电场强度与电势、电场力做功、电容与电容器储能 |

## 测试 / Tests

```bash
pip install pytest
pytest
```

## 贡献 / Contributing

欢迎提 issue 和 PR：新增公式请同时补上单元测试，并在文档字符串里写明
物理量含义与单位。

## 许可 / License

MIT，见 [LICENSE](LICENSE)。
