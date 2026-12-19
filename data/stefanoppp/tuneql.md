# stefanoppp/TuneQL

## Resumen

TuneQL (identificador `stefanoppp/TuneQL`) es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario stefanoppp como proyecto de portafolio para demostrar un pipeline MLOps completo. Su tarea concreta es la traduccion de preguntas en ingles a consultas SQLite a partir del esquema de la base de datos (text-to-SQL). El adaptador se publica con licencia Apache 2.0 y esta entrenado sobre 66.870 ejemplos del dataset sintetico `gretelai/synthetic_text_to_sql`, filtrados a consultas de solo lectura ejecutables en SQLite.

El modelo no es un modelo autonomo: requiere cargar Qwen2.5-Coder-1.5B-Instruct (revision `2e1fd397ee46e1388853d2af2c993145b0f1098a`) y aplicar encima los pesos LoRA mediante la libreria PEFT. El repo ocupa aproximadamente 0,1 GB y solo contiene los pesos del adaptador en formato safetensors. La relevancia de esta ficha radica en que documenta un caso practico de fine-tuning ligero (LoRA de rango 16) con metricas de evaluacion publicadas: mejora la exactitud de ejecucion del 49,4% al 65,8% respecto al modelo base sobre 3.071 ejemplos de test, y reduce los errores de ejecucion SQL del 10,5% al 1,0%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 1.500 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max_sequence_length de 512 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros especializado en codigo. El fine-tuning se realizo con TRL `SFTTrainer` en modalidad de supervised fine-tuning, con la funcion de perdida calculada unicamente sobre la respuesta SQL (no sobre el prompt). La configuracion LoRA emplea rango 16, alpha 32, dropout 0,05 y modulos objetivo consistentes en todas las capas lineales. El entrenamiento se ejecuto durante 1 epoca con batch size 16, learning rate pico de 0,0002, warmup lineal del 5% y decaimiento coseno, con una longitud maxima de secuencia de 512 tokens.

El dataset de entrenamiento es `gretelai/synthetic_text_to_sql` (licencia Apache 2.0, revision `740ab236e64503fba51be1101df7a1be83bf455d`), filtrado para conservar solo consultas de solo lectura que se ejecutan en SQLite, lo que da un total de 66.870 ejemplos de entrenamiento. El prompt utilizado (version `v1`, definido en `text2sql_v1.yaml`) consta de un mensaje de sistema seguido de un mensaje de usuario con el formato `Schema: ... Question: ...`, y el modelo responde exclusivamente con SQL. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en ingles y un esquema de base de datos.
- Generacion de codigo SQL restringida a consultas de solo lectura (el dataset de entrenamiento se filtro con esa condicion).
- Respuesta en formato de SQL puro, sin texto explicativo adicional, gracias al formato de prompt `Schema: ... Question: ...`.
- Capacidad multilingue limitada al ingles; no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking), vision, audio ni otras modalidades.
- Hereda las capacidades generales de generacion de texto y codigo del modelo base Qwen2.5-Coder-1.5B-Instruct, aunque el adaptador esta especializado en text-to-SQL.

## Casos de uso

- Asistente de consultas sobre bases de datos SQLite en herramientas internas: el modelo recibe el esquema y la pregunta del usuario y devuelve una consulta SQL de solo lectura lista para ejecutar, lo que permite a analistas no tecnicos consultar datos sin escribir SQL.
- Generacion de SQL en entornos de analitica de solo lectura: al estar entrenado exclusivamente con consultas de solo lectura, encaja en pipelines donde las consultas generadas se ejecutan contra replicas o bases de datos de consulta.
- Prototipado de interfaces de lenguaje natural sobre datos: util para demos y pruebas de concepto que traducen preguntas en ingles a SQL sobre esquemas pequenos, dado el tamano reducido del modelo base (1.500 millones de parametros).
- Evaluacion de pipelines MLOps: el propio autor lo presenta como modelo de portafolio para demostrar un flujo completo de entrenamiento, versionado (revisiones de modelo base, dataset, prompt y run de MLflow) y evaluacion.
- Generacion de consultas en notebooks y entornos de ciencia de datos: el modelo puede integrarse en flujos de analisis exploratorio donde se dispone del esquema de la base de datos y se requiere una primera version de la consulta.
- Base para fine-tuning adicional en dominios especificos: al ser un adaptador LoRA pequeno (repo de 0,1 GB) sobre un modelo base abierto, sirve como punto de partida para ajustar text-to-SQL a esquemas o dominios concretos.
- Filtrado y validacion previa de consultas: combinado con un validador que compruebe la politica de solo lectura y aplique timeouts, puede usarse como primer paso en un pipeline de generacion y verificacion de SQL.

## Benchmarks y rendimiento

Evaluacion sobre 3.071 ejemplos de test reservados, con decodificacion greedy. La exactitud de ejecucion ejecuta el SQL generado y el SQL de referencia sobre la base de datos SQLite del ejemplo y compara las filas resultantes.

| Metrica | Modelo base | Este adaptador |
|---|---|---|
| Exactitud de ejecucion | 49,4% | 65,8% |
| SQL ejecutado sin error | 89,5% | 99,0% |
| Exact match | 26,0% | 36,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 1.500 millones de parametros, la huella depende de la precision y cuantizacion elegidas para el modelo base (el adaptador LoRA anade una cantidad minima de memoria).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible de forma explicita, aunque el tamano del modelo base (1.500 millones de parametros) es compatible con GPU de consumo; no se especifican modelos concretos.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` junto con `transformers.AutoModelForCausalLM` y `AutoTokenizer` del modelo base. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TuneQL (este adaptador) | No disponible (base de 1.500 M) | No disponible | 65,8% exactitud de ejecucion en su test | Apache 2.0 | Hugging Face, 37 descargas |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1.500 M | No disponible | 49,4% exactitud de ejecucion en el mismo test | Apache 2.0 | Hugging Face |
| Otros modelos text-to-SQL | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparacion documentada es frente al modelo base Qwen2.5-Coder-1.5B-Instruct.

## Limitaciones y advertencias

- Entrenado con datos sinteticos y solo en ingles; las preguntas reales de usuarios son mas ruidosas y variadas que las del dataset sintetico.
- Rendimiento debil en funciones de ventana (window functions), joins multiples y subconsultas, segun el propio autor.
- El SQL generado debe validarse antes de ejecutarse: aplicar politica de solo lectura y timeouts para evitar consultas costosas o no deseadas.
- El autor indica explicitamente que es un modelo de portafolio y que no esta pensado para uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y del dataset de entrenamiento; conviene verificar las condiciones de Qwen2.5-Coder-1.5B-Instruct y de `gretelai/synthetic_text_to_sql`.
- Riesgo de alucinacion en la generacion de SQL: el modelo puede producir consultas sintacticamente validas pero semanticamente incorrectas, como refleja el 36,3% de exact match frente al 65,8% de exactitud de ejecucion.
- No se documentan sesgos conocidos ni limitaciones de contexto mas alla de la longitud maxima de entrenamiento de 512 tokens.
- El adaptador requiere una revision concreta del modelo base (`2e1fd397ee46e1388853d2af2c993145b0f1098a`) y la revision `v1` del adaptador para reproducir los resultados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/stefanoppp/TuneQL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
