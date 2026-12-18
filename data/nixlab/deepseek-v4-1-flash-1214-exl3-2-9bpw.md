# nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw es una cuantización de precisión mixta EXL3 (media de 2,91 bits por peso) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario nixlab. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) multimodal de DeepSeek, con aproximadamente 105.600 millones de parámetros totales según los metadatos del Hub. La cuantización se ha generado con `exllamav3 v1.7.4` y está pensada para ejecutarse en un nodo de 2× NVIDIA DGX Spark (GB10) mediante el motor TensorFold con tensor parallelism TP2.

El objetivo de esta ficha es ofrecer una versión del modelo que quepa en el presupuesto de memoria de dos DGX Spark (196,81 GiB / 211,32 GB de pesos en 43 shards) manteniendo una calidad cercana al original FP8/FP4. Para ello se aplica una receta de bits por tensor protegida en las proyecciones `w2` de los expertos enrutados, se mantienen en precisión nativa la torre de visión y los sesgos de router, y se conservan claves específicas del drafter MTP/DSpark para que el motor TensorFold pueda usar decodificación especulativa.

La relevancia de esta publicación es práctica: demuestra que un MoE multimodal de más de 100.000 millones de parámetros puede servirse en hardware de escritorio de gama alta (dos DGX Spark) con velocidades de decodificación de entre 67 y 100 tokens por segundo y ventanas de contexto de hasta 1.048.576 tokens, según las mediciones del autor. No obstante, requiere descargar aparte las tablas Engram FP8 sin cuantizar del modelo base, lo que añade unos 203 GB adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP/DSpark drafter y tablas Engram |
| Parámetros totales | 105.619.640.018 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración de referencia del autor (TensorFold TP2) |
| Tipos de cuantización | EXL3 (trellis/suh/svh/mul1), media 2,91 bpw en el decoder; 2-3 bit en expertos, 5-6 bit en atención, 6 bit en head e indexer, 4 bit en MTP; torre de visión en 16 bit nativo |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), 43 shards, 211,32 GB (196,81 GiB) |
| Librería de inferencia | exllamav3 (v1.7.4) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 @ `1589ebaad349c28fa53ee02584ff0b48c1728522` |
| Tablas Engram | Requeridas aparte: shards FP8 `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` (~203 GB) del modelo base |
| Número de tensores núcleo | 192.495 |
| Descargas / likes | 737 descargas, 5 likes |
| Fecha de creación / actualización | 2026-12-14 / 2026-12-15 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek (familia V4.1-Flash, revisión 1214), con 40 capas de trunk más 3 capas MTP. La cuantización EXL3 se ha calibrado con Hessians ponderados por afinidad de expertos (`-mae 0.01`) sobre un conjunto de calibración de 655.360 tokens de cuatro dominios: código, matemáticas, tool calling y modo thinking, con contexto de 4K. La receta de bits es entera por tensor (sin tensores a medio bit) y protege las proyecciones `w2` de los expertos enrutados a 3 bits en las 40 capas, evitando cualquier `w2` a 2 bits.

El reparto de bits es el siguiente: expertos enrutados `w1`/`w3` a 3 bits en las capas 0-17 y 25-39, y a 2 bits en las capas 18-24; atención a 5 bits en las capas 1-38 y a 6 bits en las capas 0 y 39; sparse indexer a 6 bits (`indexer.wq_b`) y 8 bits (`indexer.wk`); expertos compartidos a 5 bits en las 40 capas; proyecciones Engram `wkv` a 6 bits en las capas 1 y 14, con `k_weight`/`q_weight` en F32; sesgos de router (`gate.bias`, `gate.bias_vl`) en F32 bit-exactos; head de salida a 6 bits; drafter MTP/DSpark (`mtp.0-2`) a 4 bits con `confidence_head.proj` en F16 y claves `markov_head.embed`/`head` preservadas para TensorFold. La torre de visión se mantiene sin cuantizar (16 bits). El codebook es `mul1` y `out_scales=always`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento extendido con modo thinking (`enable_thinking`), con etiquetas think en la plantilla.
- Generación de código: HumanEval pass@1 del 87,20% (143/164) en la versión cuantizada.
- Capacidades matemáticas y de razonamiento científico (referencia del modelo base en THU-ResearchMath privado: 65,7 en 1214 frente a 42,7 en 1017).
- Tool calling y function calling, con calibración específica en el conjunto de calibración.
- Uso como agente en tareas multi-paso: Terminal Bench 4.1 (61,1), Terminal Bench Science 0.1 (46,5), SWE-sweep (13,1) y OSWorld V2.1 (83,3) como referencia del base 1214.
- Multimodalidad image-text-to-text con torre de visión nativa sin cuantizar.
- Ventana de contexto larga: hasta 1.048.576 tokens en la configuración de referencia.
- Decodificación especulativa mediante drafter MTP/DSpark (tasas de aceptación del 59,6% al 75,3%).
- Soporte de tensor parallelism TP2 mediante el motor TensorFold.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de código y agentes de terminal en local: el modelo base 1214 obtiene 61,1 en Terminal Bench 4.1 y 13,1 en SWE-sweep, y la cuantización mantiene 87,20% en HumanEval. Se puede usar como agente de edición de repositorio con tool calling en un nodo de 2× DGX Spark, aprovechando el drafter DSpark para alcanzar 100,6 tok/s en generación de código Python.
- Razonamiento largo con contexto extenso: la ventana de hasta 1.048.576 tokens permite analizar repositorios completos, expedientes o documentación técnica en una sola pasada, con prefill medido de 2.369 tok/s a 7,5K tokens de contexto.
- Atención al cliente automatizada multi-turno: la combinación de modo thinking opcional y contextos muy largos permite mantener conversaciones con historial extenso y derivar a herramientas internas mediante function calling.
- Análisis de documentos con imágenes: al conservar la torre de visión en 16 bits, el modelo puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto, algo útil en tareas de automatización de escritorio (OSWorld V2.1: 83,3 en el base 1214).
- Evaluación matemática y científica asistida: el salto del base 1017 al 1214 en THU-ResearchMath (42,7 a 65,7) lo hace adecuado para revisión de derivaciones y resolución de problemas con modo thinking activado.
- Servidor de inferencia local para equipos pequeños: el checkpoint está diseñado para ejecutarse en 2× DGX Spark con TensorFold TP2, ofreciendo 67-100 tok/s de decodificación sin depender de la nube, lo que encaja en entornos con requisitos de privacidad.
- Generación de resúmenes de código sobre contextos de 7-8K tokens: la medición de prefill a 2.369 tok/s y decodificación de 89 tok/s con 75,3% de aceptación del drafter indica un rendimiento práctico para pipelines de revisión de código.

## Benchmarks y rendimiento

Calidad de la cuantización EXL3 2,91 bpw frente al base FP8/FP4 1214, evaluada con `exllamav3 v1.7.4` y los shards Engram originales adjuntos:

| Benchmark | Base FP8/FP4 1214 | EXL3 2,91 bpw | Delta |
|---|---:|---:|---:|
| HumanEval (164 tareas Python, greedy pass@1) | — | 87,20% (143/164) | — |
| WikiText-2 Perplexity (65.536 tokens) | 2,8393 | 2,9416 | +0,1023 (+3,60%) |
| WikiText-2 Label in Top-1 | 74,93% | 74,25% | -0,68 pp |
| WikiText-2 Label in Top-2 | 84,43% | 83,83% | -0,60 pp |
| WikiText-2 Label in Top-5 | 91,51% | 91,23% | -0,28 pp |
| WikiText-2 Top-1 Agreement (EXL3 vs Base) | — | 92,52% | — |
| WikiText-2 KL(EXL3 \|\| Base) | — | 0,0602 nats (mediana 0,0095) | — |
| WikiText-2 High-Conf KL (p ≥ 0,95, 49,3%) | — | 0,00751 media / 0,00039 mediana | — |
| qbench Multi-Domain + 8K LongCtx + Tools PPL | 1,5374 | 1,5608 | +0,0234 (+1,52%) |
| qbench Multi-Domain + 8K LongCtx + Tools KL | 0,0013 (suelo de ruido) | 0,0283 (mediana 0,0047; p ≥ 0,95 media 0,0021) | — |

Referencia del modelo base sin cuantizar (1214 frente a 1017, publicado por DeepSeek; no medido sobre esta cuantización):

| Benchmark | Base V4.1-Flash-1017 | Base V4.1-Flash-1214 |
|---|---:|---:|
| Terminal Bench 4.1 | 38,9 | 61,1 |
| Terminal Bench Science 0.1 | 11,3 | 46,5 |
| SWE-sweep | 4,9 | 13,1 |
| OSWorld V2.1 | 74,9 | 83,3 |
| THU-ResearchMath (privado) | 42,7 | 65,7 |

Rendimiento en vivo en 2× NVIDIA DGX Spark (GB10, RoCE 200 GbE dual-rail, motor TensorFold `exl3-tp2-928adbd0e57d`, contexto 1.048.576, 4 streams, DSpark activo, visión activa, temperature=0):

| Carga | Tokens de prompt | TTFT / Prefill | Generados | Velocidad de decodificación | Aceptación DSpark |
|---|---:|---:|---:|---:|---:|
| Prosa (`enable_thinking=false`) | 37 | 0,19 s | 512 tok | 67,2 tok/s | 59,6% (2,35 tok/ronda) |
| Código Python (`enable_thinking=false`) | 34 | 0,14 s | 512 tok | 100,6 tok/s | 75,2% (3,82 tok/ronda) |
| Razonamiento + código (`enable_thinking=true`) | 61 | 0,21 s | 768 tok | 75,9 tok/s | 60,1% (2,49 tok/ronda) |
| Prefill ~7,5K + resumen de código | 7.462 | 3,15 s (2.369 tok/s) | 256 tok | 89,0 tok/s | 75,3% (4,00 tok/ronda) |

## Requisitos de hardware

- VRAM estimada para inferencia: 196,81 GiB (211,32 GB) de pesos en 43 shards, más las tablas Engram FP8 sin cuantizar (~203 GB) descargadas aparte del modelo base. El total de memoria debe contemplar pesos, caché KV y buffers del motor; el autor no publica la cifra exacta de VRAM total necesaria.
- GPU recomendadas: 2× NVIDIA DGX Spark (GB10) con TensorFold TP2, que es la configuración de referencia. No se han publicado pruebas en A100, H100 ni otras GPU.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; el tamaño de pesos (211,32 GB más ~203 GB de Engram) excede la memoria de cualquier GPU de consumo individual actual. La configuración documentada son dos DGX Spark.
- Opciones de despliegue: exllamav3 v1.7.4 con el motor TensorFold TP2 y el repositorio `MiaAI-Lab/DeepSeek-v4.1-Flash-1017-2x-DGX-Sparks` (script `scripts/local.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: TTFT de 0,14-0,21 s en prompts cortos y 3,15 s para 7.462 tokens (2.369 tok/s de prefill); decodificación de 67,2 a 100,6 tok/s según carga; aceptación del drafter DSpark del 59,6% al 75,3%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw | 105,6 B totales (activos no disponibles) | Hasta 1.048.576 tokens | HumanEval 87,20%; PPL WikiText-2 2,9416; 67-100 tok/s en 2× DGX Spark | MIT | Hugging Face, 737 descargas, 5 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible en la información | No disponible | Terminal Bench 4.1: 61,1; OSWorld V2.1: 83,3; THU-ResearchMath: 65,7 | No disponible | Hugging Face, revisión `1589ebaa` |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base anterior) | No disponible en la información | No disponible | Terminal Bench 4.1: 38,9; OSWorld V2.1: 74,9; THU-ResearchMath: 42,7 | No disponible | Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: la perplejidad en WikiText-2 sube un 3,60% y la KL en qbench es 0,0283 nats frente a un suelo de ruido de 0,0013 en el base. Aunque la concordancia Top-1 es del 92,52%, no es equivalente al modelo original.
- Requiere descargar las tablas Engram FP8 sin cuantizar del modelo base (~203 GB) y usar la revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`. El autor advierte explícitamente de no reutilizar shards Engram de versiones 1017 o anteriores.
- El checkpoint está construido y validado para el motor TensorFold de exllamav3 en 2× DGX Spark; no hay garantía de funcionamiento en otros motores (vLLM, llama.cpp, Ollama) ni en otras configuraciones de GPU.
- La licencia MIT se aplica a este repositorio de cuantización; no se especifica en la información disponible la licencia del modelo base DeepSeek-V4.1-Flash-1214, que debe verificarse antes de uso comercial.
- Los datos de benchmarks del modelo base (Terminal Bench, OSWorld, THU-ResearchMath) son referencias del original sin cuantizar, no mediciones sobre este checkpoint.
- THU-ResearchMath es un conjunto privado de la Universidad de Tsinghua, por lo que sus cifras no son reproducibles externamente.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación en la documentación disponible.
- El repositorio se creó y actualizó en diciembre de 2026 y cuenta con pocas descargas (737), por lo que la validación comunitaria es limitada.
- El modo thinking y el drafter DSpark añaden consumo de tokens y latencia; las mediciones con `enable_thinking=true` muestran 75,9 tok/s frente a 100,6 tok/s en código sin thinking.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revisión del modelo base: `1589ebaad349c28fa53ee02584ff0b48c1728522`
- Repositorio de despliegue en 2× DGX Spark: https://github.com/MiaAI-Lab/DeepSeek-v4.1-Flash-1017-2x-DGX-Sparks
- Shards Engram requeridos: `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` del modelo base (revisión `1589ebaa`)
