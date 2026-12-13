# WhitehatD/Ministral-3B-Cortex

## Resumen
Ministral-3B-Cortex es un ajuste fino supervisado (y posteriormente alineado con DPO) del modelo mistralai/Ministral-3-3B-Instruct-2512-BF16, desarrollado por WhitehatD para la competicion White Circle Halo (pista `ft-mistral`) y entrenado con la herramienta Halo. Resuelve un problema concreto: responder preguntas sobre el historial de conversaciones pasadas de un usuario (memoria a largo plazo) razonando brevemente y terminando con una linea `Answer:`. Es el lector de memoria de crag, una herramienta de memoria local para agentes de programacion, por lo que esta disenado para ejecutarse en un portatil.

El modelo tiene 3.849.090.048 parametros y una ventana de contexto de 16.384 tokens segun el protocolo de evaluacion descrito. Su interes radica en que un modelo de 3B, con un ajuste fino relativamente ligero (una epoca sobre 20.432 ejemplos) y una media de pesos con el modelo base (WiSE-FT), mejora de forma sustancial las capacidades de recuperacion temporal y de actualizacion de conocimiento sobre el base, acercandose a modelos mas grandes en la tarea especifica de memoria conversacional.

La relevancia actual esta en la combinacion de tamano reducido, licencia Apache 2.0 y un build de 4 bits de 2.0 GB que permite inferencia en dispositivo con llama.cpp, lo que lo hace viable para herramientas de memoria local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, derivado de Ministral-3-3B-Instruct-2512) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (limite usado en evaluacion; el modelo base escala queries con llama_4_scaling desde esa posicion) |
| Tipos de cuantizacion | 4 bits (build GGUF de 2.0 GB disponible en Ministral-3B-Cortex-GGUF); otras no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo secundario) |

## Arquitectura y entrenamiento
Arquitectura transformer derivada de Ministral 3, con el mecanismo de escalado de queries `llama_4_scaling` que el modelo base activa a partir de la posicion 16.384 (beta 0.1). El ajuste fino es un full fine-tune con Halo SFT (`scripts/training/sft.py`, config `ministral3-3b-memory-sft-v17.yaml`): una epoca sobre 20.432 ejemplos, learning rate 1e-5 con schedule coseno, batch efectivo 32, secuencias de hasta 16.384 tokens, semilla 42 y 626 pasos sobre una H200 en Modal.

Tras el SFT, los pesos se promediaron con el modelo base a razon 0.6 mediante WiSE-FT para conservar matemáticas y conocimiento general (version v17). La version final (v18) anade un paso de DPO para corregir el comportamiento de v17, que recalculaba fechas tras obtener la respuesta y no llegaba a escribirla en aproximadamente 88 de 500 respuestas de LongMemEval. El dataset de entrenamiento es WhitehatD/ministral-cortex-memory-sft. Incluye un mecanismo de herramienta de fechas: el modelo emite llamadas como `<date>2023-05-22 - 14 days</date>` que el arnes resuelve y anade el resultado antes de continuar la generacion.

## Capacidades
- Generacion de texto conversacional y respuesta a preguntas sobre historial de sesiones previas.
- Memoria a largo plazo: razonamiento sobre notas guardadas o historial crudo de sesiones anteriores.
- Razonamiento temporal con herramienta de fechas externa (aritmetica de dias y fechas).
- Actualizacion de conocimiento: manejo de cambios en la informacion del usuario a lo largo del tiempo.
- Razonamiento multi-sesion y multi-hop sobre conversaciones.
- Salida estructurada con linea final `Answer:` que facilita el parseo en pipelines.
- Razonamiento breve (unas 124 palabras por respuesta de media), adecuado para entornos con latencia ajustada.
- Soporte de tool calling limitado a la herramienta de fechas descrita; no se documentan otras capacidades de function calling.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso
- Memoria local para agentes de programacion: integrado como lector de memoria de crag, responde consultas sobre sesiones anteriores del desarrollador en el propio portatil gracias al build GGUF de 2.0 GB y su contexto de 16.384 tokens.
- Asistentes personales con historial: responder preguntas del tipo "que acordamos sobre el despliegue la semana pasada" recuperando y razonando sobre sesiones previas, con soporte de actualizacion de conocimiento para reflejar cambios.
- Atencion al cliente con memoria de cliente: mantener coherencia entre interacciones multi-sesion y resolver preguntas temporales ("cuando se hizo el ultimo pedido") usando la herramienta de fechas.
- Analisis de transcripciones y diarios: extraer respuestas sobre conversaciones largas divididas en sesiones con cabeceras de fecha, aprovechando el rendimiento en razonamiento temporal (72,2% en LongMemEval temporal).
- Agentes de soporte tecnico multi-turno: usar el contexto de 16.384 tokens para mantener el hilo de incidencias y preferencias del usuario en un unico prompt estructurado.
- Despliegue en dispositivo sin GPU dedicada: servir con llama.cpp u Ollama en portatiles para herramientas de productividad que requieran privacidad de datos, ya que el modelo corre en 2.0 GB en 4 bits.
- Evaluacion de sistemas de memoria: usar el modelo como componente de referencia en pipelines de recuperacion aumentada con memoria (CRAG) gracias a su formato de salida parseable.

## Benchmarks y rendimiento
Resultados de la model card, media de tres ejecuciones, con gpt-oss-120b como juez (protocolo `date-recovery-v4`, temperatura 0, limite de 16.384 tokens):

| Benchmark | Base 3B | Cortex |
|---|---|---|
| LongMemEval-500 | 58,7% | 79,5% |
| LongMemEval (300 preguntas fuera del set de desarrollo) | 63,6% | 80,9% |
| LongMemEval knowledge-update | 57,7% | 92,3% |
| LongMemEval temporal reasoning | 47,4% | 72,2% |
| LoCoMo-1540 (categorias 1 a 4) | 65,4% | 74,8% |
| LoCoMo temporal | 34,1% | 69,2% |

Por tipo de pregunta (LongMemEval): multi-sesion 43,9% a 69,7%; preferencia de sesion unica 56,7% a 63,3%; usuario de sesion unica 84,8% a 91,0%; asistente de sesion unica 91,1% a 96,4%. En LoCoMo: single-hop 85,9% a 88,6%; open-domain 47,2% a 41,3% (empeora); multi-hop 46,5% a 51,3%.

Comparativa con otros modelos pequenos en LongMemEval-500 (mejor ejecucion, media de tres): Qwen3-4B-Instruct-2507 348, granite-4.2-3b 308, gemma-4-E4B 308, Phi-4-mini 229, Qwen3.5-4B 438 (con thinking, mediana de unas 1.700 tokens por respuesta frente a 124 de Cortex), Ministral-3-3B-Reasoning 357.

Capacidad general (lm-evaluation-harness 0.4.13, base frente a Cortex): GSM8K 85,75 y 83,78; MMLU-Pro 47,61 y 45,88; ARC-Challenge 83,79 y 85,58; IFEval prompt-level strict 44,55 y 49,72.

## Requisitos de hardware
- VRAM estimada: unos 2,0 GB en cuantizacion de 4 bits (build GGUF); en BF16, aproximadamente 7,7 GB solo para pesos, mas overhead de contexto.
- GPU recomendadas: H200 para entrenamiento (se uso una); para inferencia, cualquier GPU con suficiente VRAM, incluidas RTX 4090, RTX 3090 y GPUs de 8 GB en 4 bits.
- Cabe en GPU de consumo: si, con el build de 4 bits en GPUs de 6-8 GB; en BF16 requiere al menos 10-12 GB para contexto amplio.
- Opciones de despliegue: llama.cpp / llama-server (ruta `/completion` para continuar turnos del asistente), vLLM (con `continue_final_message` y el override `--hf-overrides '{"text_config":{"llama_4_scaling":{"original_max_position_embeddings":16384,"beta":0.1}}}'`), y cualquier servidor compatible con OpenAI que permita continuar un turno del asistente.
- Latencia y throughput: no disponibles; la model card solo indica que genera respuestas de unas 124 palabras de media, mucho mas cortas que modelos con thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LongMemEval-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3B-Cortex | 3,85B | 16.384 | 404/500 (80,8%) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-4B | no disponible | no disponible | 438/500 (87,6%) | no disponible | no disponible |
| Qwen3-4B-Instruct-2507 | no disponible | no disponible | 348/500 (69,6%) | no disponible | no disponible |
| Ministral-3-3B-Reasoning | no disponible | no disponible | 357/500 (71,4%) | no disponible | no disponible |

Cortex supera a Qwen3-4B-Instruct-2507 y a Ministral-3-3B-Reasoning en la tarea de memoria, y queda por debajo de Qwen3.5-4B, que emplea modo thinking con un coste de generacion muy superior (unas 1.700 frente a 124 palabras por respuesta).

## Limitaciones y advertencias
- Solo soporta ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- Entrenado exclusivamente para lectura de memoria conversacional; su capacidad general es ligeramente inferior al base en GSM8K (83,78 frente a 85,75) y MMLU-Pro (45,88 frente a 47,61).
- Empeora en LoCoMo open-domain (41,3% frente a 47,2% del base).
- Depende de la herramienta de fechas para aritmetica temporal fiable; sin ella las fechas son menos precisas.
- Riesgo de alucinacion en preguntas fuera del historial proporcionado; el prompt del sistema exige usar solo la memoria, pero no lo garantiza.
- Requiere un servidor que permita continuar un turno del asistente para el bucle de la herramienta de fechas; no todos los backends lo soportan.
- El contexto util esta limitado a 16.384 tokens; historiales mas largos deben trocearse en sesiones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer sus propias condiciones; verificar antes de produccion.
- Modelo con muy poca traccion (9 descargas, 0 likes en el momento de la consulta); no hay validacion externa independiente de los resultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WhitehatD/Ministral-3B-Cortex
- Build GGUF de 4 bits: https://huggingface.co/WhitehatD/Ministral-3B-Cortex-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/WhitehatD/ministral-cortex-memory-sft
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Repositorio Halo (rama `work`, carpeta `crag-memory/`): https://github.com/WhitehatD/halo
- Herramienta crag: https://crag.sh
- Repositorio Halo de la organizacion: https://github.com/whitecircle/halo
