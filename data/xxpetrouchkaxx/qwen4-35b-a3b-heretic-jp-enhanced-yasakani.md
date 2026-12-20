# xxPetrouchkaxx/Qwen4-35B-A3B-Heretic-JP-Enhanced-YASAKANI

## Resumen

Qwen4-35B-A3B-Heretic-JP-Enhanced-YASAKANI es un ajuste fino (fine-tune) en japonés del modelo `yanauto/Qwen4-35B-A3B-Heretic`, a su vez derivado de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `xxPetrouchkaxx` en Hugging Face bajo licencia Apache 2.0 y en el formato propietario `.yq4` de YASAKANI, un motor de inferencia con decodificación especulativa DFlash2. El objetivo declarado es mejorar el rendimiento en japonés, inglés y código sin degradar la velocidad de decodificación del modelo base.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B (35B parámetros totales, ~3B activos) con atención lineal GatedDeltaNet y atención completa en capas concretas. El ajuste se aplica como LoRA (`r=32, alpha=32`, 16,2M parámetros entrenables) sobre las capas 20 a 39, que incluyen 80 tensores Q8_32: expertos compartidos, GatedDeltaNet y atención completa. El resultado se re-quantiza y se empaqueta en un único archivo `.yq4` de 19,2 GB.

Es relevante para quienes despliegan modelos en japonés con el runtime YASAKANI: el archivo es un reemplazo directo (mismo nombre, tamaño y estructura de tensores) del `qwen4_p1_max32.yq4` original, y el autor reporta mejoras de perplejidad en JSQuAD y en inglés/código, así como mayor velocidad en `yasakani bench` respecto al baseline y a la versión oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (GatedDeltaNet atención lineal + atención completa en capas L23, L27, L31, L35, L39) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo, MoE) |
| Longitud de contexto | 524.288 tokens (según `--max-ctx 524288` usado en los benchmarks) |
| Tipos de cuantizacion | Q8_32 (formato nativo `.yq4`); no se documentan otras |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.yq4` (YASAKANI, archivo único `qwen4_p1_max32.yq4`, 19.206.526.656 bytes, SHA-256 `8e69d6d9...b570d`) |

## Arquitectura y entrenamiento

El modelo parte de `yanauto/Qwen4-35B-A3B-Heretic`, una variante "abliterated" (Heretic) del Qwen4-35B-A3B oficial. La arquitectura es MoE con expertos compartidos (`sh.gu`, `sh.down`) y dos tipos de atención: GatedDeltaNet (atención lineal) en 15 capas y atención completa (`qsa.qkv`, `qsa.o`) en 5 capas (L23, L27, L31, L35, L39). El ajuste LoRA se aplica a las capas 20–39 (80 tensores Q8_32) con `r=32, alpha=32` y 16.220.160 parámetros entrenables. Se regulariza con KL-divergencia (`KL=0.3`) frente a la salida del modelo base congelado (`.orig`). El entrenamiento fue de 1 época, learning rate 1.5e-4, acumulación de gradiente 8 y 286 pasos.

Los datos de entrenamiento suman 2.287 ejemplos (1.149.828 tokens, 839.904 tokens con etiqueta de entrenamiento): 1.800 ejemplos sin modo thinking (650 de diálogo multi-turno en japonés de `llm-jp-4.1-thinking-sft-data` y `SyntheticTalk-jp`; 500 de escritura creativa de `Japanese-Creative-Writing-39.6k`; 350 de instrucciones en japonés de `magpie-sft-v1.0`, `aya_dataset` y `llm-jp-instructions`; 300 de replay de CodeAlpaca y MBPP) y 487 ejemplos en japonés con etiquetas think generados por un checkpoint previo (L20 v5) y filtrados para eliminar mezcla de inglés o chino y razonamientos demasiado cortos. Tras el entrenamiento, la LoRA se fusiona en los 80 tensores y se re-quantiza en Q8_32; el resto de tensores (expertos enrutados, `lm_head`, embeddings, capas 0–19) es idéntico byte a byte al modelo base.

## Capacidades

- Generación de texto en japonés e inglés, con especial énfasis en japonés conversacional, escritura creativa y respuestas instructivas.
- Razonamiento con modo thinking (etiquetas think) entrenado específicamente en japonés; el autor recomienda activarlo para problemas aritméticos de varios pasos.
- Generación y edición de código (entrenado con CodeAlpaca y MBPP; evaluado en tareas `code`, `edit_code`, `edit_jsonl` y `edit_jsonl_long` de `yasakani bench`).
- Razonamiento matemático básico (evaluado en MGSM japonés; 80% de acierto con thinking desactivado).
- Capacidades multilingües limitadas a japonés e inglés según la model card.
- Compatible con decodificación especulativa DFlash2 del runtime YASAKANI (el ajuste se diseñó para no degradar el throughput).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente en japonés: el modelo está afinado con 650 ejemplos de diálogo multi-turno en japonés y mantiene la ventana de 524.288 tokens del base, lo que permite conversaciones largas con historial extenso sin truncar.
- Escritura creativa y generación de contenido editorial en japonés: los 500 ejemplos de `Japanese-Creative-Writing-39.6k` y la mejora medida en la tarea `story` de `yasakani bench` (120,7 tok/s frente a 85,9 tok/s de la versión JP39) lo hacen adecuado para generación de narrativa y textos largos.
- Asistentes de programación en japonés: el modelo mantiene capacidades de código (PPL en inglés/código 2,602) y puede integrarse en editores o pipelines que requieran respuestas en japonés con fragmentos de código.
- Edición estructurada de código y JSONL: las tareas `edit_code`, `edit_jsonl` y `edit_jsonl_long` de `yasakani bench` muestran throughput de 450–511 tok/s, útil para herramientas de refactorización o transformación de datos por lotes.
- Razonamiento matemático escolar en japonés: con thinking activado, el modelo afronta problemas de varios pasos (MGSM); con thinking desactivado la tasa de acierto cae al 80%, por lo que debe configurarse el modo thinking en producción.
- Despliegue como reemplazo directo en instalaciones YASAKANI existentes: el archivo `.yq4` es un drop-in del `qwen4_p1_max32.yq4` original, con el mismo nombre, tamaño y estructura de tensores, lo que simplifica la actualización sin cambios en la configuración del runtime.
- Evaluación comparativa interna de modelos en japonés: los benchmarks publicados (JSQuAD, JCommonsenseQA, MGSM, `yasakani bench`) permiten usar este modelo como referencia en pruebas de calidad lingüística.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en una RTX 3090 de 24 GB con YASAKANI 0.7.7 (v6) y 0.7.5 (resto), decodificación greedy, seed 42 y thinking desactivado salvo indicación.

| Benchmark | Metrica | Heretic Baseline | Official Standard (P1 v2) | Variant D (JP39) | JP-Enhanced v6 |
|---|---|---|---|---|---|
| JSQuAD (n=128) | PPL ↓ | 14,297 | 13,882 | 11,696 | 10,983 |
| JSQuAD | PPL extracción QA ↓ | 2,220 | 1,788 | 1,568 | 1,313 |
| JSQuAD | PPL continuación ↓ | 16,393 | 16,137 | 13,556 | 12,837 |
| Inglés y código (n=32) | PPL ↓ | 3,510 | 3,448 | 2,926 | 2,602 |
| JCommonsenseQA (n=200) | Acierto estricto ↑ | 88,5% | 96,0% | 93,5% | 94,0% |
| JCommonsenseQA | Formato válido ↑ | 94,0% | 99,5% | 99,0% | 100,0% |
| JCommonsenseQA | Acierto tolerante ↑ | 92,0% | 96,0% | 94,5% | 94,0% |
| MGSM ja (n=100, sin thinking) | Acierto exacto ↑ | 84,0% | 84,0% | 84,0% | 80,0% |
| MGSM ja | Velocidad ↑ | 212,6 tok/s | 209,1 tok/s | 206,4 tok/s | 234,2 tok/s |
| `yasakani bench --n 512` | Media 4 tareas ↑ | 160,1 tok/s | 154,0 tok/s | 154,9 tok/s | 172,8 tok/s |
| `yasakani bench --edit` | Media 3 tareas ↑ | 467,5 tok/s (2/3) | 444,6 tok/s (3/3) | 458,4 tok/s (2/3) | 472,8 tok/s (3/3) |

Desglose por tarea de `yasakani bench` (tok/s, `qwen4.ple8` mmap, `--max-ctx 524288`):

| Tarea | Baseline | Official | JP39 | v6 |
|---|---|---|---|---|
| `explain` | 143,4 | 139,4 | 122,0 | 137,3 |
| `code` | 213,4 | 226,2 | 201,4 | 223,0 |
| `story` | 83,3 | 76,3 | 85,9 | 120,7 |
| `proof` | 200,2 | 174,1 | 210,4 | 210,3 |
| `edit_code` | 511,5 | 485,1 | 497,1 | 511,5 |
| `edit_jsonl` | 452,7 | 429,4 | 449,8 | 456,6 |
| `edit_jsonl_long` | 438,4 | 419,3 | 428,2 | 450,3 |

El autor advierte de que las diferencias de entorno (YASAKANI 0.7.7 frente a 0.7.5) pueden explicar menos del 0,1% de las diferencias de PPL y parte de las diferencias de velocidad. No se midieron EM/F1 de extracción QA para v6.

## Requisitos de hardware

- VRAM estimada: el archivo `.yq4` ocupa 19,2 GB, por lo que la inferencia requiere al menos ~20 GB de VRAM o memoria unificada.
- GPU recomendadas: RTX 3090 de 24 GB es la plataforma en la que se midieron los benchmarks; cabe con margen en RTX 4090 (24 GB), A100 (40/80 GB) y H100 (80 GB).
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090) con el formato Q8_32 del runtime YASAKANI; no se documenta compatibilidad con GPUs de menos VRAM ni cuantizaciones más agresivas.
- Opciones de despliegue: runtime YASAKANI (versión 0.7.7 recomendada por el autor). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 172,8 tok/s de media en `yasakani bench --n 512`, 234,2 tok/s en MGSM ja, hasta 511,5 tok/s en `edit_code`. La decodificación especulativa DFlash2 depende de que el archivo mantenga el tamaño y la estructura de tensores del original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-JP-Enhanced-YASAKANI (v6) | 35B totales / 3B activos | 524.288 | Apache 2.0 | `.yq4` | Ajuste japonés en capas 20–39; PPL JSQuAD 10,983 |
| yanauto/Qwen4-35B-A3B-Heretic (baseline) | 35B / 3B | 524.288 | Apache 2.0 | `.yq4` | Base sin ajuste japonés; PPL JSQuAD 14,297 |
| xxPetrouchkaxx/Qwen4-35B-A3B-Heretic-JP39-YASAKANI (Variant D) | 35B / 3B | 524.288 | Apache 2.0 | `.yq4` | Versión previa, ajuste solo en capa 39 y `lm_head`; PPL JSQuAD 11,696 |
| Official Standard (P1 v2, `qwen4-35b-a3b-max-quality-32gb-v2.yskn`) | 35B / 3B | 524.288 | Apache 2.0 | `.yskn` | Versión oficial previa al proceso Heretic; acierto estricto 96,0% en JCommonsenseQA |

No se dispone de datos comparativos con modelos de otros ecosistemas (por ejemplo, Qwen2.5 o Llama 3 en japonés) en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una variante "abliterated" (Heretic): se ha eliminado o reducido el comportamiento de rechazo del modelo original, lo que aumenta el riesgo de generar contenido sensible o inapropiado sin filtros adicionales.
- Riesgo de alucinación: como cualquier modelo de 35B con cuantización Q8_32, puede inventar hechos; no se han publicado evaluaciones de factualidad.
- El modo thinking desactivado reduce el acierto en MGSM ja al 80% (frente al 84% de los modelos comparados) y acorta las respuestas (~25% más cortas que JP39); para razonamiento matemático de varios pasos debe activarse el modo thinking.
- El formato `.yq4` es propietario de YASAKANI y no es compatible con los runtimes habituales (vLLM, llama.cpp, TGI); la portabilidad del modelo está limitada a ese ecosistema.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual sin trayectoria verificada; conviene validar el modelo en el caso de uso propio antes de llevarlo a producción.
- Solo se documentan japonés e inglés; el rendimiento en otros idiomas no está evaluado.
- El autor advierte de que las mediciones de v6 se realizaron con YASAKANI 0.7.7 y las del resto con 0.7.5, por lo que parte de las diferencias puede deberse al entorno y no al modelo.
- No se documentan resultados de tool calling, agentes ni capacidades multimodales; no asumir su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxPetrouchkaxx/Qwen4-35B-A3B-Heretic-JP-Enhanced-YASAKANI
- Versión previa (JP39 / Variant D): https://huggingface.co/xxPetrouchkaxx/Qwen4-35B-A3B-Heretic-JP39-YASAKANI
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión oficial YASAKANI: `yasakani-dev/Qwen4-35B-A3B-YASAKANI` (referenciada en la model card)
- Datasets de entrenamiento: `Aratako/Japanese-Creative-Writing-39.6k`, `llm-jp/llm-jp-4.1-thinking-sft-data`, `llm-jp/magpie-sft-v1.0`, `KeisukeMiyamoto/SyntheticTalk-jp`, `CohereLabs/aya_dataset`, `llm-jp/llm-jp-instructions`, `sahil2801/CodeAlpaca-20k`, `google-research-datasets/mbpp` (todos en Hugging Face)
- Benchmarks utilizados: `sbintuitions/JSQuAD`, `sbintuitions/JCommonsenseQA`, `juletxara/mgsm` (todos en Hugging Face)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
