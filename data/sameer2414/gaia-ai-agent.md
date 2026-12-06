# Sameer2414/gaia-ai-agent

## Resumen

GAIA Autonomous AI Agent es un agente de IA autonomo de proposito general construido especificamente para resolver las tareas del benchmark GAIA (General AI Assistants). Lo desarrolla Sameer2414 como proyecto final de la Unidad 4 del Hugging Face Agents Course. No se trata de un modelo de pesos abiertos, sino de una aplicacion orquestadora: un pipeline en Python que combina un modelo de lenguaje servido via Hugging Face Inference Providers con un conjunto de herramientas (busqueda web, lectura de paginas, procesamiento de ficheros, OCR, analisis de datos) coordinadas mediante smolagents.

El sistema implementa un flujo de razonamiento controlado de 12 pasos que clasifica la tarea, detecta adjuntos, planifica, ejecuta con reintentos y timeouts, normaliza la respuesta para exact-match y la envia a la API oficial de scoring de GAIA solo bajo accion explicita del usuario. La interfaz es una app Gradio con soporte CLI.

Su relevancia es fundamentalmente didactica y de referencia arquitectonica: muestra como estructurar un agente multi-paso con tool calling, gestion de memoria de sesion, procesamiento multimodal de ficheros y validacion Pydantic de esquemas. No aporta pesos propios ni innovaciones en arquitectura de modelos; la eleccion del LLM subyacente es configurable mediante la variable de entorno `HF_MODEL_ID` (por defecto `Qwen/Qwen2.5-72B-Instruct`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente orquestador en Python (smolagents CodeAgent/ToolCallingAgent) sobre LLM externo via HF Inference Providers |
| Parametros totales | no disponible (depende del `HF_MODEL_ID` configurado; por defecto Qwen2.5-72B-Instruct) |
| Parametros activos | no disponible (no es MoE el agente; el LLM subyacente depende de configuracion) |
| Longitud de contexto | no disponible (heredada del LLM configurado) |
| Tipos de cuantizacion | no disponible (gestionada por el proveedor de inferencia) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no aplica (no publica pesos; el repositorio contiene codigo Python) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino una aplicacion agente. La arquitectura se organiza en capas: una interfaz Gradio/CLI (`app.py`, `main.py`), un `QuestionFetcher` que consulta la API de scoring de GAIA (`/questions`, `/random-question`), un `GAIAAgent` fachada, un `ReasoningWorkflow` de 12 pasos que orquesta `FileDownloader`, `TaskPlanner` y `AgentExecutor`, y un `AnswerFormatter` con normalizacion exact-match. El ejecutor envuelve `smolagents.CodeAgent` o `ToolCallingAgent` con reintentos y timeouts, apoyandose en `InferenceClientModel` de huggingface_hub.

El conjunto de herramientas incluye: busqueda web via `ddgs` (DuckDuckGo) con seguimiento de URLs fuente; lectura de paginas con BeautifulSoup y proteccion SSRF; procesador unificado de ficheros (PDF, TXT, CSV, JSON, XLSX, DOCX, imagenes); lector de PDF por rangos de pagina con pypdf; procesador de imagenes con Pillow, OCR opcional via Tesseract y vision via modelo HF configurable (`HF_VISION_MODEL_ID`); calculadora con evaluacion AST segura, estadistica, conversion de unidades y aritmetica de fechas; y analisis de datos con pandas (filtrado, agrupacion, ordenacion, agregacion). No hay datos de entrenamiento ni proceso de RLHF/DPO porque no se entrena ningun modelo.

## Capacidades

- Razonamiento multi-paso controlado mediante un workflow de 12 pasos con planificacion explicita.
- Tool calling y ejecucion de codigo a traves de smolagents (`CodeAgent`, `ToolCallingAgent`).
- Busqueda web y lectura de paginas con extraccion de tablas y enlaces.
- Procesamiento de documentos: PDF (con rangos de pagina y metadatos), TXT, CSV, JSON, XLSX, DOCX.
- Procesamiento de imagenes: metadatos con Pillow, OCR opcional con Tesseract y vision con modelo HF configurable.
- Analisis de datos tabulares con pandas (filtrado, agrupacion, ordenacion, agregacion).
- Calculo seguro: matematicas via AST, porcentajes, estadistica, conversion de unidades, aritmetica de fechas.
- Normalizacion de respuestas para exact-match segun el criterio del benchmark GAIA.
- Memoria de sesion y traza de ejecucion (`ExecutionTrace`).
- Interfaz Gradio y CLI, con persistencia de resultados en JSON (`data/results/*.json`).
- Envio controlado de respuestas a la API de scoring solo bajo accion explicita del usuario.

## Casos de uso

- Evaluacion en el benchmark GAIA: el agente consulta preguntas, descarga adjuntos, planifica, ejecuta herramientas y envia respuestas normalizadas al endpoint oficial de scoring, lo que permite medir su rendimiento en tareas de asistencia general.
- Prototipo de agente de investigacion web: combina busqueda DuckDuckGo con lectura de paginas y extraccion de tablas para responder preguntas que requieren sintesis de multiples fuentes.
- Automatizacion de analisis documental: procesa PDFs, DOCX y XLSX descargados como adjuntos y extrae datos estructurados mediante pandas y pypdf en un unico flujo.
- Extraccion de informacion de imagenes y documentos escaneados: usa OCR con Tesseract y vision con un modelo HF configurable para responder preguntas sobre capturas o escaneos.
- Referencia docente para construir agentes con smolagents: el codigo modular (planner, executor, reasoning, memory, tools) sirve como plantilla para cursos y proyectos de agentes.
- Base para pipelines de QA con validacion estricta: la normalizacion exact-match y la validacion Pydantic de payloads lo hacen util como esqueleto para sistemas donde la respuesta debe ajustarse a un formato cerrado.
- Entorno de pruebas de integracion con Hugging Face Inference Providers: permite cambiar de LLM subyacente mediante `HF_MODEL_ID` y comparar comportamiento del mismo agente con distintos modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local para el agente: la inferencia del LLM y del modelo de vision se delega en Hugging Face Inference Providers mediante `HF_TOKEN`.
- VRAM local estimada: no aplica para el agente; el consumo depende del LLM remoto configurado.
- GPU recomendadas: no aplica en el despliegue por defecto; si se autoaloja el LLM subyacente (por ejemplo Qwen2.5-72B-Instruct), se necesitarian multiples A100/H100 o cuantizacion agresiva.
- Cabe en GPU consumer: el agente en si no necesita GPU; solo si se sustituye la inferencia remota por un modelo local (por ejemplo un 7B cuantizado en una RTX 4090).
- Opciones de despliegue: ejecucion local con Python 3.11 y entorno virtual, servidor Gradio en `http://127.0.0.1:7860`, CLI con `python main.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del proveedor de inferencia y del numero de pasos del workflow.

## Comparativa con modelos similares

| Aspecto | GAIA Autonomous AI Agent (Sameer2414) | OpenHands (agente de codigo) | smolagents (framework base) |
|---|---|---|---|
| Tipo | Aplicacion agente sobre LLM externo | Agente de codigo open source | Libreria de agentes |
| Parametros propios | no aplica | no aplica | no aplica |
| Contexto | heredado del LLM configurado | heredado del LLM configurado | heredado del LLM configurado |
| Herramientas incluidas | busqueda, lectura web, ficheros, OCR, pandas, calculadora | edicion de codigo, terminal, navegador | conjunto minimo, extensible |
| Benchmark objetivo | GAIA | SWE-bench y similares | no aplica |
| Licencia | MIT | MIT | Apache 2.0 |
| Disponibilidad | repositorio en HF Hub con 0 descargas | ampliamente adoptado | ampliamente adoptado |

## Limitaciones y advertencias

- No es un modelo de pesos abiertos: no se puede descargar ni ejecutar de forma autonoma sin un proveedor de inferencia o un LLM local alternativo.
- Depende de `HF_TOKEN` y de Hugging Face Inference Providers; sin token, la UI y la recuperacion de preguntas funcionan pero la ejecucion del LLM devuelve error de configuracion.
- El OCR requiere `pytesseract` y el binario de Tesseract instalado; si no esta disponible, el procesamiento de imagenes se limita a metadatos y vision via modelo HF.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion externa.
- No se han publicado resultados de benchmarks del agente en GAIA; el rendimiento real es desconocido.
- La calidad de las respuestas depende enteramente del LLM subyacente configurado en `HF_MODEL_ID`.
- Riesgo de alucinacion heredado del LLM y de la busqueda web; el agente no incorpora verificacion factual independiente mas alla de la normalizacion exact-match.
- Idiomas soportados no documentados; el benchmark GAIA esta mayoritariamente en ingles.
- Licencia MIT permite uso comercial del codigo, pero el uso comercial del LLM subyacente queda sujeto a la licencia de dicho modelo.
- La fecha de creacion indicada (2026-12-06) es futura respecto a la informacion habitual de repositorios; conviene verificar la vigencia del proyecto antes de integrarlo.
- El envio de respuestas a la API de scoring es explicito y manual, lo que limita la automatizacion completa de evaluaciones por lotes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sameer2414/gaia-ai-agent
- API de scoring de GAIA (referenciada en la model card): https://agents-course-unit4-scoring.hf.space
- smolagents (framework utilizado): https://github.com/huggingface/smolagents
- Hugging Face Agents Course: https://huggingface.co/learn/agents-course
- Benchmark GAIA: https://huggingface.co/spaces/gaia-benchmark/leaderboard
