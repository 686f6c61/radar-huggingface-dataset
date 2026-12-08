# sergolsub/valen-decision-1.5-27B-MLX-8bit

## Resumen

Valen-Decision-1.5-27B es un modelo de decisión estructurada construido sobre una arquitectura Qwen3.5 (tag `qwen3_5`), desarrollado por el equipo Valen-Team. A diferencia de un LLM generativo convencional, el modelo está diseñado para responder a preguntas de decisión cerradas mediante cabezas específicas: preguntas de tipo noul (sí/no), choice (selección entre criterios), score (puntuación ordinal) y box (localización de objetos con IoU). El repositorio aquí descrito es una conversión a 8 bits en formato MLX, realizada por el usuario sergolsub, para su ejecución en Apple Silicon mediante `mlx_lm`.

El modelo cuenta con 26.085.330.160 parámetros (~26,1 mil millones) y se distribuye bajo licencia Apache 2.0, heredada de los pesos originales en bf16 de Valen-Team. La conversión no implica reentrenamiento ni cambios de arquitectura: únicamente cuantiza a 8 bits el modelo original. El repositorio incluye además ficheros auxiliares para la inferencia de las cabezas de decisión (`decision_config.json`, `joint_config.json`, `heads.safetensors`) y scripts de glue en Python (`valen_mlx.py`, `d3_mlx.py`).

Su relevancia actual radica en que permite ejecutar un modelo de 27B con capacidades de grounding visual y decisión estructurada en hardware de consumo Apple (probado en un Mac mini M4 Pro de 48 GB), con un pico de memoria residente de 17,12 GB y una latencia mediana de decisión de 2174 ms. Es una pieza poco habitual: un modelo orientado a la toma de decisiones y no a la generación libre de texto, empaquetado para el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (tag `qwen3_5`), con cabezas de decisión adicionales (noul, choice, score, box) |
| Parametros totales | 26.085.330.160 (~26,1 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una version 4 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX), 11 shards + `heads.safetensors` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Qwen3.5, según el tag del repositorio. Sobre el tronco del modelo se añaden cabezas de decisión especializadas que permiten responder a cuatro tipos de tarea: `noul` (pregunta binaria sí/no), `choice` (elección entre un conjunto de criterios con descripciones), `score` (puntuación ordinal sobre una lista de niveles) y `box` (localización de un objeto devolviendo una caja con métrica IoU). El repositorio incluye `heads.safetensors` (56 MB) con los pesos de estas cabezas, así como `decision_config.json` y `joint_config.json` para su configuración.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La conversión a 8 bits realizada por sergolsub no introduce reentrenamiento ni cambios arquitectónicos; únicamente cuantiza los pesos. El autor publica una auditoría de cuantización a nivel de tensor (`kl_audit.json`): 1234 tensores comparados, KL medio de 2,39e-04 y máximo de 5,84e-03, siendo la peor capa `language_model.model.layers.0.linear_attn.in_proj_b.weight`. La evaluación funcional tras cuantizar reporta una precisión del 88,9 %, con 92,5 % en noul, 88,0 % en choice, 84,0 % en score y una perplejidad de calibración de 1,798. En la tarea de grounding, el IoU medio es 0,8207 (frente a 0,8314 del original en torch bf16) y el mínimo IoU respecto a torch es 0,9148.

## Capacidades

- Decisión binaria (noul): responder preguntas de sí/no con instrucciones en lenguaje natural.
- Selección entre criterios (choice): elegir una opción de un conjunto definido con descripciones, útil para enrutamiento o clasificación.
- Puntuación ordinal (score): asignar un nivel de una escala definida (por ejemplo, severidad de una incidencia).
- Grounding visual / localización (box): devolver cajas delimitadoras con métrica IoU para objetos descritos en texto.
- Inferencia estructurada por tarea: cada pregunta se plantea como un objeto independiente con su tipo e instrucciones.
- Ejecución nativa en Apple Silicon mediante MLX (`mlx_lm`), con un cargador propio (`valen_mlx.py`).
- No se documentan capacidades de generación libre de texto, tool calling, agentes multi-paso ni soporte multilingüe explícito en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: usar el tipo `choice` con criterios como billing/shipping para clasificar automáticamente incidencias entrantes según su equipo responsable, tal como muestra el ejemplo de la model card.
- Detección de intención de reembolso: emplear `noul` para determinar si el cliente solicita un reembolso a partir del texto del mensaje, integrándolo en un pipeline de atención al cliente.
- Triaje de severidad: usar `score` con niveles como cosmetic/annoying/blocks para priorizar incidencias técnicas en un sistema de gestión de errores.
- Grounding en imágenes para control de calidad: emplear `box` para localizar objetos concretos (por ejemplo, señales o componentes) en imágenes industriales o de inspección.
- Moderación y clasificación de contenido: combinar `noul` y `choice` para decidir si un contenido cumple políticas y a qué categoría pertenece.
- Automatización de decisiones en flujos de negocio: usar el modelo como clasificador determinista en pipelines donde se requiere una salida estructurada (sí/no, categoría, nivel, caja) en lugar de texto libre.
- Prototipado local en Mac: desplegar el modelo en un Mac mini M4 Pro para experimentar con decisiones estructuradas sin depender de GPU dedicada, gracias a los 17,12 GB de pico de memoria y los 2174 ms de latencia mediana.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a su propia evaluación, no a benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks estándar en la información disponible.

| Metrica | 8-bit | 4-bit |
|---|---|---|
| Accuracy | 88,9 % | 87,8 % |
| noul | 92,5 % | 92,5 % |
| choice | 88,0 % | 88,0 % |
| score | 84,0 % | 80,0 % |
| PPL (calibracion) | 1,798 | 1,806 |
| Tamano en disco | 28,15 GB | 15,34 GB |
| Latencia mediana | 2174 ms | 2160 ms |

| Metrica de grounding | Valor |
|---|---|
| IoU medio (cabeza box) | 0,8207 |
| Hits a IoU >= 0,5 | 4/4 |
| IoU medio original torch bf16 | 0,8314 |
| Minimo IoU vs torch | 0,9148 |

| Par de cuantizacion (KL de salida) | Filas | Media | p95 | Max |
|---|---|---|---|---|
| 8-bit → 4-bit | 100 | 8,55e-03 | 4,65e-02 | 7,11e-02 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 17,12 GB en MLX 8-bit (medido en Mac mini M4 Pro de 48 GB); el repo ocupa 28,15 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (probado en M4 Pro de 48 GB). No hay datos de ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta con al menos ~20 GB de memoria unificada disponibles; no se documenta su ejecución en GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx_lm` con el cargador propio `valen_mlx.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: carga en 7,77 s; latencia mediana de decisión de 2174 ms; 0,52 decisiones cortas por segundo sostenidas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (decisión estructurada con cabezas de grounding) en la documentación proporcionada. La única comparación disponible es entre las propias versiones del modelo:

| Version | Precision | PPL | Disco | Latencia mediana |
|---|---|---|---|---|
| Original bf16 (upstream) | no medida | no medida | no medida | no medida |
| MLX 8-bit | 88,9 % | 1,798 | 28,15 GB | 2174 ms |
| MLX 4-bit | 87,8 % | 1,806 | 15,34 GB | 2160 ms |

## Limitaciones y advertencias

- Modelo especializado en decisiones estructuradas: no está pensado para generación libre de texto ni para tareas generales de razonamiento abierto.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado explícitamente; al tratarse de un modelo de decisión, el riesgo se manifiesta como clasificaciones erróneas más que como texto inventado.
- Contexto e idiomas: no se especifica la longitud de contexto ni los idiomas soportados; los ejemplos de la model card están en inglés.
- Licencia: Apache 2.0, heredada del modelo original; en caso de conflicto prevalece la licencia del repositorio upstream.
- La cuantización a 8 bits introduce una degradación medible (KL medio 2,39e-04 por tensor, precisión 88,9 % frente a un original no medido en la eval del autor).
- Requiere el cargador propio (`valen_mlx.py`) y no es compatible directamente con stacks estándar de inferencia (vLLM, llama.cpp, TGI).
- Solo se ha validado en Apple Silicon; no hay datos de rendimiento en GPUs NVIDIA.

## Enlaces

- Repositorio Hugging Face (8-bit MLX): https://huggingface.co/sergolsub/valen-decision-1.5-27B-MLX-8bit
- Modelo base original: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Version 4-bit MLX del mismo autor: https://huggingface.co/sergolsub/valen-decision-1.5-27B-MLX-4bit
