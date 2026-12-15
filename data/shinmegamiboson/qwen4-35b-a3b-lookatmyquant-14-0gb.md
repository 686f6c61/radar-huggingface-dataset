# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.0GB es una version cuantizada del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion la ha desarrollado el usuario shinmegamiboson mediante su compilador LookAtMyQuant v4, que reduce los pesos del transformer de 69,06 GB en BF16 a 14,02 GB en memoria de GPU (21,94 GB en disco) sin fine-tuning ni reentrenamiento.

El modelo resuelve el problema de ejecutar un MoE de 35B en hardware de consumo o en una unica GPU de gama alta: con 14 GB de VRAM cabe en tarjetas como la RTX 4090 o en Apple Silicon, manteniendo segun el autor el 99,75% de la precision del modelo original en BF16 en un conjunto de benchmarks de razonamiento largo (AIME 2025, GPQA Diamond y LiveCodeBench v6). Es relevante ahora porque demuestra que la cuantizacion extrema con decodificadores trellis periodicos puede preservar el rendimiento en tareas de razonamiento de contexto muy largo (hasta 128.000 tokens de salida en evaluacion) con una huella de memoria cuatro veces menor.

El checkpoint se distribuye con la libreria `trellis` y requiere el runtime `lookatmyquant >= 0.6.1`, con soporte para Apple Silicon (MLX) y NVIDIA CUDA. Incluye una tabla n-gram de 160 millones de filas (6,88 GB) que se transmite desde SSD y un embedding de tokens en BF16 de 1,02 GB residente en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Multi-Token Prediction (MTP) y decodificadores trellis periodicos |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion usa hasta 128.000 tokens de salida |
| Tipos de cuantizacion | LookAtMyQuant v4 (trellis periodico), pesos comprimidos a 14,02 GB en GPU; embedding en BF16; tabla n-gram en 6,88 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Formato propio `trellis` (libreria trellis / lookatmyquant); no GGUF ni safetensors estandar |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano en disco | 21,94 GB (repo 21,9 GB) |
| Memoria en GPU | 14,02 GB (sin embedding CPU ni tabla n-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token. La version LookAtMyQuant no ha sido reentrenada ni fine-tuneada: es una compresion directa de los pesos del transformer original (69,06 GB en BF16) mediante el compilador LookAtMyQuant v4, que aplica cuantizacion con decodificadores trellis periodicos. El proceso reduce los pesos a 14,02 GB en GPU y 21,94 GB en disco, incluyendo un embedding de tokens BF16 de 1,02 GB que reside en CPU y una tabla n-gram de 160 millones de filas (6,88 GB) que se transmite desde SSD bajo demanda.

La innovacion tecnica principal es la combinacion de cuantizacion trellis con una tabla n-gram externa que se consulta sin ocupar VRAM, mas un companion de Multi-Token Prediction (MTP) de 373,6 MB en 3 bits que se carga automaticamente con `lookatmyquant >= 0.7.0` para decodificacion especulativa nativa. En H100 con CUDA, el emparejamiento con el drafter `Qwen4-35B-A3B-LookAtMyQuant-drafter` mantiene paridad exacta en decodificacion greedy con 1,55 tokens por paso de verificacion. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con razonamiento de contexto largo (evaluado con hasta 128.000 tokens de salida).
- Razonamiento matematico avanzado: AIME 2025 con 95,33% avg@10 en esta cuantizacion.
- Razonamiento cientifico de nivel graduado: GPQA Diamond con 87,88% pass@1.
- Generacion de codigo: LiveCodeBench v6 con 72,00% pass@1.
- Modo de razonamiento extendido (`reasoning_effort="xhigh"` en la evaluacion) y soporte de `thinking=True` en la API de MLX.
- Decodificacion especulativa nativa mediante Multi-Token Prediction (MTP) con companion de 3 bits.
- Procesamiento de prompts con plantilla de chat (`apply_chat_template`) y streaming de tokens.
- Capacidades de vision mencionadas en la model card (seccion "Native Speculative Decoding (MTP) and Vision"), aunque el detalle esta truncado en la informacion disponible.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico de alta dificultad en produccion: el modelo mantiene 95,33% en AIME 2025 tras la cuantizacion, por lo que puede usarse en sistemas de resolucion de problemas matematicos o tutoria avanzada con una sola GPU de 16 GB.
- Generacion y revision de codigo: con 72,00% en LiveCodeBench v6 y soporte de contexto largo, es adecuado para pipelines de CI/CD que generan tests, revisan parches o resuelven incidencias con repositorios extensos.
- Evaluacion cientifica automatizada: el 87,88% en GPQA Diamond permite usarlo en flujos de respuesta a preguntas tecnicas de nivel graduado en fisica, quimica y biologia.
- Despliegue en estaciones de trabajo con Apple Silicon: con 14,53 GB de pico en Metal y 31,7 tokens/s en un M5 Max, es viable para asistentes locales de razonamiento sin GPU dedicada.
- Servicio de inferencia en una unica H100: con 15,03 GB de pico y 60,9 tokens/s en decodificacion caliente, permite servir el modelo con margen de memoria para KV cache y batching.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible para estudiar la degradacion de modelos MoE bajo compresion trellis, con divergencia KL de 0,0459 nats por token frente a BF16.
- Razonamiento de contexto muy largo: la evaluacion con hasta 128.000 tokens de salida lo hace apto para tareas de analisis extenso, aunque con riesgo de truncamiento (65 truncamientos en 1.419 completaciones).

## Benchmarks y rendimiento

Evaluacion sobre el protocolo `GSQ-RCO-eval` xhigh (`reasoning_effort="xhigh"`, `max_tokens=128.000`, `temperature=1.0`, `top_p=0.95`, `top_k=20`, 1.419 completaciones por modelo):

| Modelo | Memoria GPU (GB) | Disco (GB) | AIME 2025 (% avg@10) | GPQA Diamond (% pass@1) | LiveCodeBench v6 (% pass@1) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 sin tocar (evaluacion propia) | 69,06 | 111,04 | 96,67% | 87,37% | 71,81% | 85,28% |
| BF16 sin tocar (tarjeta ISTA) | 69,06 | 111,04 | 95,33% | 88,72% | 70,86% | 84,97% |
| **LookAtMyQuant v4 14.0 GB (este repo)** | **14,02** | **21,94** | **95,33%** | **87,88%** | **72,00%** | **85,07%** |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 14,03 | 56,50 | 95,00% | 87,54% | 71,24% | 84,59% |
| ISTA-DASLab GSQ-RCO IQ3_S | 15,11 | 57,57 | 94,33% | 86,20% | 72,19% | 84,24% |
| ISTA-DASLab GSQ-RCO Q2_K_XL | 12,96 | 55,42 | 92,67% | 87,54% | 68,95% | 83,05% |

Rendimiento medido en inferencia de un solo flujo con `lookatmyquant v0.6.1`:

| Hardware | Backend | Memoria pico (GB) | Velocidad caliente (tokens/s) |
|---|---|---:|---:|
| NVIDIA H100 80 GB | CUDA (`runtime_cuda`, con KV cache y drafter de 51,9 MB) | 15,03 | 60,9 |
| Apple M5 Max | Metal (`runtime_mlx`, carga caliente 4,56 s, 13,89 GB activos) | 14,53 | 31,7 |

Precision solo con completaciones terminadas (excluyendo truncamientos a 128K): 96,30% en AIME 2025, 88,62% en GPQA Diamond y 80,77% en LiveCodeBench v6. Divergencia KL en pensamiento largo de 4K frente a BF16: 0,0459 nats por token.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,02 GB de pesos en GPU; 15,03 GB de pico en H100 con KV cache y drafter; 14,53 GB en Apple M5 Max con backend Metal.
- GPU recomendadas: NVIDIA H100 80 GB (60,9 tokens/s medidos); cualquier GPU con al menos 16 GB de VRAM para margen de KV cache.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas de 16 GB o mas (por ejemplo RTX 4090 de 24 GB) segun la huella de 14,02 GB, aunque no se han publicado mediciones en esas tarjetas.
- Apple Silicon: soportado via MLX; medido en M5 Max con 31,7 tokens/s.
- Opciones de despliegue: runtime `lookatmyquant >= 0.6.1` con backends `runtime_cuda` (NVIDIA) y `runtime_mlx` (Apple Silicon); CLI `lamq generate`; API Python (`open_model`, `stream_tokens`, `Runtime.load`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 60,9 tokens/s en H100 (bs=1) y 31,7 tokens/s en M5 Max (bs=1); decodificacion especulativa con 1,55 tokens por paso de verificacion con el drafter.
- Almacenamiento: 21,94 GB en disco; la tabla n-gram de 6,88 GB se transmite desde SSD, por lo que se recomienda SSD rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria GPU (GB) | Disco (GB) | Media 3 tareas (%) | Formato | Licencia |
|---|---|---:|---:|---:|---|---|
| LookAtMyQuant v4 14.0 GB (este repo) | 35B MoE / 3B activos | 14,02 | 21,94 | 85,07 | trellis | no disponible |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 35B MoE / 3B activos | 14,03 | 56,50 | 84,59 | GGUF | no disponible |
| ISTA-DASLab GSQ-RCO IQ3_S | 35B MoE / 3B activos | 15,11 | 57,57 | 84,24 | GGUF | no disponible |
| ISTA-DASLab GSQ-RCO Q2_K_XL | 35B MoE / 3B activos | 12,96 | 55,42 | 83,05 | GGUF | no disponible |
| Qwen4-35B-A3B BF16 (base) | 35B MoE / 3B activos | 69,06 | 111,04 | 85,28 | BF16 | no disponible |

La ventaja principal frente a las cuantizaciones GGUF de ISTA-DASLab es el menor tamano en disco (21,94 GB frente a 55-57 GB) con memoria GPU equivalente o inferior y mejor media de tres tareas. La desventaja es que requiere un runtime propio (`lookatmyquant`) en lugar de ecosistemas estandar como llama.cpp.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de desplegar en produccion.
- Solo ingles: la model card declara `language: en`; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; el modelo es de razonamiento y generacion de texto, con los riesgos habituales de un modelo de este tipo.
- Truncamientos: 65 completaciones truncadas a 128K frente a 52 en BF16 sobre 1.419, lo que indica una ligera mayor tendencia a agotar el presupuesto de tokens.
- Dependencia de runtime no estandar: requiere `lookatmyquant >= 0.6.1` (o `>= 0.7.0` para MTP) y la libreria `trellis`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de SSD: la tabla n-gram de 6,88 GB se transmite desde disco, por lo que el rendimiento depende de la velocidad del almacenamiento.
- Sesgos conocidos: no disponible; no hay informacion sobre sesgos del modelo base ni de la cuantizacion.
- Caveat de produccion: las mediciones de velocidad son de un solo flujo (bs=1) y no se han publicado datos de throughput con batching.
- Detalle de vision truncado: la model card menciona capacidades de vision pero el texto esta cortado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Repositorio LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Variante con tabla completa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable
- Drafter para decodificacion especulativa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
