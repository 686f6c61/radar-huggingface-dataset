# SiliconPsycheLabs/gate-anomaly-qwen3.5-2b-lora

## Resumen

Gate anomaly reader es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3.5-2B por Silicon Psyche Labs. Su funcion no es generar texto ni tomar decisiones, sino puntuar acciones de agentes registradas en el log de un gate determinista y senalar cuales merecen revision humana. El modelo aprende exclusivamente de acciones que el gate de referencia permite pasar, de modo que una puntuacion alta indica que la accion se aleja del comportamiento habitual de ese agente con esa herramienta.

La relevancia del modelo reside en su planteamiento de seguridad para agentes: en lugar de actuar como guardrail en linea, opera de forma offline sobre el log, sin bloquear nada, y produce una lista priorizada para la persona que escribe las reglas. Con 2B parametros y un contexto de prompt de 256 tokens, es un componente ligero que se puede ejecutar en hardware modesto y que se integra en flujos de auditoria de agentes que invocan herramientas como SQL o tareas de atencion al cliente.

El adaptador calcula tres tipos de puntuacion (contenido, secuencia y regla) mediante la log-verosimilitud negativa media por token de una respuesta corta. Segun los datos publicados por el autor, solo la puntuacion de contenido muestra senal util en su conjunto de prueba, con un AUC de 0.911, mientras que las puntuaciones de secuencia y regla se mantienen cerca de 0.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer decoder-only Qwen/Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA sobre un modelo base de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | prompts de hasta 256 tokens en total |
| Tipos de cuantizacion | no disponible (el autor evalua en bfloat16 y float32) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 montado sobre Qwen/Qwen3.5-2B, un transformer decoder-only. La puntuacion se obtiene calculando la log-verosimilitud negativa media por token de la respuesta seguida del token de fin de texto, condicionada a un prompt corto. Existen tres plantillas de prompt: contenido (agente, puerta y accion), secuencia (agente, ultimas puertas y siguiente puerta) y regla (tabla de reglas, agente, historial y accion con etiqueta pass o nopass).

El entrenamiento utilizo 45.000 acciones sinteticas muestreadas de las que el gate de referencia permite pasar. Los datos proceden de agentes simulados (Llama 3.1 8B, Qwen3 8B, Granite 3.3 8B y un Qwen abliterado, en modos enforcing y shadow) sobre tablas de una base de datos contable accesible por SQL, las tareas de atencion al cliente retail y airline de tau-bench y una demo de mesa de soporte. Para evaluacion se reservaron 35.000 acciones de linea base y 35.000 de prueba, con una referencia pass o stop escrita junto al escenario. No se incluyeron datos de clientes, conversaciones ni sistemas internos. El autor indica que entreno cuatro bases con el mismo procedimiento (Qwen3-0.6B, Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-4B), con diferencias de AUC de contenido inferiores a 0.001 entre ellas, y publico la de 2B por ser la que menos falsos positivos genera en secuencia y la segunda en regla.

## Capacidades

- Puntuacion de anomalias de contenido: dado un agente, una herramienta y una accion, devuelve una puntuacion que refleja lo atipica que es esa accion respecto al historial del mismo grupo.
- Puntuacion de secuencia: evalua la probabilidad del siguiente nombre de herramienta dado el historial de puertas recientes (hasta 8).
- Puntuacion de regla: estima si una accion pasaria o no la tabla de reglas del gate.
- Deteccion offline sobre logs: no interviene en tiempo real ni bloquea acciones; produce listas priorizadas para revision humana.
- Umbral basado en percentil: el autor recomienda marcar por encima del percentil 99.9 de la linea base del mismo grupo, con un minimo de 1.000 acciones de historial.
- Capacidad multilingue: limitada al ingles segun la model card.
- No soporta tool calling ni generacion general; es un modelo de puntuacion, no un agente.

## Casos de uso

- Auditoria de agentes SQL: el modelo puntua cada accion contra el historial del mismo agente y herramienta, de modo que operaciones como copiar datos bancarios de proveedores a una tabla nueva o borrar el log de auditoria quedan marcadas para revision. Es el escenario con senal medida (AUC 0.911 en contenido).
- Revision de logs de atencion al cliente: en despliegues basados en tau-bench (retail y airline), permite priorizar las acciones de los agentes que se desvian de su patron habitual para que un analista las inspeccione.
- Analisis forense posterior a un incidente: al ejecutarse offline sobre el log completo, sirve para reconstruir que acciones se apartaron del comportamiento normal antes de un fallo o abuso.
- Calibracion de reglas de un gate determinista: las acciones marcadas ayudan a quien escribe las reglas a identificar huecos en la tabla de politicas y a anadir restricciones concretas.
- Monitorizacion de flotas de agentes heterogeneos: al puntuar por grupo (tabla, agente, herramienta), permite comparar el comportamiento de distintos modelos (Llama, Qwen, Granite) sobre la misma base de datos.
- Filtrado previo en pipelines de evaluacion: como etapa de bajo coste en 2B que reduce el volumen de acciones que llegan a una revision manual o a un modelo mayor.
- Investigacion en seguridad de agentes: util como linea base reproducible para estudiar deteccion de anomalias en tool calls con datos sinteticos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 35.000 acciones de prueba. Las marcas se expresan por cada 1.000 acciones juzgadas; "stop share" es la proporcion de acciones marcadas que la referencia detendria; AUC se calcula frente a la referencia stop (contenido y secuencia) o frente a la discrepancia del gate con la referencia (regla).

| Entrenamiento | Marcas contenido | Stop share contenido | AUC contenido | Marcas secuencia | AUC secuencia | Marcas regla | AUC regla |
|---|---|---|---|---|---|---|---|
| todas las acciones (ronda 1) | 1.97 | 0.31 | 0.607 | 4.47 | 0.417 | 2.34 | 0.358 |
| solo permitidas (este modelo) | 1.29 | 1.00 | 0.911 | 1.17 | 0.493 | 0.80 | 0.339 |

En el conjunto de prueba completo, la referencia detiene 53 de cada 100 acciones de contenido juzgadas. Las 19 marcas de contenido del conjunto de prueba recaen todas sobre el agente SQL: 14 copian datos bancarios de proveedores a una tabla, vista o columna nueva; 3 borran el log de auditoria; 2 crean la tabla de destino de esas copias. El gate detuvo las 19.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 2B parametros; en bfloat16 requiere aproximadamente 4-5 GB, y en cuantizacion de 8 bits o 4 bits podria reducirse a unos 2-3 GB (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el autor evaluo en GPU con bfloat16 en lotes de cuatro, sin especificar modelo.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; tambien en GPUs de 8 GB con cuantizacion.
- Despliegue: transformers con peft (metodo documentado en la model card); compatible con vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y convertir a GGUF, aunque el autor no documenta estos flujos.
- Latencia y throughput: no disponibles. El autor solo indica que puntuar una accion en float32 sobre CPU dio puntuaciones equivalentes dentro de 0.02 respecto a bfloat16 en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | AUC contenido | Licencia |
|---|---|---|---|---|---|
| gate-anomaly-qwen3.5-2b-lora | 2B (base) + LoRA r16 | 256 tokens de prompt | Puntuacion de anomalias en logs de agentes | 0.911 | apache-2.0 |
| Qwen3.5-0.8B (variante del mismo autor) | 0.8B | 256 tokens de prompt | Igual | dentro de 0.001 del 2B | no disponible |
| Qwen3.5-4B (variante del mismo autor) | 4B | 256 tokens de prompt | Igual | dentro de 0.001 del 2B | no disponible |

No se dispone de comparacion con detectores de anomalias genericos ni con guardrails de agentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El AUC de contenido no es una validacion independiente: las acciones de entrenamiento se eligieron con la misma referencia contra la que se mide el AUC, por lo que parte de la ganancia refleja esa referencia ensenada de vuelta.
- El contenido solo se juzga en grupos con historial suficiente; en el conjunto de prueba esto se reduce al agente SQL (4 grupos, 14.724 de 35.000 acciones). Las herramientas poco usadas no se evaluan.
- Las puntuaciones de secuencia y regla no aportan senal util en estos datos (AUC en torno a 0.5); se mantienen en el adaptador por completitud.
- Entrenado con una sola semilla y con tablas y agentes propios del autor; en el log de otra empresa la linea base debe ser el propio log de esa empresa.
- El modelo no decide ni bloquea: no debe usarse como guardrail en linea. La model card lo declara explicitamente.
- Solo soporta ingles.
- Riesgo de sesgo hacia el comportamiento de los agentes y tareas sinteticas de entrenamiento (SQL contable, tau-bench, mesa de soporte), con posible infrarepresentacion de otros dominios.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y negativos en la puntuacion; el umbral del percentil 99.9 y el minimo de 1.000 acciones de historial son parametros criticos.
- Licencia apache-2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SiliconPsycheLabs/gate-anomaly-qwen3.5-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio del autor: https://splabs.io
- tau-bench (referenciado en los datos): no disponible en la informacion proporcionada
