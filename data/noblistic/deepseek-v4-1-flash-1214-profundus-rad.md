# Noblistic/DeepSeek-V4.1-Flash-1214-Profundus-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-Profundus-RAD es un contenedor híbrido en formato RAD2 (`B2-1214-hybrid.rad`, 372,70 GiB) del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario Noblistic y orientado al motor de inferencia Radiance (C++/HIP) sobre GPUs AMD RDNA4 (`gfx1201`). No es el modelo nativo ni una conversión estándar a GGUF/safetensors: es una conversión cuantizada de calidad prioritaria pensada para una máquina con 4 GPU RDNA4 de 32 GB y 256 GB de RAM en configuración TP4.

El modelo base es un transformer híbrido MoE de 763B parámetros totales y aproximadamente 32B activos, con 40 capas de MLA dispersa, 384 expertos (top-6 enrutados más 1 compartido), tabla Engram, borrador DSpark de 3 etapas y torre de visión nativa. El contenedor mantiene la ventana de contexto de 512.000 tokens con YaRN×16 y caché KV en FP8 (E4M3).

Su relevancia es acotada pero específica: es un ejemplo de despliegue de un MoE de gran escala sobre hardware AMD consumer/prosumer mediante un motor alternativo a vLLM o llama.cpp, con decisiones técnicas explícitas (tabla Engram sin pérdida, suelo de cuantización de 2,1 bpw, torre de visión en BF16) y un aviso claro de que se trata de software beta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con MLA dispersa (40 capas), tabla Engram, borrador DSpark de 3 etapas y torre de visión nativa |
| Parametros totales | 763B |
| Parametros activos | ~32B (MoE con 384 expertos: top-6 enrutados + 1 compartido) |
| Longitud de contexto | 512.000 tokens (YaRN×16 integrado) |
| Tipos de cuantizacion | Expertos enrutados: `iq2_xxs` (capas 0-36) e `iq4_nl` (capas 37-39), 2,2453 bpw totales, suelo ≥2,1 bpw; densos/atención/compartidos en `q6_K`; tabla Engram en FP8 nativo con códigos afines `fp8exact`; expertos del borrador en MXFP4; `fc` en INT8 rotado (grupo 128, `fwht128`, escala bf16); caché KV en FP8 E4M3 |
| Idiomas soportados | No disponible |
| Licencia | MIT (contenedor y modelo base); motor Radiance bajo Apache-2.0 |
| Formato de pesos | RAD2 (`.rad`), contenedor propietario del motor Radiance; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido de 40 capas con atención MLA dispersa, 384 expertos por capa (top-6 enrutados más un experto compartido), una tabla Engram de n-gramas, un borrador especulativo DSpark de tres etapas y una torre de visión nativa. La conversión a RAD2 conserva la tabla Engram en FP8 nativo con verificación bit-exacta en escritura (error de cuantización 0,000e+00, 206,00 GiB) y se sirve por streaming desde NVMe local, sin cuantizar. Los expertos enrutados usan cuantización de bloques de 2 a 4 bits y los pesos densos, de atención y compartidos se mantienen en `q6_K`. La torre de visión se conserva en BF16 (0,90 GiB) en RAM del host.

No hay información disponible sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF, DPO u otras etapas de alineamiento). El contenedor añade optimizaciones de inferencia: decodificación especulativa con borrador DSpark (profundidad fija 5, verificación por traversal, aceptación medida 0,45-0,53), una optimización de prefill denominada CED_SKIP que omite el trabajo de contexto de la capa 20 en chunks de prefill sin checkpoint (con guarda `n_ahead >= 2432` tokens) y cuantización rotada INT8 con transformada FWHT128 para la capa `fc` del borrador.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`) mediante torre de visión nativa en BF16.
- Ventana de contexto de 512.000 tokens con YaRN×16, adecuada para documentos largos y conversaciones extensas.
- Decodificación especulativa con borrador DSpark para reducir latencia en generación.
- Caché KV en FP8 E4M3, con ahorro de memoria en contextos largos.
- Soporte de cuantización mixta por capa y por componente (expertos, densos, tabla Engram, torre de visión).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Análisis de documentos extensos: con 512.000 tokens de contexto, el modelo puede ingerir contratos, informes o código de repositorio completos en una sola pasada, útil para resumen y extracción estructurada.
- Procesamiento de documentos con imágenes: la torre de visión nativa permite tareas de image-text-to-text como descripción de capturas, extracción de datos de formularios escaneados o análisis de diagramas técnicos.
- Investigación en inferencia sobre AMD: el contenedor sirve como referencia reproducible para evaluar el motor Radiance y el rendimiento de MoE de gran escala sobre RDNA4 con TP4.
- Evaluación de cuantización de calidad prioritaria: útil para estudiar el impacto de cuantizaciones mixtas (iq2_xxs, iq4_nl, q6_K, FP8 exacto) en un MoE de 763B con verificación bit-exacta de la tabla Engram.
- Servicio de chat de contexto largo en entornos con hardware AMD: despliegue en una máquina de 4 GPU RDNA4 de 32 GB y 256 GB de RAM para conversaciones multi-turno con historial extenso.
- Benchmarking de decodificación especulativa: permite medir aceptación de borrador (0,45-0,53) y throughput de prefill/decode en configuraciones TP4, útil para comparar estrategias de optimización.
- Prototipado de pipelines multimodales en investigación: combinación de visión y contexto largo para tareas de razonamiento sobre documentos mixtos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, KLD, QualityBench) en la información disponible. El autor indica explícitamente que el tablero de calidad formal está pendiente y que el objetivo es un KLD medio ≤ 0,05 frente a la mejor referencia disponible.

Sí se publican mediciones de rendimiento de inferencia en la configuración de referencia (4× Radeon AI PRO R9700 32 GB, 247 GiB de RAM del host, imagen `v290-ds41-w58`, CED_SKIP activado):

| Caso | tok/s pared (CED off → on) | Notas |
|---|---:|---|
| cold 16K | 2.111,9 → 2.234,6 | 7,06 s; solo el primer chunk de 8192 tokens es elegible |
| cold 32K | 2.248,4 → 3.489,8 | 9,02 s |
| cold 60K | 2.207,2 → 3.385,6 | 17,42 s |
| cold 70K | 1.959,3 → 3.977,0 | 17,79 s |
| resume 70K | 19.086,3 → 18.782,5 | 3,77 s; 65.536 tokens en caché |
| live 249K cold request | ~3.267 | TTFT 76,47 s |

Línea base híbrida previa a w58 (fixed-5, sin CED, chunk 2048): pendiente de decodificación de 52,8 tok/s de pared; prefill en frío de 1.571 a 1.860 tok/s según longitud (15.778 a 125.933 tokens); prefijo en caché de 0,21-0,23 s para ~31K-63K tokens. Receipt de arranque: `decode_tps 84,3` (diagnóstico del motor), memoria fijada 120,09 GiB frente a `ttm` 123,64 GiB, aceptación de borrador 0,45-0,53.

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 372,70 GiB en disco; en la configuración de referencia se fijan 120,09 GiB de memoria en GPU con `ttm` de 123,64 GiB, más la tabla Engram (206,00 GiB) en streaming desde NVMe y la torre de visión (0,90 GiB) en RAM del host.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 de 32 GB (RDNA4, `gfx1201`) en TP4, que es la configuración de referencia del autor. Requiere arquitectura `gfx1201`.
- No cabe en GPU consumer de gama alta convencional (RTX 4090, 24 GB) ni en una única GPU de 32 GB: el diseño exige 4 GPU de 32 GB más 256 GB de RAM del host.
- Opciones de despliegue: motor Radiance (C++/HIP) con imagen de referencia `localhost/radiance-prod:v290-ds41-w58` (rama `ds41/prod`, commit `98489c5660051bf92cb10da1b46cea90b41a1289`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. TTFT de 76,47 s en una petición en frío de 249K tokens; decodificación de pared de 52,8 tok/s en la línea base y `decode_tps` de 84,3 en diagnóstico del motor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Profundus-RAD | 763B totales, ~32B activos | 512.000 tokens | MIT | Contenedor RAD2 para Radiance (gfx1201) | Beta; sin benchmarks de calidad publicados |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 763B totales, ~32B activos | No disponible | No disponible | Modelo base en Hugging Face | Referencia nativa del que deriva este contenedor |
| Qwen4-35B-A3B IQ8R (TP2) | ~35B totales, ~3B activos | No disponible | No disponible | Mencionado como lane complementario en el mismo motor | Citado en la model card como comparación de despliegue, no de calidad |

No se dispone de datos de rendimiento de benchmarks de calidad para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Software beta: el autor advierte de "rough edges" y de un fallo conocido de ordenación en el intercambio de modelos del motor, pendiente de corrección.
- No es el modelo nativo: es una conversión híbrida de calidad prioritaria para una máquina concreta (4×32 GB RDNA4 + 256 GB RAM); el port nativo está en la hoja de ruta.
- Sin benchmarks de calidad publicados: no hay KLD ni QualityBench; el objetivo declarado es KLD medio ≤ 0,05 frente a una referencia Q8 de 1214 aún no publicada.
- Decodificación especulativa no bit-idéntica: los lotes de verificación mueven logprobs hasta ~0,26 nats y pueden cambiar un token en empates cercanos; para salida bit-idéntica hay que fijar `num-speculative-tokens: 0`, `draft-coupling: off` y `draft-verify: token`.
- Exactitud de CED_SKIP verificada solo hasta 70K tokens (gate pendiente hasta 500K); fuera de ese rango no hay garantía medida de ausencia de pérdida.
- Dependencia de hardware muy específica: requiere GPUs AMD RDNA4 `gfx1201` y el motor Radiance; no hay rutas de despliegue estándar (vLLM, llama.cpp, Ollama, TGI).
- Dependencia de almacenamiento local: la tabla Engram (206,00 GiB) se sirve por streaming desde NVMe; no hay streaming por red.
- Idiomas soportados no documentados en la información disponible.
- Licencia MIT en el contenedor y en el modelo base; el motor Radiance es Apache-2.0. No se documentan restricciones adicionales de uso comercial.
- Riesgo de alucinación y sesgos: no hay información específica del modelo base en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Noblistic/DeepSeek-V4.1-Flash-1214-Profundus-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Repositorio de cuantización futura `radiance-ktq`: https://codeberg.org/keptn42/radiance-ktq
