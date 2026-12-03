# SEZ9/SeaTunnel-CLI-Qwen3.5-9B

## Resumen

SeaTunnel-CLI-Qwen3.5-9B es un ajuste fino del modelo base Qwen3.5-9B desarrollado por el usuario SEZ9, orientado a la generacion y reparacion automatica de configuraciones de trabajos ETL para el motor Apache SeaTunnel. El modelo transforma peticiones en lenguaje natural (por ejemplo, sincronizar una tabla de MySQL a ClickHouse) en ficheros de configuracion de SeaTunnel que se ejecutan sobre el motor real, y ademas es capaz de corregir dichas configuraciones a partir de los errores que devuelve el propio motor durante la ejecucion.

Tecnicamente se trata de un transformer denso de aproximadamente 8.950 millones de parametros (8,95 B), con pesos en BF16 y un adaptador LoRA de rango 16 fusionado en los pesos finales. El contexto de servicio recomendado es de 32.768 tokens. El modelo esta especializado en el dominio de integracion de datos y soporta unicamente ingles y chino, los dos idiomas presentes en su dataset de entrenamiento.

Su relevancia actual radica en que aborda una tarea de ingenieria concreta (generacion de configuracion ETL verificada contra un motor real) con un modelo de 9B que, segun la model card, alcanza 78,0 puntos en el benchmark interno de 100 tareas del CLI de SeaTunnel, frente a los 81,0 de Claude Sonnet 4.6 como referencia y los 44,7 del modelo base. Se distribuye bajo licencia Apache 2.0, con una version GGUF de 4 bits para equipos con poca VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tipo qwen3_5_text) con adaptador LoRA fusionado |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio recomendada con vLLM) |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF de 4 bits disponible en repositorio separado (aprox. 5,7 GB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio SEZ9/SeaTunnel-CLI-Qwen3.5-9B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de la familia Qwen3.5, sobre el que se aplico un ajuste fino supervisado (SFT) mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q/k/v/o y gate/up/down, lo que supone 29,1 millones de parametros entrenables. El adaptador resultante se fusiono en los pesos en BF16. El entrenamiento se realizo en una unica NVIDIA L40S en Amazon EC2 durante aproximadamente 6,5 horas, con 2 epocas predeclaradas y una perdida de validacion que descendio de 0,356 a 0,157. La revision del modelo base utilizada fue `c202236235762e1c871ad0ccb60c8ee5ba337b9a` y el sha256 del adaptador es `af75fc45b78e306cc17dd30e5ce9fb35b848fd094108627240100d9c963c5825`.

El dataset de entrenamiento consta de 1.945 tareas ETL sinteticas sobre 59 combinaciones de origen/destino y 819 familias de tareas, con una proporcion aproximada del 50 % en ingles y 50 % en chino. Cada tarea se ejecuto de extremo a extremo a traves del CLI de SeaTunnel con modelos maestros mas potentes, sobre un motor real con MySQL, PostgreSQL, Kafka, ClickHouse, Doris, StarRocks, Elasticsearch y MinIO, registrando cada llamada al modelo, llamada a herramienta, ejecucion de motor y reparacion en tiempo de ejecucion. Se aplico una regla de positividad estricta: solo se conservaba una muestra si la configuracion final se ejecutaba en el motor y superaba una comprobacion independiente de datos a nivel de fila. Esto produjo 3.537 muestras a nivel de rol procedentes de 830 trayectorias validas (planificador 2.086, reparacion interna 560, reparacion en tiempo de ejecucion 488, comprobacion de informacion faltante 332, generador 71). Se realizo una auditoria de fuga de datos separando por familia de tareas, sin nombres de tabla ni 4-gramas de palabras de contenido compartidos con las 100 tareas del benchmark.

Una innovacion destacable es que el modelo se entreno sin trazas de razonamiento, por lo que debe servirse con el modo thinking desactivado (enable_thinking: false) para obtener el comportamiento esperado. Ademas, el pipeline de entrenamiento incorpora reparacion interna de configuraciones y reparacion en tiempo de ejecucion a partir de errores del motor, lo que constituye el nucleo de su utilidad practica.

## Capacidades

- Generacion de configuraciones de trabajos ETL de Apache SeaTunnel a partir de peticiones en lenguaje natural, cubriendo combinaciones de origen y destino entre MySQL, PostgreSQL, Kafka, ClickHouse, Doris, StarRocks, Elasticsearch y MinIO.
- Reparacion automatica de configuraciones a partir de errores devueltos por el motor de ejecucion (reparacion interna y reparacion en tiempo de ejecucion), con hasta 3 intentos de reparacion por tarea.
- Soporte de tool calling / function calling, con parser de llamadas a herramientas `qwen3_xml` en vLLM y modo de eleccion automatica de herramienta.
- Capacidad de agente multi-paso: planificacion de la tarea, comprobacion de informacion faltante, generacion de configuracion y reparacion iterativa.
- Capacidades multilingues limitadas a ingles y chino.
- No se ha entrenado con trazas de razonamiento; debe usarse con el modo thinking desactivado.
- No dispone de capacidades de vision ni audio segun la informacion disponible.

## Casos de uso

- Generacion de configuraciones ETL en produccion: el modelo convierte una peticion como "sincroniza la tabla orders de MySQL a ClickHouse" en un fichero de configuracion de SeaTunnel que se ejecuta en el motor real, lo que reduce el tiempo de escritura manual de configuraciones y los errores de sintaxis.
- Reparacion automatica de trabajos fallidos: ante un error del motor (por ejemplo, un tipo de dato incompatible o una credencial incorrecta), el modelo recibe el mensaje de error y regenera la configuracion corregida, con hasta 3 reparaciones por tarea, lo que disminuye la intervencion manual en pipelines de datos.
- Integracion en el CLI de SeaTunnel como proveedor compatible con OpenAI: el modelo se sirve con vLLM y se conecta al CLI mediante las variables AI_PROVIDER, OPENAI_BASE_URL y OPENAI_MODEL, lo que permite usarlo como motor de un asistente de linea de comandos para ingenieros de datos.
- Asistente para equipos de ingenieria de datos: dado su entrenamiento sobre 59 combinaciones de conectores, puede ayudar a redactar configuraciones para migraciones entre bases de datos relacionales, colas de mensajes y almacenes analiticos.
- Automatizacion de pipelines CI/CD de datos: al soportar tool calling y ejecucion sobre el motor real, puede integrarse en flujos que validen configuraciones ETL antes de desplegarlas, usando la comprobacion de informacion faltante para detectar parametros ausentes.
- Despliegue local en equipos con recursos limitados: la version GGUF de 4 bits (aproximadamente 5,7 GB) permite ejecutar el modelo en una GPU de 8 GB o en un portatil mediante llama.cpp, adecuado para pruebas y desarrollo sin infraestructura dedicada.
- Traduccion de requisitos de negocio a configuracion tecnica: equipos con perfiles menos tecnicos pueden describir en ingles o chino la sincronizacion deseada y obtener una configuracion ejecutable, reduciendo la dependencia de especialistas en SeaTunnel.

## Benchmarks y rendimiento

Los resultados publicados corresponden al benchmark interno del CLI de SeaTunnel, con 100 tareas en 3 niveles de dificultad. Una tarea se considera superada si la configuracion parsea (L1), pasa el dry-run del motor (L2) y el trabajo finaliza en el motor real (L3), con un maximo de 3 reparaciones. Las ramas Qwen se evaluaron con 3 intentos por tarea e intervalo de confianza del 95 % por bootstrap de tareas.

| Modelo | CLI original | CLI mejorado (v2) |
|---|---:|---:|
| Qwen3.5-9B (base, thinking activado) | 37,0 | 44,7 |
| SeaTunnel-CLI-Qwen3.5-9B (este modelo) | 74,0 (66,7–81,3) | 78,0 (70,7–84,7) |
| Claude Sonnet 4.6 (referencia) | 57 | 81 |

Frente al modelo base con el mismo CLI, este modelo supera aproximadamente 40 tareas mas y falla en 2–4 que el base supera (McNemar pareado, p < 1e-8). El "CLI mejorado (v2)" anade correcciones de admision a la comprobacion de informacion faltante y al enrutamiento del planificador. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 20 GB de memoria de GPU.
- VRAM estimada para la version GGUF de 4 bits: aproximadamente 5,7 GB de pesos, apta para GPUs de 8 GB.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100, H100 para BF16; RTX 4090 (24 GB) tambien puede alojar el modelo en BF16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 y en GPUs de 8 GB mediante la version GGUF de 4 bits.
- Opciones de despliegue: vLLM (recomendado, con `--enable-auto-tool-choice --tool-call-parser qwen3_xml` y `--default-chat-template-kwargs '{"enable_thinking": false}'`), llama.cpp para la version GGUF, y cualquier servidor compatible con la API de OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark CLI SeaTunnel (v2) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SeaTunnel-CLI-Qwen3.5-9B | 8,95 B | 32.768 | 78,0 | Apache 2.0 | Hugging Face (SEZ9) |
| Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | 44,7 | Apache 2.0 | Hugging Face (Qwen) |
| Claude Sonnet 4.6 | no disponible | no disponible | 81 | Propietaria | API de Anthropic |

La comparativa se limita a estos tres modelos porque son los unicos con resultados publicados en el benchmark del CLI de SeaTunnel en la informacion disponible. No se dispone de datos de otros modelos especializados en ETL o generacion de configuraciones con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- "Superar" una tarea significa que el trabajo se ejecuta hasta el final; no se verifica que cada fila escrita sea semanticamente correcta.
- El entrenamiento cubre las mismas familias de conectores que el benchmark (con tablas y redacciones distintas), pero la generalizacion a combinaciones de conectores no vistas no se ha medido.
- Las puntuaciones se midieron en BF16; la version GGUF de 4 bits solo paso una prueba de humo de 3 tareas con un limite de 8 GB de VRAM, y la ejecucion completa del benchmark en 4 bits esta pendiente.
- Entrenamiento con una unica ejecucion y una unica semilla, lo que limita la robustez estadistica de los resultados.
- El modelo no se entreno con trazas de razonamiento; usarlo con el modo thinking activado puede degradar el rendimiento.
- Solo soporta ingles y chino; no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion en la generacion de configuraciones: el modelo puede producir parametros o conectores inexistentes, aunque el ciclo de reparacion contra el motor real mitiga parcialmente este riesgo.
- No se han documentado sesgos especificos, pero al derivar de Qwen3.5-9B puede heredar los sesgos del modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B.
- Para produccion, es necesario validar las configuraciones generadas contra el motor real y no confiar unicamente en la salida del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SEZ9/SeaTunnel-CLI-Qwen3.5-9B
- Version GGUF: https://huggingface.co/SEZ9/SeaTunnel-CLI-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de Apache SeaTunnel: https://github.com/apache/seatunnel
- Articulo sobre el CLI mejorado (v2): no disponible como enlace directo en la informacion proporcionada.
