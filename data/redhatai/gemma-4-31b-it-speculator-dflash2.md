# RedHatAI/gemma-4-31B-it-speculator.dflash2

## Resumen

`RedHatAI/gemma-4-31B-it-speculator.dflash2` es un modelo borrador (draft model) para decodificacion especulativa del algoritmo DFlash2, disenado para acelerar la inferencia de `google/gemma-4-31B-it`. Lo desarrolla RedHatAI y se entrena con la libreria Speculators del proyecto vLLM. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el verificador (Gemma 4 31B-it) valida en paralelo, reduciendo la latencia por token sin alterar la distribucion de salida del modelo base.

El borrador emplea un backbone Qwen3 de 5 capas (clase `DFlash2DraftModel`) con 2.747.321.856 parametros, ventana deslizante de 2.048 tokens, tamano de bloque de 8 y vocabulario completo del verificador (sin podar). Se publica bajo licencia Apache-2.0 en formato safetensors con codigo personalizado (`custom_code`), y su relevancia actual radica en que permite desplegar Gemma 4 31B-it con mayor throughput en vLLM mediante configuracion de decodificacion especulativa, un mecanismo cada vez mas habitual en serving de modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: backbone Qwen3 de 5 capas (draft transformer) para decodificacion especulativa DFlash2 sobre `Gemma4ForConditionalGeneration` |
| Parametros totales | 2.747.321.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de secuencia total de entrenamiento; ventana deslizante de 2.048 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (hereda el chat template del verificador `google/gemma-4-31B-it`) |
| Licencia | apache-2.0 (el verificador Gemma 4 se rige por su propia licencia y terminos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un draft transformer de 5 capas con backbone Qwen3 que extrae estados ocultos de las capas `1, 17, 29, 47, 59` del verificador Gemma 4 31B-it. Opera con ventana deslizante de 2.048 tokens, tamano de bloque de 8, hasta 1.024 anclas (anchors) y vocabulario completo del verificador sin podar. La longitud total de secuencia durante el entrenamiento fue de 8.192 tokens.

Se entreno con la libreria Speculators (ref `442ce1bf4e2f70dd0b45f36e63bd5849fbb35912`, imagen base vLLM `v0.29.0`) sobre respuestas regeneradas de `google/gemma-4-31B-it` a prompts de `mlabonne/open-perfectblend`. La funcion de perdida es mixta: `0.1 * CE + 0.9 * TV` (entropia cruzada y distancia de variacion total). Optimizador Muon con lr 6e-4, weight decay 0.01 y muon_lr 0.001, scheduler coseno, 2 epocas, sharding FSDP activado y gradient checkpointing desactivado. El backend de estados ocultos fue Mooncake (segmento global de 32 GiB, buffer local de 8 GiB, 8 hilos escritores). El entrenamiento se realizo en 1 nodo con 4x NVIDIA A100-SXM4-80GB; la extraccion de estados ocultos uso 4x A100-SXM4-80GB con TP=2, DP=2, `max_model_len` 32.000 y `gpu-memory-utilization` 0.92.

## Capacidades

- No genera texto de forma autonoma: produce tokens candidatos para el verificador `google/gemma-4-31B-it`.
- Acelera la decodificacion especulativa con el metodo `dflash` en vLLM (`num_speculative_tokens: 7` en el ejemplo de despliegue).
- Soporta el chat template del verificador a traves del endpoint `/chat/completions`.
- Acepta entrada de texto y produce salida de texto (segun la model card: Input Text, Output Text).
- Capacidades multilingues, tool calling y modo thinking: heredadas del verificador, no del borrador; la evaluacion se realizo con `enable_thinking: true`.
- No dispone de vision, audio ni otras modalidades propias.

## Casos de uso

- Serving de alta concurrencia con Gemma 4 31B-it: desplegar el verificador junto a este borrador en vLLM con `--speculative-config` para reducir la latencia por token en escenarios de 200 peticiones y concurrencia 16, tal como se evalua en `RedHatAI/speculator_benchmarks`.
- Generacion de codigo asistida: en tareas tipo HumanEval el borrador alcanza una tasa de aceptacion media de 6,21 tokens por paso (93,33% en posicion 0), lo que acelera completado de codigo en IDE o pipelines de revision.
- Razonamiento matematico: en el dataset `math_reasoning` logra la mayor longitud media aceptada (6,88 tokens) con 96,23% de aceptacion en posicion 0, adecuado para cadenas de razonamiento largas.
- RAG sobre documentacion corporativa: en el dataset `rag` mantiene 88,08% de aceptacion en posicion 0 y 5,10 tokens de media, util en sistemas de preguntas y respuestas con contexto recuperado.
- Traduccion automatica de documentos: en `translation` obtiene 86,28% en posicion 0 y 5,03 tokens de media, apropiado para pipelines de traduccion por lotes.
- Agentes con tool calling: en `tool_call` consigue 84,07% en posicion 0 y 4,56 tokens de media, lo que acelera bucles de agente con llamadas a funciones.
- Resumen y redaccion: en `summarization` y `writing` ronda el 82% en posicion 0 con 4,16 y 4,35 tokens de media respectivamente, util en generacion de informes y contenidos.

## Benchmarks y rendimiento

Evaluado con Speculators 0.8.0 sobre vLLM 0.29.0 contra el dataset `RedHatAI/speculator_benchmarks` (`evaluate.py ... throughput`, 200 peticiones, concurrencia maxima 16, temperatura 0, `enable_thinking: true`). Tasas de aceptacion por posicion:

| Dataset | Pos 0 | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Long. media |
|---|---|---|---|---|---|---|---|---|
| HumanEval | 93,33% | 86,27% | 79,71% | 73,61% | 67,95% | 62,67% | 57,78% | 6,21 |
| math_reasoning | 96,23% | 92,25% | 88,38% | 84,43% | 79,99% | 75,53% | 71,46% | 6,88 |
| qa | 78,86% | 61,26% | 47,40% | 37,58% | 30,73% | 25,17% | 20,59% | 4,02 |
| question | 82,31% | 65,10% | 52,27% | 42,67% | 35,90% | 30,65% | 26,26% | 4,35 |
| rag | 88,08% | 76,18% | 64,92% | 55,80% | 48,09% | 41,28% | 35,15% | 5,10 |
| summarization | 82,13% | 65,81% | 51,62% | 40,81% | 31,57% | 24,49% | 19,10% | 4,16 |
| tool_call | 84,07% | 69,21% | 56,50% | 46,84% | 38,87% | 32,89% | 27,51% | 4,56 |
| translation | 86,28% | 74,86% | 63,85% | 55,11% | 47,51% | 40,88% | 34,96% | 5,03 |
| writing | 82,26% | 65,08% | 52,14% | 42,53% | 35,80% | 30,60% | 26,22% | 4,35 |

La model card menciona una comparativa de throughput frente a interactividad (verificador sin speculator frente a verificador con este DFlash2), pero los datos numericos de esa grafica no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM del borrador: 2.747.321.856 parametros en safetensors (tamano de repo 5,5 GB); en bf16 rondaria los 5,5 GB, aunque no se indica cuantizacion disponible.
- VRAM total: debe sumarse la del verificador `google/gemma-4-31B-it` (31B parametros), que domina el consumo.
- GPU recomendadas: el ejemplo de despliegue usa `--tensor-parallel-size 4` con `draft_tensor_parallel_size: 4`, pensado para nodos de 4 GPU (el entrenamiento se hizo en 4x A100-SXM4-80GB).
- GPU consumer: no disponible; el verificador de 31B hace improbable su ejecucion en una sola GPU consumer sin cuantizacion agresiva.
- Despliegue: vLLM (v0.29.0 o superior) con `--speculative-config` y metodo `dflash`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras concretas; la model card referencia una grafica throughput/interactividad sin valores extraidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/gemma-4-31B-it-speculator.dflash2 | 2,75B (borrador) | 8.192 (entrenamiento), ventana 2.048 | Borrador especulativo DFlash2 para Gemma 4 31B-it | apache-2.0 | Hugging Face, 833 descargas, 6 likes |
| google/gemma-4-31B-it | 31B (verificador) | no disponible | Modelo generativo base | licencia Gemma 4 | Hugging Face |
| Otros speculators de RedHatAI | no disponible | no disponible | Borradores especulativos | no disponible | Hugging Face |

No se dispone de datos de otros borradores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el verificador `google/gemma-4-31B-it` y vLLM con soporte del metodo `dflash`.
- La licencia Apache-2.0 cubre el borrador, pero el verificador Gemma 4 esta sujeto a su propia licencia y terminos (ai.google.dev/gemma/terms), que deben revisarse para uso comercial.
- El rendimiento depende del dominio: la tasa de aceptacion cae a 4,02 tokens de media en `qa` y 4,16 en `summarization`, frente a 6,88 en `math_reasoning`.
- Requiere `custom_code` y `trust_remote_code: true` en la configuracion de despliegue, lo que implica ejecutar codigo del repositorio.
- No se han publicado datos de sesgos, alucinacion ni evaluaciones multilingues propios; estas propiedades dependen del verificador.
- Idiomas soportados no disponibles en los metadatos.
- El hardware de validacion no fue registrado ("Validation Hardware: Not tracked").
- La evaluacion se hizo con temperatura 0 y `enable_thinking: true`; el comportamiento con otras configuraciones de muestreo no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/gemma-4-31B-it-speculator.dflash2
- Modelo base (verificador): https://huggingface.co/google/gemma-4-31B-it
- Libreria Speculators: https://github.com/vllm-project/speculators
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de respuestas regeneradas: hf:nm-research/gemma-4-31b-it-responses-open-perfectblend
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
