# richardras/qwen3-8b-text-to-sql-think

## Resumen

Qwen3-8b-text-to-sql-think es un ajuste fino del modelo Qwen/Qwen3-8B orientado a la generacion de consultas SQLite a partir de un esquema de base de datos y una pregunta en lenguaje natural. Lo publica el usuario richardras en Hugging Face bajo licencia Apache 2.0. El modelo parte de los pesos completos de Qwen3-8B (8.190.735.360 parametros) y aplica encima un adaptador LoRA fusionado en precision bf16.

El ajuste se realizo sobre 10.000 filas del dataset gretelai/synthetic_text_to_sql, filtrando aquellas cuyo SQL es ejecutable en SQLite. De esas filas, 3.000 incorporan una traza de razonamiento cerrada generada por el modelo base con el modo thinking activado, conservada solo cuando la consulta devolvia las filas correctas. El resto responde tras el bloque think vacio que la plantilla escribe cuando el razonamiento esta desactivado, de modo que el modelo funciona tanto con thinking on como con thinking off.

Es relevante para quienes necesitan un generador de SQL local, sin dependencia de APIs externas, con un formato de salida estricto (una unica consulta, sin texto adicional) y con la posibilidad de inspeccionar el razonamiento intermedio. El contexto heredado de Qwen3-8B es de 32.768 tokens nativos, ampliable a 131.072 mediante YaRN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos (131.072 con YaRN, segun Qwen3-8B) |
| Tipos de cuantizacion | no disponible en el repo (pesos en bf16); compatible con cuantizacion GGUF/AWQ derivada |
| Idiomas soportados | no disponible (el modelo base Qwen3-8B es multilingue; el ajuste se entreno solo con datos en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), mas adaptador LoRA en `lora-adapter/` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3, con 8.190 millones de parametros. Sobre el modelo base se entreno un adaptador LoRA con rango 16 y alpha 32 aplicado a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, atencion y MLP. El adaptador se fusiono posteriormente en los pesos base en bf16, por lo que el repositorio contiene un modelo completo listo para inferencia estandar, ademas del adaptador aislado.

El entrenamiento consistio en 625 pasos con batches de 16 ejemplos (10.000 ejemplos en total) sobre las filas de gretelai/synthetic_text_to_sql cuyo SQL se ejecuta en SQLite, con una tasa de aprendizaje de 0,0002. La innovacion principal es el tratamiento del modo thinking: 3.000 ejemplos incluyen una traza de razonamiento cerrada generada por el modelo base con thinking activado y validada por ejecucion (solo se conservaron si la consulta devolvia las filas correctas); el resto de ejemplos responde tras un bloque think vacio. Esto permite que el modelo produzca SQL correcto tanto si el consumidor activa el razonamiento como si lo desactiva, sin degradar el formato de salida.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema DDL y una pregunta en lenguaje natural.
- Salida estricta: una unica consulta SQL, sin explicaciones ni markdown adicional, segun el system prompt de entrenamiento.
- Razonamiento opcional: funciona con thinking activado (traza previa a la consulta) y desactivado (bloque think vacio).
- Manejo de esquemas expresados como sentencias CREATE TABLE dentro del mensaje de usuario.
- Comprension de preguntas analiticas sobre el dataset sintetico de entrenamiento (agregaciones, joins, filtros, subconsultas habituales en text-to-SQL).
- Capacidades generales heredadas de Qwen3-8B (codigo, matematicas, multilingue), aunque no reforzadas por este ajuste.
- No se ha validado soporte de tool calling ni de agentes multi-paso especificamente para este ajuste.

## Casos de uso

- Generacion de SQL en pipelines de analitica interna: el modelo recibe el DDL de una tabla o vista y una pregunta de negocio, y devuelve una consulta SQLite lista para ejecutar, lo que permite construir interfaces de consulta en lenguaje natural sobre bases de datos locales o embebidas.
- Asistente de BI para aplicaciones de escritorio y moviles: SQLite es el motor embebido mas extendido, y un modelo de 8B cuantizado puede ejecutarse en local sin enviar esquemas ni datos a servicios externos, lo que simplifica el cumplimiento de privacidad.
- Generacion de consultas en herramientas de analisis de datos tipo notebook: integrado en un flujo donde el usuario describe la pregunta y el modelo produce la consulta que despues se ejecuta y se valida contra el resultado esperado.
- Prototipado rapido de agentes de datos: al devolver solo SQL, la salida se puede parsear y ejecutar directamente sin post-procesado, lo que reduce la complejidad del orquestador.
- Educacion y formacion en SQL: el modo thinking permite mostrar la traza de razonamiento que lleva a la consulta, util para explicar como se construye un join o una agregacion a partir de una pregunta.
- Evaluacion de esquemas y depuracion: dado un esquema concreto y una pregunta, el modelo sirve como generador de referencia para comparar con consultas escritas por humanos o para detectar ambiguedades en el diseno del esquema.
- Generacion de datos de prueba: se pueden generar consultas variadas sobre esquemas sinteticos para poblar suites de tests de motores SQL o de herramientas de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud de ejecucion, comparaciones con otros modelos text-to-SQL ni evaluaciones sobre conjuntos como Spider o BIRD.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda disponer de 20-24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones derivadas del tamano de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090 o 4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en cuantizacion de 8 bits, y en tarjetas de 8 GB en cuantizacion de 4 bits, con contexto reducido.
- Opciones de despliegue: vLLM y TGI para servido en bf16; llama.cpp y Ollama para cuantizaciones GGUF; transformers con el adaptador LoRA si se prefiere no usar los pesos fusionados.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto. Con thinking activado la generacion es mas larga y por tanto mas lenta que con thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| richardras/qwen3-8b-text-to-sql-think | 8,19 B | 32.768 (131.072 con YaRN) | Ajuste LoRA sobre Qwen3-8B para SQLite | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19 B | 32.768 (131.072 con YaRN) | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face |
| Defog/sqlcoder-7b-2 | 7 B | 16.384 | Ajuste especifico text-to-SQL | CC BY-SA 4.0 | Hugging Face |
| NumbersStation/nsql-6B | 6 B | 2.048 | Ajuste especifico text-to-SQL | CC BY-NC 4.0 (no comercial) | Hugging Face |

La ventaja diferencial de este ajuste frente a los modelos text-to-SQL dedicados es la licencia Apache 2.0 sin restricciones de uso comercial y la herencia del modo thinking de Qwen3. Como contrapartida, el entrenamiento se limita a 10.000 ejemplos sinteticos y no hay benchmarks publicados que permitan comparar su exactitud con sqlcoder-7b-2 o nsql-6B.

## Limitaciones y advertencias

- El ajuste se entreno exclusivamente sobre gretelai/synthetic_text_to_sql filtrado a SQL ejecutable en SQLite; el rendimiento en dialectos como PostgreSQL, MySQL o T-SQL no esta validado y probablemente sea inferior.
- Los datos de entrenamiento son sinteticos y en ingles; no hay evidencia de soporte para preguntas en castellano ni para esquemas con convenciones locales.
- No se han publicado evaluaciones de exactitud de ejecucion ni de robustez ante esquemas ambiguos, por lo que el riesgo de alucinacion de columnas o tablas inexistentes no esta cuantificado.
- El modelo espera un system prompt y un formato de mensaje concretos (esquema en sentencias CREATE TABLE y pregunta tras la etiqueta "Question:"); desviarse de ese formato puede degradar la calidad de la salida.
- La salida esta disenada para ser solo la consulta SQL; si se necesita explicacion o validacion, hay que anadirla en el post-procesado o en un segundo paso.
- El repositorio tiene muy poca traccion (1 descarga, 0 likes) y una unica revision; no hay garantias de mantenimiento ni de soporte por parte del autor.
- Aunque la licencia del modelo es Apache 2.0, conviene revisar los terminos del dataset gretelai/synthetic_text_to_sql y del modelo base Qwen3-8B antes de un despliegue comercial.
- El contexto largo (131.072 tokens) requiere activar YaRN y aumenta el consumo de memoria de la cache KV; no se ha validado el rendimiento del ajuste con esquemas de decenas de miles de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardras/qwen3-8b-text-to-sql-think
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Repositorio de Qwen3: https://github.com/QwenLM/Qwen3
