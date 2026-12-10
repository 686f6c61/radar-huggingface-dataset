# ThakiCloud/MetisRCA-E4B

## Resumen
MetisRCA-E4B es un modelo especializado en diagnostico de causa raiz de incidentes, desarrollado por ThakiCloud como un fine-tune del checkpoint `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`. Su funcion es recibir un sintoma, una lista de causas candidatas procedentes de un runbook y un conjunto de observaciones de solo lectura identificadas por id, y devolver un unico objeto JSON con la causa raiz demostrable, los identificadores de evidencia que la sustentan, la siguiente herramienta a ejecutar y el estado de confianza. Esta disenado para integrarse como capa de seleccion de evidencia y abtencion dentro de bucles de agentes de diagnostico de incidentes.

El modelo resuelve un problema concreto: forzar a un modelo pequeno a no inventar causas cuando las observaciones no las determinan. Cuando la evidencia es insuficiente, responde `INSUFFICIENT_EVIDENCE` y nombra la siguiente herramienta de solo lectura, lo que permite al agente recoger mas datos y volver a invocarlo. Con aproximadamente 8.000 millones de parametros totales y pesos publicados en BF16 y GGUF, esta pensado para despliegues on-device u on-premise en plataformas Kubernetes, GPU y bases de datos.

La relevancia actual reside en su enfoque en la abtencion calibrada: declara una tasa de causas fabricadas del 0,26% sobre un conjunto de test interno de 1566 filas no vistas. No obstante, el propio autor advierte que en mecanismos nunca vistos durante el entrenamiento queda por debajo de Qwen3.5-4B en una comparativa tipo Cloud-OpsBench (0,783 frente a 0,831) y sobre-abstiene en aproximadamente el 15% de las filas determinables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Nemotron-3.5-Bolt-E4B, tag gemma4); fine-tune con LoRA |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF Q4_K_M, GGUF Q4_K_M-NV, GGUF Q8_0 |
| Idiomas soportados | en |
| Licencia | OpenMDW-1.1 (etiquetada como `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (adaptador PEFT en `adapter/` y pesos BF16 fusionados), GGUF |

## Arquitectura y entrenamiento
El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, un checkpoint de aproximadamente 8.000 millones de parametros con arquitectura transformer decoder-only (el autor lo etiqueta con `gemma4` y `nemotron`). Sobre esa base se aplica un fine-tune mediante LoRA, cuyo adaptador se publica en el subdirectorio `adapter/`, junto con los pesos BF16 fusionados y tres ficheros GGUF. El repositorio incluye tambien un fichero `imatrix` para la cuantizacion GGUF.

El entrenamiento se orienta a una tarea de formato estricto: una llamada por estado de diagnostico, con el contrato fijado en el system prompt y la respuesta limitada a un objeto JSON con las claves `root_cause`, `evidence_ids`, `next_tool` y `confidence_state`. Segun la model card, las etiquetas de entrenamiento provienen de ground truth de benchmark y de reglas, no de un modelo de lenguaje. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo opera con el chat template del checkpoint base y con el modo de razonamiento desactivado (`enable_thinking=False`).

Como innovacion destacable, el autor publica una politica opcional de abtencion en tiempo de inferencia (`abstain_policy.py`, calibrada como v4) que reutiliza los mismos pesos y eleva el top-1 en mecanismos nunca vistos de 0,783 a 0,824 (0,828 en la comparativa tipo Cloud-OpsBench), reduciendo la sobre-abtencion del 15% al 9,4% sin incrementar las causas fabricadas.

## Capacidades
- Diagnostico de causa raiz de incidentes a partir de sintoma, causas candidatas de runbook y observaciones identificadas por id.
- Seleccion de evidencia: devuelve los `evidence_ids` concretos que deciden el diagnostico.
- Abtencion explicita: responde `INSUFFICIENT_EVIDENCE` y propone la siguiente herramienta de solo lectura (`next_tool`) cuando las observaciones no determinan la causa.
- Salida estructurada garantizada en un unico objeto JSON con cuatro campos.
- Soporte de tool calling en el sentido de nombrar la siguiente herramienta de inspeccion, no de invocacion arbitraria.
- Integracion en bucles de agentes multi-paso: cada llamada corresponde a un estado de diagnostico y permite iterar recogiendo mas evidencia.
- Capacidad multimodal declarada por el pipeline (`image-text-to-text`), si bien la model card no documenta tareas de vision.
- Capacidades multilingues limitadas al ingles (`en`).
- No se documenta modo de razonamiento extendido; se usa con thinking desactivado.

## Casos de uso
- Diagnostico automatizado de incidentes en Kubernetes: el modelo recibe el sintoma de alerta, las causas candidatas del runbook y las metricas de los servicios, y devuelve la causa demostrable con los ids de observacion que la sustentan, lo que permite a un operador o a un modelo mayor revisar el veredicto.
- Capa de abtencion en bucles de agentes SRE: cuando las observaciones no bastan, el modelo indica la siguiente herramienta de solo lectura a ejecutar, evitando que el agente cierre un diagnostico sin evidencia suficiente.
- Triaje de alertas en plataformas de GPU y bases de datos: con causas candidatas como fugas de memoria, defectos de codigo o saturacion de CPU o disco, el modelo discrimina entre mecanismos plausibles usando las metricas antes y despues de la alerta.
- Investigacion sobre grounding de evidencia en modelos pequenos: sirve como punto de partida para estudiar como un modelo de ~8B selecciona observaciones decisivas y calibra su abtencion.
- Base para fine-tunes propios sobre otro runbook o formato de telemetria: el adaptador LoRA y los pesos fusionados permiten reentrenar sobre un catalogo de causas distinto manteniendo el contrato JSON.
- Despliegue on-premise con requisitos de privacidad: los GGUF Q4_K_M y Q8_0 permiten ejecutar el modelo en infraestructura local sin enviar telemetria a servicios externos.
- Generacion de informes de post-incidente asistidos: la salida estructurada con causa y evidencia facilita la redaccion automatica de resumenes auditables.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Incident root-cause diagnosis (greedy v4) | metisrca-heldout, split test_unseen (1566 filas, interno) | Top-1 | 0,8727 |
| Incident root-cause diagnosis (greedy v4) | metisrca-heldout, split test_unseen | Evidence F1 | 0,8183 |
| Incident root-cause diagnosis (greedy v4) | metisrca-heldout, split test_unseen | Fabricated-cause rate (menor es mejor) | 0,0026 |

Comparativa declarada en la model card para mecanismos nunca vistos:

| Modelo | Top-1 (Cloud-OpsBench like-for-like) | Sobre-abtencion en filas determinables |
|---|---|---|
| MetisRCA-E4B (sin politica) | 0,783 | ~15% |
| MetisRCA-E4B (con `abstain_policy.py` v4) | 0,828 | 9,4% |
| Qwen3.5-4B | 0,831 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16, aproximadamente 16 GB para los pesos mas overhead de contexto; en GGUF Q8_0, en torno a 8-9 GB; en GGUF Q4_K_M, aproximadamente 5-6 GB. Son estimaciones basadas en el tamano de ~8B parametros, no datos publicados por el autor.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con concurrencia; RTX 4090 o RTX A6000 para BF16 en una sola GPU; GPUs consumer con 8 GB o mas para las variantes GGUF cuantizadas.
- Cabe en GPU consumer: si, con las variantes GGUF Q4_K_M y Q8_0 en tarjetas de 8 GB o mas.
- Opciones de despliegue: transformers con el adaptador PEFT o los pesos fusionados; llama.cpp u Ollama con los ficheros GGUF; vLLM o TGI para servir los pesos BF16. El repositorio incluye `imatrix` para la cuantizacion GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetisRCA-E4B | ~8B | no disponible | Diagnostico RCA con abtencion y salida JSON | OpenMDW-1.1 | Hugging Face (adaptador, BF16, GGUF) |
| Qwen3.5-4B | ~4B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| FleetWorker-E4B | ~8B | no disponible | Etiquetado de tareas en tablero | OpenMDW-1.1 | Hugging Face (ThakiCloud) |
| KO-VoicePersona-E4B | ~8B | no disponible | Persona de voz en coreano (preview) | OpenMDW-1.1 | Hugging Face (ThakiCloud) |

FleetWorker-E4B y KO-VoicePersona-E4B comparten el mismo checkpoint base, licencia y estructura de ficheros, por lo que la comparativa mas directa es dentro de la familia de especialistas de ThakiCloud. Frente a Qwen3.5-4B, el autor reconoce que MetisRCA-E4B queda por debajo en mecanismos nunca vistos sin la politica de abtencion (0,783 frente a 0,831) y practicamente iguala con ella (0,828 frente a 0,831).

## Limitaciones y advertencias
- Rendimiento inferior a Qwen3.5-4B en mecanismos nunca vistos durante el entrenamiento (0,783 frente a 0,831 en comparativa tipo Cloud-OpsBench sin politica de abtencion).
- Sobre-abtencion en aproximadamente el 15% de las filas determinables de mecanismos no vistos; se reduce al 9,4% solo si se aplica la politica opcional `abstain_policy.py`.
- Las etiquetas de entrenamiento provienen de ground truth de benchmark y reglas, no de un modelo de lenguaje, lo que puede limitar la generalizacion a dominios con runbooks distintos.
- Solo soporta ingles (`en`); no hay capacidades multilingues documentadas.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card la etiqueta como `other` con enlace a openmdw.ai.
- Riesgo de alucinacion mitigado pero no eliminado: la tasa declarada de causas fabricadas es del 0,26% sobre el split interno, no verificada de forma independiente.
- Los resultados de benchmarks son internos y no verificados (`verified: false`); no hay evaluaciones en benchmarks estandar publicos.
- El modelo esta disenado para operar con un contrato de prompt estricto y thinking desactivado; usarlo fuera de ese formato puede degradar la calidad de la salida.
- Se recomienda revision humana o de un modelo mayor sobre el veredicto antes de actuar en produccion.
- No se documentan sesgos especificos, longitud de contexto ni datos de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/MetisRCA-E4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Coleccion de especialistas ThakiCloud Bolt E4B: https://huggingface.co/collections/ThakiCloud/thakicloud-bolt-e4b-specialists-6ade97db98b0258cb49447a0
- FleetWorker-E4B: https://huggingface.co/ThakiCloud/FleetWorker-E4B
- KO-VoicePersona-E4B: https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B
