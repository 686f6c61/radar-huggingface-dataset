# tunedtensor/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es una cuantizacion en formato GGUF del modelo Meta Muse Glimmer 1.5 30B, distribuida por el usuario tunedtensor. El artefacto principal es un unico fichero Q4_K_M de 16,94 GB (~70 % menos que los 55,71 GB de los pesos BF16 originales) que incluye tokenizador y plantilla de chat, pensado para ejecutarse en llama.cpp sin necesidad de descargar el checkpoint BF16 completo.

El repositorio corresponde a una exportacion solo de texto: la plantilla embebida soporta mensajes system, user y assistant, usa el ajuste de razonamiento bajo de Meta (low reasoning) y abre el canal de respuesta directa. No incluye herramientas (tools) ni fecha actual, y no admite entradas de vision.

Su relevancia radica en que permite ejecutar un modelo de aproximadamente 27.850 millones de parametros en hardware de gama alta de consumo o estaciones compactas como la NVIDIA DGX Spark, con una degradacion medida muy pequena frente al BF16 en tareas de seleccion multiple y generacion (1,4 y 1,0 puntos porcentuales respectivamente en las muestras evaluadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Meta; cuantizado a GGUF) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 4096`; limite del modelo base no especificado) |
| Tipos de cuantizacion | Q4_K_M (mixed precision por tensor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 original en el repo base |

## Arquitectura y entrenamiento

No se proporcionan detalles de arquitectura (tipo de transformer, atencion, atencion lineal o SSM) en la informacion disponible. Los metadatos del Hub indican un modelo base `meta-models/Muse-Glimmer-1.5-30B` del que esta ficha es una cuantizacion (`base_model_relation: quantized`), sin destilacion ni entrenamiento adicional: la cuantizacion se realizo directamente desde el checkpoint BF16 fijado (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`) con TT 0.38.0 y llama.cpp (commit `84e908c625fb60992b4cdef8180fb12fa9b4c4bf`).

Q4_K_M mezcla precisiones entre tensores. La cuantizacion se ejecuto en una NVIDIA DGX Spark de 128 GB. No se informa del numero de tokens de entrenamiento, la composicion del dataset ni de si el modelo base uso RLHF o DPO. La model card menciona que la plantilla embebida emplea el ajuste de razonamiento bajo de Meta y omite el canal de herramientas.

## Capacidades

- Generacion de texto conversacional en formato system/user/assistant mediante la plantilla de chat incluida.
- Seleccion multiple y respuestas cortas de conocimiento general (evaluado en ARC-Challenge, WinoGrande, HellaSwag y MMLU).
- Razonamiento aritmetico de varios pasos (evaluado en GSM8K).
- Evaluacion y razonamiento sobre codigo en modo out-of-context (evaluado en CRUXEval-O).
- Generacion de llamadas a funciones en formato JSON (evaluado en BFCL v3 simple, aunque la plantilla embebida omite las herramientas).
- Seguimiento de instrucciones en formato estricto (evaluado en IFEval strict).
- Modo de razonamiento bajo por defecto en la plantilla, con respuesta directa.
- Capacidades multilingues: no disponible.
- Vision y audio: no soportadas (exportacion solo de texto).
- Etiquetas think: la plantilla usa el ajuste de razonamiento bajo de Meta; no se describe el tratamiento explicito de dichas etiquetas.

## Casos de uso

- Asistente conversacional local en puesto de trabajo: con 16,94 GB de fichero y llama.cpp en una GPU de 24 GB o superior, permite mantener conversaciones multi-turno con `llama-cli -hf tunedtensor/Muse-Glimmer-1.5-30B-GGUF:Q4_K_M -c 4096` sin servicios en la nube.
- Generacion asistida de codigo offline: el modelo mantiene practicamente intacto el rendimiento de GSM8K y CRUXEval-O tras cuantizar (123/128 y 78/128 frente a 123/128 y 82/128 en BF16), lo que lo hace util para completar y revisar fragmentos de codigo en entornos sin conexion.
- Prototipado de pipelines de function calling: aunque la plantilla no declara herramientas, el modelo obtiene 114/128 en BFCL v3 simple proponiendo un JSON de llamada, por lo que se puede usar como generador de argumentos estructurados en demos y pruebas internas.
- Investigacion con presupuesto de VRAM reducido: para experimentos academicos se puede reproducir la cuantizacion con el spec `builtin:muse15-30b-gguf` de TT y comparar contra los resultados BF16 (referencia en `benchmark.json`).
- Evaluacion comparativa de cuantizaciones: al publicarse resultados BF16 y Q4_K_M sobre las mismas muestras y semillas (42 y 2026), este repositorio sirve como caso de estudio de perdida de calidad al cuantizar a 4 bits.
- Despliegue en estaciones de trabajo tipo DGX Spark: el autor verifico el flujo completo en una Spark de 128 GB, por lo que es una opcion directa para entornos donde no se quiere servir el checkpoint BF16 de 55,71 GB.
- Clasificacion y respuesta a preguntas de opcion multiple: el 84,55 % de acierto en la bateria de 2.000 preguntas lo hace adecuado para tareas de evaluacion interna y filtrado de contenidos.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el checkpoint BF16 (Transformers) con el GGUF Q4_K_M en llama.cpp sobre la misma DGX Spark:

| Tarea | BF16 | Q4_K_M GGUF |
|---|---:|---:|
| ARC-Challenge | 473 / 500 | 471 / 500 |
| WinoGrande | 380 / 500 | 372 / 500 |
| HellaSwag | 458 / 500 | 448 / 500 |
| MMLU | 405 / 500 | 400 / 500 |
| **Seleccion multiple (total)** | **1.716 / 2.000 (85,80 %)** | **1.691 / 2.000 (84,55 %)** |
| GSM8K | 123 / 128 | 123 / 128 |
| CRUXEval-O | 82 / 128 | 78 / 128 |
| BFCL v3 simple | 114 / 128 | 114 / 128 |
| IFEval strict | 98 / 128 | 97 / 128 |
| **Respuestas generadas (total)** | **417 / 512 (81,45 %)** | **412 / 512 (80,47 %)** |

Condiciones: seleccion multiple con dos muestras disjuntas de 250 items por tarea (semillas 42 y 2026); generacion con 128 prompts por tarea, decodificacion greedy y limites de 320 tokens (GSM8K), 128 (CRUXEval-O y BFCL) y 1.024 (IFEval). Contando como fallo las respuestas que alcanzaron el limite de tokens, los totales bajan a 415/512 (BF16) y 408/512 (GGUF). No se ejecutaron herramientas reales en BFCL.

## Requisitos de hardware

- VRAM/ memoria: el fichero Q4_K_M ocupa 16,94 GB; hay que sumar la cache de contexto, el runtime y buffers de trabajo. No se publican cifras de memoria total observada.
- GPU recomendadas: NVIDIA DGX Spark (128 GB) fue el hardware usado por el autor. No se publican mediciones en A100, H100 ni RTX.
- GPU de consumo: el autor no confirma explicitamente que quepa en tarjetas de 24 GB; en la practica, un fichero de 16,94 GB mas contexto a 4096 tokens queda cerca del limite de 24 GB y requeriria pruebas propias.
- Opciones de despliegue: llama.cpp (libreria declarada), via `llama-cli -hf` o con el fichero local; el repo incluye `endpoints_compatible` y etiqueta `dgx-spark`.
- Latencia y throughput: no disponibles.
- Requisito de version: se indica "una build reciente de llama.cpp con soporte para Muse Glimmer".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tunedtensor/Muse-Glimmer-1.5-30B-GGUF (Q4_K_M) | ~27,85 B | no disponible | GGUF | apache-2.0 | HF, 0 descargas en el momento de la ficha |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~27,85 B | no disponible | BF16 (safetensors) | apache-2.0 | HF, checkpoint base |
| Otras cuantizaciones o modelos de ~30 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de otros modelos comparables en la informacion disponible, por lo que solo se compara la cuantizacion frente a su propio checkpoint base: misma arquitectura y licencia, con mejoras de 70 % en tamano a cambio de 1,25 puntos porcentuales en seleccion multiple y 0,98 puntos en generacion.

## Limitaciones y advertencias

- La model card advierte que las muestras de benchmark son fijas y no establecen la inteligencia general del modelo, la calidad en contexto largo ni el rendimiento en otro hardware.
- Exportacion solo de texto: no admite vision y la plantilla omite herramientas y fecha actual; el soporte de tool calling real no esta garantizado aunque el modelo puntue bien en BFCL.
- El canal de razonamiento se fija al ajuste bajo de Meta, por lo que no se expone el modo de razonamiento completo.
- La cuantizacion Q4_K_M puede degradar tareas no evaluadas (idiomas, generacion larga, matematica compleja); las diferencias medidas provienen tanto de la precision de pesos como del runtime.
- Riesgo de alucinacion inherente a un modelo generativo; no hay datos publicados sobre tasas de alucinacion.
- Idiomas soportados no disponibles: la ficha no confirma si el modelo maneja castellano con calidad.
- Licencia apache-2.0 declarada en el repo y en el fichero LICENSE, pero la model card enlaza ademas una politica de uso de Meta (USAGE_POLICY.md); conviene revisar ambas antes de un despliegue comercial.
- El repositorio tenia 0 descargas y 0 likes en el momento de redactar la ficha: no cuenta aun con validacion de la comunidad.
- Requiere una build de llama.cpp con soporte especifico para Muse Glimmer; versiones antiguas fallaran al cargar el fichero.

## Enlaces

- Hugging Face: https://huggingface.co/tunedtensor/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 fijado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- TT 0.38.0: https://github.com/tunedtensor/TT/releases/tag/v0.38.0
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/84e908c625fb60992b4cdef8180fb12fa9b4c4bf
- Spec de comunidad: https://github.com/tunedtensor/community-specs/tree/main/specs/muse15-30b-gguf
- Instrucciones de build: https://github.com/tunedtensor/TT/tree/v0.38.0/examples/single-spec/compression/muse-glimmer-1.5-gguf
