# tideyard-core

Caudales en litros por minuto, m3/h, galones por minuto y cfm.

## Uso

```python
from caudal import analiza, convierte, formatea, mejor, suma, tabla

convierte(1, "l/min", "gpm")          # 0.264172...
analiza("2,5 GPM")                    # (2.5, 'gpm')
formatea(1.23456789, "l/min", 3)      # '1.235 l/min'
mejor(4.166666666666667e-05, "m3/s")  # (2.5, 'l/min')
tabla(1, "m3/s", ["m3/h", "l/s"])     # {'l/s': 1000.0, 'm3/h': 3600.0}
suma(["2 l/min", "500 m3/s"])         # (30000002.0, 'l/min')
```

## Estructura

```
caudal.py  modulo principal
tests/     tests con pytest
docs/      notas de diseno
```
