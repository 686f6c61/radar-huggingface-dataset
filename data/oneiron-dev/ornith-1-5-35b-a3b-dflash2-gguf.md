# oneiron-dev/Ornith-1.5-35B-A3B-DFlash2-GGUF

## Resumen

Ornith-1.5-35B-A3B-DFlash2-GGUF es un modelo borrador (draft model) cuantizado en formato GGUF para decodificación especulativa, publicado por oneiron-dev. No es un modelo de generación autónomo, sino un componente auxiliar diseñado para acelerar la inferencia del modelo objetivo `ornith-ai/Ornith-1.5-35B-A3B`, un transformer MoE de 35.000 millones de parámetros totales y 3.000 millones activos. El borrador se deriva de `jzinno/Ornith-1.5-35B-A3B-DFlash2` y se convierte con el script upstream `convert_hf_to_gguf.py`.

La relevancia de esta ficha radica en que cuantiza y recorta el vocabulario (técnica VocaTrim `d2t`) del borrador DFlash2 para que quepa en memoria junto al modelo objetivo en una GPU de consumo. Según las mediciones del autor en una RTX 4090 con `llama.cpp`, la variante `d2t98k-Q4_0` alcanza 339,30 tok/s frente a los 216,15 tok/s del objetivo sin borrador (1,570x de aceleración), con una longitud de aceptación viva de 3,25 tokens por paso y 20.148 MiB de VRAM pico.

El modelo se distribuye con licencia Apache 2.0, está etiquetado únicamente en inglés y requiere una versión de `llama.cpp` que soporte `--spec-type draft-dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador con 6 capas de ventana deslizante, 8 taps de objetivo, `block_size=16` (DFlash2) |
| Parametros totales | 660.534.784 (según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE el borrador; el objetivo sí es MoE 35B-A3B) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `-c 4096`) |
| Tipos de cuantizacion | Q4_0, Q4_0_D2, Q4_K_M, Q8_0 y variantes con VocaTrim `d2t-65K` y `d2t-98K` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El borrador DFlash2 es un modelo auxiliar de decodificación especulativa que propone `block_size=16` tokens en paralelo para que el modelo objetivo los verifique en una sola pasada. Consta de 6 capas con atención de ventana deslizante y 8 taps que extraen representaciones de capas intermedias del modelo objetivo; la conversión a GGUF preserva los taps exactos por índice 1-based, las secciones de dimensión M-RoPE y los metadatos del tokenizador del objetivo.

Las variantes publicadas aplican cuantización Q4_0 (con selector y proyecciones de convolución causal en F16 en la variante `_D2`) y, en las versiones VocaTrim, recortan el vocabulario del borrador a 65.536 o 98.304 tokens mediante la técnica `d2t`, reduciendo el coste del head de salida. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Decodificación especulativa en paralelo con `block_size=16` tokens por paso.
- Integración directa en `llama.cpp` mediante `--spec-type draft-dflash2` y `-md` para cargar el borrador junto al objetivo.
- Compatibilidad con cualquier GGUF de `Ornith-1.5-35B-A3B` como modelo objetivo.
- Soporte de muestreo greedy (`--spec-draft-sampling greedy`) y probabilístico (`--spec-draft-sampling probabilistic`).
- Longitud de aceptación viva de 3,25 tokens por paso en greedy sobre MT-Bench 80.
- No es un modelo de generación autónomo: no produce respuestas por sí mismo, solo propone tokens candidatos.
- Capacidades multilingües limitadas al inglés según la etiqueta `language: en`.

## Casos de uso

- Aceleración de servidores de chat en producción: cargar el borrador `d2t98k-Q4_0` junto al objetivo `IQ4_XS` en `llama-server` con `--spec-type draft-dflash2` para multiplicar por 1,57 el throughput en una RTX 4090, manteniendo la calidad de salida del objetivo.
- Despliegue en GPU de consumo: con 20.148 MiB de VRAM pico (18.408 MiB del objetivo más 1.740 MiB del borrador), es viable en una RTX 4090 de 24 GB con caché KV `q8_0` y contexto de 4.096 tokens.
- Inferencia de código y matemáticas de alta velocidad: en las categorías `coding` y `math` del benchmark, el borrador alcanza 376,95 y 422,87 tok/s respectivamente (1,743x y 1,957x sobre el objetivo plano), lo que lo hace adecuado para pipelines de generación de código interactiva.
- Extracción estructurada de información: la categoría `extraction` logra 395,45 tok/s (1,834x) con una longitud de aceptación de 3,85 tokens, útil en tareas de parsing y extracción de campos.
- Evaluación comparativa de borradores: servir como referencia reproducible frente a DFlash v1 `Q8_0` (319,70 tok/s) y al DFlash2 `F16` externo (311,19 tok/s) en el mismo banco MT-Bench 80.
- Servicio multi-cliente con muestreo no greedy: con `--spec-draft-sampling probabilistic` y `T=1.0`, `top_p=0.95`, `top_k=20`, mantiene 305,03 tok/s (1,413x) sobre el objetivo plano.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con `llama.cpp` upstream, `question.jsonl` (80 prompts de MT-Bench, 8 categorías balanceadas, decodificación greedy, `q8_0` KV cache, `--spec-draft-n-max 4`):

| Arm | Weighted tok/s | vs Plain | Live acc. len | Peak VRAM (MiB) |
|---|---:|---:|---:|---:|
| Plain target (dos runs en frío) | 216,15 | baseline | — | — |
| `ngram-mod` | 215,06 | 0,995x | — | — |
| DFlash v1 `Q8_0` | 319,70 | 1,479x | 3,07 | — |
| DFlash2 `F16` externo | 311,19 | 1,440x | 3,22 | — |
| DFlash2 Q8_0 (vocab completo) | 325,56 | 1,506x | 3,27 | 19.904 |
| DFlash2 Q4_K_M (vocab completo) | 330,50 | 1,529x | 3,26 | 19.660 |
| DFlash2 Q4_0-mix (vocab completo) | 329,89 | 1,526x | 3,25 | 19.720 |
| DFlash2 Q4_0_D2 (vocab completo) | 329,65 | 1,525x | 3,25 | 19.848 |
| Q4_0_D2 + VocaTrim d2t-65K Q8_0 | 333,21 | 1,542x | 3,19 | 20.112 |
| Q4_0_D2 + VocaTrim d2t-98K Q8_0 | 335,87 | 1,554x | 3,24 | 20.244 |
| Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 335,88 | 1,554x | 3,20 | 20.048 |
| Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 339,30 | 1,570x | 3,25 | 20.148 |

Desglose por categoría de la variante ganadora (`d2t98k-Q4_0`):

| Categoría | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 376,95 | 1,743x | 3,67 |
| extraction | 395,45 | 1,834x | 3,85 |
| humanities | 294,90 | 1,363x | 2,79 |
| math | 422,87 | 1,957x | 4,14 |
| reasoning | 354,98 | 1,641x | 3,42 |
| roleplay | 285,34 | 1,320x | 2,68 |
| stem | 318,82 | 1,476x | 3,04 |
| writing | 314,20 | 1,453x | 2,97 |

## Requisitos de hardware

- VRAM estimada: 1.740 MiB adicionales sobre el objetivo (20.148 MiB pico total con objetivo `IQ4_XS` y KV `q8_0`).
- GPU recomendada: RTX 4090 de 24 GB, única configuración medida en la información proporcionada.
- Cabe en GPU de consumo: sí, en RTX 4090 con contexto de 4.096 tokens y caché KV `q8_0`; no se han publicado mediciones en GPUs de menor VRAM.
- Opciones de despliegue: `llama.cpp` upstream con `--spec-type draft-dflash2` y `llama-server`; no se indica compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: 339,30 tok/s (1,570x sobre objetivo plano) en greedy; 311,80 tok/s con borrador greedy y 305,03 tok/s con borrador probabilístico en muestreo no greedy.

## Comparativa con modelos similares

| Modelo borrador | Formato | Tamaño repo | Licencia | Throughput (tok/s) | Live acc. len | VRAM pico (MiB) |
|---|---|---:|---|---:|---:|---:|
| DFlash2 `d2t98k-Q4_0` (este) | GGUF | 4,4 GB | Apache 2.0 | 339,30 | 3,25 | 20.148 |
| DFlash2 `Q8_0` (vocab completo) | GGUF | no disponible | Apache 2.0 | 325,56 | 3,27 | 19.904 |
| DFlash v1 `Q8_0` | GGUF | no disponible | no disponible | 319,70 | 3,07 | no disponible |
| DFlash2 `F16` externo | GGUF | no disponible | no disponible | 311,19 | 3,22 | no disponible |
| `ngram-mod` (línea base sin borrador neuronal) | integrado en llama.cpp | — | — | 215,06 | — | — |

## Limitaciones y advertencias

- No es un modelo de generación autónomo: solo propone tokens candidatos y requiere el objetivo `Ornith-1.5-35B-A3B` cargado en paralelo.
- Requiere una versión de `llama.cpp` con soporte de `--spec-type draft-dflash2`; versiones anteriores no lo cargarán.
- Solo inglés según la etiqueta `language: en`; el rendimiento en otros idiomas no está documentado.
- Las mediciones de rendimiento proceden de un único entorno (RTX 4090, 80 prompts de MT-Bench, `q8_0` KV cache); no hay datos en otras GPUs ni con contextos mayores.
- El repositorio tiene 0 likes y 1.760 descargas en el momento de la consulta, lo que limita la validación comunitaria independiente.
- Los datos de entrenamiento del borrador no están disponibles, por lo que no se puede evaluar sesgo ni riesgo de alucinación del borrador (aunque la salida final la produce el objetivo).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `ornith-ai/Ornith-1.5-35B-A3B` debe verificarse por separado antes de desplegar en producción.
- El estado del repo (actualizado en diciembre de 2026) sugiere una publicación reciente; conviene comprobar posibles revisiones.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Ornith-1.5-35B-A3B-DFlash2-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo intermedio DFlash2: https://huggingface.co/jzinno/Ornith-1.5-35B-A3B-DFlash2
- Objetivo GGUF de referencia (bartowski): https://huggingface.co/bartowski/Ornith-1.5-35B-A3B-GGUF
- Borrador DFlash v1 comparado: https://huggingface.co/na0x2c6/Ornith-1.5-35B-A3B-DFlash-GGUF
- Borrador DFlash2 F16 externo: https://huggingface.co/Cobra91310/Ornith-1.5-35B-A3B-DFlash2-draft-GGUF
