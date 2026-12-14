"""phykit —— 高中物理常用计算工具箱（零依赖）。

模块：

- :mod:`phykit.kinematics` 匀变速直线运动、自由落体、抛体
- :mod:`phykit.circuits`   欧姆定律、电功率、串并联、焦耳定律
- :mod:`phykit.energy`     动能、势能、动量、碰撞
"""

from . import circuits, energy, kinematics
from .kinematics import G

__all__ = ["kinematics", "circuits", "energy", "G"]
__version__ = "0.1.0"
