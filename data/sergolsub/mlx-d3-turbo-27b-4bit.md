# sergolsub/mlx-d3-turbo-27B-4bit

## Resumen

`mlx-d3-turbo-27B-4bit` es una conversión cuantizada a 4 bits en formato MLX del modelo `vllm-sr/d3-turbo`, publicada por el usuario sergolsub para su ejecución en Apple Silicon mediante la librería `mlx_lm`. No se trata de un modelo de chat generativo al uso: la model card describe una interfaz `decide()` orientada a la toma de decisiones estructuradas sobre texto, con tipos de salida específicos (`noul`, `choice`, `score`, `box`). El modelo tiene 26.085.330.160 parámetros totales (aproximadamente 26,1 mil millones) y ocupa 14,87 GB en disco tras la cuantización.

La relevancia de esta ficha reside en que ejemplifica un patrón creciente: adaptaciones de pesos de gran tamaño a cuantización de 4 bits para hardware de consumo (en este caso, un Mac mini M4 Pro con 48 GB de memoria unificada), con métricas de calidad publicadas por el autor. El modelo base pertenece a la familia `qwen3_5` según los tags de Hugging Face, aunque la model card no detalla la arquitectura interna más allá de la etiqueta.

La licencia es Apache 2.0, heredada de los pesos originales, y el repositorio incluye código de carga personalizado (`d3_mlx.py`), configuración de decisión y checksums SHA-256 de todos los ficheros. La información disponible es limitada en cuanto a datos de entrenamiento, idiomas y benchmarks convencionales; esta ficha lo refleja explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `qwen3_5` según tags; detalles no disponibles) |
| Parametros totales | 26.085.330.160 (≈26,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX, cuantización afín con group size; derivada de una conversión previa a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (25 shards, layout MLX) + `readout.safetensors` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5` en los tags de Hugging Face. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se documenta si el modelo base incorpora innovaciones como atención lineal, decodificación especulativa o mezcla de expertos.

Lo que sí está documentado es el proceso de cuantización: los pesos 4 bits se obtuvieron a partir de una conversión previa a 8 bits del mismo autor (dequantize → requantize afín a 4 bits, manteniendo el mismo group size). No hubo reentrenamiento ni cambios de arquitectura. El repositorio incluye ficheros de "glue" para inferencia con cabezas de decisión (`d3_mlx.py`, `decision_config.json`, `joint_config.json`), lo que sugiere que el modelo base incorpora una o varias cabezas específicas para tareas de decisión estructurada. La interfaz pública `decide()` acepta un texto y un diccionario de preguntas tipadas, devolviendo respuestas estructuradas.

## Capacidades

- Toma de decisiones estructuradas sobre texto libre mediante la interfaz `decide()`, con cuatro tipos de salida documentados:
  - `noul`: respuesta booleana/sí-no (p. ej., "¿el cliente quiere un reembolso?").
  - `choice`: selección entre criterios con etiqueta y descripción (p. ej., asignar a un equipo).
  - `score`: puntuación ordinal sobre una lista de criterios (p. ej., severidad).
  - `box`: localización de un objeto descrito en texto, devolviendo coordenadas (detección grounded por lenguaje).
- Procesamiento de texto de tickets, incidencias y descripciones para clasificación y enrutamiento.
- Capacidad de grounding visual por descripción textual (tipo `box`), aunque no se documenta si el modelo procesa imágenes directamente o solo texto.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni generación de texto libre conversacional.
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Enrutamiento de tickets de soporte**: clasificar una incidencia entrante en equipos (facturación, envíos, técnico) usando `choice` con criterios etiquetados. El modelo devuelve la etiqueta y la decisión es directamente accionable en un pipeline de ticketing.
- **Detección de intención de reembolso**: aplicar `noul` sobre el texto del cliente para decidir si solicita reembolso, como paso previo a un flujo automatizado de atención al cliente.
- **Priorización de incidencias**: usar `score` con criterios ordinales (cosmético, molesto, bloqueante) para asignar severidad y ordenar la cola de trabajo de un equipo de soporte.
- **Grounding de objetos descritos en lenguaje natural**: emplear `box` para localizar un objeto descrito en una escena (p. ej., "la señal de stop detrás del banco"), útil en pipelines de anotación o verificación visual asistida.
- **Triaje en entornos con recursos limitados**: desplegar en un Mac mini M4 Pro con 48 GB para prototipado local sin GPU dedicada, gracias a los 15,79 GB de memoria pico y 7,54 s de carga medidos.
- **Evaluación de calidad de cuantización en producción**: usar las métricas publicadas (accuracy 84,4 %, PPL 2,075, KL 8-bit→4-bit media 2,19e-02) como referencia para decidir si la pérdida de calidad respecto a 8 bits es aceptable en un flujo concreto.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la evaluación propia del autor sobre un conjunto no especificado, comparando las versiones 8 bits y 4 bits (la versión bf16 original no fue medida). No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar.

| Version | Accuracy | noul | choice | score | PPL | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|
| 8 bits | 87,8 % | 95,0 % | 84,0 % | 80,0 % | 2,060 | 27,85 GB | 2461 ms |
| 4 bits | 84,4 % | 85,0 % | 84,0 % | 84,0 % | 2,075 | 14,87 GB | 2119 ms |

Divergencia de salida (KL sobre probabilidades de decisión, en nats):

| Par | Filas | Media | p95 | Máx |
|---|---|---|---|---|
| 8 bits → 4 bits | 100 | 2,19e-02 | 9,20e-02 | 2,05e-01 |
| original → 8 bits | — | no registrado | — | — |
| original → 4 bits | — | no registrado | — | — |

Mediciones en Mac mini M4 Pro 48 GB: carga 7,54 s, memoria residente pico 15,79 GB, latencia mediana de decisión 2119 ms, throughput sostenido 0,72 decisiones cortas/s.

## Requisitos de hardware

- **VRAM/memoria**: 15,79 GB de memoria residente pico medida en Mac mini M4 Pro 48 GB; el repo ocupa 14,87 GB en disco.
- **GPU recomendadas**: Apple Silicon con memoria unificada suficiente (el autor valida M4 Pro de 48 GB). No hay datos para GPU NVIDIA/AMD.
- **Consumer GPU**: no se documenta soporte en GPU de consumo tipo RTX 4090; el formato es MLX, específico de Apple Silicon.
- **Despliegue**: `mlx_lm` con carga personalizada vía `d3_mlx.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato MLX no es directamente compatible con ellos).
- **Latencia y throughput**: mediana de 2119 ms por decisión y 0,72 decisiones cortas/s sostenidas en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `sergolsub/mlx-d3-turbo-27B-4bit` | ≈26,1 B | no disponible | MLX 4 bits | Apache 2.0 | Conversión 4 bits; interfaz `decide()` |
| `sergolsub/d3-turbo-27B-MLX-8bit` | ≈26,1 B | no disponible | MLX 8 bits | Apache 2.0 | Misma base, mayor calidad (87,8 % accuracy), 27,85 GB |
| `vllm-sr/d3-turbo` (upstream) | ≈26,1 B | no disponible | bf16 | Apache 2.0 | Pesos originales; sin métricas publicadas en esta ficha |

No se dispone de información sobre otros modelos comparables de la misma categoría (toma de decisiones estructuradas) ni de sus métricas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinación no cuantificado; las métricas publicadas son de accuracy sobre un conjunto propio no descrito.
- No se especifican idiomas soportados; el uso en castellano no está validado.
- La ventana de contexto no está disponible, lo que impide planificar el tamaño máximo de entrada en producción.
- El modelo está diseñado para decisiones estructuradas, no para generación de texto libre ni conversación; usarlo fuera de ese dominio no está respaldado por la documentación.
- La licencia Apache 2.0 se hereda del upstream; ante conflicto, prevalece la del repositorio original `vllm-sr/d3-turbo`.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- La versión 4 bits pierde calidad respecto a 8 bits (accuracy 87,8 % → 84,4 %; `noul` 95,0 % → 85,0 %), con una KL media de 2,19e-02 nats frente a la versión 8 bits.
- No se registró la KL frente a los pesos bf16 originales, por lo que la pérdida total de calidad respecto al modelo base no está cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/mlx-d3-turbo-27B-4bit
- Modelo base (upstream): https://huggingface.co/vllm-sr/d3-turbo
- Conversión 8 bits del mismo autor: https://huggingface.co/sergolsub/d3-turbo-27B-MLX-8bit
