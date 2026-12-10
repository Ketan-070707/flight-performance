"""Steady, level-flight performance for a simplified parabolic drag polar (SI)."""
from dataclasses import dataclass
import argparse
import csv
import math
from pathlib import Path


@dataclass(frozen=True)
class Aircraft:
    mass: float = 1200.0
    area: float = 16.2
    cd0: float = 0.028
    aspect_ratio: float = 7.3
    efficiency: float = 0.8
    cl_max: float = 1.5

    def __post_init__(self):
        if not all(math.isfinite(x) and x > 0 for x in vars(self).values()):
            raise ValueError('All aircraft parameters must be finite and positive')
        if self.efficiency > 1:
            raise ValueError('Efficiency must not exceed 1')

    @property
    def k(self):
        return 1 / (math.pi * self.aspect_ratio * self.efficiency)


def stall_speed(a: Aircraft, density=1.225):
    if not math.isfinite(density) or density <= 0:
        raise ValueError('Density must be finite and positive')
    return math.sqrt(2 * a.mass * 9.80665 / (density * a.area * a.cl_max))


def performance(a: Aircraft, speed: float, density=1.225):
    if not math.isfinite(speed) or speed <= 0:
        raise ValueError('Speed must be finite and positive')
    vs = stall_speed(a, density)
    q = 0.5 * density * speed**2
    cl = a.mass * 9.80665 / (q * a.area)
    cd = a.cd0 + a.k * cl**2
    drag = q * a.area * cd
    return {'speed_m_s': speed, 'cl': cl, 'cd': cd, 'drag_n': drag,
            'power_w': drag * speed, 'lift_to_drag': cl / cd,
            'above_stall': speed >= vs}


def optimum_speeds(a: Aircraft, density=1.225):
    vs = stall_speed(a, density)
    scale = 2 * a.mass * 9.80665 / (density * a.area)
    cl_best_glide = math.sqrt(a.cd0 / a.k)
    cl_min_power = math.sqrt(3 * a.cd0 / a.k)
    return {'stall_m_s': vs,
            'min_drag_m_s': max(vs, math.sqrt(scale / cl_best_glide)),
            'min_power_m_s': max(vs, math.sqrt(scale / cl_min_power))}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mass', type=float, default=1200)
    p.add_argument('--area', type=float, default=16.2)
    p.add_argument('--cd0', type=float, default=0.028)
    p.add_argument('--aspect-ratio', type=float, default=7.3)
    p.add_argument('--efficiency', type=float, default=0.8)
    p.add_argument('--cl-max', type=float, default=1.5)
    p.add_argument('--density', type=float, default=1.225)
    p.add_argument('--start', type=float, default=25)
    p.add_argument('--stop', type=float, default=80)
    p.add_argument('--samples', type=int, default=12)
    p.add_argument('--csv', type=Path)
    args = p.parse_args()
    if not (math.isfinite(args.start) and math.isfinite(args.stop) and 0 < args.start < args.stop and 2 <= args.samples <= 10000):
        p.error('Require 0 < start < stop and 2 to 10000 samples')
    try:
        a = Aircraft(args.mass, args.area, args.cd0, args.aspect_ratio, args.efficiency, args.cl_max)
        opts = optimum_speeds(a, args.density)
        rows = [performance(a, args.start + i*(args.stop-args.start)/(args.samples-1), args.density) for i in range(args.samples)]
    except ValueError as exc:
        p.error(str(exc))
    for key, value in opts.items():
        print(f'{key}: {value:.2f}')
    print(f"{'V (m/s)':>9} {'Drag (N)':>10} {'Power (kW)':>12} {'L/D':>8}  State")
    for r in rows:
        print(f"{r['speed_m_s']:9.2f} {r['drag_n']:10.1f} {r['power_w']/1000:12.2f} {r['lift_to_drag']:8.2f}  {'OK' if r['above_stall'] else 'BELOW STALL'}")
    if args.csv:
        with args.csv.open('w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


if __name__ == '__main__':
    main()
