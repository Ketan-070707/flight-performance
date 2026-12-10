# Flight Performance Toolkit

An educational Python project exploring steady, level-flight performance using a simplified parabolic drag polar.

## Run

Python 3.10+; no external dependencies.

```bash
python flight.py
python flight.py --mass 1350 --start 30 --stop 90 --samples 25 --csv results.csv
python -m unittest discover -s tests -v
```

The CLI reports stall speed, minimum-drag speed, minimum-power speed, drag, required aerodynamic power and lift-to-drag ratio. All quantities use SI units.

## Model

- Dynamic pressure: q = rho V² / 2
- Level flight: L = mg; CL = mg / (q S)
- Drag polar: CD = CD0 + k CL², where k = 1 / (pi e AR)
- Drag: D = q S CD; power: P = D V
- Stall speed: sqrt(2mg / (rho S CLmax))

Minimum drag occurs at CL = sqrt(CD0/k); minimum aerodynamic power at CL = sqrt(3 CD0/k). Optimum speeds are constrained by stall speed.

## Limitations and development

This is an educational steady-state model, not an approved aircraft performance tool. Default parameters are illustrative. Below-stall values are extrapolations. Propulsive efficiency, compressibility and weather are not modeled.

This starter implementation was generated with AI assistance for a student portfolio. Future work: derive the equations, compare published aircraft data and add drag and power plots.
