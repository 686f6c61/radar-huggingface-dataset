# orca-zhang/SonicJev-4B

## Resumen

SonicJev-4B es un modelo multimodal (texto, imagen y vídeo de 4 fotogramas) de tipo *decision model* y *tool-routing*, desarrollado por orca-zhang como un ajuste fino (distillación) de Qwen/Qwen3.5-4B. Su propósito no es generar texto libre, sino sustituir la decodificación autoregresiva token a token por una lectura lineal de 24 vías en una sola pasada (*single-pass*), devolviendo probabilidades calibradas para elegir herramienta, clasificar una imagen o aplicar una barrera de seguridad con latencia prácticamente nula.

El modelo se destila a partir de Cloudflare/clef-2 (57B) mediante supervisión de distribuciones suaves en cuatro tareas: enrutado de herramientas, clasificación general y guardarraíles, clasificación visual y razonamiento temporal sobre vídeo de 4 fotogramas. Los pesos se comprimen con SLIM-Q (cuantización mixta informada por sensibilidad y capas, usando `imatrix`), produciendo GGUFs `IQ4_XS`/`IQ3_XS`/`IQ2_XS` compatibles con `llama.cpp` y `llama-server` sin parches de runtime.

Con 4.205.751.296 parámetros (4,2B) y licencia Apache 2.0, es relevante ahora porque permite desplegar enrutado multimodal y clasificación en CPU de 8 hilos o en GPUs de consumo (RTX 4060) con latencias de decenas de milisegundos, algo inviable con modelos generativos de tamaño comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-4B con cabeza de lectura lineal de 24 vías (*single-pass readout*) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `IQ4_XS`, `IQ3_XS`, `IQ2_XS` (SLIM-Q); safetensors en precisión completa |
| Idiomas soportados | en, zh (metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (compatible con `llama.cpp` upstream, tag `qwen35`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como base y sustituye la cabeza generativa por una cabeza de lectura lineal de 24 vías (`tool-route.json`) que evalúa en una única pasada de forward texto, estado estructurado, imágenes y vídeo de varios fotogramas, emitiendo probabilidades calibradas en lugar de tokens. La destilación se realiza desde Cloudflare/clef-2 (57B) mediante supervisión de distribuciones de probabilidad suaves en cuatro dominios: enrutado de herramientas, clasificación general y guardarraíles, clasificación visual y razonamiento temporal sobre 4 fotogramas de vídeo.

La compresión emplea SLIM-Q (Sensitivity- and Layer-Informed Mixed Quantization), que combina la energía de activaciones medida con `imatrix` y priors de sensibilidad arquitectónica (`scripts/auto_quant_plan.py`) para asignar precisiones mixtas (`IQ4_XS`, `IQ3_XS`, `IQ2_XS`) sin degradar la calibración de la cabeza de lectura. El resultado son GGUFs que corren nativamente en `llama.cpp` y `llama-server` sin modificaciones del runtime. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Enrutado de herramientas (*tool routing*) en una sola pasada, con salida de probabilidades calibradas en lugar de JSON generado.
- Clasificación general de texto y guardarraíles (guardrails) con latencia de un único forward.
- Clasificación de imágenes (entrada image-text-to-text).
- Razonamiento temporal sobre vídeo de 4 fotogramas.
- Clasificación multilingüe: 100,0% de precisión zero-shot en `sib200` (20 idiomas) para la variante 4B.
- Evaluación conjunta de texto, estado estructurado, imagen y vídeo en el mismo forward.
- Compatibilidad con `llama.cpp` upstream y `llama-server` (tag `qwen35`), sin parches.
- Soporte de cuantización mixta SLIM-Q con `imatrix`.
- No se documenta soporte de *tool calling* generativo clásico, agentes multi-paso ni modo de razonamiento extendido; el modelo está orientado a decisión, no a generación.

## Casos de uso

- Enrutado de herramientas en asistentes: dado un mensaje del usuario y el catálogo de herramientas disponibles, el modelo devuelve en un solo forward la probabilidad de cada una de las 24 vías, eliminando la latencia de generar JSON. Apropiado porque su benchmark `eval.json` alcanza 10/11 (90,9%) en la variante 4B.
- Guardarraíles de contenido en producción: clasificación de peticiones entrantes en categorías de seguridad con latencia de ~62 ms por petición en RTX 4060, lo que permite insertarlo como filtro síncrono antes del LLM principal.
- Moderación y clasificación de imágenes: etiquetado de imágenes en pipelines de contenido (95,0% en `beans`+`cifar10` en la variante 4B) sin necesidad de un modelo de visión generativo.
- Análisis temporal de vídeo corto: detección de eventos o cambios en secuencias de 4 fotogramas (100,0% en el benchmark de razonamiento temporal de 4 fotogramas), útil para preclasificación en sistemas de vigilancia o control de calidad.
- Clasificación de sentimiento y noticias en flujos de datos: 95,0% en `ag_news`+`sst2` y 94,0% en AG News, adecuado para enrutado de tickets, análisis de reseñas o triaje de incidencias.
- Enrutado multilingüe: con 100,0% en `sib200` zero-shot sobre 20 idiomas, sirve para clasificar consultas en inglés y chino (idiomas declarados) y en otros 20 idiomas evaluados, antes de derivar al modelo generativo correspondiente.
- Despliegue en el borde (edge) o en CPU: con 2.483,2 MiB de GGUF `IQ4_XS` y 641,3 MiB de `mmproj`, cabe en equipos sin GPU dedicada y mantiene 562,4 ms por petición en CPU de 8 hilos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (checkpoints más recientes, benchmarks held-out):

| Modelo | Base | Cuantización SLIM-Q | Tamano GGUF | `mmproj` | Throughput (`llama-bench`) | Tool-Route (`eval.json`) | General (`ag_news`+`sst2`) | Vision (`beans`+`cifar10`) | Video temporal (4 fotogramas) |
|---|---|---|---|---|---|---|---|---|---|
| SonicJev-0.8B | Qwen3.5-0.8B | `IQ3_XS` | 427,5 MiB | 195,5 MiB | L4 `pp256/tg32`: 18.107,5 / 297,9 tok/s | 7/11 (63,6%) | 16/20 (80,0%) | 20/20 (100,0%) | 20/20 (100,0%) |
| SonicJev-2B | Qwen3.5-2B | `IQ4_XS` | 1.173,4 MiB | 637,3 MiB | L4 `pp256/tg32`: 10.579,4 / 168,7 tok/s | 9/11 (81,8%) | 18/20 (90,0%) | 19/20 (95,0%) | 20/20 (100,0%) |
| **SonicJev-4B** | Qwen3.5-4B | `IQ4_XS` | **2.483,2 MiB** | 641,3 MiB | L4 `pp256/tg32`: 4.930,1 / 83,3 tok/s | **10/11 (90,9%)** | **19/20 (95,0%)** | **19/20 (95,0%)** | **20/20 (100,0%)** |
| SonicJev-9B | Qwen3.5-9B | `IQ3_XS` | 4.097,8 MiB | 875,6 MiB | A100 `pp512`: 4.020,6 tok/s | 11/11 (100,0%) | 20/20 (100,0%) | 20/20 (100,0%) | 20/20 (100,0%) |
| SonicJev-27B | Qwen3.5-27B | `IQ2_XS` | 10.123,1 MiB | 884,6 MiB | A100 CUDA | 11/11 (100,0%) | 19/20 (95,0%) | 20/20 (100,0%) | 20/20 (100,0%) |

Precisión zero-shot en `sib200` (20 idiomas) para 0.8B / 2B / 4B: 93,0% / 100,0% / 100,0%.

Benchmarks de decisión en 10 suites (`scripts/eval_10_benchmarks.py`, `n=50` por suite):

| Modelo | BBH | Financial PhraseBank | JudgeBench | RAGTruth | WinoGrande | JevBench (hard) | Banking77 | MASSIVE 1.1 | AG News | DAIR Emotion |
|---|---|---|---|---|---|---|---|---|---|---|
| Original Jev (publicado) | 94,3% | 77,0% | 78,6% | 77,3% | 90,7% | 74,1% | 80,3% | 81,7% | 91,0% | 48,0% |
| SonicJev-0.8B (`IQ3_XS`) | 45,8% | 32,0% | 44,0% | 38,0% | 50,0% | 26,0% | 32,0% | 56,0% | 90,0% | 82,0% |
| SonicJev-2B (`IQ4_XS`) | 60,4% | 48,0% | 70,0% | 44,0% | 52,0% | 22,0% | 42,0% | 54,0% | 98,0% | 46,0% |
| **SonicJev-4B (`IQ4_XS`)** | 54,2% | 62,0% | 74,0% | 38,0% | 62,0% | 24,0% | 22,0% | 72,0% | 94,0% | 60,0% |
| SonicJev-9B (`IQ3_XS`) | 64,6% | 62,0% | 80,0% | 40,0% | 66,0% | 24,0% | 22,0% | 84,0% | 98,0% | 62,0% |
| SonicJev-27B (`IQ2_XS`) | 72,9% | 74,0% | 72,0% | 68,0% | 82,0% | 34,0% | 34,0% | 88,0% | 98,0% | 68,0% |

Comparativa de latencia head-to-head (misma máquina: CPU de 8 hilos y RTX 4060):

| Modelo | Tamano en disco | CPU 8 hilos `p50` | RTX 4060 CUDA `p50` | Latencia vs. SonicJev-0.8B (CPU / GPU) | Tool-Route (`eval.json`) | General (20) |
|---|---|---|---|---|---|---|
| SonicJev-0.8B (`IQ4_XS`) | 495,0 MiB | 169,9 ms/req | 17,19 ms/req | 1,00x / 1,00x | 8/11 (72,7%) | 18/20 (90,0%) |
| SonicJev-2B (`IQ3_XS`) | 1.020,6 MiB | 245,1 ms/req | 33,11 ms/req | 1,44x / 1,93x más lento | 10/11 (90,9%) | 16/20 (80,0%) |
| **SonicJev-4B (`IQ3_XS`)** | 2.063,4 MiB | 562,4 ms/req | 62,42 ms/req | no disponible | no disponible | no disponible |

Nota: la comparativa de latencia head-to-head de la model card aparece truncada en el punto correspondiente a SonicJev-4B, por lo que no se dispone de la columna de latencia relativa ni de los resultados de evaluación para esa variante en esa tabla concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5 GB para el GGUF `IQ4_XS` (2.483,2 MiB) más ~0,64 GB del proyector multimodal `mmproj` (641,3 MiB); en torno a 3,2 GB en total. La variante `IQ3_XS` ocupa 2.063,4 MiB en disco.
- GPU recomendadas: L4 (throughput publicado: `pp256` 4.930,1 tok/s, `tg32` 83,3 tok/s), RTX 4060 (62,42 ms por petición en la variante `IQ3_XS`), A100 para las variantes 9B y 27B.
- Cabe en GPU de consumo: sí, en RTX 4060 y tarjetas con 4 GB o más de VRAM; también en CPU de 8 hilos (562,4 ms por petición para la variante `IQ3_XS`).
- Opciones de despliegue: `llama.cpp` y `llama-server` con el tag `qwen35` upstream, sin parches; conversión GGUF con `imatrix`; pesos safetensors para `transformers`.
- Latencia y throughput: 62,42 ms `p50` por petición en RTX 4060 CUDA (`IQ3_XS`) y 562,4 ms en CPU de 8 hilos; 4.930,1 tok/s de prefill (`pp256`) y 83,3 tok/s de generación (`tg32`) en L4 con `IQ4_XS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Tool-Route | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **SonicJev-4B** | 4,2B | no disponible | Decisión y enrutado multimodal en una pasada | 10/11 (90,9%) | Apache 2.0 | Hugging Face, ModelScope |
| SonicJev-2B | ~2B | no disponible | Igual, menor tamano | 9/11 (81,8%) | Apache 2.0 | Hugging Face, ModelScope |
| SonicJev-9B | ~9B | no disponible | Igual, mayor precisión | 11/11 (100,0%) | Apache 2.0 | Hugging Face |
| Original Jev (publicado) | no disponible | no disponible | Referencia de decisión de la que se destila | no disponible | no disponible | no disponible |
| Cloudflare/clef-2 | 57B | no disponible | Modelo profesor | no disponible | no disponible | no disponible |
| Qwen3.5-4B | 4,2B | no disponible | Base generativa multimodal | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni JSON, sino probabilidades sobre 24 vías; no debe usarse como sustituto de un LLM conversacional.
- Riesgo de alucinación no aplica en el sentido clásico, pero sí de calibración errónea: la cuantización SLIM-Q puede degradar la calibración de la cabeza de lectura, especialmente en `IQ2_XS` e `IQ3_XS`.
- Rendimiento desigual entre suites: en la variante 4B, Banking77 cae a 22,0% y JevBench (hard) a 24,0%, muy por debajo del Original Jev publicado (80,3% y 74,1% respectivamente).
- Idiomas declarados limitados a inglés y chino; el resto de idiomas solo se han evaluado en `sib200` zero-shot.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y del profesor Cloudflare/clef-2.
- El repositorio ocupa 16,4 GB, aunque los artefactos GGUF son mucho menores; hay que seleccionar explícitamente el formato al descargar.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad del propio modelo.
- La comparativa de latencia publicada está truncada para la variante 4B, por lo que faltan datos de latencia relativa.

## Enlaces

- Hugging Face: https://huggingface.co/orca-zhang/SonicJev-4B
- Repositorio GitHub: https://github.com/orca-zhang/SonicJev
- ModelScope: https://modelscope.cn/models/orcazhang/SonicJev-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo profesor: Cloudflare/clef-2 (`@cf/cloudflare/clef-2`)
- Script de cuantización: `scripts/auto_quant_plan.py` (en el repositorio GitHub)
- Script de evaluación: `scripts/eval_10_benchmarks.py` (en el repositorio GitHub)
