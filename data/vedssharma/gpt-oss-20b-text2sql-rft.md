# vedssharma/gpt-oss-20b-text2sql-rft

## Resumen

gpt-oss-20b-text2sql-rft es un ajuste fino supervisado del modelo abierto gpt-oss-20b de OpenAI, realizado por el autor vedssharma sobre la copia en BF16 de Unsloth. El modelo está especializado en una única tarea: la traducción de texto a SQL (text-to-SQL). Dado el esquema de una base de datos SQLite y una pregunta en lenguaje natural, genera una única consulta SQL como respuesta. Se desarrolló para la competición White Circle Halo, en la pista `ft-gpt-oss`.

La relevancia de este modelo radica en su metodología de entrenamiento: en lugar de aprendizaje por refuerzo (GRPO), que el autor probó sin éxito en tres ocasiones, se empleó muestreo por rechazo (rejection sampling) para generar datos de entrenamiento a partir de las propias respuestas correctas del modelo base. El resultado es una mejora medible en precisión de ejecución sobre preguntas retenidas de dominios no vistos durante el entrenamiento.

El modelo conserva la arquitectura y el tamaño del gpt-oss-20b original (20.914.757.184 parámetros según los pesos en safetensors), con licencia Apache-2.0 y pesos en BF16 (41,8 GB), a diferencia de la versión original que usa MXFP4. Está pensado exclusivamente para inglés y para la tarea text-to-SQL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (gpt-oss, familia gpt-oss de OpenAI); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 20.914.757.184 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos publicados en BF16; no se detallan otras cuantizaciones en la información disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un transformer de la familia gpt-oss de OpenAI, en la copia BF16 de Unsloth. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con la herramienta Halo 1.3.0. Los datos de entrenamiento provienen del dataset `vedssharma/halo-text2sql-rft`, compuesto por 7.323 conversaciones. Para 4.800 preguntas de las 19 plantillas más difíciles (de un total de 34), el modelo base muestreó 8 respuestas con esfuerzo de razonamiento bajo; se conservaron hasta 2 respuestas correctas por pregunta en las que el modelo falla a veces y 1 en las que siempre acierta. Este es el mecanismo de muestreo por rechazo que da nombre al modelo.

El entrenamiento se ejecutó en un nodo de 8 GPU B200 con paralelismo de expertos 8, FlashAttention 4, attention sinks activos y congelados, y pérdida calculada sobre el canal final (la SQL) usando el razonamiento como contexto. Se usó una tasa de aprendizaje de 2e-6 con decaimiento coseno, 10 pasos de calentamiento, 64 conversaciones por paso, una época (113 pasos) y semilla 42. El entrenamiento completo duró 380 segundos. El autor indica que el aprendizaje por refuerzo offline (GRPO) sobre las mismas muestras redujo la precisión en los tres intentos, motivo por el que se optó por el muestreo por rechazo. El checkpoint publicado es el paso 113 de 113, elegido antes de puntuar ningún checkpoint.

## Capacidades

- Generación de consultas SQL a partir de un esquema SQLite y una pregunta en lenguaje natural, devolviendo una única consulta.
- Razonamiento intermedio (modo thinking) con esfuerzo de razonamiento bajo, que es el régimen en el que fue entrenado y evaluado.
- Manejo de preguntas multi-paso (multi-step) sobre esquemas sintéticos, con mejora específica en ese subconjunto.
- Formato de prompt específico: el esquema en un bloque de código `sql`, seguido de la pregunta.
- Capacidad conversacional según los tags del modelo, aunque la evaluación se limita a text-to-SQL.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el modelo traduce preguntas de negocio en lenguaje natural a SQL ejecutable sobre esquemas SQLite, lo que permite a usuarios no técnicos consultar datos sin escribir SQL.
- Generación de SQL en herramientas de BI y analítica: integrado en un pipeline que recibe el esquema de la base de datos y la pregunta del analista, devuelve la consulta lista para ejecutar, reduciendo el tiempo de iteración.
- Automatización de informes periódicos: para preguntas recurrentes sobre métricas (variaciones interanuales, medias móviles, mejores elementos por grupo), el modelo genera las consultas que alimentan los informes, aunque el autor advierte de un descenso de precisión en algunas de estas plantillas.
- Evaluación y benchmarking de text-to-SQL: sirve como referencia de un ajuste fino por muestreo por rechazo sobre gpt-oss-20b, útil para comparar metodologías de entrenamiento en tareas de generación de SQL.
- Prototipado de interfaces de consulta en lenguaje natural: al ser un modelo de 20B con licencia Apache-2.0, se puede desplegar en infraestructura propia para validar productos de consulta conversacional sobre datos.
- Investigación en ajuste fino eficiente: el modelo documenta un entrenamiento de 380 segundos en 8 B200 con una receta reproducible (configuración y script incluidos en la submission), lo que lo convierte en un caso de estudio para experimentos de SFT de bajo coste.

## Benchmarks y rendimiento

Precisión de coincidencia de ejecución (execution-match) sobre 400 preguntas retenidas de 4 dominios no usados en entrenamiento (car_rental, events, real_estate, streaming), promediada sobre las semillas 0, 1 y 2:

| Métrica | Base (unsloth/gpt-oss-20b-BF16) | Este modelo |
|---|---|---|
| Precisión global | 87,33 % | 93,25 % |
| Semilla 0 / 1 / 2 | 87,25 / 88,75 / 86,0 | 94,0 / 92,25 / 93,5 |
| 296 preguntas difíciles (multi-paso) | 84,01 % | 91,67 % |
| Respuestas SQL que no ejecutan (de 1.200) | 79 | 36 |
| Tokens de finalización medios | 218,5 | 308,1 |

Ambos modelos se sirvieron con vLLM en la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` sobre una B200, plantilla de chat harmony, esfuerzo de razonamiento bajo, temperatura 1,0 y max_tokens 4096. Una segunda ejecución de la misma evaluación dio 85,42 % para el modelo base y 94,0 % para este, ya que el muestreo con semilla bajo batching concurrente no es bit-exacto. Tres plantillas de pregunta empeoraron: year_over_year_change (100 → 76,67), rolling_average (85,19 → 74,07) y best_in_each_group (96,67 → 86,67).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan 41,8 GB, por lo que se necesitan al menos 48 GB de VRAM para cargar el modelo sin cuantizar, más margen para el contexto y el KV cache.
- GPU recomendadas: el autor evaluó sobre una NVIDIA B200; para BF16 son adecuadas A100 80 GB, H100 80 GB o B200. En GPUs de consumo no cabe en BF16.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB o menos; requeriría cuantización a 4 u 8 bits, no documentada en la información disponible.
- Opciones de despliegue: el autor valida el servicio con vLLM dentro de la imagen de Halo; también es compatible con transformers (librería declarada). No se documentan opciones como llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (380 segundos) y los tokens medios de finalización (308,1), no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión text-to-SQL (400 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gpt-oss-20b-text2sql-rft) | 20,9B | no disponible | 93,25 % | Apache-2.0 | Hugging Face |
| unsloth/gpt-oss-20b-BF16 (base) | 20,9B | no disponible | 87,33 % | Apache-2.0 | Hugging Face |
| openai/gpt-oss-20b | 20,9B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación directa disponible es con su modelo base, que es el mismo gpt-oss-20b sin ajuste fino. No se han publicado en la información disponible comparaciones con otros modelos especializados en text-to-SQL.

## Limitaciones y advertencias

- Ámbito restringido a una única familia de tareas: esquemas SQLite sintéticos y 34 plantillas de pregunta. Los dominios de evaluación son nuevos, pero las formas de las preguntas no.
- Solo se midió con esfuerzo de razonamiento bajo; no hay datos sobre otros niveles de esfuerzo.
- No se realizó ninguna comprobación de capacidades generales fuera de text-to-SQL.
- Regresión en tres plantillas concretas: year_over_year_change, rolling_average y best_in_each_group pierden precisión respecto al modelo base.
- Los pesos son BF16 (41,8 GB) y no el MXFP4 de la versión original de OpenAI, lo que aumenta los requisitos de memoria.
- Riesgo de alucinación de columnas o tablas inexistentes: el 36 de 1.200 SQL generados no ejecutaron correctamente en la evaluación.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- El modelo solo se midió con el comando de evaluación de la submission (vLLM en la imagen de Halo); el comportamiento con otras configuraciones de servicio no está validado.
- Licencia Apache-2.0, que permite uso comercial, pero sin garantías del autor sobre el rendimiento en dominios distintos a los evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vedssharma/gpt-oss-20b-text2sql-rft
- Dataset de entrenamiento: https://huggingface.co/datasets/vedssharma/halo-text2sql-rft
- Modelo base (copia BF16 de Unsloth): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de Halo: https://github.com/whitecircle/halo
