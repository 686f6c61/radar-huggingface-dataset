# pankaj0/qwen3.5-4b-asr-sft

## Resumen

`pankaj0/qwen3.5-4b-asr-sft` es un ajuste fino (SFT) del modelo base `unsloth/Qwen3.5-4B`, desarrollado por el usuario de Hugging Face pankaj0, especializado en el postprocesado de transcripciones automáticas de voz (ASR). Su tarea no es transcribir audio, sino limpiar el texto que ya ha producido un sistema ASR: corrige errores ortográficos de origen fonético, restaura mayúsculas y puntuación, elimina muletillas y autocorrecciones, y normaliza términos técnicos, rutas, versiones e IPs sin reescribir ni resumir lo dicho por el hablante.

El modelo cuenta con 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) en formato safetensors, con un tamaño de repositorio de 9,7 GB, y se distribuye bajo licencia Apache 2.0. Está etiquetado con `pipeline_tag: text-generation` y `library_name: transformers`, e incluye la etiqueta `image-text-to-text`, aunque la model card no documenta capacidades de visión ni de audio nativas: el modelo opera exclusivamente sobre texto de transcripción.

Su relevancia radica en cubrir una etapa concreta de los pipelines de voz a texto en producción (dictado, actas de reuniones, atención al cliente, documentación técnica hablada) donde la salida cruda del ASR es funcionalmente inutilizable sin una normalización posterior. El autor publica además una variante compañera de 2B (`pankaj0/qwen3.5-2b-asr-sft`) orientada a dispositivos con poca RAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5; arquitectura interna detallada no disponible) |
| Parámetros totales | 4.659.865.088 (~4,66B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card (formato de pesos safetensors; cuantizaciones GGUF/AWQ/GPTQ no documentadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | transformers |
| Modelo base | unsloth/Qwen3.5-4B |
| Tamaño del repositorio | 9,7 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B`, un modelo de la familia Qwen3.5 con 4,66B de parámetros. La model card no detalla la arquitectura interna del base (número de capas, dimensiones, mecanismo de atención), por lo que esos datos quedan como no disponibles. El ajuste se realizó mediante SFT (supervised fine-tuning) con la librería Unsloth, según las etiquetas del repositorio y el cuaderno de entrenamiento enlazado en Kaggle (`gspeter/sft-training`).

El entrenamiento se orientó a una tarea muy acotada: transformar transcripciones ASR crudas en texto limpio preservando el significado exacto del hablante. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta un benchmark de evaluación diagnóstico de 400 muestras retenidas, sin solapamiento con el conjunto de entrenamiento, repartido en 10 categorías de 40 muestras cada una y en tres longitudes (120 cortas, 160 medias y 120 largas).

Un detalle operativo destacable es la instrucción explícita de desactivar el modo de razonamiento (`enable_thinking=False` en `apply_chat_template`) y usar decodificación greedy (`do_sample=False`). Si se deja activado el modo de pensamiento, el modelo emite texto de razonamiento en lugar de la transcripción limpia, lo que lo invalida para el caso de uso previsto.

## Capacidades

- Limpieza de transcripciones ASR: corrige errores ortográficos de origen fonético, jerga técnica, términos de código, rutas CLI, números, versiones, unidades e direcciones IP.
- Restauración de mayúsculas y puntuación en texto plano procedente de ASR.
- Eliminación de muletillas (`um`, `uh`, arranques falsos) y autocorrecciones a mitad de frase.
- Conversión de indicaciones habladas de formato (por ejemplo, "punto de lista" o "salto de línea") en texto limpio.
- Passthrough de transcripciones ya limpias: la categoría `clean_passthrough` obtiene 0,00% de WER y 0,00% de CER en el benchmark, es decir, no degrada texto correcto.
- Preservación del significado: no resume, no responde a preguntas y no ejecuta comandos dictados por el hablante.
- Generación de texto conversacional en inglés mediante plantilla de chat con rol de sistema y usuario.
- No se documentan capacidades de visión, audio nativo, tool calling ni razonamiento multi-paso; las etiquetas `image-text-to-text` y `conversational` del Hub no van acompañadas de descripción funcional en la model card.

## Casos de uso

- Postprocesado de dictado técnico: el modelo recibe la salida cruda de un ASR y devuelve texto con puntuación, mayúsculas y términos técnicos corregidos. Es adecuado porque su benchmark cubre específicamente las categorías `code_cli_paths_symbols` (7,20% WER) y `numbers_versions_units_ips` (6,92% WER), que son los puntos débiles típicos del dictado de contenido técnico.
- Actas y notas de reuniones: transcripciones de audio de reuniones largas se pasan por el modelo para eliminar muletillas y autocorrecciones antes de archivarlas o resumirlas con otro modelo. La categoría `disfluencies_self_corrections` obtiene 10,03% WER, por lo que conviene revisar manualmente los tramos con muchas rectificaciones.
- Subtitulado y transcripción de vídeo: limpieza de subtítulos automáticos antes de publicarlos, corrigiendo puntuación y nombres propios (`proper_nouns_homophones_accents`, 3,47% WER).
- Limpieza de transcripciones de soporte al cliente: normalización de conversaciones grabadas antes de alimentar un sistema de análisis o búsqueda. El modelo no debe usarse para responder al cliente, solo para limpiar el texto.
- Pipelines de accesibilidad: conversión de voz a texto limpio para personas con discapacidad auditiva, donde la legibilidad del texto intermedio importa tanto como la transcripción.
- Preparación de datos para entrenamiento: normalización de corpus ASR crudos antes de usarlos como datos de entrenamiento de otros modelos, aprovechando el passthrough sin degradación sobre texto ya limpio.
- Integración en flujos de documentación técnica hablada: el modelo corrige rutas, versiones e IPs dictadas, lo que reduce el trabajo manual de revisión en notas de ingeniería.

## Benchmarks y rendimiento

Evaluación sobre un benchmark diagnóstico retenido de 400 muestras (10 categorías × 40 muestras; 120 cortas, 160 medias, 120 largas), sin solapamiento con el conjunto de entrenamiento.

Métricas globales:

| Métrica | Valor |
|---|---|
| WER medio | 6,21% (0,0621) |
| CER medio | 3,19% (0,0319) |
| Exact Match | 34,00% |

Desglose por categoría:

| Categoría | WER | CER |
|---|---|---|
| `clean_passthrough` | 0,00% | 0,00% |
| `boundary_splits_merges` | 3,38% | 1,62% |
| `proper_nouns_homophones_accents` | 3,47% | 1,54% |
| `cutoffs_and_polarity_traps` | 3,58% | 1,40% |
| `domain_jargon_collapse` | 5,35% | 1,84% |
| `numbers_versions_units_ips` | 6,92% | 5,12% |
| `code_cli_paths_symbols` | 7,20% | 2,70% |
| `spoken_formatting_triggers` | 7,38% | 1,99% |
| `disfluencies_self_corrections` | 10,03% | 5,82% |
| `ai_command_non_execution` | 14,82% | 9,84% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la evaluación se limita al benchmark diagnóstico propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,3 GB solo para pesos (4,66B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 12 GB de VRAM para contexto moderado.
- Cuantización en 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB. No obstante, la model card no documenta cuantizaciones publicadas ni recetas de cuantización, por lo que estos valores son estimaciones basadas en el tamaño de parámetros.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia cómoda en FP16; RTX 3090/4080 (16-24 GB) para FP16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en FP16; en GPUs de 8-12 GB sería necesario cuantizar, opción no documentada por el autor.
- Opciones de despliegue: transformers (documentado en la model card), con `device_map="auto"` y `torch_dtype="auto"`. El repositorio está marcado como `endpoints_compatible`, por lo que es desplegable en Hugging Face Inference Endpoints. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama, aunque al ser un modelo transformers estándar en safetensors deberían ser viables con la configuración adecuada.
- Latencia y throughput: no disponibles. La model card recomienda decodificación greedy (`do_sample=False`) y `max_new_tokens=512`, lo que sugiere respuestas de longitud acotada, pero no se publican cifras de latencia ni tokens por segundo.
- Alternativa para entornos con poca RAM: el autor publica `pankaj0/qwen3.5-2b-asr-sft`, pensado para móviles y dispositivos edge.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pankaj0/qwen3.5-4b-asr-sft` | ~4,66B | No disponible | Limpieza de transcripciones ASR | Apache 2.0 | Hugging Face (160 descargas) |
| `pankaj0/qwen3.5-2b-asr-sft` | ~2B (no confirmado) | No disponible | Limpieza de transcripciones ASR | No disponible | Hugging Face (variante compañera) |
| `unsloth/Qwen3.5-4B` | ~4,66B | No disponible | Modelo base generalista | No disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de limpieza de transcripciones, ni de modelos de la misma categoría con métricas públicas en la información proporcionada.

## Limitaciones y advertencias

- Comandos hablados dirigidos a un asistente: en la categoría `ai_command_non_execution` el WER sube al 14,82%, y el modelo puede desviarse hacia responder o alterar el comando en lugar de limitarse a limpiar la transcripción. Es la categoría con peor rendimiento.
- Autocorrecciones densas: las rectificaciones largas o anidadas a mitad de frase (`disfluencies_self_corrections`, 10,03% WER) pueden dejar palabras retractadas parcialmente o recortar de más.
- Formato y símbolos densos: persisten diferencias menores en puntuación, formato de código en línea y números dictados en discurso técnico complejo.
- Enfoque exclusivo en inglés: el modelo se entrenó y evaluó solo con transcripciones en inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Modo de razonamiento: si se deja `enable_thinking=True` (comportamiento por defecto en algunos flujos), el modelo emite texto de razonamiento en lugar de la transcripción limpia. Es obligatorio desactivarlo y usar decodificación greedy.
- Riesgo de alucinación: aunque la tarea es de transformación y no de generación libre, el modelo podría introducir correcciones incorrectas en nombres propios o términos técnicos; el WER del 6,21% implica que una fracción no trivial de tokens se modifica respecto a la referencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3.5-4B`, cuya licencia no se detalla en la información disponible.
- Modelo de bajo uso (160 descargas, 0 likes): no hay validación comunitaria ni reportes de producción; conviene evaluarlo con datos propios antes de desplegarlo.
- La etiqueta `image-text-to-text` del Hub no está respaldada por documentación funcional; no asumir capacidades de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pankaj0/qwen3.5-4b-asr-sft
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Variante compañera de 2B: https://huggingface.co/pankaj0/qwen3.5-2b-asr-sft
- Cuaderno de entrenamiento SFT en Kaggle: https://www.kaggle.com/code/gspeter/sft-training
