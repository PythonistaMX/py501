# Aplicaciones Agénticas con LangChain (Py501)

[![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Codespaces](https://img.shields.io/badge/GitHub-Codespaces-brightgreen?style=for-the-badge&logo=github&logoColor=white)](https://codespaces.new/PythonistaMX/py501)
[![License](https://img.shields.io/badge/License-CC--BY%204.0-blue.svg?style=for-the-badge)](LICENSE)
[![LangChain](https://img.shields.io/badge/Agentes-LangChain%201.5-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://docs.langchain.com/)
[![LangGraph](https://img.shields.io/badge/Runtime-LangGraph-1C3C3C?style=for-the-badge)](https://docs.langchain.com/oss/python/langgraph/overview)
[![Gemini](https://img.shields.io/badge/Modelo-Gemini-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev/)

Este repositorio contiene el material del taller **Py501 · Aplicaciones Agénticas con LangChain** de **Pythonista®**, impartido por José Luis Chiquete. El taller enseña a diseñar, controlar, evaluar y operar agentes de IA con el ecosistema *LangChain* 1.x: herramientas, RAG, MCP, *middleware*, *LangGraph*, memoria, *Deep Agents*, evaluación, seguridad y despliegue.

---

## 🗺️ Ruta de Aprendizaje

### Prerequisitos recomendados

Este taller asume *Python* intermedio: funciones, clases (incluidas las `dataclass`), anotaciones de tipos, diccionarios y consumo de APIs, además de saber ejecutar celdas en *Jupyter* y tener una cuenta de *GitHub*. La programación asíncrona (`async`/`await`) se explica en el taller cuando se necesita, en «*Model Context Protocol* (MCP) y comunicación entre agentes». Si necesitas construir esa base primero:

| Curso | Título | Repositorio |
| :--- | :--- | :--- |
| Py101 | Introducción a la Programación con Python | [PythonistaMX/py101](https://github.com/PythonistaMX/py101) |
| Py111 | Programación Orientada a Objetos con Python | [PythonistaMX/py111](https://github.com/PythonistaMX/py111) |

### Continuación de la ruta

Py501 abre la serie de IA Generativa, Agentes y AIOps:

| Curso | Título | Estado |
| :--- | :--- | :--- |
| **Py501** | Aplicaciones Agénticas con LangChain | ✅ Este taller |
| Py511 | RAG avanzado | Próximamente |
| Py521 | [IA Generativa en Entornos Locales](https://github.com/PythonistaMX/py521) | Disponible; no requiere Py501 |
| Py531 | Evaluación y xAI | Próximamente |
| Py541 | AIOps | Próximamente |
| Py551 | Análisis de Redes | Próximamente |

> **Nota:** Py521 no requiere Py501. Está dirigido a personas que no programan y explica por su cuenta lo que usa de *LangChain*, incluidas las cadenas con LCEL. Se puede tomar antes, después o sin Py501.

---

## 🚀 Acerca del taller

Un taller de **8 bloques de 2 horas** sobre *notebooks* de *Jupyter* que corren en **GitHub Codespaces**: cerca de 60% teoría y casos de diseño, 30% laboratorios guiados y 10% demo final. Al completarlo serás capaz de:

* **Decidir cuándo usar un agente:** niveles de autonomía, patrones de diseño y modos de falla.
* **Construir agentes con `create_agent`:** herramientas bien diseñadas, salida estructurada y *streaming*, con cualquier proveedor de modelos.
* **Conectar agentes a datos y sistemas:** RAG como herramienta y servidores MCP.
* **Controlar el ciclo del agente:** *middleware* de aprobación humana, redacción de datos personales y límites.
* **Diseñar flujos con *LangGraph*:** estado, ejecución durable, interrupciones y patrones multiagente.
* **Dar memoria a los agentes:** memoria por hilo y por usuario, y agentes profundos para tareas largas.
* **Empaquetar procedimientos como *Agent Skills*:** el formato abierto `SKILL.md`, revelación progresiva y herramientas que se revelan al leer una *skill*.
* **Llevar un agente a producción:** evaluación de respuesta y trayectoria, observabilidad, seguridad, costos y despliegue.

### 🤖 Modelo del taller: Gemini

**En este taller se usa *Gemini* de Google** como modelo por defecto (`google_genai:gemini-3.8-flash`) y para *embeddings* (`google_genai:gemini-embedding-001`). Todos los ejemplos, ejercicios y soluciones están escritos para esa configuración, y la única clave obligatoria es `GOOGLE_API_KEY`.

El código **no depende de Gemini**: *LangChain* usa la misma interfaz para cualquier proveedor y basta cambiar la cadena `"proveedor:modelo"` (el *notebook* `03` lo demuestra con *OpenAI* y *Anthropic*). Usamos un solo modelo para que todo el grupo vea el mismo comportamiento y compare resultados en igualdad de condiciones. Para cambiarlo en todo el taller, define las variables de entorno `MODELO` y `EMBEDDINGS`. El anexo opcional `03a` ejecuta un modelo local con *Ollama* y no usa ninguna clave.

A lo largo del taller se construye un mismo sistema: el **asistente de soporte interno** de *Andina Logística*, una empresa ficticia, que consulta políticas y gestiona tickets por MCP.

---

## 📅 Temario y Estructura

El taller consta de **8 bloques de 2 horas**, divididos en 10 módulos. Los *notebooks* se numeran por tema y cada bloque abarca uno o varios.

| Módulo | Temas | Notebooks |
| :--- | :--- | :--- |
| 1. Fundamentos | Claves de API de *Gemini* y *LangSmith* como secretos de *Codespaces*; qué es un agente, ciclo de razonar-actuar-observar, autonomía, patrones y modos de falla | «Claves de API y secretos de *GitHub Codespaces*»<br>«Bienvenida, reglas del taller y entorno de trabajo»<br>«¿Qué es un agente? El ciclo, la autonomía y los modos de falla» |
| 2. Ecosistema *LangChain* v1 | Paquetes, modelos intercambiables, cadenas con LCEL (plantillas, analizadores e interfaz `Runnable`), bloques de contenido, salida estructurada, `create_agent` | «El ecosistema *LangChain* v1: paquetes, modelos y salida estructurada»<br>«Laboratorio: primer agente con `create_agent`» |
| 3. Herramientas, contexto y RAG | Ingeniería de contexto, diseño de herramientas, fragmentación, *embeddings*, reordenamiento | «Diseño de herramientas e ingeniería de contexto»<br>«Laboratorio: RAG como herramienta» |
| 4. MCP | Clientes y servidores MCP, riesgos, comunicación entre agentes (A2A) | «*Model Context Protocol* (MCP) y comunicación entre agentes» |
| 5. *Middleware* | Aprobación humana, datos personales, límites, *middleware* propio | «*Middleware*: controlar el ciclo del agente» |
| 6. *LangGraph* | Estado, reductores, *checkpointers*, interrupciones, ejecución durable, supervisor y especialistas | «*LangGraph*: estado, grafos y ejecución durable»<br>«Patrones multiagente: supervisor, traspaso y comparación» |
| 7. Memoria y *Deep Agents* | Memoria de corto y largo plazo, *store*, planificación, archivos, subagentes, *harness*, permisos y *sandboxes*, `AGENTS.md`; formato *Agent Skills* (`SKILL.md`), validación, revelación progresiva propia y con `SkillsMiddleware` | «Memoria de corto y largo plazo»<br>«*Deep Agents*: planificación, archivos y subagentes»<br>«*Agent Skills*: procedimientos que el agente carga bajo demanda» |
| 8. Evaluación y observabilidad | Conjuntos de prueba, respuesta y trayectoria, LLM como juez, experimentos en *LangSmith* | «Evaluación y observabilidad de agentes» |
| 9. Seguridad, costos y despliegue | Inyección directa e indirecta, costo por conversación, despliegue como servicio, lista de verificación | «Seguridad, costos y despliegue» |
| 10. Demo final | El sistema completo integrado | «Demo final: el asistente de soporte de punta a punta» |

### Cómo funciona el material

* **Piezas:** *notebooks* del alumno (la fuente de la verdad del taller), sus versiones resueltas en `soluciones/`, los datos del caso ficticio en `data/`, el servidor MCP en `mcp_servers/`, las pruebas sin claves en `tests/` y la guía del instructor (`INSTRUCTOR_GUIDE.md`).
* **Ejercicios:** los *notebooks* `02` a `15` tienen **ejercicios básicos** y **retos opcionales**; se trabajan en clase y como práctica. `00` y `01` no tienen ejercicios porque preparan el entorno (claves y verificación), y `16` tampoco, porque es la demo del instructor y la referencia para construir tu propio agente.
* **Bloques y *notebooks*:** cada bloque de 2 horas abarca uno o varios *notebooks*, en orden; la guía del instructor detalla la agenda de cada bloque.
* **Versión:** cada edición del taller corresponde a una etiqueta (*tag*) de este repositorio; usa la etiqueta que te indique el instructor para tener exactamente el mismo material.

### 📚 Contenidos

#### 🧭 Tabla de contenidos (enlaces rápidos)
- [00_claves_de_api_y_secretos.ipynb](00_claves_de_api_y_secretos.ipynb)
- [01_bienvenida_y_entorno.ipynb](01_bienvenida_y_entorno.ipynb)
- [02_que_es_un_agente.ipynb](02_que_es_un_agente.ipynb)
- [03_ecosistema_langchain_v1.ipynb](03_ecosistema_langchain_v1.ipynb)
- [03a_agente_local_con_ollama.ipynb](03a_agente_local_con_ollama.ipynb) *(anexo opcional)*
- [04_primer_agente_con_create_agent.ipynb](04_primer_agente_con_create_agent.ipynb)
- [05_herramientas_y_contexto.ipynb](05_herramientas_y_contexto.ipynb)
- [06_rag_como_herramienta.ipynb](06_rag_como_herramienta.ipynb)
- [07_mcp.ipynb](07_mcp.ipynb)
- [08_middleware.ipynb](08_middleware.ipynb)
- [09_langgraph_estado_y_grafos.ipynb](09_langgraph_estado_y_grafos.ipynb)
- [10_patrones_multiagente.ipynb](10_patrones_multiagente.ipynb)
- [11_memoria_de_largo_plazo.ipynb](11_memoria_de_largo_plazo.ipynb)
- [12_deep_agents.ipynb](12_deep_agents.ipynb)
- [13_agent_skills.ipynb](13_agent_skills.ipynb)
- [14_evaluacion_y_observabilidad.ipynb](14_evaluacion_y_observabilidad.ipynb)
- [15_seguridad_costos_y_despliegue.ipynb](15_seguridad_costos_y_despliegue.ipynb)
- [16_demo_final_integradora.ipynb](16_demo_final_integradora.ipynb)

#### 🔹 Módulo 1: Fundamentos de sistemas agénticos
* `00` - Claves de API: qué es un secreto, el modelo del taller (*Gemini*), obtener las claves de *Gemini* y *LangSmith*, guardarlas como secretos de *Codespaces*, verificarlas sin mostrarlas, auditar que no haya claves en el repositorio, errores comunes, fugas, ejecución local y secretos de GitHub Actions.
* `01` - Bienvenida, reglas del taller, modelo del taller (*Gemini*), claves de API como secretos de *Codespaces* y verificación del entorno.
* `02` - Qué es un agente; el ciclo de razonar, actuar y observar construido a mano; niveles de autonomía; patrones (ReAct, planificar y ejecutar, reflexión, supervisor y trabajadores); modos de falla.

#### 🔹 Módulo 2: El ecosistema *LangChain* v1
* `03` - Mapa de paquetes; `init_chat_model` con `"proveedor:modelo"`; `content_blocks` y `usage_metadata`; comparación de modelos; cadenas con LCEL (plantillas, analizadores e interfaz `Runnable`); salida estructurada con *Pydantic*; procesamiento en lote.
* `03a` - Anexo opcional, **sin claves**: agente con un modelo local en *Ollama* (`ChatOllama`, `bind_tools()`, ciclo agente-herramienta), siete experimentos sobre dónde fallan los modelos pequeños, requisitos de hardware, veredicto sobre *Codespaces* y alternativas (*vLLM*, *llama.cpp*). Requiere *Ollama* en tu equipo y `pip install -r requirements-ollama.txt`.
* `04` - Laboratorio: herramientas con `@tool`, `create_agent`, el grafo que genera, `response_format`, *streaming* y trazas en *LangSmith*.

#### 🔹 Módulo 3: Herramientas, contexto y RAG
* `05` - Ingeniería de contexto; diseño de herramientas (nombres, descripciones, tipos, granularidad, errores útiles); proteger el contexto.
* `06` - Laboratorio: fragmentación por estructura y tamaño, *embeddings*, índice vectorial, RAG agéntico y reordenamiento.

#### 🔹 Módulo 4: MCP y comunicación entre agentes
* `07` - Arquitectura de MCP y transportes; agente con políticas y tickets; servidor MCP propio; riesgos de MCP, inyección por resultados y A2A.

#### 🔹 Módulo 5: *Middleware*
* `08` - *Middleware* incluido (aprobación humana, datos personales, límites); decisiones aprobar, editar y rechazar; *middleware* propio con `@wrap_tool_call`; orden de la pila.

#### 🔹 Módulo 6: *LangGraph*
* `09` - Estado, reductores, nodos y aristas condicionales; *checkpointers*, `interrupt` y viaje en el tiempo; el asistente como grafo; falla y reanudación.
* `10` - Patrones multiagente; supervisor con especialistas como herramientas; comparación de latencia y tokens contra un solo agente.

#### 🔹 Módulo 7: Memoria y *Deep Agents*
* `11` - Memoria de corto y largo plazo; *store* por usuario con `ToolRuntime`; olvidar; memoria semántica.
* `12` - `create_deep_agent`: lista de tareas, sistema de archivos virtual y subagentes; cuándo usar cada nivel de abstracción; qué es un *harness*; `execute` y *sandboxes*; instrucciones permanentes con `AGENTS.md`; riesgo de instrucciones de terceros y permisos de archivos.
* `13` - *Agent Skills*: el formato abierto `SKILL.md` y su encabezado; validación contra la especificación; revelación progresiva hecha a mano con `@wrap_model_call` y herramientas de activación; `SkillsMiddleware` y `FilesystemMiddleware` de `deepagents` con `create_agent`; herramientas reveladas con `include_tools`; *skills* fijadas con `pinned_skills`; riesgos y descripciones que se evalúan.

#### 🔹 Módulo 8: Evaluación y observabilidad
* `14` - Conjunto de 15 casos típicos, límite y adversarios; evaluación de respuesta y trayectoria; regresiones; LLM como juez; experimentos en *LangSmith*.

#### 🔹 Módulo 9: Seguridad, costos y despliegue
* `15` - Inyección directa e indirecta y defensa en profundidad; costo por conversación; despliegue como servicio con *LangSmith Deployment* (`langgraph dev`), contenedor propio y *runtimes* de nube; lista de verificación de 20 puntos.

#### 🔹 Módulo 10: Demo final
* `16` - Sistema completo: RAG, MCP, grafo con clasificador, *middleware*, memoria por usuario y prueba de regresión.

> **📝 Nota:** Las celdas `# TU CÓDIGO AQUÍ` y **✍️ Tu respuesta** son para ti. Las versiones resueltas están en `soluciones/` (`NN_..._soluciones.ipynb`); `00`, `01` y `16` no tienen ejercicios. Cada *notebook* es independiente y se puede abrir y ejecutar por separado.

#### 📁 Datos y servicios
* `data/politicas/` - Políticas internas de *Andina Logística* (empresa ficticia): vacaciones, equipo de cómputo y gastos de viaje.
* `data/agente/` - `AGENTS.md` de «*Deep Agents*: planificación, archivos y subagentes».
* `data/skills/` - Biblioteca de *skills* de «*Agent Skills*: procedimientos que el agente carga bajo demanda»: `comprobar-gastos-de-viaje` (con referencias, plantilla y programa) y `redactar-ticket-de-soporte`.
* `tests/` - Pruebas sin claves de API de las *skills* (`python -m pytest -q tests`); el *workflow* las ejecuta siempre.
* `mcp_servers/tickets_server.py` - Servidor MCP simulado de tickets (transporte `stdio`); guarda los tickets en `data/tickets.db`.

---

## 🛠️ Instalación y Uso

¡Olvídate de configurar entornos locales complejos! Este repositorio está configurado para **GitHub Codespaces** y para [contenedores de desarrollo](https://containers.dev/) de *Visual Studio Code*. No se usa una máquina virtual.

### 1. Claves de API

Las claves se configuran en clase, con el instructor, al inicio del módulo 1; si quieres adelantarte, 📘 **sigue el *notebook* [`00_claves_de_api_y_secretos.ipynb`](00_claves_de_api_y_secretos.ipynb).** Puedes leerlo aquí en GitHub antes de crear el *Codespace* y ejecutar sus celdas de verificación ya dentro de él. Explica cómo obtener cada clave, cómo guardarla como secreto de Codespaces, cómo verificarla sin mostrarla, los errores comunes y qué hacer si una clave se filtra.

| Secreto | Obligatorio | Dónde se obtiene |
| :--- | :--- | :--- |
| `GOOGLE_API_KEY` | **Sí** (*Gemini*, modelo del taller) | [Google AI Studio](https://aistudio.google.com/) → **API Keys** |
| `LANGSMITH_API_KEY` | Recomendado (trazas y evaluación) | [smith.langchain.com](https://smith.langchain.com/) → **Settings → API Keys** |
| `OPENAI_API_KEY`, `ANTHROPIC_API_KEY` | No (solo para comparar modelos) | Consola de cada proveedor |

En resumen: GitHub → **Settings → Codespaces → Codespaces secrets → New secret**, con el nombre exacto de la tabla y acceso a este repositorio (o a tu *fork*).

> ⚠️ **Nunca** escribas una clave en un *notebook* ni en un archivo del repositorio: es público y el historial de Git la conservaría.

### 2. Crear el *Codespace*

1. Haz clic en el botón **"Code"** (verde) arriba a la derecha.
2. Ve a la pestaña **"Codespaces"**.
3. Haz clic en **"Create codespace on main"**.

El entorno se iniciará automáticamente con:
* *Python* 3.14
* Extensiones de *Python* y *Jupyter* para VS Code
* Todas las bibliotecas del taller con versiones fijadas en `requirements.txt`: *LangChain*, *LangGraph*, *LangSmith*, integraciones de *Gemini*, *OpenAI* y *Anthropic*, adaptadores de MCP y *Deep Agents*.

> ⚠️ **ADVERTENCIA: el ecosistema cambia rápido.** El taller usa *LangChain* 1.5 y *LangGraph* 1.2. Los tutoriales anteriores a la versión 1.0 usan `AgentExecutor`, `initialize_agent` o `create_react_agent`, que hoy son código heredado. `deepagents` aún no llega a la versión 1.0 y puede romper compatibilidad entre versiones menores. No actualices `requirements.txt` durante el taller.

La primera vez tarda unos minutos porque instala las librerías. Si creaste los secretos con el *Codespace* ya abierto, detenlo y vuelve a abrirlo para que se carguen. Después abre `00_claves_de_api_y_secretos.ipynb`, ejecuta su sección 6 para verificar las claves, y continúa con `01_bienvenida_y_entorno.ipynb`, elige el kernel **Python 3.14** (`/usr/local/bin/python`) en **Select Kernel** y ejecuta las celdas en orden con `Shift + Enter`.

> 💡 Cada ejecución llama a *Gemini* y consume la cuota de tu `GOOGLE_API_KEY`; el nivel gratuito tiene límites por minuto y por día. Codespaces se detiene solo tras un rato de inactividad; para no gastar tus horas gratuitas, detenlo al terminar: **github.com/codespaces** → `…` → **Stop codespace**.

También puedes abrir el repositorio en *VS Code* y elegir **Reopen in Container**. *Jupyter* corre dentro del contenedor.

### Ejecución Local (Opcional)
Si prefieres trabajar en tu máquina:

```bash
# Clonar el repositorio
git clone https://github.com/PythonistaMX/py501.git
cd py501

# Crear entorno virtual (Python 3.14)
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar claves (ver la sección 9 de 00_claves_de_api_y_secretos.ipynb)
cp .env.example .env      # y completa GOOGLE_API_KEY

# Iniciar Jupyter
jupyter lab
```

En local, la celda de preparación de cada *notebook* carga `.env` automáticamente.

### Nota técnica: `langgraph-api` y la versión del SDK de MCP

Esta nota es para quien mantiene el taller; no cambia nada de lo que hace el alumno.

* **Qué pasa.** La sección 3 de `15_seguridad_costos_y_despliegue.ipynb` levanta un servidor local con `langgraph dev`, que viene en el paquete `langgraph-cli[inmem]==0.4.44`. Ese paquete instala a su vez `langgraph-api` 0.17.8. A un paquete que llega así, porque otro lo necesita y no porque se pida en `requirements.txt`, se le llama dependencia transitiva.
* **Por qué es un riesgo.** `langgraph-api` 0.17.8 ya no tiene soporte (*End of Life*): sus autores ya no publican correcciones de errores ni de seguridad para esa versión. El propio servidor lo avisa al iniciar: «langgraph-api 0.17.8 is End of Life. No bug fixes or security updates will be provided».
* **Por qué no se actualiza.** Las versiones nuevas de `langgraph-api` (0.18 y posteriores) exigen la versión 2 del SDK de MCP (la biblioteca oficial de *Python* del protocolo MCP, el paquete `mcp`): `mcp>=2.3.0,<3`. En cambio, `langchain-mcp-adapters==0.3.2`, que es su versión más reciente y la que usa `07_mcp.ipynb`, solo funciona con la versión 1: `mcp>=1.24.0,<2.0.0`. Las dos exigencias no se pueden cumplir en el mismo entorno, así que `requirements.txt` fija `mcp==1.30.0` y `langgraph-api` se queda en 0.17.8.
* **Qué tan grave es.** El riesgo se limita a ese servidor de desarrollo de la sección 3 de `15`: escucha solo en la propia máquina (`127.0.0.1`), no se expone a internet y no se usa en el resto del taller.
* **Salida propuesta, todavía no aplicada:**
  * Sacar `langgraph-cli[inmem]` de `requirements.txt` y usarlo solo en esa sección, en un entorno aparte. Por ejemplo, `uvx --from "langgraph-cli[inmem]==0.4.44" langgraph dev --no-browser` (`uvx` ejecuta una herramienta en un entorno temporal propio, sin instalarla en el entorno del taller), o un archivo `requirements-despliegue.txt` con su propio entorno virtual. Así el entorno del taller deja de tener el conflicto con `mcp`, y el servidor local puede usar una versión de `langgraph-api` con soporte.
  * Más adelante, cuando `langchain.mcp.MCPAdapter` (todavía en beta, es decir, en prueba, y basado en la versión 2 del SDK) adapte también los *resources* (datos que un servidor MCP ofrece para leer) y los *prompts* (plantillas de mensajes que ofrece el servidor), migrar `07_mcp.ipynb` a ese adaptador y quitar la restricción `mcp<2`.

---

## 📖 Recursos Adicionales

La documentación oficial de *LangChain*, *LangGraph* y *LangSmith* puede ser consultada en:

* https://docs.langchain.com/oss/python/langchain/overview
* https://docs.langchain.com/oss/python/langgraph/overview
* https://docs.langchain.com/langsmith/observability

Otros recursos:

* [Especificación de *Model Context Protocol*](https://modelcontextprotocol.io/)
* [Anuncio de *LangChain* y *LangGraph* 1.0](https://www.langchain.com/blog/langchain-langgraph-1dot0)

---

## 📝 Licencia

Este proyecto está bajo la licencia **Creative Commons Atribución 4.0 Internacional (CC-BY 4.0)**.

**Eres libre de:**
- ✅ Compartir el material en cualquier medio o formato
- ✅ Adaptar, remezclar y crear contenido derivado
- ✅ Usar con fines comerciales

**Con la condición de:**
- 📌 **Atribución:** Debes dar crédito apropiado, proporcionar un enlace a la licencia e indicar si se han realizado cambios.

Para más información, visita: https://creativecommons.org/licenses/by/4.0/

Véase el archivo [LICENSE](LICENSE) para los términos completos.

&copy; Pythonista® 2017-2027.
