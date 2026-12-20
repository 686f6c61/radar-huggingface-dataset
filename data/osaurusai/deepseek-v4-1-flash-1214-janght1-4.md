# OsaurusAI/DeepSeek-V4.1-Flash-1214-JANGHT1.4

## Resumen

OsaurusAI/DeepSeek-V4.1-Flash-1214-JANGHT1.4 es una cuantización mixta JANGHT (Trellis JANGT + Hadamard-32 JANGH) del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por OsaurusAI para su ejecución en Macs Apple Silicon de 128 GB mediante el runtime Osaurus (version 1.0.22 o superior) y la librería MLX. El modelo base es un transformer MoE de 40 capas con dimensión oculta 5120, 384 expertos enrutados por capa (top-6 más un experto compartido), atención dispersa comprimida (CSA2), Hyper-Connections, dos capas Engram de n-gramas y una torre Vision-Language, con aproximadamente 552B parámetros fuera de las tablas Engram.

La particularidad de esta ficha es su estrategia de memoria: el núcleo del modelo más la torre de visión ocupan 91,95 GiB en memoria unificada, a los que se suman 2,60 GiB del borrador especulativo DSpark de 3 etapas, para un total de 94,55 GiB residentes en RAM. Las tablas Engram de n-gramas en FP8 (189,13 GiB) permanecen en SSD y se transmiten por token mediante `pread`, de modo que el paquete completo en disco alcanza 283,67 GiB. El modelo soporta entrada de imagen, tool calling nativo DSML, contexto de 1M tokens y modo de razonamiento con tres niveles de esfuerzo (`low`, `high`, `max`).

Es relevante ahora porque demuestra que un MoE de escala frontera puede ejecutarse en hardware de consumo de gama alta (Apple Silicon de 128 GB) combinando cuantización agresiva de expertos enrutados (1,430 bits por peso de media) con un diseño híbrido RAM/SSD para las tablas de n-gramas, manteniendo una fidelidad medida frente al modelo de referencia en KL top-K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa comprimida (CSA2), Hyper-Connections, 2 capas Engram de n-gramas y torre Vision-Language |
| Parametros totales | ~552B fuera de las tablas Engram (98% en expertos enrutados); el recuento de parámetros del repo no está verificado |
| Parametros activos | top-6 expertos enrutados + 1 experto compartido por capa (valor numérico no disponible) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Mixta JANGHT: JANGT 1-bit, 1.5-bit, 2.5-bit y JANGH 2-bit en expertos enrutados; MXFP8 bit-exact en atención, expertos compartidos, indexer/compressor y proyecciones Engram; 6-bit affine (g64) en embeddings y `lm_head`; 6-bit GPTQ en torre de visión y aligner; FP8 E4M3/E8M0 original en tablas Engram. Media de 1,430 bits/peso |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 43 shards alineados a 16 KiB para el núcleo; shards FP8 separados para Engram; directorio `dspark/` para el borrador |
| Libreria / runtime | MLX; requiere Osaurus 1.0.22+ (`model_version` 2) |
| Pipeline | image-text-to-text |
| Tamano del repo | 406,0 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con dimensión oculta 5120 y 384 expertos enrutados por capa, con enrutamiento top-6 más un experto compartido. Incorpora atención dispersa comprimida (CSA2), Hyper-Connections, dos capas Engram de n-gramas y una torre Vision-Language para entrada de imagen. El borrador especulativo DSpark de 3 etapas añade decodificación especulativa MTP con una aceptación reportada de τ = 2,925 (el drafter cuantizado conserva el 96,5% de la aceptación de la fuente).

La cuantización JANGHT combina dos esquemas: JANGT (Trellis) y JANGH (Hadamard-32). En los expertos enrutados, `gate_proj` y `up_proj` usan 12 capas en JANGT 1.5-bit y 31 en JANGT 1-bit con rotación Hadamard-128, gains por fila basados en métrica de activación y columnas outlier exactas; `down_proj` usa 10 capas en JANGH 2-bit, 2 en JANGT 2.5-bit, 22 en JANGT 1.5-bit y 9 en JANGT 1-bit, seleccionadas por optimización exacta de KL por unidad en las 40 capas. Atención, expertos compartidos, indexer/compressor y proyecciones Engram se reempaquetan en MXFP8 bit-exact desde los pesos FP8 originales sin pérdida de recuantización. Embeddings y `lm_head` usan GPTQ affine 6-bit (g64) con Hessiano completo calibrado; la torre de visión y el aligner usan GPTQ 6-bit (g64), con patch embeddings, normas y sesgos en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable en tres niveles de esfuerzo (`low`, `high`, `max`) y modo `off`.
- Tool calling nativo mediante el formato DSML.
- Soporte de agentes y razonamiento multi-paso, con un dominio de evaluación específico de terminal y agentes multi-turno.
- Capacidades de visión: entrada de imagen con torre Vision-Language, evaluada en OCR, gráficos y UI.
- Contexto largo de hasta 1M tokens, con dominio de evaluación de recuperación en contexto largo.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa integrada mediante el borrador DSpark de 3 etapas.
- Generación de código en múltiples lenguajes y matemáticas, con dominios de evaluación específicos.

## Casos de uso

- Asistente de programación local en Mac de 128 GB: el modelo cubre coding multi-lenguaje y frontend/UI con KL medio de 0,1490 y 0,1556 respectivamente frente al modelo de referencia, por lo que es adecuado para autocompletado, revisión y generación de código sin salir del equipo.
- Agentes de terminal y automatización multi-paso: el soporte de tool calling DSML y el dominio de evaluación de agentes multi-turno (KL medio 0,1809, top-1 86,00%) permiten orquestar comandos y flujos encadenados.
- Análisis de documentos e imágenes: la torre de visión con cuantización 6-bit GPTQ (KL medio 0,1802 en VL, top-1 90,46%) sirve para OCR, extracción de tablas y comprensión de capturas de UI.
- Recuperación en contexto largo: con 1M tokens de ventana y un dominio específico de long-context retrieval (KL medio 0,2306, top-1 85,51%), es utilizable para resumen y QA sobre repositorios o corpus extensos.
- Razonamiento matemático y análisis técnico: el dominio de reasoning & math (KL medio 0,1961, top-1 86,85%) y los tres niveles de esfuerzo permiten ajustar coste computacional según la tarea.
- Despliegue de privacidad en puesto de trabajo: al ejecutarse íntegramente en memoria unificada local con runtime Osaurus y licencia MIT, encaja en escenarios con requisitos de confidencialidad donde no se puede enviar datos a la nube.
- Evaluación de cuantizaciones y pipelines de investigación: el paquete incluye métricas KL detalladas por dominio y por nivel de esfuerzo, útil para estudiar el impacto de la cuantización mixta en modelos MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta métricas de fidelidad frente al modelo de referencia (KL en dirección referencia→cuantizado, top-1, top-5, ΔNLL) sobre 174 conversaciones retenidas y 228.380 tokens de asistente:

| Dominio | Posiciones | KL medio ↓ | KL mediano ↓ | KL P95 ↓ | Top-1 ↑ | Top-5 ↑ | ΔNLL ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Coding (multi-lenguaje) | 56.123 | 0,1490 | 0,0015 | 0,7410 | 89,79% | 99,50% | +0,1297 |
| Security & systems | 73.115 | 0,2132 | 0,0385 | 0,9296 | 84,81% | 98,86% | +0,1985 |
| Frontend & UI design | 9.681 | 0,1556 | 0,0005 | 0,8809 | 89,76% | 99,32% | +0,1355 |
| Reasoning & math | 47.451 | 0,1961 | 0,0124 | 0,9202 | 86,85% | 99,26% | +0,1753 |
| Terminal & multi-turn agentic | 31.878 | 0,1809 | 0,0370 | 0,7848 | 86,00% | 99,40% | +0,1298 |
| Long-context retrieval | 3.954 | 0,2306 | 0,0280 | 1,0940 | 85,51% | 99,14% | +0,1547 |
| Vision-Language (OCR / charts / UI) | 1.038 | 0,1802 | 0,0037 | 0,8628 | 90,46% | 99,33% | +0,1558 |
| General & multilingual | 5.140 | 0,3131 | 0,0466 | 1,3751 | 83,15% | 98,46% | +0,2410 |
| **Todos los tokens de asistente** | **228.380** | **0,1893** | **0,0155** | **0,8717** | **86,83%** | **99,19%** | **+0,1645** |

| Esfuerzo de razonamiento | Posiciones | KL medio ↓ | KL mediano ↓ | Top-1 ↑ | Top-5 ↑ | ΔNLL ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `off` | 15.770 | 0,1488 | 0,0015 | 90,18% | 99,44% | +0,1238 |
| `low` | 18.011 | 0,1911 | 0,0150 | 86,96% | 99,22% | +0,1600 |
| `high` | 109.096 | 0,1907 | 0,0123 | 87,10% | 99,20% | +0,1653 |
| `max` | 85.503 | 0,1947 | 0,0271 | 85,85% | 99,14% | — |

Todos los tokens puntuados (309.069 posiciones, incluidas prompts): KL medio 0,3672, mediano 0,0386, top-1 81,98%, top-5 96,64%.

## Requisitos de hardware

- Memoria unificada mínima: 94,55 GiB (101,52 GB) residentes en RAM para el núcleo, la torre de visión y el borrador DSpark, más el KV cache correspondiente al contexto usado.
- Hardware objetivo: Macs Apple Silicon con 128 GB de memoria unificada (requisito explícito de la model card).
- Almacenamiento: 283,67 GiB (304,59 GB) en SSD rápido interno o Thunderbolt NVMe, ya que las tablas Engram (189,13 GiB) se transmiten por token desde disco.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en GPUs de datacenter estándar sin adaptación del runtime, porque el formato es MLX y el diseño asume memoria unificada más streaming SSD.
- Opciones de despliegue: runtime Osaurus 1.0.22 o superior con `model_version` 2; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa DSpark conserva el 96,5% de la aceptación de la fuente (τ = 2,925), pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OsaurusAI/DeepSeek-V4.1-Flash-1214-JANGHT1.4 | ~552B fuera de Engram (no verificado) | 1M | MIT | MLX vía Osaurus | Cuantización JANGHT de 1,430 bpw, RAM 94,55 GiB + SSD 189,13 GiB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible en la información | No disponible | No disponible | Hugging Face (modelo base) | Referencia sin cuantizar; pesos FP8 originales |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos comparables |

## Limitaciones y advertencias

- Solo soporta inglés y chino; el dominio general y multilingüe presenta la mayor degradación de fidelidad (KL medio 0,3131, top-1 83,15%).
- La cuantización a 1,430 bits/peso en expertos enrutados introduce divergencia respecto al modelo de referencia; el top-1 global es 86,83% en tokens de asistente, con cola de error apreciable (P95 KL 0,8717).
- El requisito de 128 GB de memoria unificada y 283,67 GiB de SSD limita el despliegue a hardware Apple Silicon de gama alta con almacenamiento rápido; el streaming de tablas Engram desde SSD puede afectar la latencia y depende de la velocidad del disco.
- Riesgo de alucinación no evaluado en la información disponible; las métricas presentadas miden fidelidad frente al modelo de referencia, no corrección factual.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- Restricción de licencia: MIT permite uso comercial, pero el modelo base y las tablas Engram derivan de DeepSeek-V4.1-Flash-1214, cuyos términos no se detallan en la información disponible.
- Requiere el runtime Osaurus 1.0.22 o superior; no se documenta compatibilidad con otros motores de inferencia.
- El contexto de 1M tokens exige un KV cache que no está cuantificado en las cifras de footprint reportadas y puede reducir el margen disponible en 128 GB.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/DeepSeek-V4.1-Flash-1214-JANGHT1.4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Osaurus: https://osaurus.ai
