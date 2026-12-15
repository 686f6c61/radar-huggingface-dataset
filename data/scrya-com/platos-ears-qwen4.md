# scrya-com/platos-ears-qwen4

## Resumen

Plato's Ears — Qwen4-35B-A3B es un port independiente de un adaptador audio-texto ("ear") que proyecta representaciones musicales de 2048 dimensiones sobre un modelo receptor congelado, Qwen4-35B-A3B-NVFP4. Lo publica el usuario `scrya-com` en Hugging Face, y el trabajo original (Plato's Ears) procede de `m-e-acc/platos-ears`, con origen en un modelo maestro GLM-5.3-Flash de 4096 dimensiones. El objetivo es dotar de comprensión musical a un modelo de lenguaje sin actualizar ni un solo parámetro del receptor: todo el entrenamiento ocurre "ex-vivo" sobre el puente de audio.

El repositorio no contiene un modelo generativo completo, sino los pesos del puente (`UnitNormPolyphonicEar`), sondas auxiliares, un arnés en C++ sobre `qwengine` y los scripts de entrenamiento y evaluación. La técnica central es Procrustes ortogonal por capas (L04/L08/L12) combinada con atención cruzada de doble flujo ("Cochlea-v3") y conexiones hiper-constreñidas a la variedad de 4 flujos del receptor. El puente se entrenó en 6.000 pasos (238,9 s en una RTX 5090) contra los embeddings congelados de Qwen4.

Es relevante porque propone una vía de adaptación cross-modal barata y reproducible (sin backprop sobre el modelo base) para tareas de teoría musical, con trazas de benchmark verificables publicadas en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente cross-modal sobre receptor transformer Qwen4-35B-A3B (40 capas, 4 flujos residuales); Procrustes ortogonal por capas + atención cruzada dual-stream |
| Parametros totales | No disponible (el repositorio pesa 0,2 GB; el puente `bridge_qwen4_35b_l00_world_ear.pt` ocupa 218 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (receptor Qwen4-35B-A3B-NVFP4); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) para el puente y sondas; C++ (`qwengine_ear.cpp`) para el arnés de inferencia |

## Arquitectura y entrenamiento

El componente principal es `UnitNormPolyphonicEar`, un puente de 2048 dimensiones con normalización unitaria (`mu_u`, `sem_norm=0.43623`). Proyecta embeddings de audio/música al espacio del receptor mediante Procrustes ortogonal ajustado en SVD en las capas L04, L08 y L12, con una atención cruzada de doble flujo denominada Cochlea-v3. El puente se empalma en la capa L00 del receptor y se propaga por los 4 flujos residuales (`ws.X`) del transformer.

El entrenamiento es "zero-backprop": ningún parámetro del receptor Qwen4 se actualiza. El conjunto de datos se construye con un anclaje SVD sin fuga de 2.600 muestras, 1.108 clips de entrenamiento (3.160 ventanas) y 204 clips de test retenidos del `music_theory_gauntlet`. El ajuste Procrustes alcanza `anc_cos=0.8091` en L04, y el puente se entrena en 6.000 pasos (238,9 s en RTX 5090). El arnés C++ permite además anular selectivamente el hashing PLE de n-gramas de la capa 1 (`zero_ple`), lo que se usa en las ablaciones.

## Capacidades

- Comprensión musical cross-modal: clasificación de acordes, arco dinámico, contorno melódico, tempo y cambios de sección.
- Detección de honestidad (el modelo puede responder "no sé" ante preguntas fuera de dominio).
- Empalme de embeddings de audio en las 4 corrientes residuales del receptor mediante `qwengine_ear`.
- Anulación opcional de PLE en capa 1 para aislar el efecto del puente.
- Modo "think" con hasta 768 tokens de razonamiento y extracción posterior a la etiqueta think.
- Verificación de paridad de texto bit-exacta con y sin empalme (`gen_ids` idénticos, p. ej. `17*23` → "391").
- No se reportan capacidades de tool calling, agentes, visión ni audio general más allá del dominio musical evaluado.

## Casos de uso

- Análisis armónico automatizado: clasificar el acorde dominante en fragmentos musicales usando el puente L00 y la cabeza de clasificación; el benchmark reporta 88,33 % en `mt_chord_mode` en el puente puro y hasta 80 % en inferencia viva con modo think.
- Detección de cambios de sección en pistas largas: el puente alcanza 100 % en `mt_section_shift` en L00, útil para indexado y segmentación de catálogos musicales.
- Estimación de tempo robusta: 100 % en `mt_musical_tempo` tanto en L00 como en inferencia viva, adecuado para pipelines de etiquetado automático.
- Seguimiento de contorno melódico para transcripción asistida: 96,88 % en L00 y 87,50–93,75 % en vivo, aplicable a herramientas de notación.
- Filtrado de calidad y control A/B en producción musical: el arnés `song-harness` permite comparar versiones de una misma canción (margen `+0.10178` en el puente L00).
- Investigación en adaptación cross-modal sin reentrenamiento: el repositorio incluye scripts reproducibles (`train_qwen4_ear.py`, `eval_qwen4_live.py`, `ablate_qwen4_live.py`) para replicar el método sobre otros receptores congelados.
- Evaluación de honestidad en asistentes musicales: la cabeza de honestidad alcanza 100 % en L00 y 91,67–100 % en vivo, útil para evitar respuestas inventadas sobre teoría musical.

## Benchmarks y rendimiento

Resultados del puente L00 frente al maestro GLM-5.3 (204 clips retenidos):

| Sistema | Chord (60) | Arc (32) | Contour (32) | Tempo (32) | Shift (24) | Honesty (24) | Overall (204) | A/B (5) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| GLM-5.3 4096-d L00 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 5/5 (+0,01899) |
| Qwen4 2048-d L00 bridge | 88,33 % | 100,0 % | 96,88 % | 100,0 % | 100,0 % | 100,0 % | 97,06 % | 5/5 (+0,10178) |

Inferencia viva con `qwengine_ear` en RTX 5090 (`QWENGINE_PLE_VRAM=0`):

| Brazo | Renorm | zero_ple | α | Think | Chord | Arc | Contour | Tempo | Shift | Honesty | Overall | A/B |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| arm0 | No | Off | 1,0 | Off | 43,33 % | 84,38 % | 87,50 % | 100 % | 54,17 % | 100 % | 73,53 % | 3/5 |
| arm1_zero_ple | No | On | 1,0 | Off | 43,33 % | 87,50 % | 93,75 % | 100 % | 50,00 % | 91,67 % | 73,53 % | 2/5 |
| arm2_zero_ple_alpha15 | No | On | 1,5 | Off | 61,67 % | 90,62 % | 93,75 % | 100 % | 54,17 % | 91,67 % | 79,90 % | 2/5 |
| unit_a15 | Sí | On | 1,5 | Off | 78,33 % | 93,75 % | 90,62 % | 100 % | 62,50 % | 75,00 % | 83,82 % | 3/5 |
| unit_a20 | Sí | On | 2,0 | Off | 78,33 % | 93,75 % | 90,62 % | 100 % | 58,33 % | 91,67 % | 85,29 % | 2/5 |
| unit_a25 | Sí | On | 2,5 | Off | 76,67 % | 87,50 % | 90,62 % | 100 % | 62,50 % | 83,33 % | 83,33 % | 2/5 |
| best_unit_think | Sí | On | 2,0 | 768 tok | 80,00 % | 100,0 % | 87,50 % | 100 % | 50,00 % | 100 % | no disponible (truncado) | no disponible |

La paridad de texto bit-exacta (`splices=[]`, `zero_ple=True` frente a `False`) se verificó en 3 de 3 prompts.

## Requisitos de hardware

- GPU de referencia en las pruebas: RTX 5090 (entrenamiento del puente en 238,9 s y evaluación viva).
- El receptor es Qwen4-35B-A3B en NVFP4, por lo que la inferencia viva requiere una GPU con soporte NVFP4 y VRAM suficiente para el modelo cuantizado (no se especifica la cifra exacta).
- El puente por sí solo ocupa 218 MB y puede evaluarse en GPUs de consumo con PyTorch.
- Despliegue: arnés C++ propio (`qwengine_ear`) sobre `qwengine`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de entrenamiento (238,9 s) y el número de pasos (6.000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento musical | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plato's Ears Qwen4 (este) | Puente de 218 MB sobre receptor 35B-A3B | No disponible | 97,06 % L00 / 85,29 % vivo | Apache 2.0 | Hugging Face |
| Plato's Ears original (`m-e-acc/platos-ears`) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| GLM-5.3-Flash (maestro L00) | 4096-d de embedding | No disponible | 100 % en el gauntlet | No disponible | No disponible en este repo |

No se dispone de datos de otros adaptadores musicales comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un port independiente y no está afiliado a M (e/acc), Rowan, Esoteric Ventures, Stanford Hazy Research ni al equipo de Qwen.
- El repositorio no contiene el receptor Qwen4-35B-A3B-NVFP4: hay que obtenerlo por separado.
- Los scripts incluyen rutas locales del entorno de compilación (`/run/media/johndpope/1TB/...` y `/home/johndpope/models/...`) que deben modificarse.
- El puente rinde por debajo del maestro GLM-5.3 en `mt_chord_mode` (88,33 % frente a 100 %) y en `mt_melodic_contour` (96,88 % frente a 100 %).
- En inferencia viva, la honestidad cae al 75 % en `unit_a15` y el rendimiento en `mt_section_shift` se queda en el 50–62,5 %, muy por debajo del 100 % del L00.
- `unit_a25` sobreajusta y produce corrupción de tokens (se cita el ejemplo "grock").
- La tabla de `best_unit_think` aparece truncada en la model card: el Overall no está disponible.
- El modo think consume hasta 768 tokens adicionales, con el coste de latencia asociado.
- No se especifican idiomas soportados ni sesgos conocidos; el dominio evaluado se limita a teoría musical.
- El uso comercial está permitido por Apache 2.0, pero el receptor Qwen4 tiene su propia licencia que debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/scrya-com/platos-ears-qwen4
- Write-up interactivo: https://scrya.com/platos_ears_qwen4
- Trabajo original: https://huggingface.co/m-e-acc/platos-ears
- Paper referenciado (arXiv:2405.07987): https://arxiv.org/abs/2405.07987
