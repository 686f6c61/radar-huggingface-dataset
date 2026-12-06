# sergolsub/clef-flash-9B-MLX-4bit

## Resumen

clef-flash-9B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Cloudflare/clef-flash, publicada por el usuario sergolsub. El modelo original lo desarrolla Cloudflare y está orientado a la toma de decisiones estructuradas (clasificación, elección entre opciones, puntuación de severidad y respuestas de sí/no) en lugar de a la generación libre de texto. Esta versión permite ejecutar el modelo en Apple Silicon mediante la librería `mlx_lm`, reduciendo el peso en disco de 18,82 GB (bf16) a 6,5 GB.

La conversión no implica reentrenamiento ni cambios de arquitectura: se parte de una conversión previa a 8 bits y se recuantiza a 4 bits afín con el mismo tamaño de grupo. El autor publica una evaluación comparativa entre las tres versiones (bf16, 8 bits y 4 bits) con métricas de precisión, perplejidad y divergencia KL sobre las probabilidades de decisión, lo que permite cuantificar la pérdida de calidad introducida por la cuantización.

El modelo tiene 8.953.803.264 parámetros (aproximadamente 9B) y se distribuye bajo licencia Apache 2.0, heredada de los pesos originales. Es relevante para desarrolladores que necesiten clasificadores ligeros y deterministas ejecutables localmente en Mac, con un consumo de memoria máximo medido de 7,48 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5` en Hugging Face; transformer, detalles no disponibles) |
| Parámetros totales | 8.953.803.264 (≈9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín MLX (derivada de una conversión 8 bits previa; grupo de cuantización no especificado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX), 3 shards; incluye `joint_head.safetensors` (244 MB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de la etiqueta `qwen3_5` asociada al modelo en Hugging Face, que sugiere una base de la familia Qwen 3.5, y de la existencia de una cabeza de decisión (`joint_head.safetensors`, `decision_config.json`, `joint_config.json`) que permite emitir decisiones estructuradas con tipos `noul` (sí/no), `choice` (selección entre criterios) y `score` (puntuación sobre una escala). El modelo original es de Cloudflare; no se han publicado en esta información detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta publicación no está en el modelo base sino en el proceso de cuantización y su auditoría: la conversión a 4 bits se obtiene desquantizando la versión 8 bits y recuantizando en modo afín con el mismo tamaño de grupo, y el autor reporta la divergencia KL media por fila entre las probabilidades de decisión de cada versión y las del original bf16 (2,48e-04 para 8 bits, 1,92e-02 para 4 bits), así como la perplejidad de calibración (2,341 en bf16, 2,385 en 4 bits).

## Capacidades

- Toma de decisiones estructuradas: el método `decide()` permite clasificar una entrada de texto en respuestas booleanas (`noul`), elegir entre un conjunto de opciones con criterios descriptivos (`choice`) y asignar una puntuación ordinal sobre una escala (`score`).
- Clasificación de tickets y solicitudes: el ejemplo de la model card muestra la detección de peticiones de reembolso y la asignación a equipos (facturación, envíos) a partir de texto libre.
- Evaluación de severidad: puntuación de impacto de incidencias técnicas (por ejemplo, errores de exportación por cuota de disco) sobre escalas definidas por el usuario.
- Salida determinista con probabilidades: la cabeza de decisión expone probabilidades por fila, lo que facilita umbrales y auditoría.
- Ejecución local en Apple Silicon mediante `mlx_lm` y un cargador propio (`clef_mlx.py`).
- No se documentan en la información disponible capacidades de generación libre de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Triaje de soporte al cliente: el modelo recibe el texto de una incidencia y decide si el cliente solicita un reembolso (`noul`) o a qué equipo debe enrutarse (`choice`), con latencia mediana de 734 ms por decisión en un Mac mini M4 Pro.
- Enrutamiento de tickets en mesas de ayuda: definiendo criterios como "billing" y "shipping", el modelo asigna cada mensaje al equipo correspondiente sin necesidad de reglas manuales.
- Priorización de incidencias técnicas: usando el tipo `score` con una escala como "cosmetic", "annoying", "blocks", se clasifica la severidad de errores de plataforma para ordenar la cola de trabajo.
- Moderación o filtrado binario: el tipo `noul` permite construir clasificadores de sí/no (por ejemplo, "¿el usuario pide hablar con una persona?") ejecutables localmente.
- Procesamiento por lotes en local: con 2,15 decisiones cortas por segundo sostenidas, es adecuado para clasificar volúmenes moderados de mensajes en un portátil o Mac mini sin depender de la nube.
- Prototipado de pipelines de decisión: la API `decide()` con criterios declarativos permite iterar rápidamente sobre esquemas de clasificación antes de fijar un modelo mayor.
- Evaluación de cuantización en producción: sirve como referencia para medir la degradación real (KL, precisión) al desplegar modelos de decisión en 4 bits frente a bf16.

## Benchmarks y rendimiento

El autor publica una evaluación propia (no benchmarks estándar como MMLU o HumanEval) sobre el mismo conjunto y máquina (Mac mini M4 Pro 48 GB):

| Versión | Precisión | noul | choice | score | PPL | KL de salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 81,8% | 84,6% | 84,0% | 75,0% | 2,341 | referencia | 18,82 GB | 734 ms |
| 8 bits | 83,0% | 87,2% | 84,0% | 75,0% | 2,349 | 2,48e-04 | 10,47 GB | 737 ms |
| 4 bits | 80,7% | 84,6% | 76,0% | 79,2% | 2,385 | 1,92e-02 | 6,5 GB | 734 ms |

Divergencia KL por fila (nats) frente al original bf16:

| Par | Filas | Media | p95 | Máx. |
|---|---|---|---|---|
| original → 8 bits | 97 | 2,48e-04 | 1,19e-03 | 3,39e-03 |
| 8 bits → 4 bits | 97 | 1,82e-02 | 8,33e-02 | 2,13e-01 |
| original → 4 bits | 97 | 1,92e-02 | 8,55e-02 | 2,14e-01 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria pico medida: 7,48 GB en residente durante la inferencia (Mac mini M4 Pro 48 GB).
- Tamaño en disco: 6,5 GB (pesos 4 bits) más la cabeza de decisión de 244 MB.
- Tiempo de carga medido: 1,9 s.
- Cabe en equipos Apple Silicon con al menos 16 GB de memoria unificada; el autor lo valida en un M4 Pro de 48 GB.
- Despliegue exclusivamente mediante MLX (`mlx_lm`) y el cargador `clef_mlx.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 734 ms por decisión; throughput sostenido de 2,15 decisiones cortas por segundo.
- No se dispone de datos para GPU NVIDIA (A100, H100, RTX 4090) porque el formato es específico de MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergolsub/clef-flash-9B-MLX-4bit | ≈9B | no disponible | MLX safetensors 4 bits | Apache 2.0 | Hugging Face (90 descargas) |
| sergolsub/clef-flash-9B-MLX-8bit | ≈9B | no disponible | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Cloudflare/clef-flash (original) | ≈9B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (clasificadores de decisión de ~9B) en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada la calidad: la precisión cae del 81,8% (bf16) al 80,7%, y la métrica `choice` baja del 84,0% al 76,0%, la mayor pérdida observada entre versiones.
- La divergencia KL frente al original es dos órdenes de magnitud mayor en 4 bits (1,92e-02) que en 8 bits (2,48e-04), con un máximo por fila de 2,14e-01 nats; conviene validar el esquema concreto de decisión antes de desplegar.
- No hay auditoría de KL a nivel de peso por tensor en este repositorio; el autor indica que no se ejecutó.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA ni a otros runtimes sin conversión adicional.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos; al ser un modelo de decisión, el riesgo principal es la clasificación errónea silenciosa.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que prevalece la licencia del repositorio original en caso de conflicto.
- El modelo base es de Cloudflare y esta publicación es una conversión de terceros; no hay garantía de soporte ni mantenimiento por parte del autor original.
- El conjunto de evaluación es pequeño (97 filas con ambas versiones respondidas), por lo que las diferencias de precisión deben interpretarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/clef-flash-9B-MLX-4bit
- Modelo original: https://huggingface.co/Cloudflare/clef-flash
- Conversión 8 bits: https://huggingface.co/sergolsub/clef-flash-9B-MLX-8bit
