import pytest

from caudal import ALIAS, UNIDADES, canon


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
