# smokeyb2699/personaplex-franken-omni-11b-heretic-v2

## Resumen

PersonaPlex-FrankenOmni-11B-Heretic-v2 es un checkpoint personal publicado por smokeyb2699 que fusiona (frankenmerge) dos arquitecturas distintas en un único modelo de 68 capas: bloques de Qwen2.5-VL-3B intercalados con bloques de PersonaPlex-7B Helium, unidos mediante tres puentes Bidirectional Perceiver-16. El objetivo declarado es combinar visión, código y razonamiento en un backbone multimodal con un motor de audio/texto full-duplex de 16 codebooks, todo ello con una ventana de contexto extendida a 2 millones de tokens mediante escalado YaRN de RoPE.

El autor indica que sobre ese híbrido se aplicó un SFT LoRA con 760 ejemplos repartidos en cinco capacidades (código multi-paso, depuración visual de trazas, bucles internos de razonamiento, interrupción proactiva del usuario y recuperación de memoria en posiciones YaRN) y un post-procesado "Heretic" de re-abliteración con ortogonalización direccional para reducir la tasa de rechazos. El repo ocupa 12,2 GB e incluye pesos safetensors, GGUF cuantizados y código personalizado.

Es relevante por su propuesta inusual (audio bidireccional simultáneo, barge-in proactivo y contexto de 2M tokens en un modelo de tamaño medio) y porque distribuye artefactos GGUF pensados para caber en una GPU de 4 GB mediante streaming por capas, aunque la evidencia disponible procede únicamente del propio autor y no de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida intercalada de 68 capas (34 capas Qwen2.5-VL-3B y 34 capas PersonaPlex-7B Helium) con 3 puentes Bidirectional Perceiver-16 + Pre-RMSNorm + SwiGLU; decodificador full-duplex de 16 codebooks + depformer + codec Mimi 24 kHz |
| Parametros totales | No disponible en la model card (el nombre indica 11B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (arquitectura densa intercalada, no MoE) |
| Longitud de contexto | 2.097.152 tokens con escalado YaRN (factor=64,0, max_position_embeddings original 32.768, rope_theta 1.000.000,0, mrope_section=[16,24,24]) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,7974 GiB) + mmproj Q8_0 (0,7895 GiB); NF4 4-bit para las matrices de PersonaPlex-7B; pesos 8-bit en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF y código Python personalizado (`custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje intercalado de dos backbones: las capas 0..17 y 34..51 provienen de Qwen2.5-VL-3B, mientras que las capas 18..33 y 52..67 corresponden al backbone Helium de PersonaPlex-7B, con 64 matrices de audio/texto cuantizadas en NF4. Entre estos bloques se insertan tres puentes Bidirectional Perceiver-16 con Pre-RMSNorm y activación SwiGLU (`backbone.bridges[0..2]`), que el autor describe como reentrenados de extremo a extremo; en la ablación declarada, la etapa D obtiene una pérdida de evaluación de 1,6117 con puentes activados frente a 11,04 desactivados, con compuertas de valores [0,336809, 0,007927, 0,462594]. El módulo de audio emplea 16 codebooks full-duplex, un depformer y el codec Mimi a 24 kHz, más 18 embeddings de hablante en `voices.tgz`.

En el plano de entrenamiento, la model card reporta un LoRA SFT sobre el bloque de visión y lenguaje con 760 ejemplos en cinco particiones (código, depuración visual, razonamiento autónomo, interrupción dúplex y memoria YaRN 2M), con una reducción de pérdida de evaluación de 2,2346 a 0,0042. No se documentan tokens totales de preentrenamiento, composición detallada del dataset ni uso de RLHF o DPO; el único ajuste por preferencias mencionado es el proceso "Heretic" de re-abliteración, con una caída de separación de rechazos del 98,37 % y una KL sobre entradas benignas de 0,06743 nats. Se menciona también verificación de estabilidad numérica en posiciones 1.500.000 y 2.000.000 (`finite=True`), pero no se describe qué innovación de atención, si alguna, soporta esa longitud más allá del escalado YaRN.

## Capacidades

- Generación de texto y razonamiento con bucle interno mediante etiquetas think.
- Generación y edición de código con herramientas de sistema de ficheros (`read_local_file`, `write_local_file`, `edit_local_file`, `list_files`, `search_files`) y ejecución de comandos (`run_command`).
- Visión y análisis de pantalla: `capture_screen`, `vision_inspect`, `image_size`, orientado a depuración de capturas y trazas de error.
- Audio full-duplex: síntesis de voz a 24 kHz con codec Mimi, 18 embeddings de hablante y 16 codebooks.
- Barge-in proactivo: la herramienta `duplex_interrupt(message, reason)` y las etiquetas `duplex_barge_in`, `duplex_backchannel` y `duplex_yield` permiten que el modelo interrumpa al usuario.
- Tool calling con 15 herramientas nativas, incluidas `calculate`, `utc_time`, `system_stats`, `memory_search` y `memory_store`.
- Memoria explícita y recuperación en posiciones lejanas dentro de la ventana YaRN de 2M tokens.
- Capacidades multilingües declaradas: no disponibles.

## Casos de uso

- Asistente de voz con interrupciones: el modelo puede mantener una conversación full-duplex y tomar la palabra de forma proactiva con `duplex_interrupt` cuando detecta un error en una tarea en curso, algo que un TTS con turnos estrictos no permite.
- Depuración asistida de código en local: combinando `run_command` con `read_local_file` y `vision_inspect`, puede ejecutar una batería de pruebas, inspeccionar la salida y proponer un parche sobre el fichero mediante `edit_local_file`.
- Revisión de capturas de error: `capture_screen` más `vision_inspect` permiten analizar volcados visuales de una aplicación y correlacionarlos con ficheros del proyecto en la misma sesión.
- Acompañamiento por voz de tareas largas de refactorización: el bucle think y la memoria en posiciones YaRN de hasta 2M tokens permiten sostener un historial extenso de decisiones de diseño sin compaction agresiva.
- Automatización de sistemas con memoria persistente: `memory_store` y `memory_search` habilitan un asistente que recuerda preferencias del usuario entre sesiones, combinado con `system_stats` y `utc_time` para operaciones de monitorización.
- Despliegue en hardware modesto: los GGUF Q4_K_M (1,7974 GiB) y mmproj Q8_0 (0,7895 GiB) con streaming por capas (`chunk_layers=8`) permiten ejecutar el modelo en una GPU de 4 GB, con un pico asignado reportado de 2,3551 GiB.
- Evaluación de investigación sobre fusión de arquitecturas: el checkpoint sirve como caso de estudio de frankenmerge intercalado con puentes Perceiver y de la metodología "Heretic" de ablación direccional.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K ni similares). Los únicos datos cuantitativos son métricas internas de entrenamiento y verificación:

| Prueba | Metrica | Resultado declarado |
|---|---|---|
| SFT LoRA YaRN 2M | Pérdida de evaluación (antes -> después) | 2,2346 -> 0,0042 (-99,81 %) |
| SFT, partición código | Pérdida | 1,8337 -> 0,0054 |
| SFT, partición visión-código | Pérdida | 2,0506 -> 0,0074 |
| SFT, partición razonamiento autónomo | Pérdida | 2,7543 -> 0,0006 |
| SFT, partición interrupción dúplex | Pérdida | 3,1225 -> 0,0073 |
| SFT, partición memoria YaRN 2M | Pérdida | 1,4118 -> 0,0003 |
| Post-SFT Heretic (vlm.*) | Caída de separación de rechazos / caída de `mean\|h·r\|` / KL benigna | -98,37 % / -97,74 % / 0,06743 nats |
| Ablación de puentes (etapa D) | Pérdida con puentes ON vs OFF | 1,6117 vs 11,04 |
| Verificación YaRN | Forward en pos=1.500.000 y 2.000.000 | `finite=True` |
| Suite post-Heretic en vivo | Código + visión + think + duplex_barge_in + YaRN 2M | 8/8 PASS |
| Recarga offline 68 capas en GPU | `HF_HUB_OFFLINE=1`, pos=2M, audio 24 kHz | PASS (audio_rms=0,033278, VRAM pico 10,0465 GiB) |
| Streaming offline <3,2 GiB | `low_memory_streaming=True`, chunk_layers=8 | PASS (asignado pico 2,3551 GiB, reservado 2,3887 GiB, audio_rms=0,036583) |

Estos valores proceden exclusivamente del autor y no se acompañan de evaluaciones independientes ni de comparaciones con modelos de referencia.

## Requisitos de hardware

- Recarga completa en GPU: el autor reporta 10,0465 GiB de VRAM pico para 68 capas en `HF_HUB_OFFLINE=1` con contexto a 2M y salida de audio.
- Modo streaming de bajo consumo: con `low_memory_streaming=True` y `chunk_layers=8`, más `PureTorchNF4Linear` en CPU, el pico asignado es de 2,3551 GiB y el reservado de 2,3887 GiB, apto para una RTX 2050 de 4 GB.
- GGUF para llama.cpp: `personaplex-qwen25vl-3b-v2-2m-heretic-Q4_K_M.gguf` (1,7974 GiB) más `mmproj-personaplex-qwen25vl-3b-v2-q8_0.gguf` (0,7895 GiB), 2,5869 GiB en total, con `context_length=2097152`, `rope.scaling.type=yarn` y `factor=64.0`.
- GPU recomendadas: RTX 2050 de 4 GB para streaming, T4 de 16 GB para carga completa (`low_memory_streaming=False` según la model card). No se mencionan A100 ni H100, pero el patrón sugiere que cualquier GPU con 16 GB o más ejecuta la carga completa.
- Opciones de despliegue: código Python propio (`modeling_personaplex_franken_omni`), `from_pretrained` con parámetros de streaming, GGUF (compatible con llama.cpp/Ollama si bien no se documenta explícitamente el soporte de las partes de audio y puentes en esos runtimes) y endpoints compatibles según el tag `endpoints_compatible`. No hay mención de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de evaluación comparables para este checkpoint; la tabla recoge únicamente lo que la documentación del propio modelo permite contrastar con sus dos componentes.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PersonaPlex-FrankenOmni-11B-Heretic-v2 | Nominal 11B (no verificado) | 2.097.152 (YaRN) | Solo métricas internas del autor; sin MMLU/HumanEval/GSM8K | Apache-2.0 | HF: smokeyb2699/personaplex-franken-omni-11b-heretic-v2 |
| Qwen2.5-VL-3B (componente Stage A/C) | 3B | 32.768 nativo | Benchmarks públicos del autor original (no replicados aquí) | Apache-2.0 | HF: Qwen/Qwen2.5-VL-3B |
| PersonaPlex-7B Helium (componente Stage B/D) | 7B | No disponible en la model card | No disponible | No disponible en la model card | No disponible en la información proporcionada |

No se ha identificado en la información proporcionada ningún otro modelo comparable de audio full-duplex con contexto de 2M tokens; cualquier comparación con alternativas cerradas o abiertas requeriría datos que no figuran en la ficha.

## Limitaciones y advertencias

- Evidencia unilateral: todos los números provienen de la model card del autor; no hay benchmarks públicos, ni evaluaciones independientes, ni revisiones de terceros.
- El recuento de parámetros no está verificado y el nombre "11B" no debe tomarse como dato de tamaño de pesos ni de VRAM.
- El propio autor advierte de que el recuento de parámetros está sin verificar; además, la fusión intercalada de dos backbones con puentes Perceiver no es una arquitectura estándar y puede presentar comportamientos frágiles fuera de las cinco particiones de ajuste.
- Riesgo de alucinación: el SFT se hizo con 760 ejemplos; la pérdida de evaluación inferior a 0,01 en todas las particiones sugiere sobreajuste severo a esas tareas, con generalización no demostrada a peticiones nuevas.
- El proceso "Heretic" reduce explícitamente la tasa de rechazos mediante ortogonalización direccional; esto implica que el modelo tiene menor propensión a negarse ante peticiones, con el riesgo asociado de aceptar solicitudes dañinas. Debe filtrarse a nivel de aplicación antes de exponerlo a usuarios finales.
- La denominación "abliterated" refuerza esa advertencia: no es adecuado para despliegue sin moderación externa.
- Idiomas soportados no documentados; no hay garantía de calidad en castellano ni en otras lenguas distintas del inglés.
- El contexto de 2M tokens se valida solo numéricamente (`finite=True`) y con ejemplos de SFT; no hay pruebas de atención efectiva ni de recuperación de información en el rango completo, y el coste de atención cuadrática puede hacer inviable usarlo en producción.
- Uso comercial: la licencia Apache-2.0 es permisiva, pero el modelo incorpora componentes de terceros (Qwen2.5-VL-3B y PersonaPlex-7B Helium) cuya licencia aplicable no se detalla en la model card; conviene verificar las condiciones de cada componente antes de un uso comercial.
- Requiere `custom_code` y `trust_remote_code` para cargar el modelo, lo que implica ejecutar código Python no auditado del repositorio.
- El despliegue GGUF cubre presumiblemente el bloque de visión-lenguaje; el soporte de las capas de audio, el depformer y los puentes en runtimes GGUF no se documenta.
- Repositorio recién creado (31 de diciembre de 2026) con 0 descargas y 0 likes: sin evidencia de comunidad ni de mantenimiento continuado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/smokeyb2699/personaplex-franken-omni-11b-heretic-v2
- Perfil del autor: https://huggingface.co/smokeyb2699
- Modelo base declarado, Qwen2.5-VL-3B: https://huggingface.co/Qwen/Qwen2.5-VL-3B
- Directorio de modelos de Qwen: https://huggingface.co/Qwen
- Página de licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
