# richardras/qwen3-8b-text-to-sql

## Resumen

Qwen3-8B-text-to-sql es un ajuste fino supervisado del modelo Qwen3-8B de Alibaba, publicado por el usuario richardras en Hugging Face. Su proposito es concreto: traducir una pregunta en lenguaje natural y un esquema de base de datos expresado en sentencias CREATE a una unica consulta SQL valida para SQLite. El modelo base aporta la capacidad general de razonamiento y generacion de codigo, y el ajuste la orienta hacia una tarea de traduccion texto-a-SQL con un formato de salida estricto.

El ajuste se realizo mediante un adaptador LoRA (r=16, alpha=32) aplicado sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, que posteriormente se fusiono en los pesos en bf16. El entrenamiento consistio en una sola epoca sobre 10.000 filas del dataset gretelai/synthetic_text_to_sql, filtrando aquellas cuyo SQL se ejecuta correctamente en SQLite, con una tasa de aprendizaje de 0,0002 y 16 ejemplos por paso.

El modelo es relevante porque demuestra un patron habitual y muy economico en la practica: partir de un modelo general de 8.000 millones de parametros y especializarlo con un LoRA de bajo coste para una tarea acotada. Su licencia Apache 2.0 y su tamano permiten desplegarlo en infraestructura propia, aunque su adopcion publica es todavia muy baja (22 descargas y ningun like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA adicional en `lora-adapter/`) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-8B original, un transformer decoder-only denso de 8.190 millones de parametros. Sobre esa base se entreno un adaptador LoRA con rango 16 y alpha 32 sobre siete modulos lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj), que despues se fusiono en los pesos principales en bf16. El repositorio ocupa 16,6 GB e incluye tanto el modelo fusionado como el adaptador aislado en `lora-adapter/`.

El entrenamiento consistio en una epoca sobre 10.000 filas de gretelai/synthetic_text_to_sql, restringidas a ejemplos cuyo SQL se ejecuta en SQLite, con tasa de aprendizaje 0,0002 y tamano de lote de 16. La model card no documenta el numero total de tokens vistos, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO; por el planteamiento descrito, se trata de un ajuste supervisado puro. La innovacion principal no es arquitectonica sino de formato: el modelo se entrena con un system prompt fijo y un mensaje de usuario con la plantilla `Database schema:\n<CREATE statements>\n\nQuestion: <question>`, y se le instruye a responder unicamente con la consulta SQL, sin texto adicional.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema en sentencias CREATE y una pregunta en lenguaje natural.
- Salida restringida a una unica consulta SQL, sin explicaciones ni markdown, segun el system prompt de entrenamiento.
- Manejo de esquemas con multiples tablas, ya que la entrada incluye las sentencias CREATE completas.
- Razonamiento basico sobre la pregunta para seleccionar tablas, columnas y condiciones de filtrado.
- Capacidad heredada del modelo base para generar codigo y razonar, aunque el ajuste la ha especializado y no se documenta su conservacion fuera de la tarea.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas; el dataset de entrenamiento es predominantemente en ingles.

## Casos de uso

- Asistente de consultas para analistas: dado el esquema de un data warehouse y una pregunta de negocio, el modelo devuelve la consulta SQLite lista para ejecutar, lo que reduce el tiempo de escritura manual de consultas repetitivas.
- Integracion en herramientas de BI: el modelo puede conectarse a un catalogo de esquemas y generar consultas bajo demanda para paneles exploratorios, siempre con validacion previa en un entorno de solo lectura.
- Generacion de consultas en aplicaciones de escritorio o moviles que embeben SQLite: al ser un modelo de 8.000 millones de parametros, puede ejecutarse en local con cuantizacion y evitar el envio de esquemas a servicios externos.
- Prototipado de interfaces de lenguaje natural sobre bases de datos: util para validar rapidamente si un esquema y un conjunto de preguntas son abordables antes de invertir en un sistema mas complejo.
- Aumento de datos para entrenamiento: las consultas generadas pueden servir como candidatas para ampliar conjuntos de pares pregunta-SQL, filtrando despues por ejecucion correcta.
- Educacion y formacion en SQL: el modelo puede producir consultas de referencia para ejercicios sobre esquemas docentes, con la ventaja de que su salida es directamente ejecutable en SQLite.
- Automatizacion de tareas de mantenimiento de datos: generacion de consultas de agregacion o filtrado sobre bases SQLite locales en scripts de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud de ejecucion, coincidencia exacta con la consulta de referencia ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica conviene disponer de 20-24 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 8-9 GB; con 4 bits, alrededor de 4,5-5 GB, aunque el autor no publica pesos cuantizados y habria que generarlos.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para secuencias moderadas.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion agresiva, en GPUs de 8-12 GB como RTX 3060 12 GB o RTX 4070, a costa de velocidad y posible perdida de calidad.
- Opciones de despliegue: vLLM o TGI para servicio en bf16; llama.cpp u Ollama tras convertir los pesos a GGUF; transformers con peft para cargar el adaptador `lora-adapter/` sobre el modelo base.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| richardras/qwen3-8b-text-to-sql | 8,19 B | no disponible | Ajuste LoRA para texto-a-SQL en SQLite | Apache 2.0 | Hugging Face, 22 descargas |
| Qwen/Qwen3-8B | 8,19 B | no disponible en esta ficha | Modelo generalista base | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Defog/sqlcoder-7b-2 | 7 B | no disponible en esta ficha | Especializado en texto-a-SQL (PostgreSQL) | no disponible en esta ficha | Hugging Face |
| NumbersStation/nsql-6B | 6 B | no disponible en esta ficha | Especializado en texto-a-SQL | no disponible en esta ficha | Hugging Face |

La comparacion con alternativas especializadas se limita a la categoria y al tamano, ya que no hay datos de rendimiento publicados para este ajuste. Frente al Qwen3-8B original, la diferencia es el formato de salida forzado y el sesgo hacia SQLite; frente a especializados como sqlcoder, el idioma SQL de destino y el esquema de entrenamiento son distintos.

## Limitaciones y advertencias

- Entrenado exclusivamente con SQL ejecutable en SQLite: es probable que falle o genere sintaxis incorrecta para dialectos como PostgreSQL, MySQL o BigQuery.
- Una sola epoca sobre 10.000 ejemplos sinteticos: la cobertura de esquemas reales complejos, tipos de datos exoticos y consultas anidadas puede ser limitada.
- Riesgo de alucinacion: puede inventar tablas o columnas que no aparecen en el esquema, o producir consultas sintacticamente validas pero semanticamente incorrectas.
- No se documentan evaluaciones de exactitud ni pruebas de ejecucion, por lo que su fiabilidad en produccion es desconocida.
- El formato de prompt es estricto: desviarse del system prompt o de la plantilla `Database schema:...\n\nQuestion:...` puede degradar la calidad de la salida.
- Idiomas no declarados: el dataset de entrenamiento es en ingles, por lo que el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar las consultas generadas antes de ejecutarlas contra bases de datos reales.
- No se publican pesos cuantizados ni versiones GGUF; el despliegue en hardware limitado requiere conversion manual.
- Adopcion muy baja (22 descargas, 0 likes): no hay comunidad ni reportes de uso que permitan contrastar su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardras/qwen3-8b-text-to-sql
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Repositorio de Qwen3: https://github.com/QwenLM/Qwen3
- Paper o blog del autor: no disponible
- Demo o espacio asociado: no disponible
