"""Pruebas sin claves de API de las skills del taller (14_agent_skills).

Comprueban que cada skill de data/ cumple la especificación Agent Skills
(https://agentskills.io/specification), que SkillsMiddleware de deepagents la
descubre y la revela por niveles, y el programa incluido en la skill de gastos.
Usan un modelo falso: no llaman a ningún servicio.

Ejecución: python -m pytest -q tests
"""

import importlib.util
import os
import re
import string
import sys

import pytest
import yaml
from deepagents.backends import FilesystemBackend
from deepagents.middleware import FilesystemMiddleware, SkillsMiddleware
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call
from langchain.tools import tool
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(RAIZ, "data")
BIBLIOTECAS = [os.path.join(DATA, "skills")]
SKILLS = sorted(os.path.join(b, n) for b in BIBLIOTECAS for n in os.listdir(b)
                if os.path.isfile(os.path.join(b, n, "SKILL.md")))
CAMPOS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
PERMITIDOS = set(string.ascii_lowercase + string.digits + "-")


def separar(carpeta):
    with open(os.path.join(carpeta, "SKILL.md"), encoding="utf-8") as archivo:
        lineas = archivo.read().splitlines()
    assert lineas[0].strip() == "---", "SKILL.md debe empezar con '---'"
    fin = next(i for i, linea in enumerate(lineas[1:], start=1) if linea.strip() == "---")
    return yaml.safe_load("\n".join(lineas[1:fin])), "\n".join(lineas[fin + 1:])


def test_hay_skills():
    nombres = {os.path.basename(s) for s in SKILLS}
    assert {"comprobar-gastos-de-viaje", "redactar-ticket-de-soporte"} <= nombres


@pytest.mark.parametrize("carpeta", SKILLS, ids=os.path.basename)
def test_encabezado_cumple_la_especificacion(carpeta):
    encabezado, cuerpo = separar(carpeta)
    nombre = encabezado["name"]
    assert 1 <= len(nombre) <= 64
    assert not set(nombre) - PERMITIDOS
    assert not nombre.startswith("-") and not nombre.endswith("-") and "--" not in nombre
    assert nombre == os.path.basename(carpeta)
    assert 1 <= len(encabezado["description"].strip()) <= 1024
    if "compatibility" in encabezado:
        assert 1 <= len(str(encabezado["compatibility"]).strip()) <= 500
    assert set(encabezado) <= CAMPOS
    assert all(isinstance(k, str) and isinstance(v, str) for k, v in encabezado.get("metadata", {}).items())
    assert len(cuerpo.splitlines()) <= 500


@pytest.mark.parametrize("carpeta", SKILLS, ids=os.path.basename)
def test_enlaces_relativos_existen(carpeta):
    _, cuerpo = separar(carpeta)
    for destino in re.findall(r"\]\(([^)#]+)\)", cuerpo):
        if "://" not in destino:
            assert os.path.isfile(os.path.join(carpeta, destino)), destino


class ModeloFalso(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


def falso(*respuestas):
    return ModeloFalso(messages=iter(respuestas))


def llamar(herramienta, i, **args):
    return AIMessage("", tool_calls=[{"name": herramienta, "args": args, "id": f"c{i}"}])


@tool
def calcular_excedentes(tope_hospedaje: float) -> str:
    """Herramienta de prueba ligada a la skill de gastos."""
    return f"tope {tope_hospedaje}"


def agente_espiado(modelo, **invocacion):
    vistos = []

    @wrap_model_call
    def espiar(request, handler):
        vistos.append({"herramientas": {getattr(h, "name", "") for h in request.tools},
                       "sistema": request.system_message.text if request.system_message else ""})
        return handler(request)

    backend = FilesystemBackend(root_dir=DATA, virtual_mode=True)
    agente = create_agent(modelo, middleware=[
        FilesystemMiddleware(backend=backend, tools=["ls", "read_file"]),
        SkillsMiddleware(backend=backend, sources=["/skills/"], tools=[calcular_excedentes]),
        espiar,
    ])
    entrada = {"messages": [{"role": "user", "content": "Revisa mis gastos."}], **invocacion}
    return agente.invoke(entrada), vistos


def test_catalogo_sin_instrucciones():
    """Nivel 1: el mensaje de sistema lleva nombre y descripción, no el cuerpo."""
    _, vistos = agente_espiado(falso(AIMessage("fin")))
    sistema = vistos[0]["sistema"]
    for nombre in ("comprobar-gastos-de-viaje", "redactar-ticket-de-soporte"):
        assert nombre in sistema
    assert "## Pasos" not in sistema
    assert vistos[0]["herramientas"] == {"ls", "read_file"}


def test_herramienta_revelada_al_leer_la_skill():
    """Nivel 2: calcular_excedentes solo aparece después de leer el SKILL.md que la nombra."""
    r, vistos = agente_espiado(falso(
        llamar("read_file", 1, file_path="/skills/comprobar-gastos-de-viaje/SKILL.md", limit=1000),
        llamar("calcular_excedentes", 2, tope_hospedaje=2200),
        AIMessage("fin"),
    ))
    assert "calcular_excedentes" not in vistos[0]["herramientas"]
    assert "calcular_excedentes" in vistos[1]["herramientas"]
    assert "tope 2200" in [m.text for m in r["messages"] if m.type == "tool"][-1]


def test_skill_fijada():
    """pinned_skills agrega el cuerpo de la skill sin que el modelo la lea."""
    r, _ = agente_espiado(falso(AIMessage("fin")), pinned_skills=["redactar-ticket-de-soporte"])
    fijados = [m for m in r["messages"] if m.additional_kwargs.get("lc_source") == "pinned_skill"]
    assert len(fijados) == 1 and "Redactar un ticket de soporte" in fijados[0].text


def test_programa_calcular_excedentes():
    ruta = os.path.join(DATA, "skills", "comprobar-gastos-de-viaje", "scripts", "calcular_excedentes.py")
    especificacion = importlib.util.spec_from_file_location("calcular_excedentes", ruta)
    programa = importlib.util.module_from_spec(especificacion)
    sys.dont_write_bytecode = True   # no deja __pycache__ dentro de la carpeta de la skill
    especificacion.loader.exec_module(programa)
    resultado = programa.calcular_excedentes(
        [{"concepto": "hospedaje", "monto": 5000, "dias": 2},
         {"concepto": "alimentos", "monto": 1500, "dias": 2},
         {"concepto": "transporte", "monto": 250, "dias": 1}],
        {"hospedaje": 2200, "alimentos": 900})
    assert [(p["tope"], p["excedente"]) for p in resultado] == [(4400, 600), (1800, 0), (None, 0)]
    with pytest.raises(ValueError):
        programa.calcular_excedentes([{"concepto": "hospedaje", "monto": 100}], {})
    with pytest.raises(ValueError):
        programa.calcular_excedentes([{"concepto": "hospedaje", "monto": -1, "dias": 1}], {})
