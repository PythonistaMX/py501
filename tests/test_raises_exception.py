"""El ejecutor de la CI no debe detener un cuaderno en una celda etiquetada.

Las autocomprobaciones de ejercicios del alumno fallan a propósito hasta
que el alumno escribe la solución. Experto docente marca esas celdas con
la etiqueta raises-exception. nbclient respeta esa etiqueta si
allow_errors es False y force_raise_errors es False; esta prueba cubre
ese contrato, sin ejecutar un kernel.
"""

from __future__ import annotations

import asyncio

import nbformat
import pytest
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError


def _cliente_y_celda(etiquetas: list[str] | None) -> tuple[NotebookClient, object]:
    celda = nbformat.v4.new_code_cell("raise RuntimeError('esperado')")
    if etiquetas:
        celda.metadata["tags"] = etiquetas
    cuaderno = nbformat.v4.new_notebook(cells=[celda])
    cliente = NotebookClient(
        cuaderno,
        allow_errors=False,
        force_raise_errors=False,
        kernel_name="python3",
    )
    return cliente, celda


def _respuesta_de_error() -> dict:
    return {
        "content": {
            "status": "error",
            "ename": "RuntimeError",
            "evalue": "esperado",
            "traceback": [],
        }
    }


def test_con_raises_exception_no_lanza() -> None:
    cliente, celda = _cliente_y_celda(["raises-exception"])
    asyncio.run(cliente._check_raise_for_error(celda, 0, _respuesta_de_error()))


def test_sin_etiqueta_lanza_cell_execution_error() -> None:
    cliente, celda = _cliente_y_celda([])
    with pytest.raises(CellExecutionError):
        asyncio.run(cliente._check_raise_for_error(celda, 0, _respuesta_de_error()))


def test_force_raise_errors_ignora_la_etiqueta() -> None:
    cliente, celda = _cliente_y_celda(["raises-exception"])
    cliente.force_raise_errors = True
    with pytest.raises(CellExecutionError):
        asyncio.run(cliente._check_raise_for_error(celda, 0, _respuesta_de_error()))
