import math

import pytest

from caudal import ALIAS, BASE, ESCALA, UNIDADES, canon, factor


def test_canon_de_los_simbolos_y_de_los_nombres():
    assert canon("m3/s") == "m3/s"
    assert canon("  L/MIN ") == "l/min"
    assert canon("metroscubicosporsegundo") == "m3/s"
    assert canon("m3h") == "m3/h"


def test_canon_no_se_inventa_unidades():
    for malo in ["", "   ", "metro", "grado"]:
        with pytest.raises(ValueError):
            canon(malo)


def test_canon_deja_quietas_las_claves_de_la_tabla():
    for unidad in UNIDADES:
        assert canon(unidad) == unidad
        assert canon(unidad.upper()) == unidad
        assert canon(" " + unidad + " ") == unidad
    for escrito, clave in ALIAS.items():
        assert canon(escrito) == clave
        assert clave in UNIDADES


def test_canon_con_algo_que_no_es_texto():
    for malo in [None, 5, 2.5, ["m3/s"], ("m3/s",)]:
        with pytest.raises(ValueError):
            canon(malo)


def test_el_factor_de_la_unidad_base_es_uno():
    assert factor(BASE) == 1.0
    assert factor(BASE.upper()) == 1.0


def test_factores_conocidos():
    assert factor("l/min") == 1.6666666666666667e-05
    assert factor("m3/s") == 1.0
    assert math.isclose(factor("gpm"), 6.30901964e-05)
    assert factor("metroscubicosporsegundo") == factor("m3/s")


def test_la_escala_va_de_menor_a_mayor():
    factores = [factor(u) for u in ESCALA]
    assert factores == sorted(factores)
    assert len(set(factores)) == len(factores)
    assert all(u in UNIDADES for u in ESCALA)
