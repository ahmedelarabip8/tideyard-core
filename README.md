# tideyard-core

![tests](https://github.com/ahmedelarabip8/tideyard-core/actions/workflows/tests.yml/badge.svg)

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

## API

| funcion | que devuelve |
| --- | --- |
| `canon(unidad)` | el simbolo canonico de una unidad |
| `factor(unidad)` | cuantas unidades base vale |
| `convierte(cantidad, desde, hacia)` | la cantidad en otra unidad |
| `analiza(texto)` | la pareja (cantidad, unidad) de un texto |
| `formatea(cantidad, unidad, cifras=6)` | la cantidad escrita con su unidad |
| `mejor(cantidad, unidad)` | la cantidad en el escalon que mejor se lee |
| `tabla(cantidad, unidad, unidades=None)` | la cantidad en varias unidades |
| `suma(textos, hacia=None)` | el total de varias cantidades escritas |

## Medir

El banco de pruebas vive en `bench/` y se lanza como modulo, siempre desde la raiz del repo:

```
python -m bench.medir
```
