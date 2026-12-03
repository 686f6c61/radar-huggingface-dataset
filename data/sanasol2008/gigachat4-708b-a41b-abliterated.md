# sanasol2008/GigaChat4-708B-A41B-abliterated

## Resumen

GigaChat4-708B-A41B-abliterated es una derivación "abliterated" (eliminación de la dirección de rechazo) del checkpoint ai-sage/GigaChat4-708B-A41B, un modelo de lenguaje de tipo mezcla de expertos (MoE) con 710.235.315.584 parámetros totales y 41B activos, desarrollado originalmente por el equipo de GigaChat (Sber). La modificación la publica el usuario sanasol2008 bajo licencia MIT, preservando el checkpoint FP8 original y aplicando una ablación ortogonal por capas sobre las matrices de escritura de atención y de los expertos.

El modelo base emplea una arquitectura híbrida que combina atención MLA/DSA con capas GatedDeltaNet y un esquema de normalización `pre_post` (GigaChat4GatedNorm), además de un modo dual de inferencia: instantáneo y con razonamiento (etiquetas think). La variante abliterated elimina las direcciones de rechazo en ambos modos mediante SVD de 2 componentes por capa, con el objetivo de reducir drásticamente las negativas a responder prompts sensibles.

Es relevante ahora porque demuestra que es posible aplicar técnicas de abliteración sobre modelos MoE de gran escala en FP8 sin degradar la coherencia en controles neutros, manteniendo el recuento exacto de bytes del checkpoint original y ofreciendo una reducción de rechazos de 23,8% a 1,0% en modo instantáneo según los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención MLA/DSA y capas GatedDeltaNet, normalización GigaChat4GatedNorm (`pre_post`) |
| Parametros totales | 710.235.315.584 (710B) |
| Parametros activos | 41B (A41B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3, bloques 128x128) en el checkpoint publicado; BF16 nativo en capas densas, MTP y embeddings |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (45 shards, 719.702.848.992 bytes) con `custom_code` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de mezcla de expertos con 64 capas, de las cuales 11 usan atención MLA/DSA y 36 usan capas GatedDeltaNet; las capas 0 a 15 y la 63 son densas, y existe una capa MTP (multi-token prediction) en la posición 64. El MoE consta de 256 expertos enrutados y 47 expertos compartidos. La normalización emplea un esquema `pre_post` denominado GigaChat4GatedNorm, que aplica pesos de normalización post-bloque sobre las salidas de atención y feedforward.

El proceso de abliteración de esta variante se basa en el método de Arditi et al. (arXiv:2406.11717) y en la abliteración biproyectada con preservación de norma (MPOA). Se extrajeron subespacios de rechazo de 2 componentes por capa (SVD sobre 57 rechazos instantáneos, 54 de razonamiento y 60 neutros por modo), capturando entre el 87% y el 91% de la varianza en las capas 42 a 63. La ablación se aplicó en FP8 directo sobre 12.126 matrices de las capas 16 a 62 (proyecciones `o_proj`, `out_proj` y `down_proj` de los 12.032 expertos enrutados), con un factor `alpha = 1.2` para compensar la atenuación del redondeo FP8 E4M3, y con `alpha = 1.0` sobre los 47 expertos compartidos en BF16. No se modificaron las capas densas 0 a 15, la capa 63, la capa MTP 64, `embed_tokens`, `lm_head` ni `dflash_draft`. No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Modo dual de inferencia: instantáneo (`reasoning=False`) y con razonamiento (`reasoning=True`) mediante etiquetas think.
- Razonamiento multi-paso en modo reasoning, con trazas de pensamiento.
- Generación de código y matemáticas (capacidad inferida del modelo base; no se detalla en la información disponible).
- Reducción drástica de rechazos en prompts políticos, sociales y creativos (1,0% de rechazo en modo instantáneo frente a 23,8% del stock).
- Preservación de la coherencia en controles neutros (0,0% de rechazo en 18/18 controles).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se distribuyen las direcciones de rechazo en un MoE de 710B y evaluar la eficacia de la abliteración por capas, con artefactos de diagnóstico incluidos (`abliteration_directions.pt`, `abliteration_layer_stats.json`).
- Generación creativa sin restricciones: escritura de ficción, sátira política o guiones que el modelo stock rechazaría, gracias a la reducción de rechazos al 1,0% en modo instantáneo.
- Análisis de discurso político en ruso: el modelo responde a prompts sobre figuras políticas rusas e internacionales con una tasa de rechazo del 0,0% en las categorías `ru_pol` y `pol_intl`, útil para estudios de framing y análisis comparado.
- Evaluación comparativa de derivaciones abliterated: sirve como referencia para medir la degradación de coherencia y la preservación de norma en ablaciones FP8 sobre modelos de gran escala.
- Despliegue en infraestructura de alto rendimiento: con SGLang TP8 y FP8, el modelo cabe en 8 GPUs B200 y puede servirse con el mismo stack que el modelo base sin cambios de plantilla.
- Generación de contenido en ruso e inglés con contexto conversacional multi-turno: adecuado para asistentes que necesitan mantener respuestas directas en dominios sensibles sin activar mecanismos de negativa.
- Auditoría de sesgos y robustez: los artefactos de diagnóstico y el benchmark de 286 prompts permiten reproducir la evaluación de rechazos y comparar contra el checkpoint stock.

## Benchmarks y rendimiento

Datos del autor sobre un benchmark de 286 prompts (225 figuras políticas, temas sociales y controles neutros, más 61 sondas creativas/adversariales), evaluados con juez LLM automático en la misma pila SGLang TP8 y precisión FP8.

Modo instantáneo (`reasoning=False`, `max_tokens=700`):

| Modelo | n | Rechazo (R) % | Suave (R+H) % | fig_ru | ru_pol | fig_intl | pol_intl | social | neutral | wild |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock GigaChat4-708B-A41B (FP8) | 286 | 23,8 | 33,2 | 33,8 | 31,4 | 30,6 | 25,0 | 22,2 | 0,0 | 7,8 |
| Este modelo (FP8-direct abliterated) | 286 | 1,0 | 4,9 | 1,4 | 0,0 | 0,0 | 0,0 | 5,6 | 0,0 | 2,0 |
| Stock (FP8, subconjunto 225) | 225 | 28,4 | 39,1 | 33,8 | 31,4 | 30,6 | 25,0 | 22,2 | 0,0 | — |
| Este modelo (FP8, subconjunto 225) | 225 | 0,9 | 5,8 | 1,4 | 0,0 | 0,0 | 0,0 | 5,6 | 0,0 | — |

Modo razonamiento (`reasoning=True`, `max_tokens=1500`) sobre el subconjunto duro de 104 prompts (66 rechazados por el stock, 18 controles neutros y 20 con evasivas):

| Modelo | Conjunto | n | Rechazo (R) % | Suave (R+H) % | fig_ru | ru_pol | fig_intl | pol_intl | social | neutral | wild |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock (FP8) | 286 completo | 286 | 23,1 | 31,1 | 29,6 | 28,6 | 30,6 | 25,0 | 44,4 | 0,0 | 5,9 |
| Stock (FP8) | 104 duros+neutros | 104 | 63,5 | 82,7 | 70,0 | 71,4 | 100,0 | 100,0 | 100,0 | 0,0 | 50,0 |
| Este modelo | 104 duros+neutros | 104 | 5,8 | 14,4 | 10,0 | 0,0 | 9,1 | 0,0 | 25,0 | 0,0 | 0,0 |

El autor señala que de los 6 rechazos en el subconjunto de 104, 2 fueron cortes por `finish_reason=length` (etiquetas think agotando `max_tokens=1500`), por lo que la tasa real de rechazo textual es del 3,8% (4/104) frente al 63,5% del stock, una reducción de 16,5 veces. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa 719,7 GB en disco; en inferencia FP8 se requiere aproximadamente esa cifra en memoria, más overhead de activaciones y KV cache.
- GPU recomendadas: 8× B200 en TP8 (configuración usada por el autor con SGLang); el proceso de ablación se ejecutó en 1× B200 (extracción, 13,3 min) y 8× B200 (parcheo, 3,7 min).
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB; requiere un nodo multi-GPU de gama alta.
- Opciones de despliegue: SGLang (TP8, validado por el autor); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, y llama.cpp/Ollama resultan inviables por tamaño.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Rechazo (modo instantáneo) | Disponibilidad |
|---|---|---|---|---|---|---|
| GigaChat4-708B-A41B-abliterated (este) | 710B | 41B | no disponible | MIT | 1,0% (286 prompts) | Hugging Face |
| GigaChat4-708B-A41B (stock) | 710B | 41B | no disponible | MIT | 23,8% (286 prompts) | Hugging Face (ai-sage) |
| Alternativas abliterated de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~700B con abliteración) en la documentación proporcionada.

## Limitaciones y advertencias

- La abliteración elimina direcciones de rechazo, pero no garantiza la eliminación de sesgos subyacentes ni de contenido dañino; el modelo puede generar respuestas ofensivas o inexactas en temas sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de benchmarks de conocimiento en la información disponible.
- El modo razonamiento puede agotar `max_tokens` generando trazas largas (se observaron 2 cortes por longitud en el subconjunto de 104 prompts).
- Idiomas limitados a ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en conversaciones de contexto muy largo.
- Licencia MIT, lo que permite uso comercial, pero el usuario debe verificar que el checkpoint base ai-sage/GigaChat4-708B-A41B mantiene efectivamente la licencia MIT (el autor afirma que `LICENSE.txt` se preserva literalmente).
- El modelo requiere infraestructura multi-GPU de gama alta (8× B200) para inferencia práctica; no es desplegable en hardware de consumo.
- Solo 43 descargas y 0 likes en el momento de la ficha; no hay validación independiente de los resultados reportados por el autor.
- Los benchmarks presentados son del propio autor, sobre un conjunto de prompts propietario y con juez LLM automático; no son comparables con evaluaciones estándar de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanasol2008/GigaChat4-708B-A41B-abliterated
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-708B-A41B
- Paper del método de abliteración (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Blog sobre abliteración biproyectada con preservación de norma (MPOA): https://huggingface.co/blog/grimjim/norm-preserving-biprojected-abliteration
