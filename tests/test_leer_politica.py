"""Pruebas sin claves de API de la herramienta leer_politica de los notebooks.

Toman la celda que define listar_politicas y leer_politica en cada notebook
(y en sus soluciones), la ejecutan con POLITICAS apuntando a data/politicas y
comprueban que la herramienta lee las políticas existentes y rechaza nombres
que salen de la carpeta, como "../../README".

Ejecución: python -m pytest -q tests
"""

import glob
import json
import os

import pytest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POLITICAS = os.path.join(RAIZ, "data", "politicas")


def celdas_con_leer_politica():
    rutas = sorted(glob.glob(os.path.join(RAIZ, "*.ipynb")) + glob.glob(os.path.join(RAIZ, "soluciones", "*.ipynb")))
    for ruta in rutas:
        with open(ruta, encoding="utf-8") as archivo:
            cuaderno = json.load(archivo)
        for indice, celda in enumerate(cuaderno["cells"]):
            fuente = "".join(celda["source"])
            if celda["cell_type"] == "code" and "def leer_politica(" in fuente:
                yield pytest.param(fuente, id=f"{os.path.relpath(ruta, RAIZ)}[{indice}]")


CELDAS = list(celdas_con_leer_politica())


def herramienta(fuente):
    from langchain.tools import tool

    espacio = {"os": os, "POLITICAS": POLITICAS, "tool": tool}
    exec(compile(fuente, "<celda>", "exec"), espacio)
    return espacio["leer_politica"]


def test_hay_celdas():
    assert len(CELDAS) >= 11


@pytest.mark.parametrize("fuente", CELDAS)
def test_lee_una_politica_existente(fuente):
    texto = herramienta(fuente).invoke({"nombre": "vacaciones"})
    with open(os.path.join(POLITICAS, "vacaciones.md"), encoding="utf-8") as archivo:
        assert texto == archivo.read()


@pytest.mark.parametrize("fuente", CELDAS)
@pytest.mark.parametrize("nombre", ["../../README", "../../../etc/passwd", "../skills/comprobar-gastos-de-viaje/SKILL", "/etc/hostname", "viaticos"])
def test_rechaza_nombres_fuera_de_la_carpeta(fuente, nombre):
    assert herramienta(fuente).invoke({"nombre": nombre}).startswith("No existe la política")
