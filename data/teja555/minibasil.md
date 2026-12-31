# Teja555/MiniBasil

## Resumen

MiniBasil DUO 20M es un modelo de lenguaje de difusión por bloques con profundidad recurrente, desarrollado por Teja555 como implementación independiente a escala reducida del modelo Basil 1B. Se entrenó desde inicialización aleatoria con el objetivo DUO (Diffusion Duality) sobre 20 millones de tokens del conjunto TinyStories, en una GPU de portátil RTX 3050 con 4 GB de VRAM en 1,674 horas de GPU.

El modelo tiene 14.896.768 parámetros entrenables y una arquitectura de transformer de difusión con Bucles (1 capa Prelude, 2 capas compartidas en bucle de 1 a 4 iteraciones y 3 capas Coda, hasta 12 capas efectivas). Su ventana de contexto máxima es de 256 tokens con bloques de 8 posiciones, y el vocabulario es de 4.096 tokens.

El propio autor lo clasifica explícitamente como un artefacto de investigación acotado con resultado negativo, no como un asistente, un modelo de razonamiento ni un generador de texto para producción. La generación libre falla la puerta de calidad predeclarada (0 de 12 continuaciones coherentes), por lo que la evaluación de salida temprana adaptativa no se llegó a ejecutar. Es relevante para investigadores que estudien modelos de difusión para lenguaje, retroalimentación de estado uniforme (DUO) o arquitecturas con profundidad recurrente en regímenes de datos muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con bloques, profundidad recurrente (looped), AdaLN-Zero y RoPE; familia `mini` |
| Parametros totales | 14.896.768 (73 tensores FP32, 59.593.432 bytes en `model.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (tamaño de bloque 8; el prompt y `--budget` deben ser múltiplos positivos de 8 y sumar como máximo 256) |
| Tipos de cuantizacion | No disponible (almacenado en `float32`; entrenamiento con autocast `BF16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (PyTorch); checkpoint fuente `tokens-20000000.pt` |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Capas | 1 Prelude + 2 Core compartidas (bucle de 1 a 4 veces) + 3 Coda (12 capas efectivas con 4 bucles) |
| Anchura / Cabezas / Dimensión de cabeza | 384 / 6 / 64 |
| Anchura FFN / Condicionamiento | 1536 / 64 |
| Vocabulario | 4.096 (BPE a nivel de byte de TinyStories, embedding y cabeza de salida sin atar) |
| Objetivo de entrenamiento | ELBO negativo exacto DUO (Apéndice M), tiempos de bloque estratificados por microbatch, retroalimentación latente desacoplada al 90% |
| Exposición de entrenamiento | 20.000.000 tokens de entrada, 26.081 actualizaciones AdamW, LR 0,0008, clip 10 |
| Biblioteca compatible | Paquete nativo `minibasil` en PyTorch (no es compatible con `AutoModel` de `transformers`) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de difusión por bloques con profundidad recurrente: una capa Prelude, dos capas Core compartidas que se ejecutan en bucle entre 1 y 4 veces, y tres capas Coda. A 4 bucles se alcanzan 12 capas efectivas con 11,04 GFLOPs por bloque. El condicionamiento temporal se realiza mediante AdaLN-Zero con anchura 64, y las posiciones se codifican con RoPE. El vocabulario de 4.096 tokens proviene de un BPE a nivel de byte entrenado sobre TinyStories, con embedding de entrada y cabeza de salida sin atar.

El entrenamiento parte de inicialización aleatoria y aplica el ELBO negativo exacto de DUO descrito en el Apéndice M del trabajo de Diffusion Duality, con tiempos de bloque estratificados por microbatch y un 90% de retroalimentación latente desacoplada. Se procesaron 20 millones de tokens de un prefijo deduplicado de TinyStories en 26.081 actualizaciones de AdamW, con autocast BF16, tasa de aprendizaje 0,0008 y recorte de gradiente 10. El artefacto se verificó en CPU (FP32) y en CUDA RTX 3050 (BF16): los 73 tensores, 64 pasadas de denoising por dispositivo, los logits y los compromisos de tokens coincidieron con el checkpoint original de PyTorch con una diferencia máxima absoluta de logits de 0,0.

## Capacidades

- Generación de texto autoregresiva aproximada mediante decodificación por difusión de bloques de 8 tokens.
- Denoising parcial de tokens enmascarados: recupera el 29,43% de los tokens cambiados en 5 niveles de ruido.
- Profundidad de cómputo configurable en tiempo de inferencia (1 a 4 bucles) con control del presupuesto de tokens (`--budget`).
- Inferencia offline reproducible con semilla fija (`--seed`) en CPU y CUDA.
- Generación condicionada por prompt en inglés de hasta 256 tokens de contexto.
- No dispone de tool calling, function calling, modo thinking, visión, audio, razonamiento matemático ni capacidad de diálogo multi-turno.
- Multilingüismo limitado al inglés; no hay soporte de otros idiomas.

## Casos de uso

- Investigación sobre modelos de difusión para lenguaje: el checkpoint sirve como reproducción a pequeña escala del objetivo DUO y de la arquitectura Basil para validar implementaciones en equipos con una sola GPU de 4 GB.
- Estudio de arquitecturas con profundidad recurrente: permite medir empíricamente el efecto del número de bucles (1 a 4) sobre precisión nativa, NLL de escritura y coste en GFLOPs sin necesidad de clústeres.
- Reproducibilidad de resultados negativos: útil como referencia documentada de un régimen de datos insuficiente (20M tokens) en el que la generación coherente no emerge, para calibrar puertas de calidad en proyectos de investigación.
- Docencia y laboratorios sobre difusión discreta: el código `minibasil` y los pesos en `safetensors` permiten inspeccionar paso a paso el proceso de denoising por bloques en un entorno controlado.
- Evaluación de métricas de calibración y fidelidad: los datos publicados de ECE (15,21%), recuperación de tokens cambiados y preferencia de dos opciones permiten contrastar metodologías de evaluación en modelos pequeños.
- Pruebas de verificación de artefactos: los checksums SHA-256 publicados y la coincidencia exacta de logits entre dispositivos sirven para validar pipelines de carga y conversión de pesos.

## Benchmarks y rendimiento

Evaluación acotada del checkpoint DUO de 20M (4 bucles salvo indicación; 64 historias de desarrollo × 11 prefijos × 8 slots × 3 muestras = 16.896 slots; 64 historias de confirmación disjuntas; 128 pares contrafactuales mínimos):

| Metrica (4 bucles) | 1.5M | 5M | 10M | 15M | 20M |
|---|---:|---:|---:|---:|---:|
| Recuperacion de tokens cambiados (5 niveles de ruido) | 14,83% | 22,63% | 26,52% | 26,78% | 29,43% |
| Precision nativa de tokens (desarrollo) | 6,04% | 7,44% | 8,55% | 8,95% | 9,72% |
| Precision de tokens (confirmacion) | 5,89% | 7,21% | 8,15% | 8,29% | 9,14% |
| NLL de escritura (nats) | 6,715 | 6,713 | 6,694 | 6,595 | 6,586 |
| ECE top-1 (20 bins) | 4,95% | 13,15% | 16,96% | 16,42% | 15,21% |
| Pares de hechos ambos correctos (/ 384) | 0 | 0 | 0 | 0 | 0 |
| Preferencia de dos opciones | 50,33% | 50,20% | 50,65% | 52,93% | 53,06% |
| Trigramas repetidos (texto libre) | 4,12% | 3,84% | 2,65% | 3,15% | 1,96% |
| Extractos coherentes (/ 12, revision enmascarada) | 0 | 0 | 0 | 0 | 0 |

Comparativa a profundidad fija con el checkpoint de 20M:

| Bucles | Precision nativa | NLL de escritura (nats) | GFLOPs estimados / bloque | Barrido de 704 bloques (s) |
|---:|---:|---:|---:|---:|
| 1 | 9,21% | 6,530 | 5,51 | 1,263 |
| 2 | 9,80% | 6,550 | 7,35 | 1,703 |
| 3 | 9,81% | 6,569 | 9,19 | 2,075 |
| 4 | 9,72% | 6,586 | 11,04 | 2,515 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos en FP32 ocupan 59,59 MB (0,1 GB de repositorio), por lo que cualquier GPU con 4 GB o incluso inferencia en CPU es suficiente.
- GPU recomendadas: NVIDIA GeForce RTX 3050 Laptop (4 GB) es la plataforma de referencia usada para entrenamiento e inferencia; cualquier GPU NVIDIA con soporte BF16 o FP32 funciona.
- Cabe en GPU de consumo: sí, en cualquier tarjeta de consumo actual, incluidas RTX 3050, RTX 4060, RTX 4090, así como en CPU.
- Opciones de despliegue: paquete nativo `minibasil` en PyTorch con `python -m minibasil.inference.bundle`; no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU, una generación con profundidad 4 y presupuesto 16 devuelve una continuación en el orden de los segundos; el barrido de 704 bloques con 4 bucles tarda 2,515 s en la plataforma de referencia (RTX 3050 Laptop).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniBasil DUO 20M | 14,9M | 256 | Difusion por bloques con DUO | Apache-2.0 | Hugging Face (Teja555/MiniBasil) |
| Basil 1B (Miele et al., arXiv:2612.37545) | 1.000M | No disponible | Difusion por bloques con profundidad recurrente | Apache-2.0 (codigo fuente fijado) | GitHub Rhine-AI-Lab/basil |
| Modelos TinyStories tipicos (referencia del dataset) | No disponible | No disponible | Generacion autoregresiva | No disponible | No disponible en la informacion proporcionada |

La comparación directa de rendimiento con Basil 1B no está disponible en la información proporcionada: MiniBasil es una implementación inspirada en él, no una versión reducida con resultados comparables publicados.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: 0 de 12 continuaciones coherentes en texto libre, 0 de 384 pares de hechos ambos correctos y 9,72% de precisión nativa de tokens; el modelo falla la puerta de calidad de generación.
- Salidas frecuentemente agramaticales, repetitivas o incoherentes, incluso con ejemplos cortos ("little named named. He loved to play...").
- Entrenado exclusivamente sobre un prefijo deduplicado de TinyStories de 20M tokens; sin datos generales, sin ajuste de instrucciones y sin RLHF ni DPO.
- No es seguro para búsqueda de hechos, razonamiento matemático ni despliegue en producción.
- Soporte únicamente en inglés.
- Ventana de contexto de 256 tokens con restricciones estrictas: prompt y presupuesto deben ser múltiplos positivos de 8 y sumar como máximo 256.
- No es compatible con `transformers`, por lo que no se integra en ecosistemas estándar (vLLM, TGI, Ollama, llama.cpp) sin trabajo adicional.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; el sesgo del modelo queda limitado al dominio de TinyStories.
- Licencia Apache-2.0 permite uso comercial, pero el estado de investigación y el resultado negativo desaconsejan cualquier uso productivo.

## Enlaces

- Hugging Face: https://huggingface.co/Teja555/MiniBasil
- Paper de Basil 1B (Miele et al., arXiv:2612.37545v1): https://arxiv.org/abs/2612.37545v1
- Código fuente fijado de Basil (Apache-2.0): https://github.com/Rhine-AI-Lab/basil/tree/4df164f4ad5c331e0c702e3b9184942864496357
- Paper "The Diffusion Duality" (arXiv:2506.10892): https://arxiv.org/abs/2506.10892
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories/tree/f54c09fd23315a6f9c86f9dc80f725de7d8f9c64
- Paper de TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
