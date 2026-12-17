# rkcth/Qwen4-35B-A3B-Radiance-IQ3R-v4

## Resumen

Qwen4-35B-A3B Radiance IQ3R-v4 es una cuantización de 3 bits del modelo Qwen/Qwen4-35B-A3B, un MoE híbrido de 40 capas con arquitectura Gated DeltaNet + QSA, 256 expertos enrutados con top-8, HyperConn `hc_count=4`, tabla PLE de n-gramas, contexto nativo de 1M tokens, torre de visión en BF16 y cabeza MTP nativa. La publica el usuario rkcth en Hugging Face como contenedor nativo `.rad` para el runtime Radiance.

El objetivo es reducir la huella de pesos en GPU a unos 17,5 GiB, de modo que el modelo quepa en una GPU de 24 GiB con margen amplio para caché KV, o en una Radeon AI PRO R9700 de 32 GiB con más de 14 GiB libres. Los expertos enrutados se cuantizan con trellis MAD de 3 bits (IQR-V4) y el tronco con INT8 rotado W8A8, manteniendo en BF16 las partes sensibles (mixers HyperConn, proyecciones PLE y torre de visión).

La relevancia práctica es que permite ejecutar un MoE de 35B con contexto de 1M en hardware consumer de gama alta, con una divergencia KL media de 0,04924 frente al BF16 de referencia y un 92,41 % de acuerdo top-1, además de decodificación especulativa nativa mediante la cabeza MTP incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Gated DeltaNet + QSA, 40 capas, 256 expertos enrutados top-8, HyperConn `hc_count=4`, tabla PLE de n-gramas, torre de visión BF16, cabeza MTP nativa |
| Parametros totales | 35B (según nombre del modelo base; desglose activo no disponible) |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados) |
| Longitud de contexto | 1M tokens nativo (configuración de ejemplo limitada a 131.072) |
| Tipos de cuantizacion | Expertos enrutados: trellis MAD 3 bits (`codes=u3`, `tcq=16`, `tcq_code=mad`, `transform=fwht128`, `tcq_gain=1.08`); tronco y expertos compartidos: INT8 rotado W8A8 (`group=128`, `scale=bf16`); `lm_head`: INT8 sin rotar; tabla PLE: FP8 E4M3 con escala exacta `5.126953125e-3`; HyperConn, proyecciones PLE y torre de visión: BF16; cabeza MTP: `u2` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor nativo `.rad` (`qwen4-35b-a3b-iq3r-v4.rad`, 36,66 GiB / 39.362.695.184 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas Gated DeltaNet con capas QSA en proporción 3:1, un esquema de mezcla de expertos (MoE) con 256 expertos enrutados y selección top-8, mecanismo HyperConn con `hc_count=4`, una tabla PLE de n-gramas de 19,07 GiB en E4M3, contexto nativo de 1M tokens, torre de visión en BF16 y una cabeza de borrador MTP (Multi-Token Prediction) que permite decodificación especulativa. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO del modelo base.

Esta ficha corresponde a una cuantización derivada del checkpoint BF16 mediante el formato IQR-V4 de Radiance: trellis MAD de 3 bits con transformada FWHT-128 en los expertos enrutados, INT8 rotado con grupo 128 en el tronco y expertos compartidos, y preservación en BF16 de los pesos sensibles (mixers `hc_down`/`hc_up`, proyecciones `ple_key`/`ple_value` y torre de visión). La receta exacta se incluye en `qwen4-35b-a3b-iq3r-v4.recipe` y la integridad se verifica con `SHA256SUMS`.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas no declarados en la model card).
- Razonamiento y matemáticas: el autor reporta evaluación en AIME Math con PPL 2,2221 frente a 2,1753 del BF16.
- Generación de código Python y SQL: PPL 1,8543 en Python frente a 1,8469 del BF16.
- Tool calling y salida JSON estructurada: PPL 1,9383 en JSON de tool-calling frente a 1,9282 del BF16.
- Contexto largo: 1M tokens nativos con evaluación específica sobre 27.076 posiciones QSA de más de 2.051 tokens.
- Capacidades de visión: torre de visión en BF16 incluida en el contenedor.
- Decodificación especulativa nativa mediante cabeza MTP `u2`, con configuración recomendada `num-speculative-tokens: 2`, `draft-suffix: on` y `draft-suffix-max: 6`.
- Soporte de agentes y razonamiento multi-paso no documentado explícitamente en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos y documentación de producto en la misma ventana sin truncar.
- Generación de código en producción: el buen rendimiento en Python (Top-1 96,68 %) y en JSON de tool-calling (Top-1 96,69 %) lo hace adecuado para asistentes de código integrados en pipelines de CI/CD que invocan herramientas externas.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar contratos, informes o bases de código completas en una sola pasada, con una degradación medida de PPL de 3,9138 frente a 3,8719 del BF16 en posiciones de contexto largo.
- Razonamiento matemático asistido: el modelo mantiene un 91,37 % de acuerdo top-1 en AIME Math, suficiente para tutores o verificadores de problemas con revisión humana.
- Procesamiento de tablas y datos estructurados: la evaluación sobre tablas estructuradas y SQL indica que puede usarse para extracción y consulta sobre datos tabulares.
- Despliegue en estación de trabajo con GPU de 24 GiB: al ocupar unos 17,5 GiB de pesos, deja margen para caché KV en una RTX 4090 o similar, permitiendo servir varias secuencias concurrentes (`max-num-seqs: 8` en la configuración de ejemplo).
- Inferencia multimodal básica: la torre de visión en BF16 permite tareas de descripción o extracción de información a partir de imágenes, aunque no se detallan benchmarks de visión.

## Benchmarks y rendimiento

Evaluación de la cuantización frente al BF16 de referencia con el evaluador KLD de Radiance (top-512 más bucket de cola exacto, caché KV en BF16) sobre 77 documentos multi-dominio y 64.761 posiciones puntuadas:

| Cuantización | Pesos en GPU | Fichero total | KL media | KL mediana | KL p99 | Acuerdo top-1 | PPL candidato / BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ8R | ~36,6 GiB | 54,51–54,88 GiB | 0,01554 | 0,00150 | 0,1906 | 95,38 % | 2,9958 / 2,9936 (+0,07 %) |
| IQ4R-v4 | ~21,5 GiB | 40,50 GiB | 0,02611 | 0,00266 | 0,3239 | 94,03 % | 3,0051 / 2,9936 (+0,38 %) |
| IQ3R-v4 (este repo) | ~17,5 GiB | 36,66 GiB | 0,04924 | 0,00529 | 0,6126 | 92,41 % | 3,0246 / 2,9936 (+1,03 %) |

Desglose por dominio de IQ3R-v4 frente a BF16:

| Dominio | Posiciones | KL media | Top-1 | PPL candidato / BF16 |
|---|---:|---:|---:|---:|
| Python code | 12.199 | 0,01461 | 96,68 % | 1,8543 / 1,8469 |
| Tool-calling JSON | 7.715 | 0,01942 | 96,69 % | 1,9383 / 1,9282 |
| Contexto largo QSA (>2K) | 27.076 | 0,04366 | 90,47 % | 3,9138 / 3,8719 |
| AIME Math | 9.492 | 0,11485 | 91,37 % | 2,2221 / 2,1753 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17,5 GiB de pesos en GPU; la tabla PLE de n-gramas (19,07 GiB en E4M3) se mapea por defecto en RAM del host, no en VRAM.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GiB (configuración de ejemplo con `tp: 1`, más de 14 GiB libres para caché KV); cualquier GPU de 24 GiB con margen para KV.
- Cabe en GPU consumer: sí, en GPUs de 24 GiB o superiores (por ejemplo, RTX 4090 de 24 GiB) con `tp: 1`.
- Opciones de despliegue: exclusivamente el runtime Radiance `v2.5.0+` (servidor con `radiance.yaml`, puerto 8080 en el ejemplo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras medidas; la model card recomienda decodificación especulativa con la cabeza MTP (`num-speculative-tokens: 2`, `draft-suffix: on`, `draft-suffix-max: 6`) para mejorar el throughput sin desperdiciar especulación.
- Configuración de referencia: `kv-cache-dtype: i8`, `max-model-len: 131072`, `max-num-seqs: 8`, `checkpoint-slots: 0`.

## Comparativa con modelos similares

| Modelo | Pesos en GPU | Fichero total | KL media vs BF16 | Top-1 | Licencia | Runtime |
|---|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B Radiance IQ8R | ~36,6 GiB | 54,51–54,88 GiB | 0,01554 | 95,38 % | Apache 2.0 | Radiance |
| Qwen4-35B-A3B Radiance IQ4R-v4 | ~21,5 GiB | 40,50 GiB | 0,02611 | 94,03 % | Apache 2.0 | Radiance |
| Qwen4-35B-A3B Radiance IQ3R-v4 | ~17,5 GiB | 36,66 GiB | 0,04924 | 92,41 % | Apache 2.0 | Radiance |
| Qwen4-35B-A3B BF16 (referencia) | no disponible | no disponible | — | — | Apache 2.0 | no disponible |

Las tres variantes comparten modelo base, arquitectura y licencia; difieren en el compromiso entre huella de memoria y fidelidad. IQ3R-v4 es la más compacta, con una pérdida de PPL de +1,03 % frente al BF16, mientras que IQ4R-v4 reduce esa pérdida a +0,38 % a cambio de 4 GiB adicionales de pesos. No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce divergencia frente al BF16: KL media 0,04924, KL p99 0,6126 y un 7,59 % de posiciones donde el top-1 difiere del modelo de referencia. El dominio más afectado es AIME Math (KL media 0,11485).
- El contenedor `.rad` solo es compatible con Radiance `v2.5.0+`; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI sin conversión adicional no documentada.
- La tabla PLE de n-gramas ocupa 19,07 GiB en RAM del host por defecto; hay que dimensionar la memoria del sistema en consecuencia.
- La torre de visión y las proyecciones PLE se mantienen en BF16, por lo que el ahorro de memoria se concentra en los expertos enrutados y el tronco.
- No se declaran idiomas soportados ni sesgos conocidos en la model card.
- Riesgo de alucinación: no documentado específicamente para esta cuantización; aplican los riesgos habituales del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse contra sus propios términos si difieren.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; no hay validación comunitaria extensa.
- La fecha de creación indicada (2026-12-04) y el runtime Radiance no son verificables con la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ3R-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante IQ8R: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ8R
- Variante IQ4R-v4: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance (tag `v2.5.0`)
