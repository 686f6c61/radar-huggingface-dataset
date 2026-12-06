# sergolsub/knowline-12B-MLX-8bit

## Resumen

KnowLine-12B-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo PelaAI/KnowLine-12B-Gen1, publicada por el usuario sergolsub. No se trata de un modelo nuevo entrenado desde cero, sino de una distribución optimizada para ejecución en Apple Silicon mediante la librería `mlx_lm`, manteniendo los pesos originales sin reentrenamiento ni cambios de arquitectura. El modelo base cuenta con 11.959.730.224 parámetros (aproximadamente 12B) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que el modelo no es un generador de texto conversacional al uso: la model card describe un modo de "decisión" con cabezas específicas (`decision_config.json`, `joint_config.json`) que permiten clasificar entradas según tipos como `noul`, `choice` o `score`. Es decir, está orientado a tareas de enrutamiento y clasificación estructurada, no a generación libre. La conversión a 8 bits reduce el peso en disco de 23,92 GB (bf16) a 12,76 GB, con una degradación de calidad mínima medida mediante KL de salida (5,94e-04 de media frente al original).

El autor proporciona métricas de evaluación propias sobre un conjunto no especificado, comparando las versiones bf16, 8-bit y 4-bit en precisión, latencia y perplejidad. La información disponible no incluye detalles sobre el entrenamiento original, la composición del dataset ni la longitud de contexto, por lo que varios apartados de esta ficha quedan marcados como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4_unified` en Hugging Face; detalles no confirmados) |
| Parámetros totales | 11.959.730.224 (~12B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (MLX); existe también una versión 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, layout MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base PelaAI/KnowLine-12B-Gen1. La etiqueta de Hugging Face `gemma4_unified` sugiere una arquitectura de la familia Gemma, pero no se confirma en la model card ni se aportan datos sobre número de capas, dimensión oculta, mecanismo de atención o tipo de transformer. Tampoco se especifican los datos de entrenamiento: número de tokens, composición del corpus, uso de RLHF/DPO o técnicas de alineación.

Lo que sí documenta la model card es el proceso de conversión: cuantización a 8 bits para MLX sin reentrenamiento ni modificación de arquitectura, con los pesos originales en bf16 como referencia. Se incluyen scripts de inferencia específicos (`knowline_mlx.py`, `d3_mlx.py`) y ficheros de configuración de cabezas de decisión (`decision_config.json`, `joint_config.json`), lo que indica que el modelo incorpora un modo de clasificación estructurada además de la generación estándar. La evaluación de calidad de la cuantización se realizó mediante KL de salida sobre probabilidades de decisión, con un valor medio de 5,94e-04 nats frente al bf16 original, lo que sugiere una degradación muy baja.

## Capacidades

- Clasificación estructurada mediante cabezas de decisión: tipos `noul` (sí/no), `choice` (selección entre criterios) y `score` (puntuación ordinal sobre una lista de criterios).
- Enrutamiento de tickets o incidencias: el ejemplo de la model card muestra asignación a equipos (`billing`, `shipping`) según el texto de entrada.
- Detección de intención binaria: por ejemplo, determinar si un cliente solicita un reembolso.
- Puntuación de severidad: asignación de un nivel (`cosmetic`, `annoying`, `blocks`) a una incidencia.
- Generación de texto: no se documenta explícitamente en la model card, pero el formato safetensors y la etiqueta `gemma4_unified` sugieren capacidades de generación estándar del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el modelo puede clasificar una incidencia entrante y asignarla a un equipo concreto (`billing`, `shipping`, etc.) mediante la cabeza de decisión tipo `choice`, como se muestra en el ejemplo de la model card. Es adecuado porque la salida es una etiqueta estructurada, no texto libre, lo que facilita su integración en pipelines.
- Detección de solicitudes de reembolso: usando la cabeza `noul`, el modelo responde sí/no a preguntas como "¿el cliente quiere un reembolso?", permitiendo automatizar la primera capa de triaje en atención al cliente.
- Priorización de incidencias: la cabeza `score` permite asignar severidad (`cosmetic`, `annoying`, `blocks`) a errores técnicos, útil para colas de soporte o sistemas de alertas.
- Clasificación en local sobre Apple Silicon: con 12,76 GB en disco y 14,44 GB de memoria residente pico en un Mac mini M4 Pro de 48 GB, el modelo puede ejecutarse íntegramente en hardware de consumo Apple sin GPU dedicada, lo que lo hace apto para prototipado y despliegues edge.
- Automatización de decisiones en flujos de negocio: cualquier proceso que requiera una decisión discreta a partir de texto (aprobación, categorización, scoring) puede beneficiarse del modo de decisión con criterios configurables.
- Evaluación y comparación de cuantizaciones: el repositorio incluye métricas de KL, latencia y precisión que permiten comparar 8-bit frente a bf16 y 4-bit, útil para equipos que necesiten justificar una elección de cuantización en producción.
- Procesamiento por lotes de baja latencia: con una latencia mediana de 1748 ms y 0,91 decisiones cortas por segundo en M4 Pro, es viable para volúmenes moderados de clasificación en local.

## Benchmarks y rendimiento

La model card proporciona una evaluación propia (no benchmarks estándar como MMLU o HumanEval) sobre un conjunto no especificado, comparando versiones del modelo en un Mac mini M4 Pro de 48 GB:

| Versión | Precisión | noul | choice | score | PPL | KL de salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 86,7% | 95,0% | 80,0% | 80,0% | 1,894 | referencia | 23,92 GB | 1730 ms |
| 8-bit | 87,8% | 95,0% | 84,0% | 80,0% | 1,900 | 5,94e-04 | 12,76 GB | 1748 ms |
| 4-bit | 84,4% | 82,5% | 92,0% | 80,0% | 1,904 | 4,67e-02 | 6,8 GB | 1748 ms |

KL de salida por fila (probabilidades de decisión, en nats):

| Par | Filas | Media | p95 | Máx |
|---|---|---|---|---|
| original → 8-bit | 100 | 5,94e-04 | 2,11e-03 | 1,25e-02 |
| 8-bit → 4-bit | 100 | 4,72e-02 | 1,63e-01 | 7,32e-01 |
| original → 4-bit | 100 | 4,67e-02 | 1,57e-01 | 6,66e-01 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,44 GB de memoria residente pico medida en Mac mini M4 Pro de 48 GB con MLX 8-bit.
- GPU recomendadas: Apple Silicon (M-series) con al menos 16 GB de memoria unificada; el autor midió en M4 Pro de 48 GB. No se documenta soporte para GPU NVIDIA o AMD en esta conversión.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente (16 GB o más). No aplica a GPU dedicadas convencionales por el formato MLX.
- Opciones de despliegue: `mlx_lm` (librería MLX), con scripts propios `knowline_mlx.py` y `d3_mlx.py` incluidos en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia mediana de 1748 ms por decisión y 0,91 decisiones cortas por segundo en M4 Pro 48 GB. Tiempo de carga: 1,17 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| sergolsub/knowline-12B-MLX-8bit | ~12B | no disponible | Apache 2.0 | safetensors MLX 8-bit | Hugging Face |
| PelaAI/KnowLine-12B-Gen1 (original) | ~12B | no disponible | Apache 2.0 | safetensors bf16 | Hugging Face |
| sergolsub/knowline-12B-MLX-4bit | ~12B | no disponible | Apache 2.0 | safetensors MLX 4-bit | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (clasificación estructurada de ~12B) dentro de la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas del modelo base.
- No se especifica la longitud de contexto soportada, lo que impide evaluar su idoneidad para entradas largas.
- El modelo está orientado a decisiones estructuradas; su uso como generador de texto libre no está documentado y podría no ser fiable.
- La licencia Apache 2.0 se hereda del modelo original; en caso de conflicto, prevalece la licencia del repositorio upstream.
- La evaluación de calidad se realizó sobre un conjunto propio no publicado, con solo 100 filas para el cálculo de KL; los resultados deben interpretarse con cautela.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPU NVIDIA/AMD sin reconversión.
- La versión 4-bit muestra una degradación notable en `noul` (82,5% frente a 95,0%) y un KL de salida mucho mayor (4,67e-02), por lo que no se recomienda para producción sin validación adicional.
- No se han publicado resultados de benchmarks estándar, lo que dificulta la comparación objetiva con otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/knowline-12B-MLX-8bit
- Modelo base original: https://huggingface.co/PelaAI/KnowLine-12B-Gen1
- Versión 4-bit del mismo autor: https://huggingface.co/sergolsub/knowline-12B-MLX-4bit
