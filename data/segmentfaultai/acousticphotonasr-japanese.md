# SegmentfaultAI/AcousticPhotonASR-Japanese

## Resumen

AcousticPhotonASR Japanese es un modelo de reconocimiento automático del habla (ASR) en japonés desarrollado por SegmentfaultAI. Parte de los pesos de Qwen3-ASR-1.7B, que se trasplantan a una arquitectura propia denominada PHOTON, con una extensión que inyecta características acústicas en cada decodificador local. El modelo está diseñado para reconocimiento en streaming desde micrófono, generando resultados recursivos que distinguen entre texto "en curso" durante la locución y texto "confirmado" en pausas o cortes de frase.

El modelo resuelve el caso de transcripción en tiempo real en local, sobre hardware de consumo: el repositorio incluye un runner de PyTorch (`live_asr.py`) que captura audio en intervalos de 50 ms, recalcula resultados parciales cada 0,8 s de habla y confirma la transcripción tras unos 0,7 s de silencio o 12 s de corte. Se distribuye en BF16 (4,16 GB) y en una cuantización GGUF Q4_K_M propia (1,26 GB) que se expande a BF16 en el arranque.

Con 2.080.007.808 parámetros y licencia Apache 2.0, es relevante para desarrolladores que necesiten ASR japonés en tiempo real sin depender de servicios en la nube, con la advertencia de que su arquitectura personalizada solo está validada con el runner incluido y no dispone de backend nativo para llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHOTON (transformer con decodificadores locales y proyección de características acústicas jerárquica), derivada de Qwen3-ASR-1.7B |
| Parametros totales | 2.080.007.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original), GGUF Q4_K_M (Q4_K para matrices 2D, Q6_K en proyecciones V seleccionadas, salida FFN y salida de vocabulario, F32 en sesgos, normalizaciones y formas no soportadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (`acousticphoton`, tipo MOSTLY_Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B y traslada sus pesos a la arquitectura PHOTON, descrita en el paper arXiv:2512.20687. La modificación principal consiste en pasar características acústicas a cada decodificador local, además de incorporar proyecciones jerárquicas, un vector de inicio y coeficientes de condicionamiento sobre la entrada de tokens. La inferencia es recursiva: el modelo recibe audio del micrófono de forma continua y emite resultados parciales durante el habla.

El ajuste se realizó en japonés congelando el codificador acústico y las capas transformer compartidas, y entrenando únicamente las proyecciones jerárquicas, el vector de inicio y los coeficientes de condicionamiento. Se usó el split de entrenamiento de FLEURS japonés durante 600 pasos, seleccionando el checkpoint del paso 200 por menor tasa de error de caracteres en 12 muestras del split de desarrollo. No se documenta el volumen total de tokens de entrenamiento ni el uso de RLHF o DPO. La cuantización GGUF se generó con las reglas K-quant de GGML (llama.cpp b12172), con 297 tensores en Q4_K, 52 en Q6_K y 368 en F32.

## Capacidades

- Reconocimiento automático del habla en japonés con salida de texto.
- Transcripción en streaming desde micrófono con resultados parciales ("途中") y confirmados ("確定").
- Detección de cortes de frase por silencio (aproximadamente 0,7 s) o por duración máxima (12 s).
- Captura de audio en intervalos de 50 ms y recálculo de resultados parciales cada 0,8 s de habla acumulada.
- Ejecución local en GPU (CUDA) o CPU, sin dependencia de servicios externos.
- Extracción de características acústicas (pipeline `feature-extraction` en los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, visión, audio generation ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones en japonés en local: el modelo procesa audio de micrófono de forma continua y confirma frases tras pausas de 0,7 s, lo que permite generar actas en directo sin enviar audio a la nube.
- Subtitulado en vivo de eventos o clases: los resultados parciales cada 0,8 s de habla permiten mostrar texto en curso con una latencia de aproximadamente 1 a 2,8 s según el formato y el hardware.
- Dictado por voz en aplicaciones de escritorio: el runner incluido acepta entrada de micrófono del sistema en Windows y puede integrarse en herramientas de productividad para redactar texto en japonés.
- Asistentes de voz embebidos en hardware de consumo: la variante Q4_K_M de 1,26 GB y el soporte de CPU permiten desplegar el modelo en equipos con GPU modesta (probado en RTX 3060 Ti de 8 GB).
- Investigación en ASR y arquitecturas híbridas: la implementación PHOTON con inyección de características acústicas por decodificador local sirve como base para experimentos de reconocimiento en streaming.
- Transcripción por lotes de audios cortos en japonés: el modelo procesa archivos de 5 a 9 s con un RTF de 0,147 en Q4_K_M, adecuado para pipelines de transcripción de clips o notas de voz.
- Evaluación comparativa de cuantizaciones: el repositorio incluye scripts y resultados JSON que permiten reproducir la comparación entre BF16 y Q4_K_M en el mismo hardware.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre FLEURS japonés (32 muestras de test, 1.577 caracteres tras normalización NFKC sin espacios ni puntuación), en RTX 3060 Ti 8 GB con PyTorch 2.8.0+cu128:

| Metrica | BF16 | Q4_K_M |
|---|---:|---:|
| Tasa de error de caracteres (CER) | 5,64 % (89 errores) | 5,64 % (89 errores) |
| Transcripciones idénticas entre formatos | — | 16 de 32 |

Comparación de velocidad frente a Qwen3-ASR-1.7B Q4_K_M (mismo hardware, misma conversión GGML b12172, ambos GGUF expandidos a BF16 en GPU):

| Metrica | Qwen3-ASR-1.7B Q4_K_M | AcousticPhotonASR Q4_K_M |
|---|---:|---:|
| Tiempo total en 32 muestras (415,7 s de audio) | 42,11 s | 61,03 s |
| RTF (segundos de proceso por segundo de audio) | 0,101 | 0,147 |
| Velocidad respecto a tiempo real | 9,87x | 6,81x |
| Latencia hasta primer resultado parcial (1 locución, mediana) | 1,01 s | 2,80 s |
| CER en texto completo | 6,09 % | 5,64 % |

Latencia de primera salida parcial con entrada de micrófono en tiempo real (modelo cargado y calentado):

| Audio | Original BF16 | Q4_K_M |
|---|---:|---:|
| Voz sintética japonesa, 3 frases (9,98 s) | 1,06 s | 1,06 s |
| Grabación humana en japonés (8,88 s) | 2,75 s | 2,73 s |

El autor indica que AcousticPhotonASR es 0,69 veces la velocidad de Qwen3-ASR-1.7B (44,9 % más de tiempo de proceso) y que la latencia del primer resultado parcial es 1,80 s mayor. Estas cifras corresponden al runner de PyTorch incluido; no se han medido con ejecución directa de operaciones cuantizadas en llama.cpp.

## Requisitos de hardware

- VRAM estimada: el modelo BF16 ocupa 4,16 GB en pesos; con overhead de activaciones y audio, una GPU de 8 GB es suficiente (validado en RTX 3060 Ti 8 GB).
- La variante Q4_K_M reduce la descarga a 1,26 GB, pero se expande a BF16 en la GPU al arrancar, por lo que el consumo de VRAM en ejecución es equivalente al del formato original.
- GPU recomendadas: RTX 3060 Ti o superior para el runner de PyTorch; no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, con al menos 8 GB de VRAM en la configuración probada.
- Ejecución en CPU: soportada por el runner, pero el rendimiento en tiempo real no está medido.
- Opciones de despliegue: únicamente el runner propio `live_asr.py` con PyTorch 2.8.0 (CUDA 12.8 o CPU) y los scripts `photon_gguf.py` y `export_kquant.py`. No hay backend nativo para vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Throughput medido: RTF de 0,147 en Q4_K_M y 6,81 veces tiempo real en RTX 3060 Ti; latencia de primera salida parcial de 2,73 a 2,80 s en grabación humana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER japonés (FLEURS, 32 muestras) | RTF (RTX 3060 Ti) | Licencia | Despliegue |
|---|---|---:|---:|---:|---|---|
| AcousticPhotonASR Japanese | 2,08 B | no disponible | 5,64 % | 0,147 | Apache 2.0 | Runner PyTorch propio |
| Qwen3-ASR-1.7B (base, Q4_K_M) | aproximadamente 1,7 B | no disponible | 6,09 % | 0,101 | no disponible en la información | Ecosistema transformers, GGUF |
| Otros modelos ASR japoneses | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo está disponible frente al modelo base Qwen3-ASR-1.7B, que presenta menor CER (5,64 % frente a 6,09 %) pero mayor velocidad (RTF 0,101 frente a 0,147) y menor latencia de primera salida parcial (1,01 s frente a 2,80 s).

## Limitaciones y advertencias

- Solo soporta japonés; no se documenta cobertura multilingüe.
- La arquitectura PHOTON es personalizada y solo está validada con el runner incluido; no funciona con backends estándar como llama.cpp, Ollama o LM Studio.
- El GGUF Q4_K_M no ejecuta operaciones cuantizadas de forma nativa: se expande a BF16 en el arranque, por lo que el ahorro es de tamaño de descarga, no de VRAM ni de velocidad.
- La evaluación se limita a 32 muestras de FLEURS y a un único hardware (RTX 3060 Ti); la latencia y la precisión pueden variar con el hablante, el ruido ambiental y el dispositivo.
- La latencia del primer resultado parcial (2,80 s en Q4_K_M) es 1,80 s mayor que la del modelo base, lo que puede ser problemático en aplicaciones de subtitulado en directo.
- El ajuste se realizó con solo 600 pasos sobre FLEURS japonés y se seleccionó el paso 200 con 12 muestras de desarrollo, lo que limita la evidencia sobre generalización.
- Riesgo de alucinación y errores en nombres propios, términos técnicos y audio con ruido no evaluado.
- No se documentan sesgos específicos, pero al entrenarse solo con FLEURS puede presentar menor robustez ante acentos regionales o registros coloquiales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-1.7B puede tener condiciones adicionales que conviene verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SegmentfaultAI/AcousticPhotonASR-Japanese
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Revisión concreta del modelo base usada en la comparación: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Paper PHOTON: https://arxiv.org/abs/2512.20687
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Reglas de cuantización GGML (llama.cpp b12172): https://github.com/ggml-org/llama.cpp/blob/b12172/src/llama-quant.cpp
- Evaluación del original BF16: https://huggingface.co/SegmentfaultAI/AcousticPhotonASR-Japanese/blob/main/training.json
- Evaluación de Q4_K_M: https://huggingface.co/SegmentfaultAI/AcousticPhotonASR-Japanese/blob/main/q4-k-m-evaluation.json
- Resultados parciales del original: https://huggingface.co/SegmentfaultAI/AcousticPhotonASR-Japanese/blob/main/live-evaluation.json
- Resultados parciales de Q4_K_M: https://huggingface.co/SegmentfaultAI/AcousticPhotonASR-Japanese/blob/main/q4-k-m-live.json
- Comparación de velocidad: https://huggingface.co/SegmentfaultAI/AcousticPhotonASR-Japanese/blob/main/speed-comparison.json
