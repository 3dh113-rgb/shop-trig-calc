# shop-trig-calc

Small Python CLI for shop-floor geometry: right triangles, polar ↔ cartesian, and bolt-circle hole coordinates.

机加工常用几何计算的小型 Python 命令行工具：直角三角形、极坐标 ↔ 直角坐标、分度圆孔坐标。

## Features / 功能

- Right triangle (right angle at C): solve sides `a`, `b`, hypotenuse `c` and acute angles A, B
- Polar → cartesian and cartesian → polar (angle from +X, degrees, counter-clockwise)
- Bolt circle: hole XY from PCD, hole count, and start angle

直角三角形（直角在 C）：已知两边或边+角求其余边角  
极坐标 ↔ 直角坐标（角度自 +X 轴起，逆时针，单位度）  
分度圆（螺栓孔圆）：由 PCD、孔数、起始角求各孔 XY

## Formulas / 公式

```
c² = a² + b²
sin A = a/c ,  cos A = b/c ,  tan A = a/b

x = r · cos(θ) ,  y = r · sin(θ)
r = √(x² + y²) ,  θ = atan2(y, x)

bolt radius = PCD / 2
hole i angle = start_angle + (i-1) · (360° / N)
```

**Example (documented, not a measured part):** sides a=3, b=4 → c=5 (3-4-5 triangle).  
**示例（说明用，非实测零件）：** a=3, b=4 → c=5（3-4-5 直角三角形）。

**Example bolt circle:** PCD=100, N=4, start=0° → holes at (50,0), (0,50), (-50,0), (0,-50) when center is origin.  
**分度圆示例：** PCD=100，4 孔，起始角 0° → 原点为中心时孔位于 (50,0)、(0,50)、(-50,0)、(0,-50)。

## Requirements / 依赖

Python 3.9+ (stdlib only).

仅需 Python 3.9+（标准库）。

## Usage / 用法

```bash
# Right triangle
python3 shop_trig_calc.py triangle --a 3 --b 4
python3 shop_trig_calc.py triangle --c 10 --angle-a 30

# Polar / cartesian
python3 shop_trig_calc.py polar --r 10 --angle 45
python3 shop_trig_calc.py cartesian --x 3 --y 4

# Bolt circle
python3 shop_trig_calc.py bolt-circle --pcd 100 --holes 6 --start-angle 0
python3 shop_trig_calc.py bolt-circle --pcd 80 --holes 8 --start-angle 22.5 --cx 10 --cy 20
```

## Tests / 测试

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT © 2026 Steven Yu
