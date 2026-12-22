# SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw es un drafter (modelo borrador) cuantizado en EXL3 a 5.0 bits por peso, publicado por SharkQuant, diseñado para acelerar la decodificación especulativa del modelo objetivo meta-models/Muse-Glimmer-1.5-30B. No es un modelo generativo completo, sino un asistente DFlash-2 de 5 capas que propone bloques de hasta 15 tokens en paralelo para que el modelo objetivo los verifique de forma exacta.

Su relevancia radica en que reduce la latencia de decodificación entre 2x y 3x sin pérdida de calidad (paridad exacta, ndiff = 0 en las pruebas publicadas), ocupando solo 1.88 GB en disco y unos 1.55 GiB de VRAM, un 66 % menos que el asistente BF16 oficial de Meta (5.54 GB). Es compatible con ExLlamaV3 en CUDA y con xe-serve en Intel Arc Battlemage, y funciona con objetivos EXL3 de 4.0 a 5.0 bpw sin reentrenamiento.

La arquitectura subyacente es DFlash2DraftModel, con hidden_size de 6656 e intermediate_size de 19968, y toma activaciones de las capas 1, 13, 25, 37 y 49 del objetivo de 52 capas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (5 capas bidireccionales, hidden_size=6656, intermediate_size=19968) |
| Parametros totales | 939.537.920 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo) |
| Tipos de cuantizacion | EXL3 5.0 bpw, head_bits=6, codebook=mul1, out_scales=auto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 de 5 capas bidireccionales que actúa como asistente de decodificación especulativa. Toma como puntos de anclaje (taps) las capas 1, 13, 25, 37 y 49 del objetivo Muse Glimmer 1.5 de 52 capas. La geometría de bloque es block_size = 16, con hasta K = 15 tokens borrador en paralelo por ronda, conv_kernel_size = 2 y selector_rank = 256.

La cuantización se realizó con ExLlamaV3 1.7.4 a partir del asistente BF16 oficial de Meta, usando codebook mul1 y out_scales=auto en la ruta no calibrada de DFlash-2. El autor indica que el drafter es universal: acelera objetivos stock, abliterated, fusion y EXL3 de 4.0 a 5.0 bpw sin reentrenamiento. No se han publicado datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Propuesta de tokens borrador en paralelo (hasta K = 15 por ronda) para decodificación especulativa.
- Verificación exacta delegada en el modelo objetivo: la distribución final siempre es la del objetivo (ndiff = 0 en comprobaciones greedy).
- Compatibilidad con prompts de código, razonamiento, chat y multimodales según las pruebas del autor.
- Funcionamiento en CUDA con ExLlamaV3 y en Intel Arc Battlemage con xe-serve (1x y 2x con --tp 2).
- No es un modelo generativo autónomo: no responde por sí mismo, requiere siempre el modelo objetivo.
- Soporte de tool calling, agentes o capacidades multilingües: no disponible (depende del objetivo).

## Casos de uso

- Aceleración de inferencia en producción con ExLlamaV3: emparejar este drafter con SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw para reducir la latencia de decodificación entre 1.3x y 2.13x en RTX PRO 6000 Blackwell según el tipo de prompt (código, chat o prosa).
- Despliegue en hardware Intel Arc: usar xe-serve en una Arc Pro B70 de 32 GB para pasar de 28.44 tok/s en serie a 85.69 tok/s en modo greedy con K = 7 (3.01x).
- Pipelines de generación de código: los prompts de completado de Python son los que más se benefician (145.81 frente a 68.58 tok/s), por lo que encaja en asistentes de autocompletado o revisión de código.
- Servicios de chat multi-turno: con K = 7 se obtiene 1.71x en prompts conversacionales sobre Python, útil para backends de atención al cliente o asistentes internos con presupuesto de VRAM ajustado (1.55 GiB para el drafter).
- Evaluación de modelos con presupuesto de tiempo: la suite offline de 15 comprobaciones sobre Mako Fusion Abliterated pasa de 34.66 s a 11.58 s (2.99x), adecuado para benchmarks repetitivos o generación de datasets sintéticos.
- Despliegue en configuraciones multi-GPU: con --tp 2 en 2x Arc Pro B70 se recomienda K = 15 para maximizar el rendimiento.
- Integración con objetivos cuantizados de terceros: funciona con objetivos EXL3 de 4.0 a 5.0 bpw, abliterated o fusion, sin reentrenar el drafter.

## Benchmarks y rendimiento

NVIDIA RTX PRO 6000 Blackwell (ExLlamaV3 1.7.4), batch_size = 1, greedy, 128 tokens generados, mediana de 3 ejecuciones, emparejado con SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw (18/18 coincidencias exactas):

| Prompt | Objetivo solo (tok/s) | K = 7 (tok/s) | K = 15 (tok/s) | Mejor speedup |
|---|---:|---:|---:|---:|
| Completado de Python | 68.58 | 145.81 | 141.45 | 2.13x |
| Chat sobre Python | 68.72 | 117.21 | 116.05 | 1.71x |
| Completado de prosa | 68.73 | 89.52 | 86.91 | 1.30x |

Suite offline Mako Fusion Abliterated EXL3 5.0 bpw (15 comprobaciones, K = 7, greedy): tiempo total de 34.66 s a 11.58 s (2.99x), 1.327 tokens borrador aceptados, 15/15 salidas idénticas.

Intel Arc Pro B70 32 GB (xe-serve v0.17.1, KV int4 de 1M, T = 1.0, top_p = 0.95, top_k = 64, K = 7):

| Hardware y objetivo | Modo | Decode (tok/s) | Notas |
|---|---|---:|---|
| 1x B70, línea base serie | Greedy (256 tok) | 28.44 | Referencia sin drafter |
| 1x B70, 0xBakeer/TandemLLM-...-4.00-H6 | T = 1.0 (prosa) | 55.10 | Vision ON |
| 1x B70, 0xBakeer/TandemLLM-...-4.00-H6 | T = 1.0 (código) | 66.03 | Vision ON |
| 1x B70, 0xBakeer/TandemLLM-...-4.00-H6 | T = 1.0 (razonamiento) | 77.96 | xhigh + tope de 1.024 tokens de pensamiento |
| 1x B70, 0xBakeer/TandemLLM-...-4.00-H6 | T = 1.0 (visión+texto) | 83.17 | 37.9 % de aceptación de borradores |
| 1x B70, Mako Fusion 5.0 bpw | Greedy (256 tok, K = 7) | 85.69 | 3.01x frente a serie |

## Requisitos de hardware

- VRAM del drafter: aproximadamente 1.55 GiB residentes, además de la VRAM que requiera el modelo objetivo.
- Disco: 1.88 GB (un único shard safetensors).
- GPU probadas: NVIDIA RTX PRO 6000 Blackwell (CUDA, ExLlamaV3 1.7.4) e Intel Arc Pro B70 de 32 GB (xe-serve v0.17.1, 1x y 2x con --tp 2).
- No hay datos publicados sobre funcionamiento en GPUs de consumo (RTX 4090, etc.); el drafter en sí cabe en cualquier GPU con más de 2 GB libres, pero el objetivo de 30B determina el requisito real.
- Despliegue: ExLlamaV3 (CUDA) y xe-serve (Intel Arc). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- K recomendado: K = 7 en una sola GPU (CUDA y 1x Arc B70); K = 15 en configuraciones --tp 2.
- Throughput medido: hasta 145.81 tok/s en RTX PRO 6000 Blackwell (completado de Python) y 85.69 tok/s en 1x Arc Pro B70 (greedy).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw | Drafter EXL3 5.0 bpw | 939,5 M parametros, 1.88 GB | no disponible | 2x-3x de speedup, ndiff = 0 | Apache 2.0 |
| Asistente BF16 oficial de Meta (Muse-Glimmer-1.5-30B-assistant) | Drafter BF16 | 5.54 GB | no disponible | Referencia de calidad; el EXL3 mantiene alineación | no disponible |
| Objetivo SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw | Modelo objetivo | 30B (EXL3 5.0 bpw) | no disponible | 68.58 tok/s en RTX PRO 6000 sin drafter | no disponible |

No se dispone de datos de otros drafters comparables (por ejemplo, drafters EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere siempre un modelo objetivo Muse Glimmer 1.5 30B en EXL3 (4.0 a 5.0 bpw) y ambos checkpoints deben residir en directorios separados.
- Los datos de rendimiento proceden del autor y de un conjunto reducido de prompts; no hay benchmarks estandarizados (MMLU, HumanEval, GSM8K) publicados.
- El rendimiento depende fuertemente del tipo de tarea: el speedup cae a 1.30x en prosa frente a 2.13x en código.
- No hay información sobre idiomas soportados; la cobertura multilingüe depende del modelo objetivo.
- La cuantización EXL3 5.0 bpw con head_bits = 6 está orientada a preservar la aceptación de borradores, pero no se han publicado métricas de degradación en tareas de razonamiento complejo.
- Compatibilidad limitada a ExLlamaV3 (CUDA) y xe-serve (Intel Arc); no se documenta soporte en otros motores de inferencia.
- Aunque la licencia es Apache 2.0, el uso comercial está sujeto también a la licencia del modelo objetivo, que no se detalla en la información disponible.
- El repositorio tiene solo 241 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente BF16 oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3/tree/01194eba7a506a160ec9e05c8e172f2361a0b519
- Objetivo emparejado: SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw (referenciado en la model card; sin URL directa en la información disponible)
