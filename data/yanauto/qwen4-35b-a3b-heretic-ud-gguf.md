# yanauto/Qwen4-35B-A3B-Heretic-UD-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-UD-GGUF es una colección de cuantizaciones GGUF de precisión mixta dinámica (estilo UD) construidas por el usuario yanauto sobre el modelo base yanauto/Qwen4-35B-A3B-Heretic, a su vez una variante "abliterated" (sin censura) de la familia Qwen4 en configuración MoE con 35B de parámetros totales y 3B activos. El modelo está pensado para ejecutarse en llama.cpp y despliegues locales, y su rasgo diferencial es una compresión agresiva de la tabla de embeddings por capa (PLE, `per_layer_token_embd`) que reduce drásticamente el tamaño en disco manteniendo el rendimiento en RAM activa.

La ficha técnica reporta 56.376.690.560 parámetros en safetensors (pese al nombre comercial "35B-A3B"), un repositorio de 98,5 GB y licencia Apache-2.0. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen+texto, y los idiomas soportados son inglés y chino. Es relevante ahora porque demuestra que es posible llevar un MoE de este tamaño a tarjetas consumer de gama alta con cuantizaciones IQ2/IQ3 auditadas y con métricas reproducibles de perplejidad y rechazo.

El autor publica benchmarks deterministas (WikiText-2 en inglés y Wikipedia en chino) y una auditoría bilingüe de rechazo, además de recetas reproducibles en GitHub. La variante PLE_Q1_0 es especialmente interesante: reduce el peso en disco un 32,8% adicional a costa de un pequeño incremento de perplejidad en inglés y una degradación notable en chino, lo que la hace recomendable solo para cargas de trabajo en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla de embeddings por capa (PLE, `per_layer_token_embd`) |
| Parametros totales | 56.376.690.560 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ2_XXS, UD-IQ3_XXS, UD-IQ3_XXS-PLE_Q1_0 (también estándar IQ2_XS, IQ3_XXS, IQ4_XS, Q8_0 en el repo base) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, `b13002`, `--allow-requantize` desde `Q8_0` con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parámetros totales y 3B activos por token. La variante Heretic aplica técnicas de "abliteration" para eliminar los mecanismos de rechazo del modelo original, y la variante UD-GGUF añade una optimización de precisión mixta dinámica sobre los tensores: promueve a mayor precisión los tensores "calientes" (attention, ssm_out, shexp, embd, output), reduce bloques poco usados (`blk.40`) y protege las capas MoE tempranas (`blk.0..3`) y tardías (`blk.24..39`).

La innovación principal es la compresión PLE (`per_layer_token_embd`): la tabla de embeddings por capa, que ocupa 11,52 GB en cuantización IQ4_NL, se comprime a 2,88 GB en Q1_0, manteniéndose cacheada en RAM. Esto reduce el tamaño en disco hasta un 32,8% (de 26,32 GB a 17,68 GB en la variante IQ3_XXS) y acelera el prefill un 80,5% y el decode un 16,2% en una GPU L4. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y conversaciones multi-turno (etiqueta `conversational`).
- Entrada multimodal imagen+texto (pipeline `image-text-to-text`).
- Soporte de decodificación especulativa MTP (multi-token prediction), con tasas de aceptación del 49,5% al 54,0% según cuantización.
- Modelo "uncensored"/abliterated: rechaza menos peticiones que el modelo original, con tasas de rechazo medidas del 0,0% al 5,0% en inglés.
- Capacidades de código y matemáticas no verificadas explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local en GPU consumer: la variante UD-IQ2_XXS ocupa 11,88 GB de RAM activa y 11.279 MiB de VRAM en servidor, por lo que cabe en tarjetas de 12-16 GB como la RTX 4070 Ti o RTX 4080, permitiendo ejecutar un MoE de 35B en hardware de gama alta doméstico.
- Servicio de chat bilingüe inglés/chino: el modelo mantiene perplejidad de 8,26 en inglés y 15,43 en chino con IQ3_XXS, adecuado para asistentes conversacionales en ambos idiomas.
- Procesamiento de documentos con imágenes: gracias al pipeline image-text-to-text, puede integrarse en pipelines de extracción de información de capturas, formularios o documentos escaneados combinando imagen y texto.
- Inferencia de alto throughput en servidores L4/T4: la variante PLE_Q1_0 alcanza 427 tok/s de prefill y 82,7 tok/s de decode en L4, útil para servicios con muchas peticiones concurrentes y presupuesto de disco limitado.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated con métricas de rechazo auditadas (RefusalClassifierV2), sirve como base para estudiar comportamientos de rechazo y sesgos en modelos sin censura.
- Prototipado rápido con llama.cpp: la disponibilidad de cuantizaciones IQ2/IQ3 con imatrix permite iterar en estaciones de trabajo sin GPU dedicada de gran memoria, usando `--lazy-mode auto` para descargar capas a RAM.
- Generación de código asistida en local: aunque no hay benchmarks específicos, el modelo puede emplearse en asistentes de código offline en entornos con requisitos de privacidad, siempre que se validen sus capacidades con evaluaciones propias.

## Benchmarks y rendimiento

| Modelo / cuantización | Disco total | RAM activa | PPL EN WT2 | PPL ZH Wiki | Rechazo EN (off/high) | Calidad 5 prompts | Decode L4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| UD-IQ3_XXS | 26,320 GB | 14,789 GB | 8,2627 | 15,4290 | 5,0% / 16,0% | 5/5 | 71,2 tok/s |
| UD-IQ3_XXS-PLE_Q1_0 | 17,680 GB | 14,789 GB | 8,4759 | 19,1597 | 4,0% / 14,0% | 5/5 | 82,7 tok/s |
| UD-IQ2_XXS | 23,410 GB | 11,879 GB | 8,8485 | 17,0869 | 2,0% / 32,0% | 5/5 | 39,3 tok/s (T4) |
| UD-IQ1_M (no publicado) | 21,396 GB | 9,865 GB | 11,0035 | 22,2882 | 2,0% / 54,0% | 3/5 | 78,3 tok/s |
| IQ2_XS estándar | 23,454 GB | 11,923 GB | 9,0903 | — | — | 5/5 | 126,1 tok/s (A100) |
| IQ3_XXS estándar | 26,422 GB | 14,890 GB | 8,2584 | — | — | — | — |
| IQ4_XS estándar | 31,523 GB | 19,992 GB | 8,0087 | 14,6287 | 1,0% / 20,0% | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11.279 MiB (UD-IQ2_XXS), 14.390 MiB (UD-IQ3_XXS y PLE_Q1_0), 9.818 MiB (UD-IQ1_M, no publicado).
- GPU recomendadas: NVIDIA L4 y T4 para las mediciones publicadas; A100 para las cuantizaciones estándar del repo base.
- Cabe en GPU consumer: sí, UD-IQ2_XXS en tarjetas de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090); UD-IQ3_XXS requiere 16-24 GB.
- Opciones de despliegue: llama.cpp `b13002` con `--lazy-mode auto -fa on`; compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: en L4, UD-IQ3_XXS-PLE_Q1_0 alcanza 82,7 tok/s de decode y 427,0 tok/s de prefill; UD-IQ3_XXS logra 71,2 tok/s de decode y 236,6 tok/s de prefill; UD-IQ2_XXS en T4 rinde 39,3 tok/s de decode y 168,6 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL EN WT2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-UD-IQ3_XXS | 56,4B totales / 3B activos | no disponible | 8,2627 | Apache-2.0 | GGUF en este repo |
| Qwen4-35B-A3B-Heretic-UD-IQ2_XXS | 56,4B totales / 3B activos | no disponible | 8,8485 | Apache-2.0 | GGUF en este repo |
| Qwen4-35B-A3B-Heretic (IQ3_XXS estándar) | 56,4B totales / 3B activos | no disponible | 8,2584 | Apache-2.0 | GGUF en repo base |
| Qwen4-35B-A3B-Heretic (IQ4_XS estándar) | 56,4B totales / 3B activos | no disponible | 8,0087 | Apache-2.0 | GGUF en repo base |

No se dispone de datos de benchmarks estándar ni de modelos de otras familias comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de mecanismos de rechazo puede producir contenido inapropiado, ofensivo o peligroso sin filtro; requiere moderación externa en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; la perplejidad baja no garantiza corrección factual.
- La variante PLE_Q1_0 degrada la perplejidad en chino un 24,2% (de 15,43 a 19,16) y eleva el rechazo en chino; solo recomendada para inglés.
- Las cuantizaciones UD-IQ1_M no se publican por caer en un "cliff" de calidad (perplejidad 11,00 y 3/5 en calidad), por lo que no deben usarse en producción.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento correcto en castellano.
- Longitud de contexto no documentada; no se puede planificar el uso en tareas de contexto largo sin verificación previa.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza sin censura del modelo puede implicar obligaciones de moderación según jurisdicción.
- Los benchmarks publicados son del autor y miden perplejidad y rechazo, no capacidades de razonamiento, código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-UD-GGUF
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Repositorio de recetas y código: https://github.com/yanauto/qwen4-heretic
- Paper de referencia: https://arxiv.org/abs/2605.00649
