"""Ejecuta notebooks de py501 sin GOOGLE_API_KEY, con un modelo falso inyectado en memoria.

No modifica los .ipynb del repositorio. Pensado para el job `validar` de la CI
cuando PY501_FAKE_LLM=1.

La celda de preparación no lanza RuntimeError si MODELO no empieza por
«google_genai» (por eso se exporta MODELO=simulado). A continuación el
runner inserta, solo en memoria, una celda que sustituye MODELO por un
GenericFakeChatModel (la misma familia que tests/test_skills.py y las
demostraciones con modelo_falso() del notebook 13), parchea
init_chat_model y, para el almacén semántico del 11, init_embeddings
con FakeEmbeddings(size=3072).

Uso:
  PY501_FAKE_LLM=1 python tests/ejecutar_con_modelo_falso.py
  PY501_FAKE_LLM=1 python tests/ejecutar_con_modelo_falso.py 13_agent_skills.ipynb
"""

from __future__ import annotations

import os
import sys
import traceback

import nbformat
from nbclient import NotebookClient

# Lista de notebooks que esta CI ejecuta con el modelo falso. Se excluyen,
# con su motivo (comprobado el 29-nov-2026 sobre la serie de IA + docente):
#   03 y su solución — comparan MODELO.startswith("google_genai:"), leen
#     usage_metadata y parsean JSON; el falso no los reproduce.
#   06 y su solución — with_structured_output (.puntajes) no está simulado.
#   08 y su solución — el falso no dispara la aprobación humana (__interrupt__).
#   09 y su solución — salida estructurada (.tipo) e historial del grafo.
#   16 (no tiene solución) — salida estructurada (.tipo), igual que el 09.
#   04, 11 y 13 del alumno (no las soluciones) — Experto docente añadió
#     esqueletos con huecos y celdas de autocomprobación (I2 e I3). Esas
#     celdas deben fallar hasta que el alumno complete el ejercicio; la
#     CI no las ejecuta. Las soluciones de esos tres sí entran en la lista.
NOTEBOOKS_CON_MODELO_FALSO = [
    "00_claves_de_api_y_secretos.ipynb",
    "01_bienvenida_y_entorno.ipynb",
    "02_que_es_un_agente.ipynb",
    "05_herramientas_y_contexto.ipynb",
    "07_mcp.ipynb",
    "10_patrones_multiagente.ipynb",
    "12_deep_agents.ipynb",
    "14_evaluacion_y_observabilidad.ipynb",
    "15_seguridad_costos_y_despliegue.ipynb",
    "soluciones/02_que_es_un_agente_soluciones.ipynb",
    "soluciones/04_primer_agente_con_create_agent_soluciones.ipynb",
    "soluciones/05_herramientas_y_contexto_soluciones.ipynb",
    "soluciones/07_mcp_soluciones.ipynb",
    "soluciones/10_patrones_multiagente_soluciones.ipynb",
    "soluciones/11_memoria_de_largo_plazo_soluciones.ipynb",
    "soluciones/12_deep_agents_soluciones.ipynb",
    "soluciones/13_agent_skills_soluciones.ipynb",
    "soluciones/14_evaluacion_y_observabilidad_soluciones.ipynb",
    "soluciones/15_seguridad_costos_y_despliegue_soluciones.ipynb",
]

INJECT = r'''
# Celda inyectada por la CI (no forma parte del material del alumno).
if os.environ.get("PY501_FAKE_LLM") == "1" or (isinstance(MODELO, str) and MODELO == "simulado"):
    from itertools import repeat as _repeat
    from langchain_core.language_models.fake_chat_models import GenericFakeChatModel as _G
    from langchain_core.messages import AIMessage as _AI

    class _Simulado(_G):
        def bind_tools(self, tools, **kwargs):
            return self

        def with_structured_output(self, schema, **kwargs):
            return self

    MODELO = _Simulado(messages=_repeat(_AI("Respuesta simulada (PY501_FAKE_LLM).")))
    try:
        import langchain.chat_models as _chat_models
        _chat_models.init_chat_model = lambda *a, **k: MODELO
    except Exception:
        pass
    # El 11 (soluciones) llama init_embeddings(EMBEDDINGS) para el almacén semántico.
    try:
        from langchain_core.embeddings.fake import FakeEmbeddings as _FE
        EMBEDDINGS = _FE(size=3072)
        import langchain.embeddings as _emb
        _emb.init_embeddings = lambda *a, **k: EMBEDDINGS
    except Exception:
        pass
    print("[PY501_FAKE_LLM] MODELO sustituido por GenericFakeChatModel")
'''


def _preparar_entorno() -> None:
    for clave in (
        "GOOGLE_API_KEY",
        "GEMINI_API_KEY",
        "LANGSMITH_API_KEY",
        "OPENAI_API_KEY",
        "ANTHROPIC_API_KEY",
    ):
        os.environ.pop(clave, None)
    os.environ["LANGSMITH_TRACING"] = "false"
    os.environ["PY501_FAKE_LLM"] = "1"
    os.environ["MODELO"] = "simulado"


def ejecutar(ruta: str) -> None:
    nb = nbformat.read(ruta, as_version=4)
    for i, cell in enumerate(nb.cells):
        fuente = cell.source if isinstance(cell.source, str) else "".join(cell.source)
        if cell.cell_type == "code" and "MODELO = os.environ.get" in fuente:
            nb.cells.insert(i + 1, nbformat.v4.new_code_cell(INJECT))
            break
    # allow_errors=False detiene el cuaderno ante el primer error, salvo
    # en celdas con la etiqueta raises-exception (nbclient 0.11 lo respeta
    # si force_raise_errors permanece en False). Esa etiqueta la usará
    # Experto docente en las autocomprobaciones de ejercicios del alumno,
    # que deben fallar hasta que el alumno complete el código.
    NotebookClient(
        nb,
        timeout=300,
        kernel_name="python3",
        allow_errors=False,
        force_raise_errors=False,
        resources={"metadata": {"path": os.path.dirname(os.path.abspath(ruta)) or "."}},
    ).execute()
    print("[OK]", ruta)


def main(argv: list[str]) -> int:
    _preparar_entorno()
    rutas = argv[1:] or NOTEBOOKS_CON_MODELO_FALSO
    fallas = 0
    for ruta in rutas:
        try:
            ejecutar(ruta)
        except Exception as exc:  # noqa: BLE001
            fallas += 1
            print("[ERROR]", ruta, type(exc).__name__, str(exc)[:500], file=sys.stderr)
            traceback.print_exc()
    if fallas:
        print(f"[FALLO] {fallas} de {len(rutas)} notebooks", file=sys.stderr)
        return 1
    print(f"[OK] {len(rutas)} notebooks con modelo falso")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
