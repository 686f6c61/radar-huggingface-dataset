# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.0GB es una cuantizacion de Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollada por el usuario shinmegamiboson mediante el compilador de cuantizacion LookAtMyQuant v4. El objetivo es reducir una huella de 69,06 GB de pesos en BF16 a 14,02 GB de memoria GPU (21,94 GB en disco) sin reentrenamiento ni ajuste fino, manteniendo el rendimiento del modelo original.

La relevancia de esta ficha radica en que demuestra una compresion agresiva con perdida minima de calidad: segun la model card, el checkpoint conserva el 99,75% de la puntuacion del modelo BF16 sin cuantizar en una suite de razonamiento de 1.419 completions (AIME 2025, GPQA Diamond y LiveCodeBench v6). La cuantizacion emplea decodificadores trellis periodicos personalizados y un runtime propio (`lookatmyquant >= 0.6.1`) compatible con Apple Silicon MLX y NVIDIA CUDA, lo que permite ejecutar un modelo MoE de 35B en GPUs de consumo y en equipos Apple con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant v4 con decodificadores trellis periodicos; pesos comprimidos a 14,02 GB en GPU |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | formato propietario de LookAtMyQuant (runtime `trellis`); no se indica GGUF ni safetensors |
| Tamano en disco | 21,94 GB (incluye embedding BF16 de 1,02 GB y tabla n-gram de 6,88 GB en SSD) |
| Memoria GPU requerida | 14,02 GB (sin embedding CPU ni tabla n-gram) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | trellis (runtime `lookatmyquant`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts que activa 3.000 millones de parametros por token sobre un total de 35.000 millones. La cuantizacion LookAtMyQuant v4 comprime los 69,06 GB de pesos transformer del modelo original a 14,02 GB en GPU mediante decodificadores trellis periodicos personalizados, sin reentrenamiento ni ajuste fino. El repositorio incluye ademas una tabla n-gram de 160 millones de filas (6,88 GB en disco, transmitida desde SSD) y un embedding de tokens BF16 de 16 bits (1,02 GB, residente en CPU con 0 MB de RAM GPU en la version 0.6.2 del runtime).

El proceso de cuantizacion no modifica el embedding de tokens ni la tabla n-gram; solo comprime los pesos transformer. La model card menciona que existe una variante con la tabla n-gram completa de 40,96 GB en disco (`Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable`) y que el runtime permite pasar `--full-table` con `lookatmyquant >= 0.6.2`. No se detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO, ya que esa informacion corresponde al modelo original Qwen4-35B-A3B y no se incluye en esta ficha.

## Capacidades

- Generacion de texto conversacional y de formato largo, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento matematico avanzado: la model card reporta 95,33% en AIME 2025 (avg@10) sobre el checkpoint cuantizado.
- Razonamiento cientifico de nivel graduate: 87,88% en GPQA Diamond (pass@1).
- Generacion de codigo: 72,00% en LiveCodeBench v6 (pass@1).
- Modo de razonamiento extendido (`thinking=True` en la API MLX) con hasta 128.000 tokens de salida en la evaluacion `xhigh`.
- Decodificacion especulativa mediante un drafter opcional de 51,9 MB (`Qwen4-35B-A3B-LookAtMyQuant-drafter`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo thinking y el contexto de 128K tokens de salida son compatibles con flujos multi-paso.
- Capacidades multilingues: solo ingles segun la metadata del repositorio.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo mantiene un 95,33% en AIME 2025 tras la cuantizacion, por lo que es adecuado para tutoria matematica y resolucion de problemas paso a paso en entornos con GPU de 14-16 GB, donde el modelo BF16 de 69 GB no cabria.
- Generacion de codigo en produccion: con 72,00% en LiveCodeBench v6 y soporte de plantilla de chat, puede integrarse en pipelines de revision de codigo o generacion de tests, ejecutandose en una unica GPU consumer o en Apple Silicon con memoria unificada.
- Evaluacion cientifica y QA de nivel graduate: el 87,88% en GPQA Diamond lo hace util para asistentes de investigacion que responden preguntas tecnicas complejas, con la ventaja de caber en un H100 o en un M5 Max con 14,53 GB de memoria activa.
- Despliegue en equipos Apple Silicon: el runtime MLX permite cargar el modelo en un M5 Max con 14,53 GB de memoria activa y 31,7 tokens/s en decodificacion en caliente, lo que habilita asistentes locales de razonamiento sin depender de la nube.
- Servicio de inferencia en GPU NVIDIA de gama media: con 15,03 GB de pico en H100 (incluyendo KV cache y drafter) y 60,9 tokens/s, el modelo puede servir peticiones de razonamiento extendido en una unica GPU de 16 GB o superior.
- Comparacion y validacion de tecnicas de cuantizacion: al publicar resultados frente a BF16 y frente a GGUF de ISTA-DASLab, el checkpoint sirve como referencia reproducible para investigar compresion de modelos MoE con perdida minima (KL de 0,0459 nats/token en 4K de pensamiento largo).
- Prototipado de agentes con razonamiento largo: el modo thinking y la ventana de hasta 128.000 tokens de salida permiten cadenas de razonamiento extensas en un espacio de 14 GB de GPU, adecuado para entornos de desarrollo con recursos limitados.

## Benchmarks y rendimiento

Resultados de la model card en la suite `xhigh` (1.419 completions: AIME 2025 avg@10, GPQA Diamond pass@1 sobre n=3, LiveCodeBench v6 pass@1 sobre n=3; `max_tokens=128.000`, `temperature=1.0`, `top_p=0.95`, `top_k=20`):

| Modelo | Memoria GPU (GB) | Disco (GB) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 sin tocar (evaluacion propia) | 69,06 | 111,04 | 96,67 | 87,37 | 71,81 | 85,28 |
| BF16 sin tocar (card de ISTA) | 69,06 | 111,04 | 95,33 | 88,72 | 70,86 | 84,97 |
| LookAtMyQuant v4 14.0 GB (este repo) | 14,02 | 21,94 | 95,33 | 87,88 | 72,00 | 85,07 |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 14,03 | 56,50 | 95,00 | 87,54 | 71,24 | 84,59 |
| ISTA-DASLab GSQ-RCO IQ3_S | 15,11 | 57,57 | 94,33 | 86,20 | 72,19 | 84,24 |
| ISTA-DASLab GSQ-RCO Q2_K_XL | 12,96 | 55,42 | 92,67 | 87,54 | 68,95 | 83,05 |

Datos adicionales de la model card:

- Diferencia emparejada frente a BF16: -0,21 ± 0,96 puntos porcentuales (z = -0,22), reteniendo el 99,75% del rendimiento.
- Divergencia KL en 4K de pensamiento largo contra BF16: 0,0459 nats por token.
- Truncamientos por longitud: 65 sobre 1.419 completions (24,50M tokens de salida) frente a 52 (23,78M tokens) del BF16.
- Precision solo con completions finalizadas: 96,30% en AIME 2025, 88,62% en GPQA Diamond y 80,77% en LiveCodeBench v6.

Memoria y velocidad medidas (single-stream, bs=1, incluyendo tabla n-gram transmitida desde SSD):

| Hardware | Backend | Memoria pico (GB) | Velocidad en caliente (tokens/s) |
|---|---|---:|---:|
| NVIDIA H100 80 GB | CUDA (`runtime_cuda`, con KV cache y drafter de 51,9 MB) | 15,03 | 60,9 |
| Apple M5 Max | Metal (`runtime_mlx`, carga en caliente 4,56 s, 13,89 GB activos) | 14,53 | 31,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: 14,02 GB de pesos en GPU; 15,03 GB de pico en H100 incluyendo KV cache y drafter; 14,53 GB en Apple M5 Max con runtime MLX.
- GPU recomendadas: NVIDIA H100 80 GB (medido a 60,9 tokens/s); cualquier GPU NVIDIA con >=16 GB de VRAM es candidata por la huella de 14-15 GB, aunque no se han publicado mediciones en otras GPU.
- Cabe en GPU consumer: si, en GPUs con >=16 GB de VRAM (por ejemplo RTX 4080/4090 de 16-24 GB) segun la huella medida, aunque no hay benchmarks publicados en esas tarjetas.
- Apple Silicon: soportado via MLX; medido en M5 Max con 14,53 GB de memoria activa y 31,7 tokens/s.
- Opciones de despliegue: runtime propio `lookatmyquant >= 0.6.1` (MLX para Apple Silicon, CUDA para NVIDIA); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 21,94 GB en disco para el checkpoint; la tabla n-gram de 6,88 GB se transmite desde SSD, por lo que se recomienda SSD para evitar cuellos de botella.
- Latencia y throughput: 60,9 tokens/s en H100 80 GB con CUDA y drafter; 31,7 tokens/s en M5 Max con MLX; carga en caliente de 4,56 s en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU | Rendimiento (media 3 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LookAtMyQuant v4 14.0 GB (este repo) | 35B totales / 3B activos | no disponible | 14,02 GB | 85,07% | no disponible | Hugging Face, runtime `lookatmyquant` |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 35B totales / 3B activos | no disponible | 14,03 GB | 84,59% | no disponible | GGUF, 56,50 GB en disco |
| ISTA-DASLab GSQ-RCO IQ3_S | 35B totales / 3B activos | no disponible | 15,11 GB | 84,24% | no disponible | GGUF, 57,57 GB en disco |
| ISTA-DASLab GSQ-RCO Q2_K_XL | 35B totales / 3B activos | no disponible | 12,96 GB | 83,05% | no disponible | GGUF, 55,42 GB en disco |
| BF16 sin cuantizar (Qwen4-35B-A3B) | 35B totales / 3B activos | no disponible | 69,06 GB | 85,28% | no disponible | Hugging Face, 111,04 GB en disco |

La ventaja principal de este checkpoint frente a las alternativas GGUF de ISTA-DASLab es el tamano en disco (21,94 GB frente a 55-57 GB) con una memoria GPU equivalente o inferior y un rendimiento ligeramente superior en la media de las tres tareas. Frente al BF16, la perdida es de 0,21 puntos porcentuales con una reduccion de memoria GPU del 79,7%.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de desplegarlo en produccion.
- Solo ingles: la metadata del repositorio declara unicamente `en`, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Dependencia de runtime propietario: requiere `lookatmyquant >= 0.6.1`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion en stacks estandar.
- Formato de pesos no estandar: no se distribuye en safetensors ni GGUF, sino en el formato trellis del runtime, lo que complica la portabilidad.
- Almacenamiento y E/S: la tabla n-gram de 6,88 GB se transmite desde SSD en cada inferencia; un disco lento puede degradar la latencia.
- Truncamientos: 65 completions truncadas frente a 52 del BF16 en la suite de evaluacion, lo que sugiere un ligero aumento de la verbosidad o de la longitud de las respuestas.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion especificas; como modelo de razonamiento generativo, mantiene el riesgo habitual del modelo base.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Caveat de produccion: las mediciones de velocidad solo cubren H100 80 GB y M5 Max con `bs=1`; no hay datos de throughput con batching ni de latencia en GPU consumer.
- Contexto: la longitud de contexto del modelo no se especifica en la informacion disponible, aunque la evaluacion usa hasta 128.000 tokens de salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Compilador LookAtMyQuant (GitHub): https://github.com/ShinMegamiBoson/lookatmyquant
- Comparativa de builds y comandos: https://lookatmyquant.com/qwen4/
- Build anterior de 14.7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Variante con tabla n-gram completa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable
- Drafter para decodificacion especulativa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
