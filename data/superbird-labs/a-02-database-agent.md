# superbird-labs/a-02-database-agent

## Resumen

Prospector 2B (identificador `superbird-labs/a-02-database-agent`) es un adaptador LoRA entrenado mediante GRPO sobre el modelo base Qwen3.5-2B, desarrollado por superbird labs. Su proposito es responder preguntas sobre una base de datos en lenguaje natural conduciendo un servidor MCP en vivo: el modelo lista las tablas, describe las columnas, escribe la consulta SQL y devuelve la respuesta, sin ver el esquema de antemano.

El modelo resuelve el problema de la navegacion autonoma de esquemas desconocidos mediante tool calling multi-turno, un escenario donde los modelos pequenos tienden a divagar hasta agotar el presupuesto de turnos. El ajuste con refuerzo (30 pasos de GRPO, LoRA r16) eleva la precision en un conjunto de 184 preguntas reservadas del 48,4% al 81,5%, reduciendo el numero de llamadas a herramientas y los casos sin respuesta.

Es relevante ahora porque demuestra que un modelo de 2B parametros, entrenado en una sola GPU L40S en 55 minutos, puede aprender a comprometerse con una respuesta verificable a traves de herramientas, con receta, prompt y recompensa completamente abiertos bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5 hybrid (24 capas en ritmo 3:1: 18 gated DeltaNet + 6 full attention, anchura 2048) |
| Parametros totales | 2B (modelo base); adaptador LoRA r16 (tamano de repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (presupuesto de entrenamiento: hasta 8 turnos de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida de 24 capas con un ritmo 3:1: 18 capas de gated DeltaNet (memoria de ejecucion rapida) y 6 capas de atencion completa, con anchura 2048. Sobre este base se entrena un adaptador LoRA de rango 16 mediante GRPO (Group Relative Policy Optimization), con tasa de aprendizaje 5e-5 y decaimiento coseno hasta una decima parte del valor inicial. El entrenamiento consta de 30 pasos, 16 preguntas por paso con 8 rollouts cada una, y hasta 8 turnos de 512 tokens por episodio, ejecutado en una unica GPU L40S en 55 minutos.

Los datos provienen de la base de datos Chinook (MIT) servida a traves de `mcp-server-sqlite` en modo solo lectura, con tres herramientas: `list_tables`, `describe_table` y `read_query`. La recompensa otorga 1 por la respuesta correcta en cualquier formulacion y 0 en caso contrario; los numeros deben coincidir al centimo y los nombres deben aparecer completos. Una respuesta que enumera conjeturas no puntua, lo que desincentiva el hedging. El conjunto reservado de evaluacion contiene 184 preguntas (20% de albumes, artistas y clientes no vistos en entrenamiento).

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de base de datos.
- Tool calling / function calling con el protocolo MCP (`list_tables`, `describe_table`, `read_query`).
- Razonamiento multi-paso autonomo: el modelo encadena llamadas a herramientas hasta obtener la respuesta, sin esquema previo.
- Escritura de consultas SQL sobre esquemas descubiertos dinamicamente.
- Respuesta en lenguaje natural con calculos numericos (por ejemplo, conversion de milisegundos a minutos).
- Soporte de modo thinking desactivable (`enable_thinking=False` en la configuracion recomendada).
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Consulta en lenguaje natural sobre bases de datos propias: el modelo se conecta a un servidor MCP sobre SQLite, PostgreSQL o una API interna, descubre el esquema y responde sin configuracion previa; es adecuado porque el kit de entrenamiento esta disenado para reentrenar sobre preguntas propias.
- Asistente de analitica auditable: cada respuesta procede de llamadas a herramientas registrables y reproducibles, no de memoria parametrica, lo que permite trazar el origen de cada cifra en entornos regulados.
- Plantilla de RL para agentes: sirve como referencia limpia para observar como GRPO ensena a un modelo pequeno a dejar de explorar y comprometerse con una respuesta, con receta, entorno y recompensa abiertos.
- Automatizacion de informes sobre bases de datos de catalogo: el modelo puede calcular agregados (duraciones, totales, conteos) y devolverlos en texto, util en pipelines de reporting internos.
- Evaluacion de agentes en entornos controlados: el conjunto de 184 preguntas reservadas y el servidor SQLite de referencia permiten reproducir la comparativa base frente a adaptador en entornos de investigacion.
- Asistente on-device para consultas estructuradas: al tratarse de un adaptador de 0,1 GB sobre un modelo de 2B, puede desplegarse en hardware modesto para consultas locales sobre datos embebidos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo / checkpoint | Respuesta correcta (184 reservadas) | Sin respuesta |
|---|---|---|
| Base Qwen3.5-2B | 48,4% | 0,0% |
| Paso 10 | 69,0% | 0,0% |
| Paso 20 | 78,8% | 1,1% |
| Paso 30 (Prospector) | 81,5% | 0,5% |
| Paso 40 | 77,7% | 4,9% |

Evaluacion externa (servido fuera del bucle de entrenamiento, mismas 184 preguntas): base 52,7% frente a adaptador 89,1%; 4,7 llamadas a herramientas por pregunta frente a 5,8; 14 preguntas sin respuesta frente a 68. Decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros y el adaptador ocupa 0,1 GB, por lo que la inferencia en bfloat16 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en bfloat16; el entrenamiento se realizo en una L40S.
- Compatibilidad con GPU de consumo: si, el modelo de 2B con adaptador LoRA cabe en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base), o `surogate serve Qwen/Qwen3.5-2B --enable-auto-tool-choice` con el adaptador cargado en tiempo de ejecucion. No se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prospector 2B (este) | 2B + LoRA r16 | No disponible | 81,5% en 184 preguntas Chinook (autor) | Apache-2.0 | Hugging Face, pesos abiertos |
| Base Qwen3.5-2B | 2B | No disponible | 48,4% en el mismo conjunto | Apache-2.0 | Hugging Face |
| cetusian/octorig-2b | 2B | No disponible | Publicado como equivalente segun el autor | No disponible | Hugging Face |
| superbird-labs/tracker | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables de otros modelos en la informacion proporcionada para tareas equivalentes de agente de base de datos.

## Limitaciones y advertencias

- Entrenado sobre una unica base de datos (Chinook) y 15 tipos de pregunta; un esquema o tipo de pregunta nuevo requiere reentrenamiento.
- Los nombres deben coincidir exactamente con el almacenado; una grafia distinta se considera incorrecta.
- Resultados basados en una sola ejecucion y una sola semilla; el autor advierte de varios puntos de variabilidad.
- El conjunto de evaluacion es pequeno (184 preguntas) y los resultados no estan verificados de forma independiente.
- Riesgo de alucinacion en nombres y cifras si el modelo no completa la cadena de herramientas; el entrenamiento penaliza las conjeturas, pero no las elimina.
- Solo soporta ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion; el modelo base Qwen3.5-2B tiene su propia licencia que debe respetarse.
- El adaptador requiere cargarse sobre el modelo base exacto Qwen3.5-2B; no es un modelo autonomo.
- El prompt de entrenamiento debe replicarse (incluyendo `enable_thinking=False`) para obtener el rendimiento reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/a-02-database-agent
- Modelo equivalente: https://huggingface.co/cetusian/octorig-2b
- Demostracion (Space): https://huggingface.co/spaces/cetusian/model-hangar
- Documentacion y receta: https://docs.superbirdlabs.com/models/a-02/
- Guia de ejecucion offline: https://docs.superbirdlabs.com/models/a-02/#run-it
- Otros modelos de superbird labs: https://superbirdlabs.com/releases
- Servicios empresariales: https://superbirdlabs.com/business
- Motor surogate: https://github.com/invergent-ai/surogate
- Kit MCP de surogate: https://docs.surogate.ai/engine/examples/kits/mcp/
- Base de datos Chinook: https://github.com/lerocha/chinook-database
- mcp-server-sqlite: https://pypi.org/project/mcp-server-sqlite/
- Protocolo MCP: https://modelcontextprotocol.io
