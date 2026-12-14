# Usmish/ministral3-8b-sqlforge

## Resumen

SQLForge 8B es un ajuste fino del modelo Ministral 3 8B Instruct de Mistral AI, desarrollado por el usuario Usmish para la competición White Circle Halo (pista ft-mistral). El modelo está especializado en text-to-SQL sobre SQLite: recibe un esquema de base de datos y una pregunta en inglés, y devuelve una única consulta SQLite lista para ejecutar. Se distribuye con licencia Apache 2.0 y está pensado exclusivamente para inglés.

La relevancia del modelo reside en su metodología de entrenamiento: todas las respuestas de entrenamiento fueron verificadas ejecutándolas contra la base de datos y comparando las filas devueltas con las de la consulta de referencia. Esto elimina de forma implícita la mayor parte de las respuestas incorrectas del conjunto de datos, algo poco habitual en ajustes finos de text-to-SQL. El modelo parte de la arquitectura multimodelo de Ministral 3 (image-text-to-text) con aproximadamente 8.900 millones de parámetros, aunque el ajuste solo afecta a la torre de lenguaje.

El resultado es una mejora sustancial frente al modelo base en tareas de generación de SQL: pasa de 72-75% a 96-97% en el conjunto de evaluación propio, de 65,0% a 80,9% en Spider dev y de 9,4% a 13,0% en BIRD Mini-Dev. El coste de esta especialización es una ligera degradación en capacidades generales (MMLU baja de 71,2 a 69,6) y una restricción clara al dialecto SQLite y a una sola pregunta por turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral 3), ajuste LoRA solo en la torre de lenguaje |
| Parametros totales | 8.918.026.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral 3 de Ministral 3 8B Instruct, un transformer multimodal con torre de visión y torre de lenguaje. El ajuste fino se realizó con LoRA de rango 32 aplicado únicamente al modelo de lenguaje; la torre de visión permanece sin cambios. El entrenamiento utilizó la herramienta Halo 1.3.0 con SFT y GRPO offline, fusionando el adaptador tras cada ronda.

El proceso de entrenamiento se estructuró en varias fases: dos rondas de rejection-sampling fine-tuning sobre el conjunto SQLForge (respuestas propias ejecutadas y correctas); una fase de GRPO offline con recompensa de ejecución sobre grupos muestreados del modelo actual; cinco rondas de destilación dirigida sobre preguntas de Spider-train y BIRD-train que el modelo resolvía como máximo 4 veces de 8, usando como profesores a OmniSQL-32B, Qwen2.5-Coder-32B, Mistral Medium y Large, GLM-5.3, DeepSeek-V4-Flash y DeepSeek-V4-Pro, conservando solo las respuestas que devolvían las filas de referencia; y una ronda final de autocorrección en la que cada respuesta fallida o vacía recibía un intento de reparación con el error o resultado vacío de la base de datos. La innovación clave es que la referencia SQL nunca se usa como objetivo: las respuestas se conservan por las filas que devuelven, lo que filtra la mayoría de respuestas incorrectas.

## Capacidades

- Generación de consultas SQLite a partir de un esquema y una pregunta en inglés, devueltas en un bloque de código SQL.
- Especialización en text-to-SQL con verificación por ejecución: entrenado para producir consultas que se ejecutan correctamente y devuelven las filas esperadas.
- Manejo de esquemas con valores codificados (estilo BIRD): la model card recomienda añadir filas de ejemplo por tabla como comentario SQL y colocar pistas tras la pregunta con el prefijo `Hint:`.
- Autocorrección: entrenado con un turno de reparación ante errores de ejecución o resultados vacíos.
- Capacidades generales de lenguaje heredadas del modelo base (MMLU 69,6), aunque degradadas respecto al original.
- Soporte de conversación multi-turno y plantilla de chat de Mistral.
- Capacidad multimodal heredada de la arquitectura (image-text-to-text), aunque el ajuste no modifica la torre de visión y la model card no documenta uso de imágenes.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistentes de analítica self-service: el modelo traduce preguntas de negocio en inglés a consultas SQLite ejecutables sobre esquemas conocidos, con una tasa de acierto por ejecución del 96-97% en el dominio de entrenamiento, lo que permite integrarlo en interfaces de consulta para usuarios no técnicos.
- Generación de SQL en pipelines de datos: dado que el modelo devuelve una única consulta por turno y en formato de bloque de código, es adecuado para insertarse en flujos automatizados de transformación o extracción de datos sobre SQLite.
- Educación y formación en SQL: el modelo puede generar consultas de referencia a partir de enunciados en inglés, útil para crear ejercicios o comparar soluciones de estudiantes.
- Migración y prototipado de consultas: a partir de un esquema DDL, el modelo produce consultas para validar rápidamente hipótesis sobre una base de datos SQLite antes de escribir código de producción.
- Evaluación de esquemas y datos: con la técnica de añadir filas de ejemplo como comentarios SQL, el modelo puede resolver preguntas que dependen de valores codificados, útil en tareas de auditoría o exploración de datos.
- Agentes de bases de datos ligeras: por su tamaño de 8B y licencia Apache 2.0, puede desplegarse en entornos con recursos moderados como motor de generación de consultas dentro de un agente mayor, siempre que el dialecto sea SQLite.
- Generación de consultas para competiciones y benchmarks: su rendimiento en Spider dev (80,9%) y Spider-Syn (69,3%) lo hace útil como baseline especializado en entornos de evaluación text-to-SQL.

## Benchmarks y rendimiento

Decodificación greedy con Hugging Face transformers, evaluada ejecutando la consulta y comparando filas con la consulta de referencia.

| Test | Ministral 3 8B (base) | SQLForge 8B |
|---|---|---|
| SQLForge, seeds 0 / 1 / 2 (800 preguntas cada una) | 72,6 / 74,4 / 72,6 | 96,3 / 96,0 / 95,8 |
| SQLForge, seeds frescos 9001 / 9002 / 9003 | 73,8 / 75,1 / 73,0 | 97,4 / 97,3 / 95,9 |
| SQLForge, dominios nunca entrenados (720 preguntas, seeds frescos) | 72,4 | 96,3 |
| SQLForge, tipos de pregunta excluidos del entrenamiento (seeds 0-2 agrupados, 458 preguntas) | 52,6 | 81,0 |
| SQLForge, tipos excluidos en dominios excluidos (119 preguntas, seeds frescos) | 52,1 | 85,7 |
| Spider dev (1.034) | 65,0 | 80,9 |
| Spider-Syn (1.034) | 54,3 | 69,3 |
| Spider-Realistic (508) | 62,6 | 74,0 |
| BIRD Mini-Dev (500) | 9,4 | 13,0 |
| MMLU (1.000 preguntas) | 71,2 | 69,6 |

Intervalos de confianza bootstrap pareados al 95%: SQLForge +22,9 [+21,2, +24,6] en seeds frescos, Spider +16,0 [+13,4, +18,6], BIRD +3,6 [+0,8, +6,4]. Al remuestrear bases de datos completas, los tres intervalos se mantienen por encima de cero.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en bfloat16 ocupan aproximadamente 17,8 GB (8.918 millones de parámetros), por lo que se necesitan al menos 20-24 GB de VRAM para cargar el modelo con margen para el contexto y la caché KV.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) o RTX 4090 (24 GB) para bfloat16. En GPUs consumer de 24 GB como la RTX 4090 el modelo cabe en bfloat16, aunque con contexto limitado.
- Cuantización: no se documentan tipos de cuantización en la información disponible; el repositorio ocupa 53,5 GB, lo que sugiere pesos en varios formatos o precisión mixta, pero no se confirma.
- Opciones de despliegue: la model card usa `transformers` con `AutoModelForImageTextToText` y `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Spider dev | BIRD Mini-Dev | Licencia |
|---|---|---|---|---|---|
| SQLForge 8B | 8,9B | No disponible | 80,9 | 13,0 | Apache 2.0 |
| Ministral 3 8B Instruct (base) | 8,9B | No disponible | 65,0 | 9,4 | Apache 2.0 |
| OmniSQL-32B (profesor en destilación) | 32B | No disponible | No disponible | No disponible | No disponible |
| Qwen2.5-Coder-32B (profesor en destilación) | 32B | No disponible | No disponible | No disponible | No disponible |

Los modelos OmniSQL-32B y Qwen2.5-Coder-32B se citan como profesores en el proceso de destilación, pero no se aportan sus resultados en los benchmarks de la model card. No se dispone de datos de otros modelos comparables de 8B especializados en text-to-SQL en la información proporcionada.

## Limitaciones y advertencias

- Solo SQLite: el modelo no está entrenado para otros dialectos SQL (PostgreSQL, MySQL, T-SQL) y su uso fuera de SQLite no está validado.
- Una pregunta por turno: no está diseñado para conversaciones multi-turno complejas ni para descomponer preguntas en varias consultas.
- Las preguntas estilo BIRD que dependen de códigos y valores almacenados siguen siendo difíciles; el rendimiento en BIRD Mini-Dev es solo del 13,0%.
- Los tipos de pregunta excluidos del entrenamiento rinden unos 18 puntos por debajo de los entrenados (81 frente a 99,5), lo que indica poca generalización a patrones de consulta no vistos.
- Solo inglés: no se documenta soporte de otros idiomas.
- Riesgo de alucinación en esquemas desconocidos: aunque el entrenamiento filtra por ejecución, el modelo puede generar consultas sintácticamente válidas pero semánticamente incorrectas en esquemas muy distintos a los de entrenamiento.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar el modelo base, puede arrastrar los sesgos de Ministral 3.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantías sobre el rendimiento en producción.
- El repositorio tiene 142 descargas y 0 likes, lo que indica poca validación comunitaria.
- La fecha de creación (2026-12-08) y los modelos profesores citados (GLM-5.3, DeepSeek-V4) no son verificables en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Usmish/ministral3-8b-sqlforge)
- [Dataset de entrenamiento Usmish/sqlforge-final-train](https://huggingface.co/datasets/Usmish/sqlforge-final-train)
- [Modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16)
- [Herramienta Halo](https://github.com/whitecircle/halo)
- Competición White Circle Halo: referencia mencionada en la model card, sin URL directa disponible.
