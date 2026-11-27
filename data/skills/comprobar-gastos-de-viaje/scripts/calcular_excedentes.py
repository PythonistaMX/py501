"""Calcula el tope y el excedente de cada partida de una relación de gastos de viaje.

Uso como programa:
    python calcular_excedentes.py partidas.json

partidas.json es una lista de objetos con las claves concepto, monto y dias.
Los topes diarios se pasan como objeto en la clave "topes" del mismo archivo:
    {"topes": {"hospedaje": 2200, "alimentos": 900}, "partidas": [...]}
"""

import json
import sys


def calcular_excedentes(partidas: list[dict], topes: dict[str, float]) -> list[dict]:
    """Devuelve una copia de cada partida con las claves tope y excedente.

    Args:
        partidas: lista de diccionarios con concepto, monto y dias.
        topes: tope diario por concepto; un concepto sin tope no tiene límite diario.

    Raises:
        ValueError: si una partida no tiene concepto, monto o dias, o si un valor es negativo.
    """
    resultado = []
    for i, partida in enumerate(partidas, start=1):
        faltantes = [clave for clave in ("concepto", "monto", "dias") if clave not in partida]
        if faltantes:
            raise ValueError(f"La partida {i} no tiene: {', '.join(faltantes)}.")
        monto, dias = float(partida["monto"]), int(partida["dias"])
        if monto < 0 or dias < 1:
            raise ValueError(f"La partida {i} tiene un monto negativo o menos de un día.")
        tope_diario = topes.get(partida["concepto"])
        tope = None if tope_diario is None else round(tope_diario * dias, 2)
        excedente = 0.0 if tope is None else round(max(0.0, monto - tope), 2)
        resultado.append({**partida, "tope": tope, "excedente": excedente})
    return resultado


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as archivo:
        datos = json.load(archivo)
    print(json.dumps(calcular_excedentes(datos["partidas"], datos["topes"]), ensure_ascii=False, indent=2))
