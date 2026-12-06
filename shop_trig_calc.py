#!/usr/bin/env python3
"""Shop-floor geometry helpers: right triangles, polar/cartesian, bolt circles."""

from __future__ import annotations

import argparse
import math
import sys
from typing import List, Tuple


def solve_right_triangle(
    a: float | None = None,
    b: float | None = None,
    c: float | None = None,
    angle_a_deg: float | None = None,
    angle_b_deg: float | None = None,
) -> dict[str, float]:
    """
    Solve a right triangle with right angle at C.

    Sides: a opposite A, b opposite B, c hypotenuse.
    Provide any two independent pieces among sides and acute angles
    (except two angles alone — that only scales by similarity).
    """
    # Normalize: if one acute angle given, derive the other.
    if angle_a_deg is not None and angle_b_deg is not None:
        if abs((angle_a_deg + angle_b_deg) - 90.0) > 1e-9:
            raise ValueError("acute angles A and B must sum to 90 degrees")
    elif angle_a_deg is not None:
        if not (0.0 < angle_a_deg < 90.0):
            raise ValueError("angle A must be between 0 and 90 exclusive")
        angle_b_deg = 90.0 - angle_a_deg
    elif angle_b_deg is not None:
        if not (0.0 < angle_b_deg < 90.0):
            raise ValueError("angle B must be between 0 and 90 exclusive")
        angle_a_deg = 90.0 - angle_b_deg

    # Side validation
    for name, val in (("a", a), ("b", b), ("c", c)):
        if val is not None and val <= 0:
            raise ValueError(f"side {name} must be positive")

    # Solve from known pieces
    if a is not None and b is not None:
        c = math.hypot(a, b)
        angle_a_deg = math.degrees(math.atan2(a, b))
        angle_b_deg = 90.0 - angle_a_deg
    elif a is not None and c is not None:
        if a >= c:
            raise ValueError("side a must be less than hypotenuse c")
        b = math.sqrt(c * c - a * a)
        angle_a_deg = math.degrees(math.asin(a / c))
        angle_b_deg = 90.0 - angle_a_deg
    elif b is not None and c is not None:
        if b >= c:
            raise ValueError("side b must be less than hypotenuse c")
        a = math.sqrt(c * c - b * b)
        angle_b_deg = math.degrees(math.asin(b / c))
        angle_a_deg = 90.0 - angle_b_deg
    elif a is not None and angle_a_deg is not None:
        rad = math.radians(angle_a_deg)
        c = a / math.sin(rad)
        b = a / math.tan(rad)
        angle_b_deg = 90.0 - angle_a_deg
    elif a is not None and angle_b_deg is not None:
        rad_b = math.radians(angle_b_deg)
        # angle A = 90 - B; cos(B) = a/c => c = a/cos(B); b = a*tan(B)
        c = a / math.cos(rad_b)
        b = a * math.tan(rad_b)
        angle_a_deg = 90.0 - angle_b_deg
    elif b is not None and angle_b_deg is not None:
        rad = math.radians(angle_b_deg)
        c = b / math.sin(rad)
        a = b / math.tan(rad)
        angle_a_deg = 90.0 - angle_b_deg
    elif b is not None and angle_a_deg is not None:
        rad_a = math.radians(angle_a_deg)
        c = b / math.cos(rad_a)
        a = b * math.tan(rad_a)
        angle_b_deg = 90.0 - angle_a_deg
    elif c is not None and angle_a_deg is not None:
        rad = math.radians(angle_a_deg)
        a = c * math.sin(rad)
        b = c * math.cos(rad)
        angle_b_deg = 90.0 - angle_a_deg
    elif c is not None and angle_b_deg is not None:
        rad = math.radians(angle_b_deg)
        b = c * math.sin(rad)
        a = c * math.cos(rad)
        angle_a_deg = 90.0 - angle_b_deg
    else:
        raise ValueError(
            "need two independent inputs among a, b, c, angle-a, angle-b "
            "(two angles alone are not enough)"
        )

    assert a is not None and b is not None and c is not None
    assert angle_a_deg is not None and angle_b_deg is not None
    return {
        "a": a,
        "b": b,
        "c": c,
        "angle_a_deg": angle_a_deg,
        "angle_b_deg": angle_b_deg,
        "angle_c_deg": 90.0,
    }


def polar_to_cartesian(r: float, angle_deg: float) -> Tuple[float, float]:
    """Convert polar (r, angle from +X, degrees CCW) to cartesian (x, y)."""
    if r < 0:
        raise ValueError("radius r must be non-negative")
    rad = math.radians(angle_deg)
    return r * math.cos(rad), r * math.sin(rad)


def cartesian_to_polar(x: float, y: float) -> Tuple[float, float]:
    """Convert cartesian (x, y) to polar (r, angle_deg from +X, CCW)."""
    r = math.hypot(x, y)
    angle_deg = math.degrees(math.atan2(y, x))
    return r, angle_deg


def bolt_circle(
    pcd: float,
    holes: int,
    start_angle_deg: float = 0.0,
    center_x: float = 0.0,
    center_y: float = 0.0,
) -> List[Tuple[int, float, float, float]]:
    """
    Bolt-circle hole coordinates.

    PCD = pitch circle diameter. Holes are equally spaced.
    start_angle_deg is the angle of hole 1 from +X, degrees CCW.
    Returns list of (index, angle_deg, x, y), 1-based index.
    """
    if pcd <= 0:
        raise ValueError("PCD must be positive")
    if holes < 1:
        raise ValueError("holes must be a positive integer")
    radius = pcd / 2.0
    step = 360.0 / holes
    out: List[Tuple[int, float, float, float]] = []
    for i in range(holes):
        ang = start_angle_deg + i * step
        # Normalize display angle to (-180, 180] for readability
        ang_norm = (ang + 180.0) % 360.0 - 180.0
        x, y = polar_to_cartesian(radius, ang)
        out.append((i + 1, ang_norm, center_x + x, center_y + y))
    return out


def _fmt(x: float) -> str:
    return f"{x:.6g}"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="shop-trig-calc",
        description="Shop geometry: right triangle, polar/cartesian, bolt circle.",
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    tri = sub.add_parser("triangle", help="Solve a right triangle (right angle at C)")
    tri.add_argument("--a", type=float, help="Side a (opposite angle A)")
    tri.add_argument("--b", type=float, help="Side b (opposite angle B)")
    tri.add_argument("--c", type=float, help="Hypotenuse c")
    tri.add_argument("--angle-a", type=float, dest="angle_a", help="Angle A in degrees")
    tri.add_argument("--angle-b", type=float, dest="angle_b", help="Angle B in degrees")

    polar = sub.add_parser("polar", help="Polar -> cartesian")
    polar.add_argument("--r", type=float, required=True, help="Radius")
    polar.add_argument(
        "--angle", type=float, required=True, help="Angle from +X, degrees CCW"
    )

    cart = sub.add_parser("cartesian", help="Cartesian -> polar")
    cart.add_argument("--x", type=float, required=True)
    cart.add_argument("--y", type=float, required=True)

    bc = sub.add_parser("bolt-circle", help="Bolt-circle hole XY coordinates")
    bc.add_argument("--pcd", type=float, required=True, help="Pitch circle diameter")
    bc.add_argument("--holes", type=int, required=True, help="Number of holes")
    bc.add_argument(
        "--start-angle",
        type=float,
        default=0.0,
        dest="start_angle",
        help="Angle of hole 1 from +X, degrees CCW (default 0)",
    )
    bc.add_argument("--cx", type=float, default=0.0, help="Center X (default 0)")
    bc.add_argument("--cy", type=float, default=0.0, help="Center Y (default 0)")

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.cmd == "triangle":
            given = sum(
                x is not None
                for x in (args.a, args.b, args.c, args.angle_a, args.angle_b)
            )
            if given < 2:
                parser.error("triangle: provide at least two of --a --b --c --angle-a --angle-b")
            result = solve_right_triangle(
                a=args.a,
                b=args.b,
                c=args.c,
                angle_a_deg=args.angle_a,
                angle_b_deg=args.angle_b,
            )
            print(f"a = {_fmt(result['a'])}")
            print(f"b = {_fmt(result['b'])}")
            print(f"c = {_fmt(result['c'])}")
            print(f"angle A = {_fmt(result['angle_a_deg'])} deg")
            print(f"angle B = {_fmt(result['angle_b_deg'])} deg")
            print(f"angle C = {_fmt(result['angle_c_deg'])} deg")

        elif args.cmd == "polar":
            x, y = polar_to_cartesian(args.r, args.angle)
            print(f"x = {_fmt(x)}")
            print(f"y = {_fmt(y)}")

        elif args.cmd == "cartesian":
            r, ang = cartesian_to_polar(args.x, args.y)
            print(f"r = {_fmt(r)}")
            print(f"angle = {_fmt(ang)} deg")

        elif args.cmd == "bolt-circle":
            holes = bolt_circle(
                args.pcd, args.holes, args.start_angle, args.cx, args.cy
            )
            print(f"# PCD={_fmt(args.pcd)} holes={args.holes} "
                  f"start={_fmt(args.start_angle)} deg center=({_fmt(args.cx)},{_fmt(args.cy)})")
            print("# index  angle_deg  x  y")
            for idx, ang, x, y in holes:
                print(f"{idx}  {_fmt(ang)}  {_fmt(x)}  {_fmt(y)}")

    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
