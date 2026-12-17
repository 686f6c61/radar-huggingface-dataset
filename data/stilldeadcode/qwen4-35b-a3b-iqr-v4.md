# StillDeadcode/qwen4-35b-a3b-iqr-v4

## Resumen

Qwen4-35B-A3B IQR-V4 es una coleccion de cuantizaciones del modelo Qwen/Qwen4-35B-A3B (arquitectura MoE con 40 capas, 256 expertos enrutados con top-8 y 1M de contexto) publicada por el usuario StillDeadcode bajo el formato trellis propietario IQR-V4 de radiance. El repositorio agrupa 15 contenedores `.rad` con distintos niveles de cuantizacion (de iq2r a iq8r), todos ellos con la torre de vision en BF16 completa (333 tensores) y el drafter de decodificacion especulativa DFlash2 de incoai cuantizado a OCP-MXFP4.

El objetivo del proyecto es ofrecer una via de despliegue de un MoE de 35B parametros totales en GPUs de consumo y estaciones RDNA4 (AMD R9700), manteniendo la ventana de 1.048.576 tokens y el soporte vision-lenguaje. Los pesos se cuantizan con rotacion Hadamard de 128 puntos y GPTQ calibrado sobre 12,32M tokens de Hessians en BF16 real, incluyendo 4 trazas agenticas multi-turno de ~1M tokens en distribucion.

La relevancia practica esta en que la ristra `iq4r-v4` (~21,5 GiB de VRAM estimada) o `iq5r-v4` (~25,2 GiB) caben en una unica GPU de 32 GB con `tp: 1` y la tabla PLE de 19,07 GiB en disco, algo poco habitual para un modelo de este tamano con contexto de un millon de tokens y vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), 40 capas, 256 expertos enrutados top-8 |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | no disponible (top-8 de 256 expertos; el autor no publica el recuento exacto) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | IQR-V4 trellis de radiance en 15 rungs: iq2r, iq2r-l, iq3r-s, iq3r, iq3r-l, iq4r-s, iq4r, iq4r-l, iq5r-s, iq5r, iq6r-s, iq6r, iq6r-l, iq7r, iq8r; drafter DFlash2 en OCP-MXFP4 + cabeza de 2 bits; torre de vision en BF16; PLE en E4M3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (radiance, requiere radiance 2.6.0 o superior) |
| Tamano del repositorio | 1362,4 GB (15 contenedores) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 256 expertos enrutados y seleccion top-8, disenado para contexto de 1M tokens. Sobre ese base, el autor aplica cuantizacion IQR-V4 de radiance: cada lineal del tronco y cada experto enrutado se rota mediante una transformada de Hadamard de 128 puntos y se ajusta con GPTQ contra Hessians calibrados en BF16 real sobre 12,32M tokens. La calibracion incluye 4 trazas agenticas multi-turno de ~1M tokens en distribucion, lo que busca reducir el sesgo de cuantizacion en regimenes de contexto largo.

Cada contenedor preserva en precision completa la torre de vision (333 tensores en BF16), los mixers de hiper-conexion (`*_hc_down.weight`, `*_hc_up.weight`) y las proyecciones PLE (`blk.*.ple_key.weight`, `blk.*.ple_value.weight`). Ademas se mantienen en BF16 32 expertos enrutados identificados como super-outliers (top-4 en 8 capas de alta energia, con porcentajes como L36 98,9 %, L37 97,7 %, L22 80,3 % y L38 63,0 %), compatibles con TP1/TP2/TP4. La tabla PLE n-gram de 19,07 GiB se sirve desde disco (`ngram-placement: disk`) con escala E4M3 de ajuste exacto (0,005126953125, factor 1,00x sobre el absmax).

El drafter de decodificacion especulativa es incoai/Qwen4-35B-A3B-DFlash2 (actualizacion `1215`), empaquetado con `rad-convert --replace-draft` y cuantizado a OCP-MXFP4 en sus lineales con cabeza de 2 bits. El autor recomienda `num-speculative-tokens: 3` en 2x R9700 para evitar el fan-out del MoE de 256 expertos y el limite de tile M=8 frente a `auto` (7).

## Capacidades

- Generacion de texto y razonamiento multilingue (idiomas concretos no disponibles).
- Comprension de imagen y texto (`image-text-to-text`), con torre de vision en BF16.
- Contexto largo de hasta 1.048.576 tokens, con trazas agenticas de ~1M en el conjunto de calibracion.
- Decodificacion especulativa integrada mediante el drafter DFlash2 incluido en cada contenedor.
- Compatibilidad con tensor parallelism TP1, TP2 y TP4.
- Soporte de KV cache en BF16 o i8 (`kv-cache-dtype: i8` en la configuracion recomendada).
- Tool calling y comportamiento agentico multi-paso: no documentado explicitamente en la model card, aunque el conjunto de calibracion incluye trazas agenticas.
- Thinking mode: no disponible.
- Audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con 1M de tokens de contexto el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos, y la variante `iq4r-v4` (~21,5 GiB de VRAM) cabe en una GPU de 32 GB.
- Analisis de documentos extensos con imagenes: la torre de vision en BF16 permite procesar informes, facturas o capturas junto a texto largo sin degradar la percepcion visual por la cuantizacion.
- Agentes de codigo en pipelines CI/CD: el contexto de 1M tokens permite cargar repositorios completos y trazas de ejecucion; el drafter DFlash2 acelera la generacion de parches largos.
- Despliegue en estaciones RDNA4 (AMD R9700): el repositorio esta etiquetado para ROCm y RDNA4, y la configuracion recomendada usa `tp: 1` con `ngram-placement: disk` para caber en 32 GB.
- Servicio de inferencia de alta concurrencia: con `tp: 2` y KV cache en i8 se puede aumentar el numero de secuencias simultaneas manteniendo el contexto de 1M.
- Evaluacion comparativa de cuantizaciones: los 15 rungs permiten al investigador medir el compromiso entre VRAM (de ~13,4 a ~35,4 GiB) y fidelidad (KL mean de 0,11183 a 0,01219) sobre el mismo modelo base.
- Razonamiento multimodal de contexto largo: casos como revision de contratos con anexos escaneados o analisis de series de imagenes medicas junto a historiales extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente al modelo en BF16 real (`tp-wire: exact`, `kv-cache-dtype: bf16`, `kld-top: 512`) sobre 5,50M posiciones generadas por el modelo (3.029 documentos del split privado del radiance quantisation challenge, incluyendo 2 trazas agenticas de ~1M tokens):

| Contenedor | Tamano (GiB) | VRAM est. (GiB) | KL mean | KL p99 | top-1 | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| iq2r-v4 | 32,42 | ~13,4 | 0,11183 | 1,4501 | 88,94 % | +1,105 % |
| iq2r-l-v4 | 33,95 | ~14,9 | 0,08779 | 1,1557 | 90,19 % | +0,703 % |
| iq3r-s-v4 | 36,83 | ~17,8 | 0,04156 | 0,5590 | 93,32 % | +0,007 % |
| iq3r-v4 | 37,95 | ~18,9 | 0,03417 | 0,4572 | 93,91 % | +0,052 % |
| iq3r-l-v4 | 39,40 | ~20,3 | 0,02998 | 0,4016 | 94,31 % | -0,013 % |
| iq4r-s-v4 | 39,65 | ~20,6 | 0,02451 | 0,3232 | 94,81 % | +0,077 % |
| iq4r-v4 | 40,52 | ~21,5 | 0,02164 | 0,2844 | 95,12 % | +0,035 % |
| iq4r-l-v4 | 41,77 | ~22,7 | 0,01901 | 0,2480 | 95,43 % | +0,036 % |
| iq5r-s-v4 | 43,02 | ~24,0 | 0,01795 | 0,2340 | 95,57 % | +0,004 % |
| iq5r-v4 | 44,26 | ~25,2 | 0,01498 | 0,1929 | 95,94 % | +0,008 % |
| iq6r-s-v4 | 45,51 | ~26,4 | 0,01411 | 0,1804 | 96,07 % | +0,032 % |
| iq6r-v4 | 46,75 | ~27,7 | 0,01389 | 0,1781 | 96,11 % | +0,015 % |
| iq6r-l-v4 | 48,00 | ~28,9 | 0,01296 | 0,1651 | 96,24 % | +0,034 % |
| iq7r-v4 | 49,91 | ~30,8 | 0,01264 | 0,1607 | 96,29 % | +0,052 % |
| iq8r-v4 | 54,50 | ~35,4 | 0,01219 | 0,1550 | 96,35 % | +0,037 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~13,4 GiB (iq2r-v4) y ~35,4 GiB (iq8r-v4), segun la tabla del autor. Los rungs hasta `iq5r-v4` (~25,2 GiB) o `iq6r-s-v4` (~26,4 GiB) caben en una GPU de 32 GB con `tp: 1`.
- La tabla PLE n-gram de 19,07 GiB no se mantiene en VRAM si se usa `ngram-placement: disk`.
- GPU recomendadas: el autor documenta explicitamente AMD RDNA4 (R9700, ROCm) y el uso de `tp: 2` en 2x R9700. No hay datos publicados sobre A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB para los rungs iq2r/iq3r/iq4r-s con `ngram-placement: disk`; en 32 GB caben hasta iq5r/iq6r-s.
- Opciones de despliegue: el formato `.rad` requiere radiance 2.6.0 o superior. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion recomendada por el autor: `tp: 1`, `max-model-len: 1048576`, `kv-cache-dtype: i8`, `ngram-placement: disk`, `checkpoint-slots: 32`, `num-speculative-tokens: 3`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B totales, MoE top-8 de 256 | 1M | BF16 (safetensors, presumible) | no disponible | Modelo de referencia al que se compara la fidelidad (KL, PPL) |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | drafter DFlash2 | no disponible | Drafter de decodificacion especulativa incluido en cada contenedor |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 | 35B totales | 1M | `.rad` IQR-V4, 15 rungs | Apache 2.0 | Esta ficha; vision BF16 y drafter MXFP4 incluidos |
| StillDeadcode/qwen3.8-27b-iqr-v4 | no disponible | no disponible | `.rad` IQR-V4 | no disponible | Referencia citada por el autor para el esquema de drafter MXFP4 + cabeza 2 bits |

No se dispone de comparaciones con otros modelos de la misma categoria (por ejemplo, otros MoE de ~30-40B con vision) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere radiance 2.6.0 o superior; no es un formato estandar y no hay constancia de soporte en vLLM, llama.cpp, Ollama o TGI.
- El repositorio ocupa 1362,4 GB en total; hay que descargar unicamente el contenedor `.rad` deseado.
- Los rungs de baja precision (iq2r, iq3r) muestran degradaciones notables: KL mean 0,11183 y top-1 88,94 % en iq2r-v4, frente a 0,01219 y 96,35 % en iq8r-v4. Para produccion conviene partir de iq4r-v4 o superior.
- La tabla PLE de 19,07 GiB se sirve desde disco con `ngram-placement: disk`; el rendimiento depende de la velocidad del almacenamiento.
- Los 32 expertos super-outlier se mantienen en BF16, por lo que el ahorro de VRAM no es uniforme entre capas.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue mas alla de lo que ofrezca el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El pipeline es `image-text-to-text`; no se documenta thinking mode ni capacidades de audio.
- La calibracion GPTQ se realizo sobre trazas agenticas de ~1M tokens, lo que puede sesgar la fidelidad hacia ese regimen de uso frente a contextos cortos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Repositorio de referencia citado por el autor: https://huggingface.co/StillDeadcode/qwen3.8-27b-iqr-v4
