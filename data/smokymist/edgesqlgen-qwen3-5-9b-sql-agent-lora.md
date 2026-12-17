# smokymist/EdgeSQLGen-Qwen3.5-9B-SQL-Agent-LoRA

## Resumen

EdgeSQLGen-Qwen3.5-9B-SQL-Agent-LoRA es un adaptador LoRA publicado por el usuario smokymist sobre el modelo base Qwen/Qwen3.5-9B. Su proposito es convertir el modelo base en un agente text-to-SQL capaz de inspeccionar bases de datos SQLite, ejecutar consultas de borrador, leer los resultados y emitir una consulta SQL final. En el pipeline EdgeSQLGen el mismo adaptador tambien genera las descripciones cortas de columnas que se incluyen en el prompt de esquema.

El adaptador tiene un tamano de 80 MB en safetensors (rank 8, alpha 32) y se distribuye bajo licencia Apache 2.0, la misma que el modelo base. Segun la model card, el sistema completo (descripciones de columnas, SQL y seleccion final) se ejecuta unicamente con Qwen3.5-9B y dos adaptadores, sin modelos externos de schema-linking ni llamadas a otros LLM en inferencia.

La relevancia actual del adaptador radica en que demuestra que un modelo de 9B con un LoRA pequeno puede alcanzar un 70,66 % de execution accuracy global en BIRD dev (configuracion con 8 muestras y voto con adaptador juez), un resultado competitivo para text-to-SQL en SQLite sin depender de modelos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-9B (incluye modulos de linear-attention) |
| Parametros totales | No disponible (adaptador de 80 MB; el modelo base tiene 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (configuracion de vLLM en la model card) |
| Tipos de cuantizacion | No disponible (la model card usa bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 8 y alpha 32 aplicado sobre Qwen/Qwen3.5-9B en bf16. Los modulos objetivo incluyen q/k/v/o, los modulos de linear-attention `in_proj_qkv`, `in_proj_z` y `out_proj`, y los modulos MLP gate/up/down. El modo de razonamiento (thinking) esta activado, por lo que el modelo genera cadenas de razonamiento antes de la respuesta final.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El adaptador esta disenado para operar dentro del bucle de agente de EdgeSQLGen, con su system prompt, conjunto de herramientas y formato de perfil de esquema. En la configuracion de referencia se usan hasta 16.384 tokens nuevos por turno y hasta 20 llamadas a herramientas por pregunta.

## Capacidades

- Generacion de SQL sobre bases de datos SQLite a partir de preguntas en lenguaje natural.
- Inspeccion de bases de datos mediante herramientas: ejecucion de consultas de borrador y lectura de resultados.
- Razonamiento multi-paso con modo thinking activado.
- Uso de herramientas (tool calling) dentro del bucle de agente EdgeSQLGen.
- Generacion de descripciones de columnas para el prompt de esquema.
- Seleccion final de consulta con el adaptador juez complementario (EdgeSQLGen-Qwen3.5-9B-SQL-Judge-LoRA).
- Soporte de muestreo multiple y voto por mayoria sobre resultados de ejecucion.

## Casos de uso

- Analitica conversacional sobre SQLite: el agente inspecciona el esquema, ejecuta consultas de prueba y devuelve una consulta SQL final validada contra los datos reales, lo que reduce errores de sintaxis y de nombres de columnas.
- Generacion de SQL en pipelines de datos: el adaptador puede integrarse en un flujo que recibe una pregunta en ingles y un esquema SQLite y produce la consulta lista para ejecutar, con hasta 20 llamadas a herramientas por pregunta.
- Asistentes para bases de datos de aplicaciones moviles o de escritorio: SQLite es habitual en apps locales, y el modelo puede responder preguntas sobre los datos del usuario sin enviar el esquema a servicios externos.
- Evaluacion y benchmarking text-to-SQL: el adaptador sirve como referencia reproducible sobre BIRD dev con el script oficial de evaluacion, util para comparar configuraciones de muestreo y voto.
- Generacion automatica de documentacion de esquemas: el mismo adaptador produce descripciones cortas de columnas que alimentan el prompt de esquema, reduciendo el trabajo manual de documentacion.
- Seleccion de consultas candidatas: combinado con el adaptador juez, permite generar 8 muestras por pregunta y elegir la mejor, elevando la accuracy global de 65,06 % a 69,36 % en BIRD dev (2025-11-06).
- Prototipado de agentes SQL en entornos con recursos limitados: al ser un LoRA de 80 MB sobre un modelo de 9B, el coste de almacenamiento y despliegue es bajo frente a modelos de mayor tamano.

## Benchmarks y rendimiento

Execution accuracy en BIRD dev, evaluado con el script oficial de BIRD. Cada celda muestra simple / moderate / challenging / overall.

| Configuracion | BIRD dev (2024-06-27) | BIRD dev (2025-11-06) |
|---|---|---|
| Una respuesta, greedy | 71,03 / 57,11 / 51,72 / 64,99 | 75,23 / 61,85 / 33,33 / 65,06 |
| 8 muestras, voto por mayoria sobre resultados | 74,49 / 58,41 / 57,24 / 67,99 | 76,28 / 64,33 / 36,80 / 66,88 |
| 8 muestras, voto + adaptador juez | 76,97 / 62,07 / 57,93 / 70,66 | 78,72 / 68,17 / 36,80 / 69,36 |

Todas las filas usan unicamente Qwen3.5-9B con los dos adaptadores; no se llama a ningun modelo de schema-linking ni a un LLM externo en inferencia. Las preguntas de BIRD dev se usaron solo para reportar resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 9B en bf16, por lo que se requiere una GPU con al menos ~18-20 GB de VRAM para pesos en bf16, mas overhead de contexto (hasta 65.536 tokens).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, GPUs de 24 GB o superiores (por ejemplo RTX 4090, A100, H100) son las candidatas habituales.
- Cabe en GPU consumer: no disponible de forma explicita; con cuantizacion del modelo base podria caber en GPUs de 24 GB, pero la model card solo documenta bf16.
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 8 --max-loras 2`), sirviendo ambos adaptadores en un mismo servidor. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card indica que el modo thinking produce salidas largas y que muestrear 8 respuestas por pregunta multiplica el coste.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos o adaptadores text-to-SQL. Los unicos datos de referencia son los resultados propios en BIRD dev frente a distintas configuraciones de muestreo y voto.

## Limitaciones y advertencias

- Solo admite preguntas en ingles sobre SQLite; otros dialectos SQL no fueron probados.
- Esta construido para BIRD; la precision en esquemas o dominios muy distintos es desconocida.
- El modo thinking esta activado, por lo que las salidas son largas y el muestreo de 8 respuestas por pregunta multiplica el coste computacional.
- Las consultas gold de BIRD contienen algunos errores, por lo que la execution accuracy es una medida ruidosa.
- El adaptador esta pensado para ejecutarse dentro del bucle de agente EdgeSQLGen (system prompt, herramientas y formato de perfil de esquema); fuera de ese bucle puede generar SQL, pero los numeros reportados asumen esa configuracion.
- Riesgo de alucinacion en nombres de columnas o tablas no presentes en el esquema, mitigado parcialmente por la inspeccion de la base de datos mediante herramientas.
- Licencia Apache 2.0, sin restricciones adicionales conocidas para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/smokymist/EdgeSQLGen-Qwen3.5-9B-SQL-Agent-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador juez complementario: https://huggingface.co/smokymist/EdgeSQLGen-Qwen3.5-9B-SQL-Judge-LoRA
