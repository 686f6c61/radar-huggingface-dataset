# YukiHSun/agents-course-final-agent

## Resumen

`YukiHSun/agents-course-final-agent` no es un modelo de lenguaje entrenado, sino un repositorio de código que implementa un agente para la asignatura final del curso de agentes de Hugging Face (Unidad 4, subconjunto GAIA nivel 1). El autor lo publica como entrega del trabajo final y su función es orquestar herramientas externas y un LLM remoto para resolver tareas de razonamiento multi-paso.

El agente no contiene pesos propios: delega la generación en un modelo servido por Groq a través de una API compatible con OpenAI, por defecto `openai/gpt-oss-120b`, configurable mediante la variable de entorno `AGENT_MODEL`. La transcripción de audio se realiza con Groq Whisper. El repositorio empaqueta la lógica de herramientas, la caché de respuestas y el envío automático a la plataforma de evaluación del curso.

Su relevancia es didáctica y de referencia: muestra un patrón completo de agente con tool calling, búsqueda web, lectura de documentos, ejecución de Python y transcripción de audio, además de un flujo de envío de resultados a un endpoint de scoring. No aporta un modelo nuevo, sino una plantilla reproducible de agente para tareas tipo GAIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un agente que orquesta un LLM remoto) |
| Parametros totales | no disponible (depende del LLM configurado; por defecto `openai/gpt-oss-120b`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del LLM configurado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de código Python, sin pesos) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Su arquitectura es la de un agente basado en un bucle de razonamiento y llamadas a herramientas (tool calling) sobre una API compatible con OpenAI servida por Groq. El LLM por defecto es `openai/gpt-oss-120b`, sustituible mediante la variable `AGENT_MODEL`. La transcripción de audio se delega en Groq Whisper.

Las herramientas disponibles son: búsqueda web con DuckDuckGo, descarga de páginas y PDF, búsqueda en Wikipedia, ejecución de Python, lectura de ficheros adjuntos (xlsx, csv, py y texto), transcripción de audio con Whisper y obtención de transcripciones de YouTube. Las respuestas se cachean por tarea en el directorio `cache/` y se envían al endpoint `https://agents-course-unit4-scoring.hf.space/submit`. No se documentan datos de entrenamiento, RLHF ni innovaciones de decodificación, porque no aplica: el comportamiento depende del LLM subyacente.

## Capacidades

- Razonamiento multi-paso mediante un bucle de agente con tool calling.
- Búsqueda web (DuckDuckGo) y búsqueda en Wikipedia.
- Descarga y lectura de páginas web y ficheros PDF.
- Ejecución de código Python para cálculo y manipulación de datos.
- Lectura de ficheros adjuntos en formatos xlsx, csv, py y texto.
- Transcripción de audio mediante Groq Whisper.
- Obtención de transcripciones de vídeos de YouTube.
- Caché de respuestas por tarea para evitar recomputación.
- Envío automático de resultados al endpoint de scoring del curso.
- Capacidades multilingües: no disponibles de forma explícita; dependen del LLM configurado.

## Casos de uso

- Resolución de tareas tipo GAIA nivel 1: el agente encadena búsqueda web, lectura de documentos y cálculo para responder preguntas de razonamiento multi-paso, que es exactamente el escenario para el que fue construido.
- Evaluación de agentes en cursos y talleres: sirve como plantilla reproducible para que alumnos comparen estrategias de tool calling y caché contra el endpoint de scoring.
- Automatización de investigación documental: combina búsqueda en Wikipedia y DuckDuckGo con descarga de PDF para resumir o extraer datos de fuentes dispersas.
- Análisis de ficheros adjuntos: la herramienta de lectura de xlsx, csv y texto permite responder preguntas sobre datos tabulares sin escribir código adicional.
- Transcripción y análisis de audio o vídeo: usa Whisper para audio y el transcriptor de YouTube para extraer y procesar contenido hablado.
- Cálculo y verificación con Python: la ejecución de código permite validar resultados numéricos y evitar errores de aritmética del LLM.
- Prototipado de agentes con API compatible con OpenAI: el patrón de configuración por variable de entorno (`AGENT_MODEL`, `GROQ_API_KEY`) facilita cambiar de modelo sin tocar el código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica en local; el LLM se ejecuta en Groq y el agente solo necesita CPU y memoria para Python.
- GPU recomendadas: no aplica para el agente; para el LLM subyacente, no disponible.
- Cabe en GPU de consumo: sí, el agente en sí no requiere GPU; el modelo remoto no se ejecuta localmente.
- Opciones de despliegue: ejecución directa con `python agent.py run` tras `pip install -r requirements.txt`; requiere `GROQ_API_KEY`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la latencia de la API de Groq y del número de llamadas a herramientas por tarea.

## Comparativa con modelos similares

| Aspecto | agents-course-final-agent | Agentes GAIA de referencia (p. ej. smolagents) | Frameworks de agentes genéricos (LangChain, LlamaIndex) |
|---|---|---|---|
| Tipo | Agente de curso con herramientas fijas | Agentes de referencia para GAIA | Frameworks de orquestación |
| LLM | Groq, por defecto `openai/gpt-oss-120b` | Configurable | Configurable |
| Herramientas | Búsqueda web, PDF, Wikipedia, Python, ficheros, audio, YouTube | Variables según implementación | Amplio ecosistema de integraciones |
| Licencia | no disponible | no disponible | Varía (MIT, Apache-2.0, etc.) |
| Disponibilidad | Repositorio de código en Hugging Face | Repositorios públicos | Paquetes en PyPI |

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene pesos ni puede usarse para inferencia directa sin un LLM externo.
- Depende de la API de Groq y de una `GROQ_API_KEY` propia; sin clave el agente no funciona.
- La licencia no está declarada, lo que impide confirmar si se permite uso comercial.
- No se documentan idiomas soportados; el comportamiento multilingüe depende del LLM configurado.
- El endpoint de envío apunta a la plataforma de scoring del curso, no a un servicio de producción.
- Riesgo de alucinación y de errores en cadena: al encadenar búsqueda, lectura y cálculo, un fallo en una herramienta puede propagarse al resultado final.
- La caché por tarea en `cache/` puede devolver respuestas obsoletas si se reutiliza entre ejecuciones con datos distintos.
- No se han publicado benchmarks ni métricas de rendimiento, por lo que no hay evidencia cuantitativa de su eficacia más allá del contexto del curso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YukiHSun/agents-course-final-agent
- Endpoint de scoring del curso: https://agents-course-unit4-scoring.hf.space/submit
- Curso de agentes de Hugging Face (referencia del contexto): https://huggingface.co/learn/agents-course
- Benchmark GAIA (referencia del subconjunto nivel 1): https://huggingface.co/spaces/gaia-benchmark/leaderboard
