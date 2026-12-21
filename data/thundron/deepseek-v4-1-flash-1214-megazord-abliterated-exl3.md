# thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3 es un checkpoint derivado del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario thundron en Hugging Face. Se trata de una variante cuantizada en formato EXL3 de 5 bits con mezcla de bitrates (MixedBit), sobre la que se ha aplicado una fusión densa ("Megazord") del adaptador Looped-Swift y una ablación de 82 escritores residuales densos con rotación y preservación de norma, orientada a modificar el comportamiento de rechazo (refusal) del modelo.

El checkpoint conserva 40 shards densos y 40 shards enrutados en safetensors, con las proyecciones modificadas fusionadas en BF16 y codificadas como EXL3 `mul1` de 5 bits, mientras que las no modificadas mantienen su bitrate original. El repositorio ocupa 373,9 GB e incluye tablas Engram (memoria condicional por búsqueda escalable) y pesos de borrador multi-token DSpark para decodificación especulativa.

Su relevancia radica en que demuestra un flujo de trabajo de cuantización agresiva combinado con técnicas de edición de pesos (ablación de dirección de rechazo y fusión estática de LoRA), aunque el propio autor advierte de que no se han publicado mediciones de benchmarks sobre esta revisión concreta y de que el comportamiento de rechazo e instrucciones puede verse alterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con componentes enrutados (40 shards densos + 40 enrutados), módulos Engram y borrador DSpark |
| Parametros totales | no disponible (el autor no publica cifra verificada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5-bit `mul1` (proyecciones modificadas) y bitrate original en el resto (MixedBit); tablas Engram en FP8/HPL E |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), ficheros `.hple` (Engram nativo), `engram-upstream-*.safetensors` (FP8) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214 y aplica una fusión estática del adaptador Looped-Swift sobre 82 escritores residuales densos: salidas de atención y proyecciones `down` del FFN compartido en las capas L00–L39, además de la rama de valores Engram en L01 y L14. Las proyecciones modificadas se fusionan en BF16 y se codifican como EXL3 `mul1` de 5 bits; los 40 shards enrutados se reutilizan byte a byte del checkpoint MixedBit de referencia.

Sobre esa base se aplica una ablación "rotation-aware" y preservadora de norma, inspirada en Arditi et al. (*Refusal in Language Models Is Mediated by a Single Direction*, arXiv:2406.11717), que recalcula la proyección tras la fusión Swift. El autor cita además LoopCD (arXiv:2610.02185), Contextual On-Policy Distillation (arXiv:2608.07935), Adaptive Entropy-Sparing (arXiv:2611.11901) y Engram (arXiv:2601.07372) como referencias de entrenamiento y arquitectura. Las características dinámicas del adaptador (workspace entry aprendido, pasadas recurrentes, `phase_latch` de Adaptive Harmonic Depth y LoopCD) no se pliegan en las matrices densas: el EXL3 estándar se ejecuta a profundidad de una sola pasada.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (idiomas no declarados en la ficha).
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredado del modelo base.
- Generación de código y matemáticas (capaz por herencia del base, sin mediciones publicadas en esta revisión).
- Soporte de decodificación especulativa mediante pesos borrador DSpark multi-token.
- Memoria condicional escalable vía tablas Engram (lookup n-gram).
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente: no confirmadas en la información disponible.
- Capacidades de visión/audio: no disponibles en esta variante (pipeline text-generation).

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint permite estudiar cómo la ablación de 82 escritores residuales afecta al comportamiento de rechazo, comparando respuestas frente al modelo base en tareas sensibles.
- Evaluación de cuantización EXL3: sirve para medir la degradación de calidad al pasar a 5 bits `mul1` con mezcla de bitrates frente al modelo original en FP8/BF16.
- Despliegue en memoria limitada: al reducir el peso respecto al base, permite ejecutar un modelo de la familia Flash-1214 en GPUs con menos VRAM usando ExLlamaV3 o zord-engine.
- Generación de texto conversacional con contexto largo: aprovechando las tablas Engram para recuperación de n-gramas y memoria condicional en diálogos multi-turno.
- Aceleración por decodificación especulativa: los shards DSpark permiten reducir latencia en inferencia con zord-engine cuando el backend soporta MTP.
- Experimentación con fusión LoRA estática: el flujo Megazord sirve como referencia para fusionar adaptadores en modelos cuantizados sin reentrenar.
- Fine-tuning y destilación on-policy: como base para experimentos de LoopCD o Contextual On-Policy Distillation sobre un checkpoint ya cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no realiza ninguna afirmación de equivalencia con el modelo base sin mediciones sobre la revisión final del checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 373,9 GB, por lo que la inferencia completa requiere múltiples GPUs o descarga en disco con streaming.
- Las tablas Engram en formato upstream (FP8) suman aproximadamente 203 GB adicionales si se usa ExLlamaV3 sin `HPLE`.
- GPU recomendadas: no especificadas por el autor; por tamaño del checkpoint se orienta a configuraciones multi-GPU (A100/H100 80 GB) o a un único acelerador con offload agresivo.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB sin offload masivo a disco/RAM; no hay datos de rendimiento en ese escenario.
- Opciones de despliegue: `zord-engine` (soporte Flash-1214, requiere `engram_L01_*.hple`, `engram_L14_*.hple` y `engram-token-map.u32`) y ExLlamaV3 con soporte explícito de `DeepseekV41ForCausalLM`.
- Latencia y throughput: no disponibles; el autor señala que dependen del backend, contexto y ajustes de offload, no de un SKU concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | FP8/BF16 | MIT | Modelo original de DeepSeek; sin ablación ni fusión Megazord |
| DeepSeek-V4.1-Flash-1214-MixedBit-EXL3 | no disponible | no disponible | EXL3 MixedBit | MIT | Variante intermedia de thundron; comparte los 40 shards enrutados |
| DeepSeek-V4.1-Flash-1214-Megazord-EXL3 | no disponible | no disponible | EXL3 | MIT | Misma fusión Megazord sin la ablación de escritores residuales |
| Este modelo (Megazord-Abliterated-EXL3) | no disponible | no disponible | EXL3 5-bit `mul1` + MixedBit | MIT | Añade ablación rotation-aware y preservación de norma |

## Limitaciones y advertencias

- La ablación de 82 escritores residuales puede alterar el comportamiento de rechazo y el seguimiento de instrucciones; el autor recomienda evaluar antes de desplegar.
- No hay benchmarks publicados sobre esta revisión; no se puede asumir equivalencia con el modelo base.
- El formato EXL3 5-bit `mul1` introduce pérdida de precisión frente al FP8/BF16 original.
- El adaptador Looped-Swift se pliega de forma estática: las características dinámicas (pasadas recurrentes, `phase_latch`, LoopCD) no están activas en EXL3 estándar.
- zord-engine requiere ficheros `.hple` y un mapa de tokens Engram canónicos; ExLlamaV3 no lee `HPLE0001` y necesita los shards FP8 upstream (~203 GB extra).
- Riesgo de alucinación: no evaluado en esta revisión; al ser un modelo cuantizado y editado, puede ser mayor que en el base.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de funcionamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3
- Modelo base upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante MixedBit: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-MixedBit-EXL3
- Variante Megazord: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-EXL3
- Adaptador Looped-Swift: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Patch de ablación: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- zord-engine: https://github.com/thundron/zord-engine
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoopCD: https://arxiv.org/abs/2610.02185
- Contextual On-Policy Distillation: https://arxiv.org/abs/2608.07935
- Adaptive Entropy-Sparing: https://arxiv.org/abs/2611.11901
- Refusal in Language Models Is Mediated by a Single Direction: https://arxiv.org/abs/2406.11717
- Conditional Memory via Scalable Lookup (Engram): https://arxiv.org/abs/2601.07372
