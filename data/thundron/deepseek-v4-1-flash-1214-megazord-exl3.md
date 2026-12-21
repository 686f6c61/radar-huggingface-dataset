# thundron/DeepSeek-V4.1-Flash-1214-Megazord-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-EXL3 es una cuantización y fusión estática de un modelo de la familia DeepSeek-V4.1-Flash-1214, publicada por el usuario thundron. Se trata de un derivado del checkpoint base `thundron/DeepSeek-V4.1-Flash-1214-MixedBit-EXL3`, que a su vez parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (licencia MIT). El modelo está orientado a generación de texto y conversación, con soporte de decodificación especulativa mediante los pesos borrador DSpark y de memoria condicional mediante tablas Engram.

La variante Megazord aplica una fusión estática de 210 proyecciones LoRA (atención densa y expertos compartidos) en las capas L24–L37, entrenadas con Looped-Swift y destilación offline de trazas concisas. Las capas L38–L39 quedan sin modificar. Las proyecciones modificadas se fusionan en BF16 y se codifican en EXL3 de 5 bits (`mul1`), mientras que las no modificadas conservan su tasa de bits original. El repositorio ocupa 373,9 GB e incluye 40 shards densos y 40 shards enrutados en safetensors.

Es relevante porque ejemplifica el ecosistema de cuantizaciones EXL3 de precisión mixta para modelos de gran tamaño, con separación entre shards densos, shards enrutados, cabecera de vocabulario, pesos borrador DSpark y tablas Engram. No obstante, el propio autor advierte de que no se han publicado mediciones de benchmarks sobre esta revisión final del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención densa y expertos enrutados (MoE), con capas L24–L37 modificadas por fusión LoRA; detalles completos no disponibles |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 de 5 bits (`mul1`) para proyecciones modificadas; tasa de bits original para proyecciones no modificadas; shards enrutados reutilizados byte a byte de MixedBit; tablas Engram en FP8 (vista upstream) y HPLE (vista nativa) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (40 shards densos + 40 shards enrutados), más ficheros HPLE de Engram, `engram-token-map.u32`, pesos borrador DSpark y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un transformer con atención densa y expertos enrutados. Sobre esa base, la variante Megazord incorpora una fusión estática de 210 proyecciones LoRA en las capas L24–L37, provenientes del adaptador Looped-Swift, entrenado con destilación offline de trazas concisas (Contextual On-Policy Distillation). Las capas L38–L39 no se modifican. Las proyecciones modificadas se fusionan en BF16 y se codifican en EXL3 de 5 bits, mientras que las no modificadas mantienen su bitrate original.

El autor separa explícitamente las características de entrenamiento de las de ejecución: la entrada de workspace aprendida, los pases recurrentes, el `phase_latch` de Adaptive Harmonic Depth y LoopCD son características de runtime y no están plegadas en las matrices densas. El EXL3 estándar se ejecuta a profundidad de un solo pase. Además, el modelo incorpora tablas Engram (memoria condicional mediante búsqueda escalable) y pesos borrador DSpark para decodificación especulativa multi-token. Las referencias de entrenamiento citadas son LoopCD (arXiv:2610.02185), Contextual On-Policy Distillation (arXiv:2608.07935), Adaptive Entropy-Sparing (arXiv:2611.11901) y Swift (arXiv:2601.07372 para Engram).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y generación de código: no hay evidencia publicada específica en la información disponible; el modelo base es de propósito general.
- Decodificación especulativa multi-token mediante los pesos borrador DSpark (requiere build de zord-engine con soporte Flash-1214 draft y los shards correspondientes).
- Memoria condicional mediante tablas Engram (requiere mantener `engram_L01_*.hple`, `engram_L14_*.hple` y `engram-token-map.u32` en la raíz del checkpoint).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo de gran tamaño con cuantización EXL3 de 5 bits: el formato EXL3 permite cargar el modelo en GPUs con menos VRAM que el checkpoint BF16 original, usando ExLlamaV3 o zord-engine como backend.
- Decodificación especulativa en producción: los pesos borrador DSpark permiten acelerar la generación multi-token cuando se usa un build de zord-engine con soporte Flash-1214 draft, reduciendo la latencia por token en cargas interactivas.
- Chat conversacional con memoria condicional: las tablas Engram (HPLE en la vista nativa, FP8 en la vista upstream) aportan recuperación de contexto mediante búsqueda escalable, útil en asistentes con historial largo.
- Experimentación con fusión de LoRA y destilación: el checkpoint sirve como referencia para estudiar el efecto de plegar 210 proyecciones LoRA en capas L24–L37 frente al adaptador Looped-Swift original.
- Despliegue con ExLlamaV3: la vista upstream con partes `engram-upstream-*.safetensors` permite streaming desde disco de las tablas Engram (~203 GB), adecuado para entornos con VRAM limitada y almacenamiento rápido.
- Evaluación comparativa de variantes: junto con MixedBit y Megazord-Abliterated, permite comparar el impacto de la fusión estática y de la ablación sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se hace ninguna afirmación de benchmark ni de equivalencia con la línea base para esta exportación sin mediciones sobre la revisión final del checkpoint, y que los benchmarks del adaptador no establecen el rendimiento de esta fusión estática.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 373,9 GB; el autor advierte de que la capacidad y el throughput dependen del backend, el contexto y la configuración de offload, no de un SKU de hardware concreto.
- Las tablas Engram en la vista upstream suman ~203 GB en FP8, con streaming desde disco.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (373,9 GB) y las tablas Engram de ~203 GB hacen improbable que quepa en una GPU de consumo sin offload agresivo.
- Opciones de despliegue: zord-engine (build con soporte Flash-1214) y ExLlamaV3 (con soporte explícito de `DeepseekV41ForCausalLM`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor señala que dependen del backend, contexto y offload.
- Requisitos de disco: espacio para el checkpoint completo seleccionado, las tablas Engram y la caché del runtime; verificar con `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Megazord-EXL3 (este) | no disponible | no disponible | MIT | safetensors EXL3 + HPLE | Fusión estática de 210 LoRA en L24–L37, EXL3 5 bits |
| DeepSeek-V4.1-Flash-1214-MixedBit-EXL3 | no disponible | no disponible | MIT | safetensors EXL3 | Variante de precisión mixta; shards enrutados reutilizados por Megazord |
| DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3 | no disponible | no disponible | MIT | safetensors EXL3 | Variante Megazord con ablación |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | no disponible | Modelo base upstream |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No hay mediciones de benchmarks sobre esta revisión del checkpoint; el autor no hace afirmaciones de rendimiento ni de equivalencia con la línea base.
- Los benchmarks del adaptador Looped-Swift no establecen el rendimiento de esta fusión estática.
- Las características de runtime (workspace entry, pases recurrentes, `phase_latch`, LoopCD) no están plegadas en las matrices densas; el EXL3 estándar se ejecuta a profundidad de un solo pase.
- La vista nativa (HPLE) solo es compatible con zord-engine; ExLlamaV3 no lee `HPLE0001` y requiere las partes `engram-upstream-*.safetensors` (~203 GB).
- La decodificación especulativa DSpark requiere un build de zord-engine con soporte Flash-1214 draft y los shards borrador correspondientes; el comando de smoke test de la model card no la prueba.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Idiomas soportados no disponibles; sesgos conocidos no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Licencia MIT: permite uso comercial, pero se recomienda verificar la licencia del modelo base upstream.
- El repositorio ocupa 373,9 GB; es necesario espacio para el checkpoint completo, las tablas Engram y la caché del runtime, y verificar la integridad con `SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante MixedBit: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-MixedBit-EXL3
- Variante Megazord-Abliterated: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3
- Adaptador Looped-Swift: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- zord-engine: https://github.com/thundron/zord-engine
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- LoopCD: https://arxiv.org/abs/2610.02185
- Contextual On-Policy Distillation: https://arxiv.org/abs/2608.07935
- Adaptive Entropy-Sparing: https://arxiv.org/abs/2611.11901
- Conditional Memory via Scalable Lookup (Engram): https://arxiv.org/abs/2601.07372
- Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
