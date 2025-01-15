import math
import random

import pytest

from caudal import (ALIAS, BASE, CIFRAS, ESCALA, UNIDADES, analiza, canon,
                    convierte, factor, formatea, mejor, suma, tabla)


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


def test_convierte_entre_unidades():
    assert math.isclose(convierte(1, "l/min", "gpm"), 0.2641720523581484)
    assert math.isclose(convierte(2.5, "l/min", "m3/s"), 4.166666666666667e-05)
    assert convierte(0.0, "l/min", "gpm") == 0.0


def test_convertir_a_la_misma_unidad_no_toca_el_numero():
    rnd = random.Random(1)
    for unidad in sorted(UNIDADES):
        for _ in range(20):
            x = rnd.uniform(-1000.0, 1000.0)
            assert math.isclose(convierte(x, unidad, unidad), x)


def test_ir_y_volver_devuelve_lo_de_antes():
    rnd = random.Random(2)
    todas = sorted(UNIDADES)
    for _ in range(400):
        a, b = rnd.choice(todas), rnd.choice(todas)
        x = rnd.uniform(-10000.0, 10000.0)
        ida = convierte(x, a, b)
        assert math.isclose(convierte(ida, b, a), x, rel_tol=1e-09)


def test_convertir_en_dos_pasos_es_como_en_uno():
    rnd = random.Random(3)
    todas = sorted(UNIDADES)
    for _ in range(400):
        a, b, c = [rnd.choice(todas) for _ in range(3)]
        x = rnd.uniform(0.1, 1000.0)
        doble = convierte(convierte(x, a, b), b, c)
        assert math.isclose(doble, convierte(x, a, c), rel_tol=1e-09)


def test_convierte_con_numeros_que_no_lo_son():
    for malo in [float("nan"), float("inf"), float("-inf")]:
        with pytest.raises(ValueError):
            convierte(malo, BASE, BASE)


def test_analiza_lo_que_se_escribe_a_mano():
    assert analiza("1 l/min") == (1.0, "l/min")
    assert analiza("  2,5 GPM") == (2.5, "gpm")
    assert analiza("-3l/min") == (-3.0, "l/min")


def test_analiza_lo_que_no_es_una_cantidad():
    malos = ["", "   ", "m3/s", "12", "12 m3/s m3/s", "doce m3/s",
             "1e3 m3/s", "metro 12"]
    for malo in malos:
        with pytest.raises(ValueError):
            analiza(malo)


def test_analiza_todas_las_unidades_de_la_tabla():
    rnd = random.Random(4)
    for unidad in sorted(UNIDADES):
        x = round(rnd.uniform(-500.0, 500.0), 3)
        leido = analiza(str(x) + " " + unidad)
        assert leido[1] == unidad
        assert math.isclose(leido[0], x)
        assert analiza(str(x) + unidad) == leido
        assert analiza(" " + str(x) + "  " + unidad.upper() + " ") == leido


def test_analiza_la_coma_igual_que_el_punto():
    assert analiza("2,5 m3/s") == analiza("2.5 m3/s")
    assert analiza("+2,5 m3/s") == (2.5, "m3/s")
    assert analiza("-0,25 m3/s") == (-0.25, "m3/s")


def test_formatea_sin_ceros_de_adorno():
    assert formatea(2.5, "l/min") == "2.5 l/min"
    assert formatea(1.23456789, "l/min", 3) == "1.235 l/min"
    assert formatea(0.0, BASE) == "0 m3/s"
    assert formatea(-0.0000001, BASE, 2) == "0 m3/s"


def test_formatea_redondea_a_las_cifras_que_le_pidas():
    assert formatea(1.5, "l/min", 0) == "2 l/min"
    assert formatea(1.5, "l/min", 1) == "1.5 l/min"
    assert formatea(1.5, "l/min", 4) == "1.5 l/min"


def test_lo_que_formatea_se_puede_volver_a_leer():
    rnd = random.Random(5)
    for _ in range(300):
        unidad = rnd.choice(sorted(UNIDADES))
        x = round(rnd.uniform(-500.0, 500.0), 4)
        cantidad, clave = analiza(formatea(x, unidad, CIFRAS))
        assert clave == unidad
        assert math.isclose(cantidad, x, abs_tol=1e-06)


def test_formatea_con_cifras_negativas():
    with pytest.raises(ValueError):
        formatea(1.0, BASE, -1)


def test_mejor_sube_de_unidad_cuando_toca():
    valor, clave = mejor(4.166666666666667e-05, BASE)
    assert clave == "l/min"
    assert math.isclose(valor, 2.5)
    valor, clave = mejor(3.0, BASE)
    assert clave == "m3/s"
    assert math.isclose(valor, 3.0)


def test_mejor_se_para_en_cada_escalon_de_la_escala():
    for paso in ESCALA:
        valor, clave = mejor(UNIDADES[paso], BASE)
        assert clave == paso
        assert math.isclose(valor, 1.0)


def test_mejor_con_el_cero_se_queda_abajo():
    valor, clave = mejor(0.0, BASE)
    assert clave == ESCALA[0]
    assert valor == 0.0
    assert mejor(-0.0, "l/min")[1] == ESCALA[0]


def test_mejor_no_cambia_la_cantidad():
    rnd = random.Random(6)
    for _ in range(300):
        x = rnd.uniform(1e-06, 1e+09)
        valor, clave = mejor(x, BASE)
        assert math.isclose(convierte(valor, clave, BASE), x, rel_tol=1e-09)
        if clave != ESCALA[0]:
            assert abs(valor) >= 1.0


def test_tabla_da_la_escala_entera():
    salida = tabla(1.0, BASE)
    assert sorted(salida) == sorted(ESCALA)
    assert math.isclose(salida["l/h"], 3600000.0000000005)
    assert math.isclose(salida["l/min"], 60000.0)


def test_tabla_con_las_unidades_que_le_pidas():
    salida = tabla(1.0, BASE, ["m3/h", "l/s"])
    assert sorted(salida) == ["l/s", "m3/h"]
    assert math.isclose(salida["l/s"], 1000.0)
    assert tabla(1.0, BASE, []) == {}


def test_tabla_junta_las_formas_de_escribir_lo_mismo():
    salida = tabla(1.0, BASE, ["l/min", "L/MIN", " l/min "])
    assert list(salida) == ["l/min"]


def test_todo_lo_de_la_tabla_es_la_misma_cantidad():
    rnd = random.Random(7)
    todas = sorted(UNIDADES)
    for _ in range(200):
        x = rnd.uniform(0.1, 1000.0)
        unidad = rnd.choice(todas)
        for clave, valor in tabla(x, unidad, todas).items():
            assert math.isclose(convierte(valor, clave, unidad), x,
                                rel_tol=1e-09)


def test_suma_cantidades_escritas():
    total, clave = suma(["2 l/min", "500 m3/s"])
    assert clave == "l/min"
    assert math.isclose(total, 30000002.0)


def test_suma_a_la_unidad_que_le_pidas():
    total, clave = suma(["2 l/min", "500 m3/s"], "m3/s")
    assert clave == "m3/s"
    assert math.isclose(total, 500.0000333333333)


def test_suma_de_nada_es_cero_en_la_base():
    assert suma([]) == (0.0, BASE)
    assert suma([], "l/min") == (0.0, "l/min")


def test_sumar_de_golpe_es_como_sumar_por_partes():
    rnd = random.Random(8)
    todas = sorted(UNIDADES)
    for _ in range(200):
        textos = [str(round(rnd.uniform(1.0, 100.0), 2)) + " "
                  + rnd.choice(todas) for _ in range(5)]
        total, clave = suma(textos, BASE)
        aparte = sum(suma([t], BASE)[0] for t in textos)
        assert clave == BASE
        assert math.isclose(total, aparte, rel_tol=1e-09)
