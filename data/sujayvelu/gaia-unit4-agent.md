# Sujayvelu/gaia-unit4-agent

## Resumen

`Sujayvelu/gaia-unit4-agent` no es un modelo de lenguaje con pesos publicados, sino un Space de Hugging Face que contiene una aplicacion Gradio de agente autonomo para el reto GAIA (nivel 1), desarrollada como entrega final de la Unit 4 del Hugging Face Agents Course. El agente esta construido con `smolagents` mediante la clase `CodeAgent` y utiliza como motor de inferencia la API de Google Gemini a traves del endpoint compatible con OpenAI (`OpenAIServerModel`), con `gemini-flash-lite-latest` como modelo por defecto.

El repositorio incluye busqueda web con DuckDuckGo, descarga de paginas con proteccion SSRF, calculo en Python, procesamiento seguro de adjuntos (TXT, MD, JSON, HTML, CSV, TSV, XLSX y PDF) y un formateador de respuestas que extrae la cadena `FINAL ANSWER:` exigida por GAIA. Su relevancia es practica y educativa: sirve como plantilla reproducible de un agente con herramientas acotadas, pruebas simuladas y un flujo de evaluacion local revisable antes de enviar resultados al servidor oficial de GAIA.

No se publican pesos, arquitectura de red neuronal ni datos de entrenamiento propios: toda la capacidad de razonamiento y generacion proviene del modelo Gemini externo que el usuario configure mediante su clave de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de pesos propios; agente `CodeAgent` de `smolagents` sobre la API de Gemini) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica (repositorio de codigo Python y Space Gradio; sin archivos de pesos) |

Parametros de ejecucion configurables del agente:

| Variable | Tipo | Valor por defecto |
|---|---|---|
| `GEMINI_API_KEY` | Secret | Obligatorio |
| `GEMINI_MODEL_ID` | Variable | `gemini-flash-lite-latest` |
| `GEMINI_API_BASE` | Variable | `https://generativelanguage.googleapis.com/v1beta/openai/` |
| `GEMINI_TIMEOUT_SECONDS` | Variable | `120` |
| `GEMINI_MAX_RETRIES` | Variable | `3` |
| `GEMINI_TEMPERATURE` | Variable | `0.0` |
| `AGENT_MAX_STEPS` | Variable | `10` (rango acotado 1-20) |

## Arquitectura y entrenamiento

El proyecto es un agente basado en herramientas, no un modelo entrenado. El nucleo es un `CodeAgent` de `smolagents` con un numero maximo de pasos acotado (por defecto 10, entre 1 y 20), importaciones permitidas mediante lista blanca, proteccion frente a redirecciones SSRF, aislamiento de adjuntos serializado con bloqueo y delimitadores para mitigar inyeccion de prompts. La inferencia se delega en `OpenAIServerModel`, apuntado al endpoint compatible con OpenAI de Google Gemini, con reintentos acotados y sin fallback silencioso a otro proveedor.

El repositorio se organiza en modulos con responsabilidades separadas: `app.py` (runner Gradio oficial con `BasicAgent`, `run_and_submit_all`, `gr.LoginButton` y `POST /submit`), `agent_config.py` (configuracion por variables de entorno sin secretos en codigo ni en logs), `model_factory.py`, `file_processor.py` (descarga y extraccion segura de TXT, MD, JSON, HTML, CSV, TSV, XLSX y PDF), `gaia_agent.py`, `answer_formatter.py` (extraccion, normalizacion y deteccion de incertidumbre de `FINAL ANSWER:`) y un conjunto de pruebas `pytest` con mocks que no consume envios oficiales. No hay datos de entrenamiento, RLHF ni DPO asociados al repositorio.

## Capacidades

- Razonamiento multi-paso acotado mediante el bucle de `CodeAgent`, con limite configurable de pasos.
- Ejecucion de codigo Python con importaciones restringidas por lista blanca, util para calculos y manipulacion de datos.
- Busqueda web mediante DuckDuckGo.
- Descarga de paginas web con proteccion SSRF y control de redirecciones.
- Procesamiento de adjuntos en formatos TXT, MD, JSON, HTML, CSV, TSV, XLSX y PDF.
- Extraccion y normalizacion de la respuesta final en el formato `FINAL ANSWER:` que exige GAIA.
- Deteccion de incertidumbre en las respuestas antes del envio.
- Autenticacion con Hugging Face OAuth para el login del Space y el envio oficial de resultados.
- No soporta vision (pixeles de imagen) ni transcripcion de audio; los adjuntos de esos tipos se descargan y se reportan de forma honesta al agente.
- Capacidades multilingues: dependen exclusivamente del modelo Gemini configurado; no disponibles en la informacion del repositorio.

## Casos de uso

- Evaluacion del reto GAIA nivel 1: el agente responde preguntas que requieren busqueda web, calculo y lectura de adjuntos, y genera un informe local en `local_eval_answers.json` con ID de tarea, pregunta completa, nombre del adjunto, respuesta y errores, revisable antes de cualquier envio.
- Plantilla docente para el Hugging Face Agents Course: el codigo separa configuracion, fabrica de modelo, procesamiento de archivos y agente, lo que permite estudiar buenas practicas de agentes con herramientas acotadas.
- Automatizacion de investigacion web con verificacion: combinando DuckDuckGo y descarga de paginas con proteccion SSRF, el agente puede resolver preguntas factuales que exigen consultar varias fuentes y sintetizar una respuesta unica.
- Procesamiento de documentos adjuntos en flujos de preguntas y respuestas: `file_processor.py` extrae texto de CSV, XLSX, PDF y JSON para que el agente razone sobre el contenido sin exponer el entorno.
- Integracion en pipelines de evaluacion con pruebas simuladas: la suite `pytest` con mocks permite validar el comportamiento del agente sin clave de API ni consumo de envios oficiales, adecuada para CI.
- Despliegue como demo publica en Hugging Face Spaces: el metadata Gradio con `hf_oauth: true` y el `gr.LoginButton` permiten ofrecer una interfaz de evaluacion autenticada.
- Base para agentes de codigo acotados: el patron de importaciones en lista blanca y limite de pasos sirve como esqueleto para asistentes que ejecutan Python de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona un conjunto de validacion sintetico de 5 casos y un flujo de evaluacion local sobre 20 tareas unicas devueltas por la API de puntuacion de GAIA, pero no se incluyen puntuaciones ni metricas de rendimiento.

## Requisitos de hardware

- VRAM para inferencia: no aplica en local, ya que la inferencia se realiza contra la API de Google Gemini; el Space solo ejecuta codigo Python y Gradio.
- GPU recomendadas: no se requiere GPU; el Space puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, no necesita GPU en absoluto.
- Despliegue: Hugging Face Spaces con SDK Gradio 5.50.0, o ejecucion local con `python app.py` tras instalar `requirements.txt`.
- Latencia y throughput: no disponibles; dependen de la cuota y la latencia de la API de Gemini y del limite `AGENT_MAX_STEPS`.
- Cuotas: el autor advierte de que el nivel gratuito de Google AI Studio tiene limites de peticiones por minuto y por dia, y que los prompts del nivel gratuito pueden usarse para mejorar productos de Google.

## Comparativa con modelos similares

No disponible. El repositorio no publica pesos ni metricas que permitan compararlo con modelos de lenguaje; como referencia de categoria, se trata de un agente de codigo sobre API, no de un modelo entrenado.

## Limitaciones y advertencias

- No es un modelo: no hay pesos, arquitectura ni licencia de modelo publicados; la licencia del repositorio figura como no disponible.
- Dependencia total de una API externa: sin `GEMINI_API_KEY` valida el agente no funciona; no hay fallback a otro proveedor por diseno.
- Sin soporte de vision ni de audio: las imagenes y el audio adjuntos se descargan y se reportan, pero no se procesan.
- Riesgo de alucinacion: heredado del modelo Gemini subyacente; el formateador detecta incertidumbre, pero no verifica la veracidad de las respuestas.
- Limite de pasos: `AGENT_MAX_STEPS` esta acotado entre 1 y 20, con valor por defecto 10, lo que puede truncar tareas que requieran cadenas de razonamiento largas.
- Envio oficial de resultados: el runner local no llama a `POST /submit` por defecto; el envio requiere `--submit`, `--answers`, `--agent-code` con una URL HTTPS de repositorio publico propio y la frase exacta de confirmacion `I_HAVE_REVIEWED_THE_ANSWERS`.
- Reintentos: solo se reintenta un HTTP 429 explicito; no se reintentan fallos de red ambiguos tras un POST para evitar envios duplicados.
- Privacidad: en el nivel gratuito de Google AI Studio los prompts pueden emplearse para mejorar productos de Google; conviene revisar la politica antes de usar datos sensibles.
- El autor indica que el Space debe mantenerse publico para el flujo de evaluacion del curso; el README esta truncado en ese punto.
- Sin datos de sesgos, idiomas ni contexto: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sujayvelu/gaia-unit4-agent
- Google AI Studio API Keys: https://aistudio.google.com/apikey
- Endpoint compatible con OpenAI de Gemini (por defecto en la configuracion): https://generativelanguage.googleapis.com/v1beta/openai/
- Documentacion de `smolagents`: no disponible en la informacion proporcionada
- Paper o blog de GAIA: no disponible en la informacion proporcionada
