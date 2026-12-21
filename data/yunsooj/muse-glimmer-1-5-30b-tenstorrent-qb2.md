# yunsooJ/muse-glimmer-1.5-30b-tenstorrent-qb2

## Resumen

Muse-Glimmer-1.5-30B en su variante `tenstorrent-qb2` es un port optimizado del modelo multimodal Muse-Glimmer-1.5-30B para hardware Tenstorrent QuietBox 2, que integra cuatro chips Blackhole P300c en una malla `FABRIC_1D_RING` con 33,78 GB de DRAM por chip. Lo publica el usuario `yunsooJ` y se apoya en los checkpoints base `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` y `meta-models/Muse-Glimmer-1.5-30B-assistant`, ambos bajo licencia Apache-2.0.

El modelo base es un transformer multimodal de 30.000 millones de parámetros con ventana de contexto de 1.048.576 tokens (1M), capacidad de entender imagen y vídeo nativo, y un modo de razonamiento configurable (`fast`/`think`). Este repositorio no duplica los pesos: contiene overlays de configuración, scripts de inferencia y parches para el plugin vLLM de Tenstorrent, incluyendo decodificación especulativa DFlash-2 con un asistente de 5 capas.

La relevancia de esta ficha radica en que documenta una integración de producción poco habitual: decodificación especulativa nativa en malla Blackhole, gestión de KV cache BFP8 de 1M tokens en 14,86 GB por chip, y un encoder de visión ViT-G/14 ejecutado en CPU para no consumir DRAM de los aceleradores. Los datos de rendimiento publicados son medidos sobre esa configuración concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con encoder de visión ViT-G/14 de 50 capas y asistente DFlash-2 de 5 capas para decodificación especulativa |
| Parametros totales | 30B (modelo base); asistente DFlash-2: 5 capas, `block_size=16`, taps `[1, 13, 25, 37, 49]` |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M); pool KV paginado de 1.050.624 tokens en BFP8 (14,86 GB/chip) |
| Tipos de cuantizacion | BFP8 (pesos del asistente y KV cache en DRAM width-sharded); BF16 para `hidden_projection` `[6656, 256]` y encoder ViT; cuantizaciones GGUF/AWQ/GPTQ no disponibles en esta ficha |
| Idiomas soportados | No disponible (la model card menciona pruebas en inglés y coreano, pero no declara lista oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | Overlays Tenstorrent (tt-metal / plugin vLLM); los pesos del modelo base se descargan aparte desde Hugging Face |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de 30B parámetros con 52 capas en el target, contexto de 1M tokens, y un `output_multiplier` plegado de 0,1961 junto con un logit softcap `tanh` de 20,0. El encoder de percepción es un ViT-G/14 de 50 capas en BF16 (3,84 GB) con atención `sdpa` y caché LRU, ejecutado en CPU del host para no consumir DRAM de los chips Blackhole (0,00 GB/chip de overhead y 0 ms en tráfico solo texto).

La decodificación especulativa DFlash-2 ejecuta un asistente de 5 capas sobre la malla de 4 chips en BFP8 width-sharded (~0,66 GB/chip), compartiendo `embed_tokens`, `lm_head`, `rope_cache` y semáforos CCL con el target. El verificador del target se traza en una sola pasada (`K <= 16`) sobre las 52 capas, con un coste medido de `draft 9,30 ms + verify 28,14 ms + append 1,83 ms = 39,27 ms/pass`. La inversión exacta en host del `output_multiplier` y del softcap `tanh` sobre los top-64 logits del drafter permite un rejection sampling matemáticamente sin pérdida tanto en greedy (`temp=0`) como en muestreo estocástico canónico (`temperature=1.0, top_p=0.95, top_k=64`).

El `CandidateSelector` pairwise añade una `hidden_projection` `[6656, 256]` BF16 dentro del trazo del draft (3,4 MB/chip) y codebooks de predecesor/sucesor en RAM del host (206 MB) con un recorrido de ruta en CPU inferior a 0,2 ms sobre los top-16 candidatos. El prefill usa segmentación de 32K y un seeding de taps en chunks de 32 tokens que evita cuelgues de CCL por longitud variable tras el trazo.

No se han publicado detalles sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo `think` configurable (`skip_thinking=True`, `reasoning_effort="none"`).
- Comprensión de imagen y vídeo nativa: soporta payloads OpenAI `image_url` y `video_url` / `input_video`, con parámetros configurables `MUSE_VISION_VIDEO_FPS`, `MUSE_VISION_MAX_VIDEO_FRAMES`, `MUSE_VISION_MAX_VIDEO_FRAME_TOKENS` y `MUSE_VISION_MAX_IMAGE_TOKENS`.
- Contexto ultralargo de 1M tokens: recuperación de aguja verificada con 88.596 tokens (`TITAN-9042-OMEGA` exacto).
- Concurrencia de hasta 32 secuencias (`max_num_seqs=32`) con fallback automático a decodificación batcheada de 32 slots y reanudación automática de DFlash-2 en modo usuario único.
- Tool calling y function calling mediante parser de herramientas parcheado (`muse_glimmer_tool_parser.py`) y parser de razonamiento (`reasoning_parser.py`) que emite el token #1 como `content` visible sin buffering ni fugas de tokens especiales.
- Enrutado `fast`/`think` preservando el Automatic Prefix Caching (APC) de vLLM, con router opcional en LiteLLM para chat casual frente a preguntas genuinas y overrides `/fast` y `/think`.
- Decodificación especulativa DFlash-2 con verificación sin pérdida.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el pool KV de 1.050.624 tokens en BFP8 permite mantener historiales de conversación multi-turno muy extensos (por encima de 88.000 tokens verificados) sin truncar, con 32 usuarios concurrentes y 42,9 tok/s por usuario medidos.
- Generación de código en producción: con DFlash-2 y `CandidateSelector`, la decodificación greedy alcanza 205,2 tok/s en Python (4,73× frente a los 43,4 tok/s de baseline), lo que lo hace apto para autocompletado y generación en pipelines de CI/CD con tool calling.
- Análisis de documentos largos y recuperación de información: la ventana de 1M tokens más la segmentación de prefill de 32K permiten ingerir contratos, informes o expedientes completos y hacer preguntas de aguja sobre ellos.
- Comprensión de vídeo y visión en servidor: el encoder ViT-G/14 en CPU con caché LRU y APC de prefijos de visión permite procesar `image_url` y `video_url` sin penalizar el tráfico solo texto (0 ms de overhead).
- Asistentes con razonamiento adaptativo: el enrutado `fast`/`think` con `reasoning_effort="none"` permite respuestas rápidas en chat casual y modo razonamiento en preguntas complejas manteniendo intacto el APC entre turnos.
- Inferencia en hardware no-GPU: despliegue en Tenstorrent QuietBox 2 (4× Blackhole P300c) como alternativa a GPUs NVIDIA para servir un modelo de 30B multimodal con contexto de 1M.
- Servicio multi-usuario por lotes: con `max_num_seqs=32` se alcanzaron 291,0 tok/s agregados con 8 usuarios concurrentes y 792,3 tok/s agregados con 32 usuarios (41,7 tok/s por usuario).

## Benchmarks y rendimiento

Medidos sobre 4× Blackhole P300x2 con KV de 1M activo. Baseline de decodificación usuario único sin DFlash-2: 43,4 tok/s.

| Carga | Muestreo | Sin DFlash-2 | DFlash-2 (Unary) | DFlash-2 completo (`CandidateSelector`) | Speedup vs baseline |
|---|---|---:|---:|---:|---:|
| Código Python | Greedy (`temp=0`) | 43,4 tok/s | 188,3 tok/s | 205,2 tok/s | 4,73× |
| JSON / estructurado | Greedy (`temp=0`) | 43,4 tok/s | 123,4 tok/s | 111,4–117,8 tok/s | 2,57–2,71× |
| Explicación en coreano | Greedy (`temp=0`) | 43,4 tok/s | 64,8 tok/s | 64,4 tok/s | 1,48× |
| Código Python (sin pérdida) | `temp=1.0, p=0.95, k=64` | 43,4 tok/s | 122,8 tok/s | 77,0–122,3 tok/s (hasta 178,8 en proxy) | 1,77–4,12× |
| Explicación en coreano (sin pérdida) | `temp=1.0, p=0.95, k=64` | 43,4 tok/s | 45,9 tok/s | 47,5–60,9 tok/s | 1,09–1,40× |

Concurrencia batcheada (`max_num_seqs=32`, 128 tokens por usuario):

| Concurrencia | Tiempo de pared | Throughput agregado | Media por usuario |
|---:|---:|---:|---:|
| 4 | 3,23 s | 158,6 tok/s | 42,9 tok/s |
| 8 | 3,52 s | 291,0 tok/s | 43,0 tok/s |
| 16 | 4,0 s (dato parcial en la model card) | no disponible | no disponible |
| 32 | no disponible | 792,3 tok/s | 41,7 tok/s |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 con 4× Blackhole P300c en malla `FABRIC_1D_RING`, 33,78 GB de DRAM por chip.
- VRAM/DRAM en inferencia: pool KV BFP8 de 1.050.624 tokens ocupa 14,86 GB/chip; asistente DFlash-2 ~0,66 GB/chip; `hidden_projection` 3,4 MB/chip; encoder ViT-G/14 en CPU del host (3,84 GB BF16) con 0,00 GB/chip de overhead.
- RAM del host: ~206 MB para codebooks de predecesor/sucesor del `CandidateSelector`.
- GPU consumer: no aplica; este port está diseñado para aceleradores Tenstorrent Blackhole, no para GPUs NVIDIA o AMD.
- Despliegue: plugin vLLM de Tenstorrent (`tt-metal`) con overlays de este repositorio; el endpoint directo de referencia se expone en `:8010`. No se documenta soporte para llama.cpp, Ollama ni TGI en esta ficha.
- Latencia: 39,27 ms por pasada de decodificación especulativa (draft 9,30 ms + verify 28,14 ms + append 1,83 ms).
- Throughput: 205,2 tok/s en usuario único (código Python greedy) y 792,3 tok/s agregados con 32 usuarios concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (este port) | 30B | 1M | Texto, imagen, vídeo | Apache-2.0 | Tenstorrent Blackhole (4× P300c) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | 1M (según modelo base) | Texto, imagen, vídeo | Apache-2.0 (según ficha) | GPU convencional (no especificado) |
| meta-models/Muse-Glimmer-1.5-30B-assistant | 5 capas (asistente) | N/A | Texto (drafter) | Apache-2.0 (según ficha) | Acoplado al target |

No se dispone de datos comparativos de rendimiento frente a modelos de la misma categoría (por ejemplo, otros 30B multimodales) en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no están incluidos en este repositorio: es necesario descargar los checkpoints Apache-2.0 del target y del asistente DFlash-2 y montar los overlays sobre la imagen del plugin vLLM de Tenstorrent.
- El modelo base es una variante "Uncensored", lo que implica que puede carecer de filtros de seguridad estándar; conviene evaluar su idoneidad antes de exponerlo a usuarios finales.
- El rendimiento publicado corresponde exclusivamente a 4× Blackhole P300x2; no hay datos para otras configuraciones de hardware ni para GPUs.
- El throughput estocástico (`temp=1.0`) varía entre trayectorias muestreadas (77,0–122,3 tok/s en código Python), por lo que no debe asumirse un valor fijo en planificación de capacidad.
- La lista de idiomas soportados no está declarada; solo hay evidencia empírica de pruebas en inglés y coreano.
- La concurrencia de 16 usuarios aparece con datos incompletos en la model card (tiempo de pared de 4,0 s sin throughput agregado).
- La decodificación especulativa requiere el asistente DFlash-2 y la configuración de trazas; en solicitudes concurrentes se produce un fallback automático a decodificación batcheada de 32 slots, con la consiguiente pérdida de speedup.
- No se han publicado benchmarks académicos (MMLU, HumanEval, GSM8K) que permitan comparar calidad de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yunsooJ/muse-glimmer-1.5-30b-tenstorrent-qb2
- Modelo base target: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
