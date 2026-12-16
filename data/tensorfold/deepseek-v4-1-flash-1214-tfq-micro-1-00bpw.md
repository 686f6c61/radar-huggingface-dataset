# TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.00bpw

## Resumen

DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.00bpw es una cuantización extrema a 1,00 bit por peso (bpw) del modelo DeepSeek-V4.1-Flash-1214, publicada por TensorFold. El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) desarrollado por DeepSeek; TensorFold aplica su esquema propietario TFQ v6 (TFP6) para comprimir los expertos enrutados del MoE a 63,99 GiB, manteniendo intactos el resto de componentes (atención, expertos compartidos en FP8, embeddings, cabeza LM, torre de visión y MTP).

La relevancia de esta ficha radica en que demuestra una compresión de un orden de magnitud superior a las cuantizaciones habituales (4-8 bits), con una pérdida de calidad medida frente al modelo original: KL global de 0,408 y top-1 del 82,74% en 49.104 tokens de evaluación. El objetivo declarado es hacer que un modelo MoE de gran tamaño quepa íntegramente en RAM unificada de portátiles Apple Silicon de 96 GB y 128 GB, con 73,5-81,2 GiB de pesos activos residentes.

La licencia es MIT y el formato de pesos es safetensors junto con shards propietarios `.tffp6`. No hay datos de idiomas declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención CSA2/SWA, Hyper-Connections, expertos compartidos FP8, torre de visión y DSpark MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ v6 (TFP6), 1,00 bpw en expertos enrutados (1,0111 bpw en disco con escalas FP16 y su/sv); capas de borde a 1,25 bpw y capas intermedias a 0,97 bpw; componentes no-MoE en FP8 o packed Q4a/Q5 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (non-MoE, DSpark, visión, Engram) y shards propietarios `.tffp6` (40 shards MoE con checksum XXH64) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek con 40 capas de expertos enrutados (L00..L39), atención CSA2/SWA, Hyper-Connections, expertos compartidos en FP8, una torre de visión, un módulo DSpark MTP (`mtp.0..2`) y tablas Engram en las capas L01 y L14 (189,12 GiB en disco, transmitidas desde NVMe sin ocupar RAM de pesos). La cuantización TFQ v6 emplea un trellis gaussiano IH-4 sin LUT con `L=18`, extendido a 0,50 y 1,00 bpw (`rate_x2 = 1, 2`), situado a +0,29-0,45 dB del límite rate-distortion gaussiano de Shannon.

El proceso de calibración es secuencial en dos etapas sobre 40 capas con LDLQ-H (hessianos por experto `w^2` sobre 196.608 tokens de 4 dominios), más `2D FWHT-128`, equilibrado `su/sv` y ajuste de escalas por descenso de coordenadas. La asignación de bits por capa se hace con MCKP temperado por el Jacobiano SwiGLU (rango 0,5..4,5 bpw): capas de borde a 1,25 bpw y capas centrales a 0,97 bpw, resultando en una media exacta de 1,0000 bpw. El SNR de calibración por capa tiene mínimo 11,11 dB, mediana 25,66 dB, media 24,88 dB y máximo 43,60 dB.

## Capacidades

- Generación de texto conversacional y multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento y matemáticas: el modelo base es de la familia DeepSeek, orientada a tareas de razonamiento; la evaluación held-out incluye dominios de prosa, código, matemáticas y chat.
- Generación de código: top-1 del 91,01% en el conjunto de evaluación de código.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; DSpark MTP habilita decodificación especulativa.
- Capacidades multilingües: no disponible.
- Capacidades especiales: decodificación especulativa con DSpark drafter (126/162 borradores aceptados en la prueba de decodificación), visión mediante torre de visión, y modo de servicio Metal 4 Turbo con pesos densos empaquetados Q4a/Q5.

## Casos de uso

- Inferencia local en portátiles Apple Silicon de 128 GB: el modelo cabe íntegramente en RAM unificada (73,5-81,2 GiB de pesos activos, 85,2 GiB totales cableados en TensorFold Metal 4), lo que permite ejecutar un MoE de gran tamaño sin GPU dedicada y con más de 40 GiB de margen.
- Asistentes conversacionales multimodales en local: la pipeline image-text-to-text permite procesar imágenes y mantener conversaciones multi-turno sin enviar datos a servicios externos, útil en entornos con requisitos de privacidad.
- Evaluación de técnicas de cuantización extrema: investigadores que estudian compresión a 1 bpw pueden usar esta build como referencia reproducible (40/40 shards con XXH64 verificado, métricas KL y top-1 frente al modelo base).
- Generación de código asistida en estaciones de trabajo: el modelo obtiene 91,01% de top-1 en código en la evaluación held-out, adecuado para autocompletado y revisión de código en local.
- Despliegue en servidores con GPU CUDA: los tags incluyen `cuda` y el runtime TensorFold soporta CUDA/CPU/Metal, lo que permite servir el modelo en máquinas con VRAM suficiente para los 63,99 GiB del MoE más los componentes no-MoE.
- Investigación en decodificación especulativa: el DSpark MTP integrado (126/162 borradores aceptados, 134,2 tok/s en M5 Ultra) sirve como banco de pruebas para técnicas de aceleración de inferencia.
- Prototipado de aplicaciones de visión-lenguaje: la torre de visión intacta permite tareas de descripción de imágenes, VQA y extracción de información visual en local.

## Benchmarks y rendimiento

Evaluación held-out determinista frente a DeepSeek-V4.1-Flash-1214 (49.104 tokens: 48x1024 tokens en 12 Prosa, 12 Código, 12 Matemáticas, 12 Chat; KL en FP64 sobre vocabulario completo de 129.280):

| Modo de evaluación | KL global | Rev-KL | Top-1 | Top-5 | PPL (Gold 2,8082) | KL Código / Top-1 | KL Matemáticas / Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pure Checkpoint A16 (FP8 Dense + BF16 Head) | 0,4080 | 0,7551 | 82,74% | 96,30% | 3,5824 (+27,57%) | 0,1516 / 91,01% | 0,1534 / 92,77% |
| Pure Checkpoint A8 (FP8 Dense + BF16 Head) | 0,4086 | 0,7540 | 82,82% | 96,27% | 3,5826 (+27,58%) | 0,1519 / 91,04% | 0,1504 / 92,82% |
| Metal 4 Serve Turbo (Q4a/Q5 Dense + Q5 Head) | 0,4278 | 0,8068 | 82,33% | 96,09% | 3,6412 (+29,66%) | 0,1543 / 91,01% | 0,1753 / 92,38% |

Rendimiento de decodificación declarado: 134,2 tok/s en M5 Ultra con 85,2 GiB cableados totales y 126/162 borradores DSpark aceptados (prueba Wave 17 de Metal 4). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 73,5 GiB de pesos activos con densos empaquetados (Q4a/Q5) o 81,16 GiB con densos en FP8; 85,2 GiB totales cableados en TensorFold Metal 4 incluyendo tablas de escalas Engram y el drafter DSpark.
- GPU recomendadas: Apple Silicon de 96 GB y 128 GB (M-series Ultra) para ejecución 100% residente en RAM; en CUDA no se especifican modelos concretos, solo el soporte del runtime TensorFold CUDA.
- Cabe en consumer GPU: no en GPUs de consumo convencionales (24 GB o menos); sí en Apple Silicon de 96 GB y 128 GB.
- Opciones de despliegue: TensorFold Metal 4 (Apple Silicon), TensorFold CUDA y CPU; los shards `.tffp6` requieren el runtime TensorFold para validar los checksums XXH64. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 134,2 tok/s en M5 Ultra (decodificación con DSpark); no hay datos de latencia para otras plataformas.
- Almacenamiento: el repo ocupa 290,2 GB; las tablas Engram (189,12 GiB) se transmiten desde NVMe, por lo que se requiere almacenamiento NVMe rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.00bpw | no disponible (MoE 63,99 GiB enrutado) | no disponible | KL 0,408 / top-1 82,74% vs base | MIT | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | Referencia (gold PPL 2,8082) | no disponible | Hugging Face |
| Build TFQ 1,15bpw (mencionada en la model card) | no disponible | no disponible | no disponible (en preparación) | MIT (presumible) | no disponible |

No se dispone de datos de parámetros totales ni de benchmarks estándar de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base y la build hermana.

## Limitaciones y advertencias

- La cuantización a 1,00 bpw introduce degradación medible: la perplejidad sube un 27,57-29,66% respecto al modelo base y el KL global es de 0,408-0,428; no es equivalente al modelo original en tareas sensibles.
- El repositorio ocupa 290,2 GB y depende de shards propietarios `.tffp6` y de tablas Engram transmitidas desde NVMe; sin el runtime TensorFold no se pueden cargar los pesos.
- La model card declara `inference: false` en los metadatos, aunque describe pruebas de servicio en Metal 4; la disponibilidad de runtimes públicos no está confirmada.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar del modelo base, es previsible que comparta sus sesgos, pero no se documentan.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no declarados; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base y los componentes de terceros pueden tener condiciones adicionales no detalladas.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; es una publicación reciente sin validación comunitaria extensa.
- El alcance del recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.00bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia MIT: https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.00bpw/blob/main/LICENSE
