# staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF

## Resumen

`staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF` es una cuantización GGUF publicada por el usuario `staccs` (bajo la marca "open bake") del modelo `deepseek-ai/DeepSeek-R1-Distill-Llama-70B`, un transformer denso de 70.553.706.560 parámetros derivado de Llama y destilado por DeepSeek a partir de DeepSeek-R1. El repositorio ofrece dos variantes de peso: `lecore-mix` (25,33 GiB de pesos, 27,83 GiB totales) y `Q4_K_M` (39,60 GiB de pesos, 42,10 GiB totales), pensadas para ejecutarse con llama.cpp, Ollama y LM Studio en backends HIP, Vulkan y Metal.

La model card es inusual y conviene leerla con cautela: el autor declara explícitamente que el repositorio está en estado "bake status: OPEN", que la construcción no ha superado su propia puerta de verificación (`forward-reads-circuit: fail`, varias filas en `pending`), que no se ha ejecutado una carga completa con `from_pretrained` y que el checkpoint no contiene un mapa de pesos que respalde las afirmaciones sobre circuitos SHA-256, QWork/1 o Leanify/1. En la práctica, el artefacto útil es una cuantización GGUF de un modelo de razonamiento de 70B con licencia MIT, con mediciones parciales de MMLU y GSM8K sobre subconjuntos.

El interés actual radica en que permite ejecutar un modelo de razonamiento de 70B en hardware de 36 GB (la variante `lecore-mix`) o en equipos de 128 GB como un Strix Halo, algo relevante para desarrolladores que quieren inferencia local sin GPU de datacenter. No obstante, la falta de verificación independiente de las variantes y de los artefactos adicionales obliga a tratar el repositorio como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia `LlamaForCausalLM` (`model_type: llama`) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `lecore-mix` (25,33 GiB de pesos) y `Q4_K_M` (39,60 GiB de pesos) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 72,8 GB); la model card menciona tambien `safetensors` como formato de la familia base |
| Modelo base | `deepseek-ai/DeepSeek-R1-Distill-Llama-70B` |
| Commit upstream | `b1c0b44b4369b597ad119a196caf79a9c40e141e` |
| Commit de bake | `752ccfc98ac5ab8dcd8091759108c3b8a4f3858f6487371522c6a9238fe7291c` |
| Plantilla de chat | ninguna en upstream (segun la model card) |
| Descargas / likes | 6.558 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Llama con 70.553.706.560 parámetros, destilado por DeepSeek a partir de DeepSeek-R1 sobre la base de Llama-3.3-70B (la model card de este repositorio no detalla el dataset de destilación, el número de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo upstream y no están reproducidos aquí). La model card de este repositorio se centra en el proceso de cuantización y no en el entrenamiento: describe un "open bake" con dos ficheros GGUF, `lecore-mix` y `Q4_K_M`, y declara que el modelo no está abliterado ("stock base").

La parte técnica más llamativa de la model card es la sección de "Gate", donde el propio autor documenta que la construcción no ha superado su verificación: `stock-loader` está pendiente porque no se ha ejecutado una carga completa con `from_pretrained`, `base-identity` está pendiente porque el checkpoint upstream es solo metadatos remotos, y `forward-reads-circuit` falla porque el checkpoint preparado no tiene mapa de pesos. También se retiran afirmaciones de la tarjeta anterior sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos. La sección "Work List" enumera tareas abiertas como `host-forward`, `circuit-site`, `circuit-coverage`, `tool-slot` y `trace-return`. En consecuencia, no hay innovaciones técnicas verificadas atribuibles a esta cuantización más allá de la propia cuantización GGUF en dos variantes.

## Capacidades

- Generación de texto en inglés con modo conversacional (etiqueta `conversational` en el Hub).
- Razonamiento de tipo "thinking": el modelo base es un destilado de DeepSeek-R1 y, según la práctica habitual de esa familia, emite etiquetas think antes de la respuesta; la model card de este repositorio no documenta la plantilla de chat (indica "Chat template: none upstream"), por lo que el formato exacto de prompt debe tomarse del modelo base.
- Razonamiento matemático y resolución de problemas de varios pasos, respaldado por los resultados de GSM8K reportados (83,0% estricto, 86,0% flexible sobre los primeros 100 problemas del test).
- Conocimiento general y respuesta a preguntas de opción múltiple, con MMLU 5-shot del 69,8% sobre un subconjunto de 10 preguntas por asignatura.
- Soporte de tool calling: la model card menciona un "tool slot" nativo y sintaxis detectada `openai_tools_jinja` / `deepseek_plain`, aunque la tarea `tool-slot` figura como abierta, por lo que el soporte no está verificado en estos pesos.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no verificadas específicamente en esta cuantización.
- Capacidades multilingües: limitadas al inglés según el campo `language: en` del Hub.
- Capacidades especiales anunciadas pero no verificadas: emisión de `sha256(hex)` y `leanify(fragment)` en el slot de herramientas nativo, con traza de ejecución devuelta en la misma llamada a `generate()`. La propia model card marca estas afirmaciones como no superadas por la puerta de verificación.

## Casos de uso

- Razonamiento matemático local en estaciones de trabajo: con 27,83 GiB totales en `lecore-mix`, el modelo cabe en un equipo de 36 GB de memoria unificada y permite resolver problemas de aritmética y álgebra de varios pasos sin depender de la nube, usando el modo de razonamiento del destilado de R1.
- Asistente de análisis y resumen de documentos técnicos en inglés: la ventana de contexto del modelo base (no disponible en esta ficha) y su calidad en MMLU (69,8% en subconjunto) lo hacen adecuado para resumir documentación, extraer requisitos y responder preguntas sobre textos largos en inglés.
- Generación y revisión de código en pipelines internos: el modelo base de la familia R1-Distill-Llama-70B se usa habitualmente para completar y revisar código; aquí se puede servir con llama.cpp en modo servidor compatible con OpenAI (`endpoints_compatible` en los tags) y conectar a editores o scripts de CI.
- Evaluación de modelos y reproducibilidad de cuantizaciones: el repositorio incluye una tabla comparativa entre `lecore-mix` y una cuantización affine de 3 bits simulada (MMLU 69,8% frente a 25,3%; GSM8K 83,0% frente a 0,0%), lo que lo convierte en un caso de estudio para medir el impacto de esquemas de cuantización agresivos.
- Despliegue en hardware de memoria unificada (Strix Halo de 128 GB): la variante `Q4_K_M` (42,10 GiB totales) cabe en un equipo de 128 GB y permite servir el modelo con llama.cpp sobre ROCm/HIP o Vulkan sin GPU dedicada de datacenter.
- Prototipado de agentes con tool calling en local: los tags `endpoints_compatible` y la sintaxis `openai_tools_jinja` permiten integrar el modelo en frameworks de agentes que hablan el protocolo OpenAI, siempre que se valide empíricamente el soporte de herramientas (la tarea `tool-slot` está abierta).
- Integración en LM Studio para pruebas de escritorio: la model card indica que en un Mac de 36 GB el fichero `lecore-mix` es el que cabe, lo que facilita la evaluación rápida por parte de desarrolladores individuales.

## Benchmarks y rendimiento

La model card reporta mediciones con `lm-eval-harness 0.4.9` sobre los pesos publicados dequantizados a bf16 en GPU. MMLU 5-shot se evaluó sobre las primeras 10 preguntas de cada una de las 57 asignaturas; GSM8K 5-shot sobre los primeros 100 problemas del test (greedy, 320 tokens nuevos, sin plantilla de chat). El propio autor advierte de que son subconjuntos y de que cabe esperar ±2–4 puntos de ruido de muestreo.

| Modelo | MMLU (5-shot) | GSM8K estricto | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 69,8% | 83,0% | 86,0% |
| Affine de 3 bits stock, grupo 64 (simulado) | 25,3% | 0,0% | 0,0% |

No se han publicado resultados de benchmarks del modelo base en la información disponible, ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria para inferencia: `lecore-mix` ocupa 25,33 GiB de pesos y 27,83 GiB totales; `Q4_K_M` ocupa 39,60 GiB de pesos y 42,10 GiB totales, según la tabla de la model card.
- Compatibilidad por tamaño (según la model card): `lecore-mix` no cabe en 24 GB, sí en 36 GB y sí en 128 GB (Strix Halo); `Q4_K_M` no cabe en 24 GB ni en 36 GB, sí en 128 GB.
- GPU recomendadas: no disponible en la información proporcionada. La model card cita backends HIP, Vulkan y Metal, y menciona ROCm, MLX y MPS como "coming" mediante PRs abiertos de TensorFold; en esos PRs no se ha generado ningún token desde ningún checkpoint.
- Cabe en GPU de consumo: no en tarjetas de 24 GB (RTX 4090) con ninguna de las dos variantes; sí en equipos de memoria unificada de 36 GB (Mac) con `lecore-mix` y de 128 GB (Strix Halo) con ambas.
- Opciones de despliegue: llama.cpp (`llama-cli -hf staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF -p "Hello" -n 256`), Ollama (`ollama run hf.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF:Q4_K_M` o mediante Modelfile), LM Studio (buscar `staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF`). La model card advierte de que el loader `lecore` de llama.cpp no está verificado y que el runtime de flota usa el loader stock de llama.cpp para la arquitectura llama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (`lecore-mix`) | 70,55B | no disponible | MMLU 69,8%; GSM8K 83,0% estricto (subconjuntos) | MIT | GGUF en Hugging Face |
| `deepseek-ai/DeepSeek-R1-Distill-Llama-70B` (base) | 70,55B | no disponible | no disponible en la informacion proporcionada | MIT | safetensors en Hugging Face |
| Cuantizacion affine de 3 bits stock, grupo 64 (simulada en la model card) | 70,55B | no disponible | MMLU 25,3%; GSM8K 0,0% | no aplica (simulacion) | no aplica |

No se dispone de datos de otros modelos comparables de la misma categoría (70B de razonamiento destilado) en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: la model card declara "bake status: OPEN" y la puerta de verificación tiene `forward-reads-circuit: fail` y múltiples filas en `pending` (`stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`). No se ha ejecutado una carga completa con `from_pretrained` ni se ha generado ningún token desde los checkpoints de TensorFold.
- Afirmaciones retiradas: la tarjeta anterior afirmaba circuitos SHA-256, QWork/1 y Leanify/1 en los pesos; la versión actual las retira para este commit. Cualquier uso que dependa de esas capacidades debe considerarse no soportado.
- Artefactos sin manifiesto: el repositorio incluye `model-qwencoin-circuits.safetensors` sin manifiesto `qwencoin-circuits.json` que lo cubra, y no hay conversión de esta familia que haya pasado la puerta.
- Loader no verificado: la model card indica que el fichero `lecore-mix` usa un loader `lecore` no verificado; el runtime de flota usa el loader stock de llama.cpp para arquitectura llama.
- Medidas de benchmarks sobre subconjuntos: MMLU con 10 preguntas por asignatura y GSM8K con 100 problemas, con ±2–4 puntos de ruido de muestreo según el propio autor; no son comparables directamente con evaluaciones completas.
- Idioma: solo inglés (`language: en`); no hay soporte multilingüe declarado.
- Plantilla de chat: la model card indica "Chat template: none upstream", por lo que el formato de prompt debe tomarse del modelo base y validarse.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el modelo base es un destilado de razonamiento y, como tal, puede generar cadenas de razonamiento plausibles pero incorrectas.
- Sesgos: no documentados en la información proporcionada.
- Licencia: MIT, permisiva para uso comercial, pero la licencia no cubre la verificación de las afirmaciones técnicas de la model card.
- Caveat de producción: la falta de verificación independiente de las variantes, la ausencia de mediciones de latencia y la dependencia de un loader no verificado desaconsejan su uso en producción sin una validación propia previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- PRs de TensorFold (ROCm, MLX, MPS), sin tokens generados: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio y web del autor (enlaces de la model card, sin relación técnica con el modelo): https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
- Los resultados de búsqueda web devueltos corresponden a un juego de cartas llamado STACCS (BoardGameGeek, STICCY, Amazon) y no guardan relación con este modelo.
