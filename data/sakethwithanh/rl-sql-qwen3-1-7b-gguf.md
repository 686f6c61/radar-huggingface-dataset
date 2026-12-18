# sakethwithanH/rl-sql-qwen3-1.7b-GGUF

## Resumen

`rl-sql-qwen3-1.7b-GGUF` es un ajuste fino de Qwen3-1.7B orientado a text-to-SQL, publicado por el usuario sakethwithanH en formato GGUF. El modelo convierte preguntas en lenguaje natural (en inglés) en consultas SQLite válidas a partir del esquema de la base de datos, y está pensado para ejecutarse en entornos con recursos limitados, incluidos CPU.

El entrenamiento combina SFT sobre el conjunto de entrenamiento de Spider (8.656 ejemplos) con una fase posterior de GRPO (Group Relative Policy Optimization) con recompensas basadas en ejecución real de las consultas contra la base de datos, sin modelo de recompensa ni etiquetas de preferencia humana. Sobre el conjunto de desarrollo de Spider alcanza un 71,3 % de exactitud de ejecución, frente al 69,3 % del modelo solo con SFT.

Su relevancia radica en que demuestra que un modelo de 1,7 mil millones de parámetros, entrenado con QLoRA en una única GPU T4 gratuita de Kaggle, puede competir en una tarea estructurada concreta y distribuirse en cuantizaciones que caben en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (~1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el archivo evaluado es Q4_K_M; el repositorio incluye otras cuantizaciones GGUF) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 2,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only con atención causal estándar. El ajuste se realizó con QLoRA: base cuantizada a 4 bits, LoRA con r=16, alpha=32 sobre todas las capas lineales, usando Unsloth en una única GPU T4 de Kaggle.

El proceso tiene dos fases. Primero, SFT sobre los 8.656 ejemplos utilizables del conjunto de entrenamiento de Spider, 1 época y tasa de aprendizaje 2e-4. Después, GRPO con TRL: 8 respuestas por pregunta, recompensa compuesta de 0,2 por formato válido, 0,2 por ejecución correcta de la consulta y 1,0 por coincidencia del resultado con la respuesta de referencia; filtro de dificultad que conserva preguntas que el modelo SFT resuelve entre 1 y 3 veces de cada 4 (838 de 2.000); 200 pasos con 4 preguntas por paso, tasa 5e-6, sin penalización KL y máximo de 128 tokens nuevos.

La innovación principal es el uso de recompensas basadas en ejecución real contra la base de datos en lugar de un modelo de recompensa aprendido, lo que reduce errores de sintaxis y de ejecución SQL (de 90 a 72 consultas fallidas en el conjunto de desarrollo).

## Capacidades

- Generación de consultas SQLite a partir de una pregunta en inglés y un esquema de base de datos.
- Salida estructurada en un único tool call JSON con la forma `{"tool": "final_answer", "args": {"sql": "SELECT ..."}}`.
- Formato estricto de respuesta: 100 % en el subconjunto de evaluación de 300 preguntas tras el ajuste.
- Razonamiento de un solo turno: no explora la base de datos ni corrige sus propios errores.
- No dispone de modo de pensamiento activado: el chat template de Qwen3 se aplica con `enable_thinking=False`.
- Sin capacidades de visión, audio ni multilingüismo más allá del inglés.
- No soporta tool calling genérico ni agentes multi-paso; el único "tool" es la respuesta final con SQL.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el modelo recibe el esquema y una pregunta en inglés y devuelve una consulta SQLite ejecutable, útil para interfaces de autoservicio de datos donde el usuario no escribe SQL.
- Generación de consultas en pipelines de análisis: integrado como paso previo a la ejecución en un motor SQLite, permite automatizar extracciones repetitivas sobre conjuntos de datos pequeños o medianos.
- Prototipado de herramientas de BI conversacional: al caber en CPU (3,9 s por pregunta con 4 hilos en la exportación Q4_K_M), sirve para demos y entornos de desarrollo sin GPU.
- Educación y formación en SQL: el modelo produce consultas con formato consistente y puede usarse para generar ejemplos o comparar soluciones propuestas por estudiantes.
- Evaluación de técnicas de RL para código: el repositorio asociado incluye el pipeline completo de datos, entrenamiento y evaluación, por lo que es un caso de referencia para investigar GRPO con recompensas de ejecución.
- Automatización de tareas de extracción sobre esquemas Spider o similares: útil en entornos de investigación que ya trabajan con el conjunto Spider y necesitan un baseline ligero.
- Filtrado y enriquecimiento de datos tabulares: para preguntas simples sobre tablas pequeñas, la consulta generada puede ejecutarse directamente y devolver el resultado sin intervención humana.

## Benchmarks y rendimiento

Conjunto de desarrollo completo de Spider (1.032 de 1.034 preguntas; 2 exceden el límite de 10.000 filas del evaluador), GPU con cuantización de 4 bits, decodificación greedy:

| Modelo | Exactitud de ejecución | Consultas SQL ejecutadas |
|---|---|---|
| Qwen3-1.7B + SFT (8.656 preguntas, 1 época) | 69,3 % | 91,0 % |
| + GRPO (200 pasos), este modelo | 71,3 % | 92,9 % |

Comparación GRPO frente a SFT sobre las mismas 1.032 preguntas: 41 corregidas, 20 rotas (McNemar exacto, p = 0,010).

Subconjunto de 300 preguntas (`eval_300`):

| Modelo | Exactitud de ejecución | Formato estricto | Consultas SQL ejecutadas |
|---|---|---|---|
| Qwen3-1.7B sin entrenar | 54,7 % | 90,3 % | 86,7 % |
| + SFT sobre todo el entrenamiento | 68,0 % | 100,0 % | 92,0 % |
| + SFT + GRPO, GPU 4 bits | 69,7 % | 100,0 % | 93,7 % |
| Este archivo: Qwen3-1.7B.Q4_K_M.gguf, CPU | 67,7 % | 99,7 % | 91,3 % |

Velocidad en CPU durante la exportación: 3,9 s por pregunta con 4 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1-1,3 GB en Q4_K_M (1,7 B de parámetros a ~4 bits más overhead); el repositorio completo ocupa 2,9 GB por incluir varias cuantizaciones.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; en GPU de gama alta el modelo queda limitado por latencia más que por memoria.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con al menos 4 GB.
- Ejecución en CPU: viable; el autor reporta 3,9 s por pregunta con 4 hilos usando Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia estándar.
- Throughput y latencia: no se han publicado mediciones de tokens por segundo; solo el dato de 3,9 s por pregunta en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud en Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rl-sql-qwen3-1.7b (este) | 1,7 B | no disponible | 71,3 % (ejecución) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-1.7B + SFT (mismo pipeline) | 1,7 B | no disponible | 69,3 % (ejecución) | Apache-2.0 | no publicado como checkpoint separado |
| Qwen3-1.7B base | 1,7 B | no disponible | 54,7 % en `eval_300` (ejecución) | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos text-to-SQL comparables en la información proporcionada.

## Limitaciones y advertencias

- Un solo turno: genera una consulta a partir del esquema y no explora la base de datos ni corrige sus propios errores.
- Evaluado únicamente en Spider, con esquemas SQLite simples; las bases de datos reales de empresa son más grandes y desordenadas.
- La ganancia de GRPO sobre SFT es modesta (+2,0 puntos en desarrollo); su efecto más claro es la reducción de errores SQL (de 90 a 72 en desarrollo).
- Algunas respuestas de referencia del conjunto de entrenamiento de Spider parecen incorrectas (detectadas por acuerdo entre tres modelos, sin verificación humana), lo que introduce ruido en la recompensa.
- Solo inglés: las preguntas en otros idiomas no están soportadas.
- El formato de prompt es específico: requiere el system prompt y el mensaje de usuario construidos por `sqlagent.prompts.build_messages` y el chat template de Qwen3 con `enable_thinking=False`; usar otro formato degrada el rendimiento.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento (Spider) están bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-al-igual sobre derivados del conjunto de datos.
- El modelo no es un agente: no ejecuta las consultas ni interpreta resultados; el llamador debe encargarse de la ejecución y del manejo de errores.

## Enlaces

- Hugging Face: https://huggingface.co/sakethwithanH/rl-sql-qwen3-1.7b-GGUF
- Repositorio de código y pipeline: https://github.com/sakethwithanh/RL-SQL-AGENT
- Informe técnico (PDF): https://github.com/sakethwithanh/RL-SQL-AGENT/blob/main/report/rl-sql-report.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Conjunto de datos Spider: https://huggingface.co/datasets/xlangai/spider
