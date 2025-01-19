"""Conversion de unidades de caudal."""

from __future__ import annotations

import math
import re

__all__ = ["analiza", "canon", "convierte", "factor", "formatea", "mejor",
           "suma", "tabla"]


UNIDADES = {
    "m3/s": 1.0,
    "m3/h": 0.0002777777777777778,
    "l/s": 0.001,
    "l/min": 1.6666666666666667e-05,
    "l/h": 2.7777777777777776e-07,
    "gpm": 6.30901964e-05,
    "cfm": 0.0004719474432,
    "cfs": 0.028316846592,
}

ALIAS = {
    "metroscubicosporsegundo": "m3/s",
    "m3h": "m3/h",
    "lps": "l/s",
    "litrosporsegundo": "l/s",
    "lpm": "l/min",
    "litrosporminuto": "l/min",
    "lph": "l/h",
    "galonesporminuto": "gpm",
    "ft3/min": "cfm",
    "ft3/s": "cfs",
}

NOMBRES = {
    "m3/s": "m3/s",
    "m3/h": "m3/h",
    "l/s": "l/s",
    "l/min": "l/min",
    "l/h": "l/h",
    "gpm": "gpm",
    "cfm": "cfm",
    "cfs": "cfs",
}

BASE = "m3/s"

ESCALA = ("l/h", "l/min", "l/s", "m3/s")

CIFRAS = 6

PATRON = re.compile(r"^\s*([+-]?\d+(?:[.,]\d+)?)\s*([^\s\d][^\s]*)\s*$")


def canon(unidad) -> str:
    """El simbolo canonico de una unidad escrita de cualquier forma."""
    if not isinstance(unidad, str):
        raise ValueError("la unidad se escribe con letras")
    clave = unidad.strip().lower().replace(" ", "")
    clave = ALIAS.get(clave, clave)
    if clave not in UNIDADES:
        raise ValueError("no conozco la unidad %r" % unidad)
    return clave


def factor(unidad) -> float:
    """Cuantas unidades base vale una unidad."""
    return UNIDADES[canon(unidad)]


def convierte(cantidad, desde, hacia) -> float:
    """Pasa una cantidad de una unidad a otra."""
    if not math.isfinite(cantidad):
        raise ValueError("la cantidad tiene que ser un numero de verdad")
    return cantidad * factor(desde) / factor(hacia)


def analiza(texto) -> tuple:
    """Lee "12 m3/s" y devuelve la pareja (12.0, "m3/s")."""
    trozo = PATRON.match(texto)
    if trozo is None:
        raise ValueError("no entiendo la cantidad %r" % texto)
    return (float(trozo.group(1).replace(",", ".")), canon(trozo.group(2)))


def formatea(cantidad, unidad, cifras=CIFRAS) -> str:
    """La cantidad con su unidad, sin ceros de adorno detras."""
    if cifras < 0:
        raise ValueError("las cifras no pueden ser negativas")
    clave = canon(unidad)
    texto = ("%." + str(cifras) + "f") % cantidad
    if "." in texto:
        texto = texto.rstrip("0").rstrip(".")
    if texto in ("", "-", "-0"):
        texto = "0"
    return texto + " " + NOMBRES[clave]


def mejor(cantidad, unidad) -> tuple:
    """La misma cantidad en el escalon de ESCALA que mejor se lee."""
    en_base = cantidad * factor(unidad)
    elegida = ESCALA[0]
    for paso in ESCALA:
        if abs(en_base) >= UNIDADES[paso]:
            elegida = paso
    return (en_base / UNIDADES[elegida], elegida)


def tabla(cantidad, unidad, unidades=None) -> dict:
    """La misma cantidad escrita en varias unidades a la vez."""
    if unidades is None:
        destinos = list(ESCALA)
    else:
        destinos = [canon(u) for u in unidades]
    en_base = cantidad * factor(unidad)
    return {u: en_base / UNIDADES[u] for u in destinos}


def suma(textos, hacia=None) -> tuple:
    """Suma cantidades escritas y devuelve (total, unidad)."""
    partes = [analiza(t) for t in textos]
    if hacia is not None:
        destino = canon(hacia)
    elif partes:
        destino = partes[0][1]
    else:
        destino = BASE
    total = 0.0
    for cantidad, unidad in partes:
        total += cantidad * UNIDADES[unidad] / UNIDADES[destino]
    return (total, destino)
