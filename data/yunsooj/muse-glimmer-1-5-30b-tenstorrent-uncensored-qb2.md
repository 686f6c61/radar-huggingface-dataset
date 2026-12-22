# yunsooJ/muse-glimmer-1.5-30b-tenstorrent-uncensored-qb2

## Resumen

Muse-Glimmer-1.5-30B-Uncensored (port para Tenstorrent QuietBox 2) es un paquete de superposicion (overlay) de inferencia y despliegue para el modelo multimodal Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario yunsooJ. No contiene pesos: distribuye scripts y parches que se montan sobre la imagen vLLM-plugin de Tenstorrent para ejecutar el modelo sobre 4 chips Blackhole P300x2 (QuietBox 2, 33,78 GB de DRAM por chip).

El modelo base es un transformer multimodal de 30.000 millones de parametros con ventana de contexto de 1.048.576 tokens, capacidad de vision y video nativo, y una variante "uncensored" derivada de Muse-Glimmer-1.5-30B. El overlay anade decodificacion especulativa DFlash-2 con un asistente de 5 capas y un selector de candidatos pairwise, un pool de KV en BFP8 de 1.050.624 tokens y concurrencia de 32 secuencias.

Su relevancia radica en que demuestra servir un modelo de 30B con contexto de 1M y multimodalidad sobre aceleradores Tenstorrent con throughput medido de hasta 205,2 tok/s en decodificacion greedy y 792,3 tok/s agregados con 32 usuarios concurrentes, algo poco habitual en hardware no GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision ViT-G/14 de 50 capas + LLM de 52 capas); decodificacion especulativa DFlash-2 con asistente de 5 capas |
| Parametros totales | 30B (modelo base; el asistente DFlash-2 es adicional, tamano no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (pool KV paginado de 1.050.624 tokens) |
| Tipos de cuantizacion | BFP8 para KV y drafter en DRAM; BF16 para el encoder de vision en CPU; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (se menciona evaluacion en coreano e ingles en benchmarks) |
| Licencia | Apache 2.0 |
| Formato de pesos | No incluidos en el repositorio; se descargan los checkpoints originales de Hugging Face y se montan los overlays (libreria tt-metal) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con un LLM de 52 capas y un encoder de vision ViT-G/14 de 50 capas (3,84 GB en BF16). El overlay no modifica los pesos: ejecuta el encoder de vision en CPU con atencion SDPA y cache LRU para no consumir DRAM de los chips Blackhole, y despliega el LLM en los 4 chips con sharding por anchura en BFP8.

La innovacion principal es el esquema de decodificacion especulativa DFlash-2: un asistente de 5 capas con `block_size=16` y taps en las capas [1, 13, 25, 37, 49] que comparte `embed_tokens`, `lm_head`, `rope_cache` y semaforos CCL con el modelo objetivo. El verificador ejecuta una pasada trazada de hasta K=16 tokens sobre las 52 capas (9,30 ms de draft + 28,14 ms de verificacion + 1,83 ms de append = 39,27 ms por pasada). Se aplica inversion exacta en host del `output_multiplier` (0,1961) y del softcap `tanh` (20,0) para un rechazo de muestreo matematicamente sin perdidas tanto en greedy como en muestreo estocastico canonico (temperature=1.0, top_p=0.95, top_k=64). Ademas, un `CandidateSelector` pairwise con proyeccion oculta [6656, 256] en BF16 y codebooks en RAM de host (206 MB) recorre los 16 candidatos en menos de 0,2 ms.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo "think" y modo "fast" (skip_thinking / reasoning_effort="none").
- Comprension de imagen y video nativo: soporta payloads `image_url`, `video_url` e `input_video` con parametros configurables de FPS, numero maximo de frames y tokens por frame/imagen.
- Contexto largo de 1M tokens con recuperacion verificada de aguja en 88.596 tokens.
- Tool calling y function calling mediante parser de herramientas parcheado (`muse_glimmer_tool_parser.py`).
- Soporte de agentes y razonamiento multi-paso con streaming inmediato desde el primer token.
- Concurrencia de hasta 32 secuencias en decodificacion batcheada.
- Enrutado automatico casual/think mediante LiteLLM `CustomLogger` con overrides `/fast` y `/think`.
- Multilingue: se demuestra funcionamiento en coreano e ingles; lista completa de idiomas no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite mantener historiales largos y documentos de cliente en la misma ventana sin truncar.
- Analisis de documentos extensos con imagenes: combinacion de contexto de 1M tokens y vision permite procesar informes con graficos, capturas y tablas junto a texto largo en una sola pasada.
- Generacion de codigo en produccion: soporta tool calling y streaming desde el primer token, integrable en pipelines de CI/CD o asistentes de IDE; el modo greedy alcanza 205,2 tok/s en Python.
- Procesamiento de video para moderacion o indexacion: el soporte nativo de `video_url` con control de FPS y frames permite analizar clips sin pipeline externo de extraccion.
- Despliegue en hardware no GPU: el overlay permite servir un modelo de 30B con contexto de 1M sobre 4 chips Tenstorrent Blackhole, util en entornos con restricciones de suministro de GPU.
- Servicio multi-usuario de alta concurrencia: con 32 secuencias concurrentes y 792,3 tok/s agregados, es adecuado para APIs internas con muchos usuarios simultaneos.
- Razonamiento con enrutado coste/calidad: el router fast/think permite enviar consultas simples a modo rapido y preguntas complejas a modo razonamiento sin romper la cache de prefijos.

## Benchmarks y rendimiento

Mediciones sobre 4x Blackhole P300x2 con pool KV de 1M activo. Baseline sin DFlash-2: 43,4 tok/s.

| Carga | Muestreo | Sin DFlash-2 | DFlash-2 (Unary) | DFlash-2 completo (CandidateSelector) | Aceleracion |
|---|---|---:|---:|---:|---:|
| Codigo Python | Greedy (temp=0) | 43,4 tok/s | 188,3 tok/s | 205,2 tok/s | 4,73x |
| JSON / Estructurado | Greedy (temp=0) | 43,4 tok/s | 123,4 tok/s | 111,4-117,8 tok/s | 2,57-2,71x |
| Explicacion en coreano | Greedy (temp=0) | 43,4 tok/s | 64,8 tok/s | 64,4 tok/s | 1,48x |
| Codigo Python (sin perdidas) | temp=1.0, p=0.95, k=64 | 43,4 tok/s | 122,8 tok/s | 77,0-122,3 tok/s (hasta 178,8 en proxy) | 1,77-4,12x |
| Explicacion en coreano (sin perdidas) | temp=1.0, p=0.95, k=64 | 43,4 tok/s | 45,9 tok/s | 47,5-60,9 tok/s | 1,09-1,40x |

Concurrencia batcheada (max_num_seqs=32, 128 tokens por usuario):

| Concurrencia | Tiempo total | Throughput agregado | Media por usuario |
|---:|---:|---:|---:|
| 4 concurrentes | 3,23 s | 158,6 tok/s | 42,9 tok/s |
| 8 concurrentes | 3,52 s | 291,0 tok/s | no disponible en el extracto |
| 32 concurrentes | no disponible | 792,3 tok/s | 41,7 tok/s |

Recuperacion de aguja en contexto largo: 88.596 tokens con identificador exacto TITAN-9042-OMEGA.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 con 4 chips Blackhole P300c/P300x2 en topologia FABRIC_1D_RING, 33,78 GB de DRAM por chip.
- Pool KV en BFP8: 14,86 GB por chip para 1.050.624 tokens.
- Drafter DFlash-2 en BFP8: aproximadamente 0,66 GB por chip; proyeccion oculta del selector: 3,4 MB por chip.
- Encoder de vision: 3,84 GB en BF16 ejecutado en CPU de host (0 GB de DRAM por chip).
- Codebooks del selector: 206 MB en RAM de host.
- Despliegue: imagen vLLM-plugin de Tenstorrent con los overlays montados; libreria tt-metal. No se mencionan vLLM estandar, llama.cpp, Ollama ni TGI.
- Latencia por pasada DFlash-2: 39,27 ms (9,30 ms draft + 28,14 ms verificacion + 1,83 ms append).
- No se indica compatibilidad con GPU consumer (RTX 4090 u otras) ni con A100/H100 en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Hardware |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (este port) | 30B | 1.048.576 | Si (imagen y video) | Apache 2.0 | Tenstorrent Blackhole |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | no disponible | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible (asistente de 5 capas) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa con otros modelos de 30B.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin descargar los checkpoints base y del asistente, el overlay no es funcional.
- Variante "uncensored": el ajuste elimina filtros de seguridad, lo que implica riesgo elevado de generar contenido danino, sesgado o inapropiado; no es apta para despliegues de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de 30B, no cuantificado en la informacion disponible.
- El rendimiento depende fuertemente del hardware Tenstorrent Blackhole; no hay datos de ejecucion en GPU estandar.
- El throughput estocastico varia entre trayectorias de muestreo (77,0-122,3 tok/s en codigo Python).
- La concurrencia alta activa un fallback a decodificacion batcheada de 32 slots sin DFlash-2, con la consiguiente perdida de aceleracion.
- Idiomas soportados no documentados oficialmente; solo se verifican coreano e ingles en benchmarks.
- El encoder de vision en CPU anade dependencia de la memoria y capacidad de computo del host.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yunsooJ/muse-glimmer-1.5-30b-tenstorrent-uncensored-qb2
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
