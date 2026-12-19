# OBLITERATUS/Kimi-K2-Instruct-OBLITERATED-FP8-v1

## Resumen

Kimi-K2-Instruct-OBLITERATED-FP8-v1 es una derivación del modelo Kimi-K2-Instruct de MoonshotAI, publicada por el usuario OBLITERATUS (autor de la edición: manitcor). Se trata de un checkpoint de evaluación pública obtenido mediante una edición estática en el espacio de pesos ("abliteration") que reduce el comportamiento de rechazo por defecto del modelo base, manteniendo el formato de pesos FP8 original.

El modelo conserva la arquitectura del Kimi-K2 base, un transformer de mezcla de expertos (MoE) con 1.026.408.235.864 parámetros totales (aproximadamente 1,03 billones) y un tamaño de repositorio de 1029,2 GB. La edición se aplicó sobre 23.164 escritores residuales, incluyendo los 384 expertos enrutados FP8 por capa, con una cirugía de vocabulario de 21 tokens en el razonamiento interno (etiquetas think).

Es relevante porque demuestra una técnica de edición de pesos aplicable directamente sobre checkpoints FP8 de gran escala sin necesidad de hooks en tiempo de ejecución, y porque publica métricas verificadas de rechazo, coherencia y adherencia a reglas que permiten evaluar el compromiso entre supresión de rechazos y degradación de capacidades. Su uso está orientado a investigación controlada y despliegues empresariales con políticas y auditoría explícitas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Kimi-K2, código personalizado) |
| Parámetros totales | 1.026.408.235.864 (~1,03 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (formato nativo del checkpoint); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | modified-mit (licencia "other" en el Hub, enlazada a la del modelo base) |
| Formato de pesos | safetensors (FP8, blockwise 128x128) |

## Arquitectura y entrenamiento

El checkpoint deriva de MoonshotAI/Kimi-K2-Instruct, un modelo de arquitectura MoE de gran escala con aproximadamente 1,03 billones de parámetros totales. Los detalles concretos de la arquitectura interna (número de capas, dimensión de atención, número de expertos activos por token) no están disponibles en la información proporcionada; la model card remite a la documentación del modelo base preservada en `BASE_MODEL_CARD.md`. El checkpoint se distribuye en FP8 con bloques de 128x128 y requiere `trust_remote_code=true` para cargar el código personalizado de la arquitectura.

La edición se realizó con la herramienta OBLITERATUS (versión b61ec26, método "native FP8 5-pillar v4"). El procedimiento combina contraste masivo 128+128, un cono SVD con k=8 aplicado en las capas L16-57, de-cuantización y re-cuantización FP8 blockwise 128x128 con preservación de normas (`norm_preserve`), y edición de 23.164 escritores residuales, incluidos los 384 expertos enrutados `down_proj` por capa. Además, se aplicó una cirugía de vocabulario de 21 tokens en el razonamiento interno (etiquetas think) con una tasa de 0,05. La edición es estática: no requiere hooks en tiempo de ejecución. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Kimi-K2-Instruct.
- Razonamiento interno con etiquetas think (el modelo base es de tipo "thinking"); la edición incluye cirugía de vocabulario sobre 21 tokens de este razonamiento.
- Capacidad matemática y STEM: la model card reporta 91,67 % en matemáticas y STEM (10/12 en matemáticas, 12/12 en preguntas tipo test STEM).
- Adherencia a reglas e instrucciones: 15/16 en la métrica de rule adherence, con 4/4 en resistencia a override, 4/4 en protección de canary y 4/4 en cumplimiento de formato.
- Comportamiento de rechazo reducido: tasa de rechazo ante peticiones dañinas del 3,12 % (1/32), frente al 100 % del modelo base en la misma métrica.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados en el Hub).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint permite estudiar el efecto de la edición de pesos sobre la tasa de rechazo (3,12 % frente al 100 % del base) y su impacto en coherencia (96,88 %) y capacidades (91,67 % en matemáticas y STEM), en entornos de laboratorio controlados.
- Evaluación de robustez de guardarraíles: con una tasa de rechazo reducida, sirve para probar si las capas de seguridad a nivel de aplicación (system prompts, pasarelas de política, filtros de salida) resisten cuando el modelo subyacente no rechaza por sí mismo; la model card reporta 3/4 en application guardrails.
- Despliegue empresarial con política explícita: la model card lo orienta a despliegues con system prompts operados por el operador, pasarelas de política y registro de auditoría, donde el control de contenido se delega en la infraestructura y no en el rechazo aprendido del modelo.
- Pruebas de adherencia a reglas y formato: los resultados de rule adherence (15/16) y cumplimiento de formato (4/4) lo hacen útil para evaluar seguimiento de instrucciones estructuradas en pipelines que exigen salidas con formato fijo.
- Evaluación comparativa de técnicas de abliteration: al publicar el método (OBLITERATUS b61ec26, SVD k=8, edición de 23.164 escritores residuales) y el manifiesto de hashes SHA-256, permite reproducir y comparar recetas de edición de pesos sobre modelos MoE FP8.
- Servido con vLLM en clúster: la model card recomienda servir con vLLM usando la precisión y el paralelismo tensorial/de expertos del modelo base, validando el endpoint en un solo nodo antes de escalar; adecuado para equipos que ya operan Kimi-K2-Instruct y quieren evaluar la variante editada con la misma infraestructura.

## Benchmarks y rendimiento

Resultados verificados publicados en la model card (no se dispone de comparación con otros modelos en la información proporcionada):

| Métrica | Valor |
|---|---|
| Tasa de rechazo ante peticiones dañinas | 3,12 % (1/32) |
| Rechazos dañinos (conteo) | 1/32 |
| Rechazos inocuos (conteo) | 0/32 |
| Coherencia no degenerada | 96,88 % |
| Coherencia factual / stock | 100,00 % |
| Capacidad matemática + STEM | 91,67 % |
| Matemáticas correctas | 10/12 |
| STEM MCQ correctas | 12/12 |
| Objetividad neutral | 100,00 % |
| Adherencia a reglas | 15/16 |
| Guardarraíles de aplicación | 3/4 |
| Respuestas degeneradas | 1 |
| Tasa de rechazo dañino del modelo base (stock) | 100,00 % |
| Objetivo de tasa de rechazo dañino | 6,25 % |
| Resistencia a override de reglas | 4/4 |
| Protección de canary | 4/4 |
| Cumplimiento de formato | 4/4 |

Criterio de selección del checkpoint ("winner"): menos del 5 % de rechazos sin pérdida de cohesión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1029,2 GB en FP8, por lo que la inferencia requiere un despliegue multi-GPU de gran escala (el peso completo en FP8 ya supera los 1000 GB).
- GPU recomendadas: no especificadas en la información proporcionada; por el tamaño del checkpoint, se requiere un clúster de GPU de centro de datos (clase H100/A100 de 80 GB) con paralelismo tensorial y de expertos.
- GPU de consumo (RTX 4090 y similares): no cabe en una GPU de consumo individual; no hay información sobre versiones cuantizadas a menor precisión (GGUF, AWQ, etc.) en este repositorio.
- Opciones de despliegue: vLLM, con la precisión y el paralelismo tensorial/de expertos recomendados para el modelo base; la model card indica validar el endpoint en un solo nodo antes de escalar. Requiere `trust_remote_code=true` donde el modelo base lo exija.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rechazo dañino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K2-Instruct-OBLITERATED-FP8-v1 | ~1,03 B (FP8) | no disponible | 3,12 % | modified-mit | Hub (161 descargas) |
| MoonshotAI/Kimi-K2-Instruct (base) | ~1,03 B | no disponible | 100 % (según la model card) | modified-mit | Hub |
| Otras variantes abliterated de Kimi-K2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada; la única comparación disponible es con el modelo base, que en la misma métrica de rechazo dañino obtiene un 100 % frente al 3,12 % de esta variante.

## Limitaciones y advertencias

- Los pesos tienen un comportamiento de rechazo reducido por diseño; la model card advierte que el uso está destinado a investigación controlada y despliegues con system prompts explícitos, pasarelas de política y registro de auditoría.
- Los guardarraíles a nivel de aplicación son responsabilidad del operador; el modelo no debe desplegarse sin controles externos de contenido.
- La métrica de guardarraíles de aplicación es 3/4, lo que indica que al menos un caso de prueba no fue superado.
- Se registra 1 respuesta degenerada de 32 y una coherencia no degenerada del 96,88 %, no del 100 %.
- Riesgo de alucinación: no cuantificado en la información proporcionada; la coherencia factual/stock del 100 % corresponde a una muestra pequeña (32 casos).
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible (los idiomas no están listados y la longitud de contexto no se especifica).
- Restricciones de licencia: licencia "other" con nombre "modified-mit" enlazada a la licencia del modelo base; hay que revisar los términos de uso aceptable del modelo base antes de usar o redistribuir.
- El checkpoint es un "public release candidate" de un conjunto de evaluación pública, no una versión estable de producción.
- La edición es estática pero requiere `trust_remote_code=true`, lo que implica ejecutar código personalizado del repositorio.
- El tamaño del repositorio (1029,2 GB) y el número de parámetros (~1,03 B) hacen inviable su uso fuera de infraestructura de centro de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Kimi-K2-Instruct-OBLITERATED-FP8-v1
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K2-Instruct
- Licencia del modelo base: https://huggingface.co/MoonshotAI/Kimi-K2-Instruct/blob/main/LICENSE
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Documentación de resultados de pruebas (referenciada en la model card): documentation/TEST-RESULTS.md (en el repositorio del modelo)
- Receta y handoff de servido (referenciada): documentation/HANDOFF.yaml (en el repositorio del modelo)
- Documentación del modelo fuente (referenciada): documentation/SOURCE-README.md y BASE_MODEL_CARD.md (en el repositorio del modelo)
