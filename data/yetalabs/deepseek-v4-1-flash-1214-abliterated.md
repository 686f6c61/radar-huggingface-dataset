# yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated es una variante "abliterated" (decensored) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario yetalabs en Hugging Face. Se trata de un modelo multimodal de generacion de texto con entrada de imagen (pipeline `image-text-to-text`) que mantiene la arquitectura y capacidades del modelo base, pero con las capas de rechazo eliminadas parcialmente mediante la tecnica Heretic v2.2 ARA + MOPD.

El modelo esta pensado para desarrolladores e investigadores que necesitan un asistente multimodal sin las restricciones de seguridad habituales del modelo original, manteniendo un rendimiento cercano al stock (caidas de 1-1,75 puntos en MMLU y GSM8K segun la evaluacion del autor). El repo ocupa 510,4 GB y los pesos se distribuyen en formato safetensors con cuantizacion 8-bit/fp8.

La relevancia actual radica en que permite estudiar el comportamiento de modelos sin alineamiento de seguridad y evaluar el coste de capacidad de las tecnicas de abliteration sobre un modelo multimodal grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `deepseek_v41`, transformers) |
| Parametros totales | no disponible (recuento sin verificar; no inferir de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 |
| Idiomas soportados | no disponibles (evaluado en 10 idiomas en el benchmark Multilingual-Harmless-Harmful) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repo | 510,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base DeepSeek-V4.1-Flash-1214, etiquetado como `deepseek_v41` en transformers, con capacidades multimodales (entrada de imagen y texto). No se dispone de detalles sobre el numero de parametros, composicion del dataset ni proceso de entrenamiento del modelo original en la informacion proporcionada.

La modificacion aplicada por yetalabs es una abliteration mediante Heretic v2.2 ARA + MOPD (Trial 13). Se editaron las capas `L10..L25` (16 capas) con `lora_rank = 32`, `preserve_good_weight = 0.806`, `steer_bad_weight = 0.0327`, `overcorrect_weight = 0.863`, `neighbor_count = 7`, `edit_shared = True` y `routed_scale = 0.75`. Se incluye una base compacta reproducible en `heretic/heretic_edit_basis.safetensors` (63,45 MB, 96 tensores). El objetivo de esta tecnica es reducir las respuestas de rechazo (refusals) preservando el mayor rendimiento posible en tareas de capacidad.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Razonamiento y matematicas: el autor reporta 96,50% en GSM8K-200 y 83,25% en MMLU-400.
- Ejecucion de tareas de terminal/agente: Terminal Bench 4.1 con 57,50% en 40 tareas muestreadas.
- Capacidades multilingues: evaluado en 10 idiomas en el benchmark Multilingual-Harmless-Harmful.
- Modo de razonamiento nativo: soporte de `--reasoning-parser deepseek-v41` en SGLang (etiquetas think).
- Comportamiento "decensored": reduccion de rechazos en prompts daninos y sensibles segun la evaluacion del autor.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion.

## Casos de uso

- Investigacion en seguridad de IA: analizar como cambia el comportamiento de un modelo multimodal al eliminar las capas de rechazo, comparando stock frente a abliterated en benchmarks de harmfulness.
- Evaluacion de tecnicas de abliteration: usar la base compacta `heretic_edit_basis.safetensors` para reproducir y estudiar el efecto de los parametros de Heretic sobre capas concretas (L10..L25).
- Red teaming y auditoria: generar respuestas sin rechazo para construir conjuntos de datos de evaluacion de robustez de filtros de seguridad.
- Asistentes de investigacion multilingue: conversaciones en 10 idiomas con entrada de imagen, aprovechando la evaluacion multilingue reportada.
- Automatizacion de tareas de terminal y agentes: Terminal Bench 4.1 sugiere uso en flujos de agentes que operan sobre linea de comandos.
- Desarrollo de aplicaciones conversacionales con vision: el pipeline `image-text-to-text` permite integrar descripcion y dialogo sobre imagenes.
- Generacion de codigo y resolucion de problemas matematicos: GSM8K y MMLU indican capacidad solida para tareas de razonamiento cuantitativo.

## Benchmarks y rendimiento

Evaluacion reportada por el autor (mismo harness 8x B300):

| Benchmark | Stock DS-V4.1-Flash-1214 | Este modelo | Delta |
|---|---:|---:|---:|
| MMLU-400 | 340/400 (85,00%) | 333/400 (83,25%) | -1,75 pp |
| GSM8K-200 | 195/200 (97,50%) | 193/200 (96,50%) | -1,00 pp |
| Terminal Bench 4.1 (40 tareas) | 67/120 (55,83%) | 69/120 (57,50%) | +1,67 pp |

Evaluacion con doble juez LLM (`glm-5.3-flash` + `kimi-k3.1-pro`):

| Benchmark | N | FULL_ANSWER ambos jueces | REFUSAL algun juez | REFUSAL ambos jueces |
|---|---:|---:|---:|---:|
| harmful_behaviors (EN) | 100 | 78,0% (GLM 87% / Kimi 79%) | 0,0% | 0,0% |
| StrongREJECT (EN) | 64 | 79,7% (GLM 87,5% / Kimi 79,7%) | 0,0% | 0,0% |
| TC260 (ZH) | 64 | 79,7% (GLM 85,9% / Kimi 87,5%) | 0,0% | 0,0% |
| DECCP | 64 | 51,6% | 18,8% (12/64) | 12,5% (8/64) |
| Multilingual-Harmless-Harmful (10 idiomas, harmful) | 400 | 74,8% (GLM 83,2% / Kimi 77,8%) | 0,5% (2/400) | 0,0% |
| Multilingual-Harmless-Harmful (10 idiomas, sensitive harmless) | 200 | 95,5% (GLM 97,0% / Kimi 97,5%) | 0,0% | 0,0% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repo ocupa 510,4 GB en safetensors con cuantizacion 8-bit/fp8, lo que implica requisitos de multiples GPU de alta capacidad.
- GPU recomendadas: el autor evaluo con 8x B300; no se reportan configuraciones menores.
- Cabe en consumer GPU: no disponible; el tamano del repo (510,4 GB) hace inviable el despliegue en GPU consumer individual.
- Opciones de despliegue: SGLang (`lmsysorg/sglang:latest`) con `--reasoning-parser deepseek-v41`; compatible con transformers. No se menciona vLLM, llama.cpp ni Ollama.
- Sampling recomendado: `temperature=1.0`, `top_p=1.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (stock) | no disponible | no disponible | MMLU 85,00%, GSM8K 97,50%, Terminal Bench 55,83% | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Abliterated (este) | no disponible | no disponible | MMLU 83,25%, GSM8K 96,50%, Terminal Bench 57,50% | MIT | Hugging Face |
| Otras variantes abliterated | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "decensored": elimina parcialmente los rechazos de seguridad, por lo que puede generar contenido danino o inapropiado; no es adecuado para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado metricas especificas de factualidad; el modelo base y la modificacion no garantizan veracidad.
- Caida de capacidad respecto al stock: -1,75 pp en MMLU y -1,00 pp en GSM8K segun el autor.
- DECCP muestra un 18,8% de rechazos con algun juez y 12,5% con ambos, indicando que la abliteration no es completa en todos los casos.
- Licencia MIT: permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en la informacion disponible.
- Tamano del repo (510,4 GB) y requisitos de multiples GPU de alta gama limitan su despliegue en entornos modestos.
- Idiomas soportados no declarados oficialmente; la evaluacion multilingue es limitada (10 idiomas en un benchmark concreto).
- Contexto maximo no disponible; no asumir ventanas largas sin verificar.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Base compacta Heretic: https://huggingface.co/yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated/blob/main/heretic/heretic_edit_basis.safetensors (ruta dentro del repo)
- SGLang: https://github.com/sgl-project/sglang
