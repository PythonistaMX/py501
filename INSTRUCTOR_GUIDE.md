# Instructor Guide - Py501

Guía operativa para impartir **Py501 · Aplicaciones Agénticas con LangChain** con consistencia técnica y pedagógica. El material no fija fechas ni horarios para que sirva en cualquier edición.

## Estructura (8 bloques de 2 horas, 17 *notebooks*)

Los *notebooks* se numeran por tema, en orden, a lo largo de todo el taller; cada bloque abarca uno o varios, como indica la agenda de cada bloque más abajo.

Cada *notebook* es independiente: tiene su propia celda de preparación (`RAIZ`, `DATA`, `POLITICAS`, `MODELO`, `EMBEDDINGS` y verificación de la clave) y, cuando necesita herramientas de un *notebook* anterior, las vuelve a definir. Los temas con ejercicios tienen su versión resuelta en `soluciones/NN_tema_soluciones.ipynb`; `00`, `01` y `16` no tienen ejercicios ni soluciones. `00_claves_de_api_y_secretos.ipynb` se resuelve en los **primeros 25 minutos del bloque 1**, guiado por el instructor; no es trabajo previo.

**Modelo del taller:** *Gemini* (`google_genai:gemini-3.8-flash` y `google_genai:gemini-embedding-001`). Antes de cada edición, el material se ensaya con esa configuración; otros proveedores solo aparecen en los ejercicios de comparación de `03` y `14`. Dilo explícitamente en el bloque 1: el código es portable, pero en clase todos usan *Gemini*.

**Hilo conductor:** el asistente de soporte interno de *Andina Logística* (empresa ficticia). Las políticas están en `data/politicas/` y el servidor MCP de tickets en `mcp_servers/tickets_server.py`.

**Proporción:** cerca de 60% teoría y casos de diseño, 30% laboratorios (`04`, `06`, `07`, `08`, `09`, `11`, `14`) y 10% demo final (`16`).

## Objetivos y agenda por bloque

Los ejercicios que no alcancen a resolverse en clase quedan como práctica; los retos son siempre opcionales. Los minutos de cada agenda son estimaciones: se ajustan después del ensayo.

### Bloque 1 · Módulos 1 y 2: Fundamentos y ecosistema

**Notebooks:** [`00_claves_de_api_y_secretos`](00_claves_de_api_y_secretos.ipynb), [`01_bienvenida_y_entorno`](01_bienvenida_y_entorno.ipynb), [`02_que_es_un_agente`](02_que_es_un_agente.ipynb), [`03_ecosistema_langchain_v1`](03_ecosistema_langchain_v1.ipynb).

**Anexo opcional:** [`03a_agente_local_con_ollama`](03a_agente_local_con_ollama.ipynb) no forma parte de la agenda de ningún bloque. Se recomienda como lectura o práctica para quien quiera ejecutar el ciclo del agente con un modelo local (*Ollama*, sin claves). Su entorno es `requirements-ollama.txt` (aparte de `requirements.txt`); necesita *Ollama* instalado y `qwen3:1.7b` descargado. Antes de cada edición, repetir sus celdas con el equipo del aula: los tiempos y los fallos de la sección 5 dependen del hardware.

**Descripción:** En este bloque se crearán las claves de API como secretos de *Codespaces*, se verificará el entorno, se construirá a mano el ciclo de un agente, se recorrerá el ecosistema *LangChain* 1.x y se armará la primera cadena con LCEL (*LangChain Expression Language*).

**Objetivo:** Entender qué es un agente **construyendo su ciclo a mano** y decidir cuándo conviene usarlo.

Al terminar, el participante podrá:
1. Explicar el ciclo de razonar, actuar y observar, y los niveles de autonomía.
2. Reconocer los patrones ReAct, planificar y ejecutar, reflexión y supervisor y trabajadores.
3. Identificar los modos de falla de un agente y su defensa.
4. Explicar qué es un *LLM*, un *token* y la ventana de contexto, y distinguir modelo, agente y *harness*.
5. Explicar por qué se usa *LangChain* frente a otras opciones e inicializar modelos de cualquier proveedor con `init_chat_model`.
6. Explicar la interfaz `Runnable` y armar una cadena LCEL con `ChatPromptTemplate`, un modelo y `StrOutputParser`.

**Agenda (120 min):**

| Min | Actividad | Notebook |
|---|---|---|
| 10 | Bienvenida, reglas del taller y modelo del taller (*Gemini*) | `01_bienvenida_y_entorno` |
| 25 | Claves de *Gemini* y *LangSmith*, secretos de *Codespaces* y verificación (incluye holgura para problemas de claves) | `00_claves_de_api_y_secretos` |
| 8 | Verificación del entorno y conceptos básicos del modelo (*LLM*, *token*, mensaje de sistema, ventana de contexto) | `01_bienvenida_y_entorno` |
| 15 | Del modelo al agente; herramienta; niveles de autonomía | `02_que_es_un_agente` |
| 21 | El ciclo a mano, modelo, agente y *harness*, y ejercicio 1 (pasos y tokens; lo que falte queda como práctica) | `02_que_es_un_agente` |
| 5 | Receso | — |
| 10 | Patrones, modos de falla, permisos mínimos y caso de diseño (ejercicio 2) | `02_que_es_un_agente` |
| 7 | ¿Por qué *LangChain*? Criterios frente a otras opciones | `03_ecosistema_langchain_v1` |
| 7 | Mapa de paquetes, modelos intercambiables, temperatura y razonamiento (modelos locales, como lectura) | `03_ecosistema_langchain_v1` |
| 12 | Cadenas con LCEL, parte A: la interfaz `Runnable`, `ChatPromptTemplate`, `StrOutputParser`, el operador `\|` y la primera cadena | `03_ecosistema_langchain_v1` (sección 3) |

Los 12 minutos de LCEL salen de recortar la verificación del entorno (2), «¿Por qué *LangChain*?» (3), el mapa de paquetes (3, con modelos locales como lectura) y el ejercicio 1 de `02` (4): si no se termina en clase, se completa como práctica.

### Bloque 2 · Módulos 2 y 3: Primer agente y diseño de herramientas

**Notebooks:** [`03_ecosistema_langchain_v1`](03_ecosistema_langchain_v1.ipynb) (secciones 3 y 4), [`04_primer_agente_con_create_agent`](04_primer_agente_con_create_agent.ipynb), [`05_herramientas_y_contexto`](05_herramientas_y_contexto.ipynb).

**Descripción:** En este bloque se completarán las cadenas con LCEL y la salida estructurada, se construirá el primer agente con `create_agent` y se estudiará cómo el diseño de herramientas y del contexto determina su calidad.

**Objetivo:** Construir un agente funcional y **diagnosticar su comportamiento con trazas**.

Al terminar, el participante podrá:
1. Ejecutar cadenas LCEL con `invoke`, `batch` y `stream`, y obtener salida estructurada con *Pydantic* y `with_structured_output`.
2. Escribir herramientas con tipos, *docstrings* y errores útiles.
3. Crear un agente con `create_agent`, `response_format` y *streaming*.
4. Leer una traza en *LangSmith* para explicar qué hizo el agente.
5. Aplicar ingeniería de contexto: qué entra en la ventana y cómo protegerla.

**Agenda (120 min):**

| Min | Actividad | Notebook |
|---|---|---|
| 13 | Cadenas con LCEL, parte B: `batch()`, `stream()`, `JsonOutputParser`, `RunnableLambda` y ejercicio 1 (cadena con la política) | `03_ecosistema_langchain_v1` (sección 3) |
| 20 | *Pydantic*, salida estructurada, cadena con `with_structured_output` y ejercicio 2 (el ejercicio 3 queda como práctica) | `03_ecosistema_langchain_v1` (sección 4) |
| 15 | Herramientas y ejercicio 1 (`crear_ticket`) | `04_primer_agente_con_create_agent` |
| 12 | El agente (un `Runnable`), su grafo y las trazas | `04_primer_agente_con_create_agent` |
| 15 | Salida estructurada del agente, *streaming* y ejercicio 2 (*docstring*) | `04_primer_agente_con_create_agent` |
| 5 | Receso | — |
| 12 | Ingeniería de contexto | `05_herramientas_y_contexto` |
| 21 | Diseño de herramientas, ejercicio 1 y ejercicio 2 comentado en grupo (lo que falte queda como práctica) | `05_herramientas_y_contexto` |
| 7 | Errores útiles, salidas acotadas y cierre | `05_herramientas_y_contexto` |

Los 18 minutos extra de `03` (LCEL, parte B, y el cuadro de *Pydantic*) salen de `04` (8: `invoke()` y `stream()` ya se conocen por la interfaz `Runnable`) y de `05` (10: el ejercicio 2 se comenta en grupo en lugar de resolverse en silencio).

### Bloque 3 · Módulos 3 y 4: RAG y MCP

**Notebooks:** [`06_rag_como_herramienta`](06_rag_como_herramienta.ipynb), [`07_mcp`](07_mcp.ipynb).

**Descripción:** En este bloque se conectará el agente a documentos con RAG y a un sistema de tickets con MCP.

**Objetivo:** Conectar el agente a **datos** (RAG) y a **sistemas** (MCP) sin código a la medida.

Al terminar, el participante podrá:
1. Fragmentar documentos, indexarlos con *embeddings* y exponer la búsqueda como herramienta.
2. Distinguir RAG clásico de RAG agéntico y decidir si el reordenamiento justifica su costo.
3. Conectar un agente a un servidor MCP y escribir un servidor propio.

**Agenda (120 min):**

| Min | Actividad | Notebook |
|---|---|---|
| 15 | Fragmentación, *embeddings* e índice vectorial | `06_rag_como_herramienta` |
| 15 | Búsqueda como herramienta; RAG clásico vs. agéntico | `06_rag_como_herramienta` |
| 20 | Reordenamiento y ejercicios 1 y 2 | `06_rag_como_herramienta` |
| 20 | ¿Qué es MCP?; herramientas, recursos y *prompts* del servidor de tickets | `07_mcp` |
| 5 | Receso | — |
| 15 | Agente con políticas + tickets | `07_mcp` |
| 30 | Servidor propio: ejercicio 1 | `07_mcp` |

### Bloque 4 · Módulos 4 y 5: Riesgos de MCP y *middleware*

**Notebooks:** [`07_mcp`](07_mcp.ipynb), [`08_middleware`](08_middleware.ipynb).

**Descripción:** En este bloque se revisarán los riesgos de MCP y se agregará control al agente con *middleware*.

**Objetivo:** Agregar **gobierno** al agente sin reescribirlo.

Al terminar, el participante podrá:
1. Reconocer riesgos de MCP e inyección por resultados de herramientas.
2. Configurar aprobación humana, redacción de datos personales y límites.
3. Reanudar un agente pausado con aprobar, editar o rechazar.
4. Escribir *middleware* propio y razonar sobre el orden de la pila.

**Agenda (120 min):**

| Min | Actividad | Notebook |
|---|---|---|
| 10 | Ejercicio 2 (antigüedad sin preguntar) | `07_mcp` |
| 20 | Riesgos de MCP, permisos mínimos, A2A y reto de inyección | `07_mcp` |
| 15 | ¿Qué es el *middleware*?; *middleware* incluido | `08_middleware` |
| 25 | Pausar y reanudar; la pila, la interrupción y la reanudación; ejercicio 1 (`edit`) | `08_middleware` |
| 5 | Receso | — |
| 30 | *Middleware* propio y ejercicio 2 (aprobar solo lo urgente); el esquema híbrido queda como reto | `08_middleware` |
| 15 | Caso de diseño: orden de la pila para mover dinero | `08_middleware` |

### Bloque 5 · Módulo 6: *LangGraph*

**Notebooks:** [`09_langgraph_estado_y_grafos`](09_langgraph_estado_y_grafos.ipynb).

**Descripción:** En este bloque se construirán grafos explícitos con estado, *checkpointers* e interrupciones, y se convertirá el asistente en un grafo durable.

**Objetivo:** Saber **cuándo bajar de `create_agent` a un grafo propio** y cómo diseñarlo.

Al terminar, el participante podrá:
1. Definir estado con reductores, nodos y aristas condicionales.
2. Usar *checkpointers*, `interrupt` y el historial de *checkpoints*.
3. Reanudar un grafo tras una falla sin repetir pasos.
4. Usar agentes de `create_agent` como nodos de un grafo.

**Agenda (120 min):**

| Min | Actividad | Notebook |
|---|---|---|
| 20 | Estado, nodos y aristas con un grafo sin modelos; orquestación frente a agente autónomo | `09_langgraph_estado_y_grafos` |
| 20 | *Checkpointers*, interrupciones y viaje en el tiempo | `09_langgraph_estado_y_grafos` |
| 30 | El asistente de soporte como grafo | `09_langgraph_estado_y_grafos` |
| 5 | Receso | — |
| 15 | Falla y reanudación | `09_langgraph_estado_y_grafos` |
| 30 | Ejercicios 1 y 2 (ruta `otro`, *streaming* de tokens) | `09_langgraph_estado_y_grafos` |

### Bloque 6 · Módulos 6 y 7: Multiagente y memoria

**Notebooks:** [`10_patrones_multiagente`](10_patrones_multiagente.ipynb), [`11_memoria_de_largo_plazo`](11_memoria_de_largo_plazo.ipynb), [`12_deep_agents`](12_deep_agents.ipynb) (secciones 1 a 3).

**Descripción:** En este bloque se comparará un supervisor con especialistas contra un solo agente, se agregará memoria por usuario y se presentarán los agentes profundos.

**Objetivo:** Decidir **con datos** cuándo usar varios agentes, memoria o un agente profundo.

Al terminar, el participante podrá:
1. Construir un supervisor con especialistas como herramientas y comparar costo y latencia.
2. Distinguir memoria de corto y largo plazo e implementar memoria por usuario con `ToolRuntime`.
3. Usar `create_deep_agent` con lista de tareas, archivos y subagentes, y explicar qué es un *harness* y por qué `LocalShellBackend` no es un *sandbox*.

**Agenda (120 min):**

| Min | Actividad | Notebook |
|---|---|---|
| 10 | Patrones multiagente | `10_patrones_multiagente` |
| 25 | Supervisor vs. un solo agente; ejercicio 2 | `10_patrones_multiagente` |
| 15 | Tipos de memoria; herramientas con `ToolRuntime` | `11_memoria_de_largo_plazo` |
| 25 | Memoria por usuario; ejercicios 1 y 2 | `11_memoria_de_largo_plazo` |
| 5 | Receso | — |
| 35 | Agente profundo de análisis de políticas, *harness*, `execute` y *sandbox*, y caso de diseño (ejercicio 2) | `12_deep_agents` |
| 5 | Holgura y cierre | — |

### Bloque 7 · Módulos 8 y 9: Evaluación y seguridad

**Notebooks:** [`14_evaluacion_y_observabilidad`](14_evaluacion_y_observabilidad.ipynb), [`15_seguridad_costos_y_despliegue`](15_seguridad_costos_y_despliegue.ipynb).

**Descripción:** En este bloque se medirá el agente con un conjunto de prueba, se controlarán regresiones y se demostrará una inyección indirecta con sus defensas.

**Objetivo:** Demostrar **con datos** que el agente funciona y resistir ataques comunes.

Al terminar, el participante podrá:
1. Construir un conjunto de prueba con casos típicos, límite y adversarios.
2. Evaluar respuesta final y trayectoria, y usar un LLM como juez.
3. Ejecutar y comparar experimentos en *LangSmith*.
4. Aplicar defensa en profundidad contra la inyección directa e indirecta.

**Agenda (120 min):**

| Min | Actividad | Notebook |
|---|---|---|
| 15 | ¿Qué se evalúa?; conjunto de prueba, evaluadores y umbral de aceptación | `14_evaluacion_y_observabilidad` |
| 25 | Ejercicio 1: corregir el peor caso sin regresiones | `14_evaluacion_y_observabilidad` |
| 20 | LLM como juez (ejercicio 2) | `14_evaluacion_y_observabilidad` |
| 20 | El experimento en *LangSmith* | `14_evaluacion_y_observabilidad` |
| 5 | Receso | — |
| 35 | Inyección directa e indirecta, defensas y ejercicio 1 (defender el agente); permisos y *sandboxes* se vieron en `12_deep_agents` | `15_seguridad_costos_y_despliegue` |

### Bloque 8 · Módulos 7, 9 y 10: *Agent Skills*, costos, despliegue y demo final

**Notebooks:** [`12_deep_agents`](12_deep_agents.ipynb) (sección 4), [`13_agent_skills`](13_agent_skills.ipynb), [`15_seguridad_costos_y_despliegue`](15_seguridad_costos_y_despliegue.ipynb), [`16_demo_final_integradora`](16_demo_final_integradora.ipynb).

**Descripción:** En este bloque se empaquetarán procedimientos como *Agent Skills*, se estimarán costos, se revisarán las opciones de despliegue y la lista de verificación, y el instructor presentará el sistema completo.

**Objetivo:** Tener criterios para decir **"esto ya puede salir a producción"**.

Al terminar, el participante podrá:
1. Estimar el costo por conversación y proponer cambios de diseño que lo reduzcan.
2. Servir el agente con `langgraph dev` y elegir entre *LangSmith Deployment*, contenedor propio o *runtimes* de nube.
3. Aplicar la lista de verificación de 20 puntos a su propio agente.
4. Dar instrucciones permanentes con `AGENTS.md` y revisar las de terceros antes de activarlas.
5. Escribir y validar *skills* con el formato *Agent Skills*, explicar la revelación progresiva e implementarla a mano y con `SkillsMiddleware`.

**Agenda (120 min):**

| Min | Actividad | Notebook |
|---|---|---|
| 10 | Instrucciones permanentes (`AGENTS.md`), parámetro `memory` y permisos de archivos (sección 4) | `12_deep_agents` |
| 12 | El formato *Agent Skills*: qué es una *skill* y dónde poner cada tipo de conocimiento (sección 1, 5 min); encabezado y validación, con las salidas del validador sin recorrerlo línea por línea (sección 2, 7 min) | `13_agent_skills` |
| 12 | Revelación progresiva hecha a mano con modelo falso (sección 3) | `13_agent_skills` |
| 9 | `SkillsMiddleware`: herramientas reveladas, *skills* fijadas y una demostración con *Gemini* (sección 4) | `13_agent_skills` |
| 2 | Riesgos y descripciones (sección 5); los ejercicios 1 y 2 y los retos quedan como práctica | `13_agent_skills` |
| 15 | Costos y ejercicio 2 (costo mensual) | `15_seguridad_costos_y_despliegue` |
| 10 | Despliegue como servicio: conceptos, `langgraph dev` y llamada con `langgraph_sdk` | `15_seguridad_costos_y_despliegue` |
| 5 | Lista de verificación para producción | `15_seguridad_costos_y_despliegue` |
| 5 | Receso | — |
| 5 | Demo: arquitectura y piezas | `16_demo_final_integradora` |
| 20 | Demo: RAG + MCP + *middleware* + memoria | `16_demo_final_integradora` |
| 10 | Demo: el grafo completo e interrupción anidada | `16_demo_final_integradora` |
| 5 | Preguntas y cierre | — |

Los 35 minutos de `13_agent_skills` salen de la sección 4 de `12_deep_agents` (10: su demostración de *skills* pasó a `13`), del despliegue (5), del grafo de la demo (5), de las preguntas finales (5) y de la regresión al cambiar de modelo (10), que queda como lectura de `16_demo_final_integradora` porque el método ya se practicó en `14_evaluacion_y_observabilidad`.

Para que `13_agent_skills` quepa en 35 minutos, estas partes están marcadas en el *notebook* como «📖 Lectura opcional» y no se recorren en clase (se ejecutan igual; las celdas que siguen no dependen de ellas):
* Sección 3: la comparación de *tokens* entre el catálogo y las instrucciones completas. El bloque de sintaxis de `count_tokens_approximately()` sí se ve en clase (1 minuto), porque lo usa el *middleware* `espiar` de la demostración con modelo falso.
* Sección 3: la demostración del agente hecho a mano con *Gemini*; la sección 4 hace la misma prueba con `SkillsMiddleware`.
* Sección 4: la segunda petición con *Gemini* (la que no debe activar ninguna *skill*, que se practica en el reto 2), la clave `skills_metadata` y la relación con `create_deep_agent()`.

Si el ensayo muestra que sobra tiempo, la comparación de *tokens* es la primera parte que conviene recuperar en clase.

## Resultados de aprendizaje por módulo

- 1. Fundamentos: explicar el ciclo de un agente y elegir el nivel de autonomía adecuado.
- 2. Ecosistema *LangChain* v1: armar cadenas con LCEL y construir agentes con `create_agent` con cualquier proveedor.
- 3. Herramientas, contexto y RAG: diseñar herramientas y contexto; implementar RAG agéntico.
- 4. MCP: conectar agentes a sistemas mediante MCP y reconocer sus riesgos.
- 5. *Middleware*: agregar aprobación humana, protección de datos y límites.
- 6. *LangGraph*: diseñar flujos durables, auditables y multiagente.
- 7. Memoria y *Deep Agents*: dar memoria por usuario, resolver tareas largas y empaquetar procedimientos como *Agent Skills*.
- 8. Evaluación: medir respuesta y trayectoria y controlar regresiones.
- 9. Seguridad, costos y despliegue: aplicar defensa en profundidad, estimar costos y elegir dónde desplegar.

## Checklist previa a clase

- Recordar a los alumnos que traigan una cuenta de GitHub y una de Google con acceso a *Google AI Studio*: las claves se crean en clase con [`00_claves_de_api_y_secretos.ipynb`](00_claves_de_api_y_secretos.ipynb). Compartir el enlace como opcional para quien quiera adelantarse.
- Tener lista una clave de respaldo para quien no pueda crear la suya en clase.
- Codespace creado desde `main` y dependencias instaladas (`postCreateCommand`).
- Los *notebooks* del bloque y sus versiones en `soluciones/` corren de principio a fin con una clave real (workflow `notebooks-smoke.yml` en verde, con los secretos del repositorio configurados).
- Una clave de respaldo del instructor por si un alumno no puede usar la suya.

## Checklist de cierre de bloque

- Se cubrieron los objetivos del bloque.
- Dudas frecuentes registradas para mejorar los *notebooks*.

## Secretos de GitHub Actions (CI)

Los secretos de *Codespaces* **no** están disponibles para GitHub Actions. Para que el *workflow* `notebooks-smoke.yml` ejecute los *notebooks* con un modelo real:

1. En el repositorio: **Settings → Secrets and variables → Actions → New repository secret**.
2. Crea `GOOGLE_API_KEY` y `LANGSMITH_API_KEY` con claves **dedicadas a CI** (no tu clave personal), con presupuesto propio.

Sin esos secretos, el *workflow* solo valida la estructura y la sintaxis de los *notebooks*, ejecuta las pruebas sin claves de `tests/` y revisa el servidor MCP, y omite la ejecución.

## Riesgos comunes y mitigación

- **Claves que no aparecen en el *Codespace*:** el secreto no tiene acceso al repositorio (o al *fork* del alumno) o el *Codespace* se inició antes de crearlo. Ver la sección 7 de `00_claves_de_api_y_secretos.ipynb`.
- **Límites de la API (cuota o tasa):** las celdas están pensadas para pocas ejecuciones; usar un modelo ligero (`MODELO=google_genai:gemini-3.5-flash-lite`) y la clave de respaldo.
- **Respuestas distintas a las del instructor:** es normal; se discute el comportamiento (herramientas, orden, argumentos), no el texto exacto.
- **`asyncio.run()` en *Jupyter*:** falla porque ya hay un *event loop*; usar `await` directamente en la celda.
- **Cambios del ecosistema:** las versiones están fijadas en `requirements.txt`; no actualizar durante una edición. Revisar notas de versión de *LangChain*, *LangGraph* y `deepagents` antes de cada edición.
- **Tickets acumulados entre bloques:** borrar `data/tickets.db` para empezar de cero; el servidor la recrea.
- **`execute` con un modelo real:** solo lo demuestra el instructor, sin contenido externo ni *skills* de terceros. `LocalShellBackend` no aísla: desde su terminal se pueden leer las variables de entorno de otros procesos (incluida la clave) y salir de `root_dir`. Los participantes usan la celda con el modelo falso de `12_deep_agents`.
- **Tabla de alternativas de `03`:** antes de cada edición, confirmar sus datos en la documentación oficial de cada opción.
- ***Skills* que no se activan con *Gemini* en `13_agent_skills`:** la causa habitual es la descripción; las celdas con modelo falso muestran el mecanismo aunque el modelo real no elija la *skill*. Las *skills* del taller se validan con `python -m pytest -q tests`.
- **Tiempo insuficiente:** priorizar los laboratorios y dejar los retos como práctica.
