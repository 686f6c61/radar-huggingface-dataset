# sakethwithanH/rl-sql-qwen3-1.7b-GGUF

## Resumen

`rl-sql-qwen3-1.7b-GGUF` es un ajuste fino de Qwen3-1.7B orientado a la generacion de consultas SQLite a partir de preguntas en ingles (text-to-SQL). Lo desarrolla el usuario de Hugging Face `sakethwithanH` y se distribuye en formato GGUF para inferencia en CPU o GPU de consumo. El entrenamiento combina un ajuste supervisado (SFT) sobre el conjunto de entrenamiento de Spider con una fase posterior de aprendizaje por refuerzo mediante GRPO, donde la recompensa se calcula ejecutando la consulta generada contra la base de datos real y comparando el resultado con la respuesta de referencia.

El modelo tiene 1.720.574.976 parametros (aproximadamente 1,7 mil millones) y hereda la arquitectura y la licencia Apache-2.0 de Qwen3-1.7B. Su relevancia practica radica en que demuestra que un modelo pequeno, entrenado en una unica GPU T4 gratuita con QLoRA y GRPO, puede superar el 70 % de exactitud de ejecucion en el conjunto de desarrollo de Spider, un resultado competitivo para su tamano en la tarea de traduccion de lenguaje natural a SQL.

La ficha se centra en la variante GGUF publicada, que segun la model card rinde algo por debajo de la version en 4 bits en GPU (67,7 % frente a 69,7 % en el subconjunto de 300 preguntas), pero permite ejecutarse en CPU a unos 3,9 segundos por pregunta con 4 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (~1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (el archivo evaluado es Q4_K_M; no se detallan otras variantes) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se ajusta en dos fases. La primera es un SFT con QLoRA (base cuantizada a 4 bits, LoRA con r=16, alpha=32 y todas las capas lineales) usando Unsloth sobre una GPU Kaggle T4. Se entrena durante 1 epoca con los 8.656 ejemplos utilizables del conjunto de entrenamiento de Spider y una tasa de aprendizaje de 2e-4.

La segunda fase aplica GRPO con TRL: 8 respuestas por pregunta, una recompensa compuesta de 0,2 por formato valido, 0,2 por ejecucion correcta de la consulta y 1,0 si el resultado coincide con la clave de respuesta. Se filtra por dificultad conservando preguntas que el modelo SFT resuelve entre 1 y 3 veces de cada 4 (838 de 2.000), y se realizan 200 pasos con 4 preguntas por paso, tasa de aprendizaje 5e-6, sin penalizacion KL y un maximo de 128 tokens nuevos. La innovacion principal es el uso de recompensas basadas en ejecucion real contra la base de datos, sin modelo de recompensa ni etiquetas de preferencia humana.

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en ingles y un esquema de base de datos.
- Salida estructurada en formato de llamada a herramienta JSON: `{"tool": "final_answer", "args": {"sql": "SELECT ..."}}`.
- Razonamiento de un solo turno: produce una consulta a partir del esquema sin explorar la base de datos ni corregir errores propios.
- Soporte de plantilla de chat Qwen3 con `enable_thinking=False` para el prompt esperado.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No se documentan capacidades de vision, audio, agentes multi-paso ni tool calling generico fuera del formato JSON de respuesta.

## Casos de uso

- Asistente de consultas sobre bases de datos SQLite: el modelo recibe el esquema y una pregunta en ingles y devuelve una consulta ejecutable, util para interfaces de exploracion de datos en aplicaciones internas.
- Generacion de SQL en pipelines de analitica: puede integrarse como paso previo a la ejecucion de consultas en cuadros de mando o informes automatizados donde el esquema es estable y de complejidad moderada.
- Prototipado de interfaces de lenguaje natural sobre datos: permite anadir una capa text-to-SQL a herramientas de BI o notebooks sin depender de APIs externas, gracias a su tamano reducido y formato GGUF.
- Evaluacion y educacion en SQL: sirve para generar consultas de referencia o comparar la salida del modelo con la de un estudiante en entornos de aprendizaje.
- Pruebas de investigacion en RL para text-to-SQL: el modelo y su receta (SFT + GRPO con recompensa de ejecucion) son un punto de partida reproducible para experimentar con tecnicas de refuerzo en tareas verificables.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU a unos 3,9 segundos por pregunta con 4 hilos, es viable en portatiles o servidores sin GPU para cargas de baja concurrencia.
- Generacion de consultas en herramientas de desarrollo: puede actuar como asistente local que traduce preguntas de negocio a SQL durante sesiones de analisis de datos.

## Benchmarks y rendimiento

Resultados en el conjunto de desarrollo de Spider (bases de datos no vistas en entrenamiento, decodificacion greedy):

| Modelo | Exactitud de ejecucion | Consultas que se ejecutan |
|---|---|---|
| Qwen3-1.7B + SFT (8.656 preguntas, 1 epoca) | 69,3 % | 91,0 % |
| + GRPO (200 pasos), este modelo | 71,3 % | 92,9 % |

Conjunto completo de desarrollo: 1.032 de 1.034 preguntas (2 quedan fuera por superar el limite de 10.000 filas del evaluador), en GPU con 4 bits. Frente al SFT, GRPO corrige 41 respuestas y rompe 20 (prueba de McNemar exacta, p = 0,010).

Subconjunto de 300 preguntas (`eval_300`):

| Modelo | Exactitud de ejecucion | Formato estricto | Consultas que se ejecutan |
|---|---|---|---|
| Qwen3-1.7B sin entrenar | 54,7 % | 90,3 % | 86,7 % |
| + SFT | 68,0 % | 99,7 % | 88,3 % |
| + SFT + GRPO, GPU 4 bits | 69,7 % | 100,0 % | 93,7 % |
| Este archivo: Qwen3-1.7B.Q4_K_M.gguf, CPU | 67,7 % | 99,7 % | 91,3 % |

Velocidad en CPU durante la evaluacion del GGUF: 3,9 segundos por pregunta con 4 hilos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1,7 B de parametros, la cuantizacion Q4_K_M ocupa del orden de 1 GB de pesos, por lo que cabe en GPUs de consumo con 4 GB o mas.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es suficiente; el entrenamiento se realizo en una T4 de Kaggle con QLoRA a 4 bits.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB de VRAM o mas, y tambien en CPU.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; el modelo base tambien puede servirse con vLLM o TGI si se dispone de los pesos en safetensors (no incluidos en este repo).
- Latencia y throughput estimados: 3,9 segundos por pregunta en CPU con 4 hilos (dato medido en la evaluacion del archivo Q4_K_M); no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rl-sql-qwen3-1.7b-GGUF | 1,7 B | no disponible | 71,3 % (GPU 4 bits) / 67,7 % (GGUF CPU, eval_300) | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3-1.7B + SFT (mismo autor, sin GRPO) | 1,7 B | no disponible | 69,3 % | Apache-2.0 | no publicado como archivo independiente en la informacion disponible |
| Qwen3-1.7B sin entrenar | 1,7 B | no disponible | 54,7 % (eval_300) | Apache-2.0 | Hugging Face (Qwen/Qwen3-1.7B) |

No se dispone de datos de otros modelos text-to-SQL comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Monoturno: genera una unica consulta a partir del esquema; no explora la base de datos ni corrige sus propios errores.
- Evaluado solo en Spider, con esquemas SQLite simples; las bases de datos reales de empresa son mas grandes y desordenadas.
- La mejora de GRPO sobre SFT es modesta (+2,0 puntos en desarrollo); su efecto mas claro es la reduccion de errores SQL (de 90 a 72 en desarrollo).
- Algunas claves de respuesta del entrenamiento de Spider son incorrectas (hay una auditoria manual en curso en el repositorio), lo que anade ruido a la recompensa.
- El rendimiento en la variante GGUF en CPU es inferior al de la version en 4 bits en GPU (67,7 % frente a 69,7 % en `eval_300`).
- Idioma limitado al ingles; no se garantiza el comportamiento con preguntas en otros idiomas.
- Licencia Apache-2.0 en los pesos, pero los datos de entrenamiento (Spider) estan bajo CC BY-SA 4.0, lo que conviene revisar si se redistribuye el modelo o sus derivados.
- Riesgo de alucinacion en nombres de columnas o tablas cuando el esquema es ambiguo o incompleto; el formato JSON de salida reduce pero no elimina este riesgo.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de esquemas muy extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sakethwithanH/rl-sql-qwen3-1.7b-GGUF
- Repositorio de codigo, datos y logs de entrenamiento: https://github.com/sakethwithanh/RL-SQL-AGENT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Conjunto de datos Spider: https://huggingface.co/datasets/xlangai/spider
