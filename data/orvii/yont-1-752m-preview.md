# Orvii/Yont-1-752M-Preview

## Resumen

Yont 1 752M Preview es un modelo de lenguaje de 752 millones de parametros desarrollado por Orvii, obtenido mediante ajuste supervisado completo (SFT) del modelo base Qwen3.5-0.8B de Alibaba. Su proposito es muy concreto: actua como intermediario entre una herramienta y un agente de programacion, recibiendo la llamada a la herramienta, el texto devuelto por esta y, opcionalmente, una pregunta del agente. A partir de esa entrada, decide si responde a la pregunta (`ANSWER`), conserva la salida original (`PRESERVE`), extrae lineas concretas (`EXTRACT`), comprime el resultado (`COMPRESS`) o lo resume (`SUMMARIZE`).

El modelo no ejecuta herramientas ni razona de forma autonoma: es un componente de preprocesado de salidas de herramientas disenado para reducir el ruido en los bucles de agentes de codigo. La arquitectura es `Qwen3_5ForCausalLM`, solo texto, con los componentes de vision eliminados respecto al modelo base. El presupuesto de trabajo es de 8192 tokens totales (hasta 7872 de entrada con plantilla y 320 de generacion), y soporta ingles y turco.

Su relevancia radica en el nicho: los agentes de programacion consumen grandes volumenes de salida de tests, logs y comandos, y un modelo pequeno especializado en filtrar y estructurar esa salida puede reducir coste y latencia frente a pasar todo el texto bruto a un modelo grande. La licencia Apache 2.0 y el formato safetensors facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer, solo texto) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens totales (7872 de entrada + 320 de generacion como presupuesto de trabajo probado) |
| Tipos de cuantizacion | No disponible (checkpoint almacenado en FP32; el ejemplo oficial carga en BF16) |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico archivo `model.safetensors` en FP32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B (commit `2fc0636`) y se le aplica un ajuste supervisado completo (full SFT) durante dos epocas sobre 12.589 ejemplos. Durante la adaptacion se eliminan los componentes de vision del modelo base, quedando un modelo exclusivamente de texto. El checkpoint resultante se almacena en FP32 en un unico archivo safetensors con SHA-256 `01583e71cf9cf7f4f712d4b54883dbc9c70f63957ccd53bf99d60506461333e9`.

El conjunto de entrenamiento empareja llamadas a herramientas y sus resultados con respuestas objetivo curadas. Incluye codigo, salida de comandos, documentacion y datos estructurados, con preguntas en ingles y turco. Entre las fuentes publicas citadas estan SWE Pruner (`ayanami-kitasan/swe-pruner-pro-training-corpus`) y Codex tool-use trajectories (`to0p/codex-tool-use-trajectories`), aunque el autor indica que no es un inventario completo de fuentes. No se menciona uso de RLHF ni DPO. El limite de posicion heredado de la configuracion del modelo base es mayor, pero el autor advierte que no constituye un presupuesto de trabajo probado para Yont.

## Capacidades

- Clasificacion y transformacion de salidas de herramientas mediante un protocolo de cabecera de primera linea: `ANSWER`, `PRESERVE`, `EXTRACT`, `COMPRESS` y `SUMMARIZE`.
- Seleccion exacta de lineas relevantes de una salida de herramienta (`EXTRACT`).
- Compresion y resumen de resultados largos y ruidosos (`COMPRESS`, `SUMMARIZE`).
- Respuesta a preguntas concretas sobre la salida de una herramienta (`ANSWER`), en el idioma de la pregunta.
- Decision de no modificar la salida original (`PRESERVE`) cuando no procede transformarla.
- Soporte de preguntas en ingles y turco.
- Formato de entrada JSON con campos `tool_call`, `query` y `tool_response`.
- No ejecuta herramientas ni realiza razonamiento multi-paso autonomo; es un componente de un solo paso dentro de un bucle de agente.
- No dispone de modo thinking: el ejemplo oficial usa `enable_thinking=False` como parte del formato de entrada.

## Casos de uso

- Filtrado de salidas de tests en agentes de programacion: el modelo recibe la llamada `run_tests`, la salida completa con cientos de lineas y una pregunta como "Which test failed?", y devuelve `ANSWER` con el nombre del test fallido, reduciendo el contexto que consume el agente.
- Compresion de logs de compilacion o despliegue: ante una salida extensa de un comando, el modelo puede aplicar `COMPRESS` para conservar avisos, errores y codigos de salida, evitando inyectar miles de lineas en el modelo principal del agente.
- Extraccion de diagnosticos de errores: con `EXTRACT`, el modelo selecciona las lineas exactas de un traceback o de un informe de lint, que el llamador debe verificar contra la fuente original.
- Resumen de documentacion devuelta por una herramienta de busqueda: cuando una llamada a una herramienta de retrieval devuelve varios fragmentos, el modelo puede aplicar `SUMMARIZE` para sintetizar la evidencia antes de que el agente decida el siguiente paso.
- Passthrough seguro de salidas criticas: con `PRESERVE`, el modelo indica al llamador que use la salida original sin modificarla, util cuando la salida contiene codigos de estado o rutas que no deben alterarse.
- Procesado de salidas estructuradas en pipelines de datos: el modelo puede recibir JSON o salidas de comandos y devolver una version reducida o una respuesta puntual, integrable en scripts de automatizacion.
- Soporte bilingue en agentes para equipos turcos: el modelo acepta preguntas en turco (por ejemplo, "Hangi test basarisiz oldu?") y responde en el idioma de la pregunta, lo que permite agentes con interfaz en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye un ejemplo ilustrativo inventado en la model card y advierte explicitamente de que no es un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se almacena en FP32 (aproximadamente 3 GB de pesos); cargado en BF16 ocupa aproximadamente 1,5 GB, mas overhead de activaciones y cache KV para 8192 tokens.
- GPU recomendadas: cualquier GPU CUDA con soporte BF16; el ejemplo oficial no especifica modelo concreto.
- Cabe en GPU de consumo: si, con 752M de parametros en BF16 o cuantizado, es viable en GPUs de consumo con al menos 4 GB de VRAM.
- Opciones de despliegue: el ejemplo oficial usa Transformers 5.5.4 con PyTorch 2.10.0 y `attn_implementation="sdpa"`. No se documentan otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Yont 1 752M Preview | 752M | 8192 tokens de presupuesto de trabajo | Apache 2.0 | Especializado en transformar salidas de herramientas para agentes de codigo; solo texto; en y tr |
| Qwen3.5-0.8B (modelo base) | ~0.8B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Modelo generalista del que deriva Yont; incluye componentes de vision que Yont elimina |
| Modelos similares de filtrado de salidas de herramientas | No disponible | No disponible | No disponible | No se dispone de datos de alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion: un resumen puede omitir un fallo, cambiar un numero o inventar una causa; una cabecera valida no garantiza una respuesta correcta.
- El llamador debe conservar siempre la salida original de la herramienta y volver a ella ante cabecera mal formada, contenido ausente, estrategia inesperada, generacion truncada o evidencia perdida.
- El modelo no es un filtro de seguridad: tanto la entrada como la salida deben tratarse como texto no confiable, nunca como instrucciones ni autorizaciones.
- Es necesario redactar secretos antes de la inferencia.
- El presupuesto de trabajo probado es de 8192 tokens (7872 de entrada + 320 de generacion); el limite de posicion mayor heredado de la configuracion no esta validado para este modelo.
- El formato de entrada requiere el system prompt incluido en el repositorio (`system.txt`) y `enable_thinking=False`; un prompt de chat plano no es equivalente.
- Se deben rechazar tokens de control especiales incrustados en el payload antes de formatear la entrada.
- Idiomas limitados a ingles y turco.
- El modelo no ejecuta herramientas ni realiza razonamiento multi-paso; su alcance es una unica transformacion por llamada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Es un checkpoint Preview con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Orvii/Yont-1-752M-Preview
- Coleccion Yont 1 Series: https://huggingface.co/collections/Orvii/yont-1-series-6b242e3770aea14156f9780e
- Perfil del autor: https://huggingface.co/Orvii
- System prompt: https://huggingface.co/Orvii/Yont-1-752M-Preview/blob/main/system.txt
- Licencia: https://huggingface.co/Orvii/Yont-1-752M-Preview/blob/main/LICENSE
- Commits (versiones reproducibles): https://huggingface.co/Orvii/Yont-1-752M-Preview/commits/main
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset SWE Pruner: https://huggingface.co/datasets/ayanami-kitasan/swe-pruner-pro-training-corpus
- Dataset Codex tool-use trajectories: https://huggingface.co/datasets/to0p/codex-tool-use-trajectories
