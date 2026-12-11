# tauseefau/fabric-local-4b-GGUF

## Resumen

fabric-local-4b es un ajuste fino de Qwen3-4B-Instruct-2507 orientado a tareas de Microsoft Fabric, Power BI, T-SQL y DAX. Lo desarrolla el usuario independiente tauseefau y se distribuye en formato GGUF para su uso local con Ollama. El modelo está entrenado para operar dentro de un bucle de herramientas: buscar en la documentación, leer documentos, ejecutar comandos de solo lectura de `fab`/`az` y responder a partir de lo que encuentra, además de generar T-SQL y DAX a partir de un esquema dado. Desde la versión v8 también planifica páginas de informes de Power BI en formato JSON validable.

El modelo resuelve un problema muy concreto: dar a equipos de analítica y BI un asistente local, sin dependencia de la nube, que conozca el vocabulario y los flujos de Microsoft Fabric. Con 4.022 millones de parámetros, contexto de 8.192 tokens y cuantización Q4_K_M de unos 2,5 GB, puede ejecutarse en GPU de consumo modestas. La licencia Apache 2.0 del modelo base facilita su integración en entornos corporativos.

Es relevante ahora porque demuestra que un modelo pequeño especializado, con datos de entrenamiento curados y verificados, puede superar en su nicho a modelos generalistas mucho mayores en tareas de tool calling con grounding. No es un producto oficial de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507), ajuste fino con LoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (num_ctx configurado en Ollama) |
| Tipos de cuantizacion | GGUF; se distribuye Q4_K_M (unos 2,5 GB), otras variantes GGUF segun el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla de chat y parametros de Ollama incluidos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.000 millones de parametros, y se ajusta mediante LoRA. La version v4 se entreno en bf16 LoRA con longitud maxima de 8.192 tokens, 2 epocas, en una RTX 4090 alquilada durante unas 2 horas. La version v8 usa LoRA de rango 16, 2 epocas y secuencias de hasta 8.192 tokens sobre 5.555 ejemplos.

Los datos de la v4 combinan 690 transcripciones de uso de herramientas grabadas por un modelo profesor (DeepSeek v4.1 flash) contra un workspace de Fabric de demostracion, conservadas solo cuando la respuesta estaba fundamentada en la salida de las herramientas, mas 805 filas de ejemplos de T-SQL, DAX, enrutamiento de skills y respuesta documental. La v8 anade planes de pagina generados por el profesor sobre 21 datasets abiertos, validados y ejecutados en DuckDB y juzgados por un evaluador, ademas de respuestas DAX ejecutadas sobre un modelo semantico de demostracion. Los conjuntos de evaluacion de Ofcom y los datasets sinteticos nuevos nunca se usaron en entrenamiento. El dataset es publico en tauseefau/fabric-agent-data.

## Capacidades

- Tool calling en formato Qwen: busqueda en documentacion, lectura de documentos, grep y ejecucion de comandos de solo lectura de `fab`/`az`.
- Respuesta fundamentada (grounded): las respuestas se construyen a partir de la salida de las herramientas, no solo de conocimiento memorizado.
- Generacion de T-SQL y DAX a partir de un esquema de tablas, columnas y medidas.
- Planificacion de paginas de informes de Power BI en JSON: visuales, medidas, granularidad, filtros y top N, pensado para validacion por un checker.
- Enrutamiento de skills y respuesta documental sobre la documentacion de Fabric.
- Conversacion multi-turno con plantilla de chat compatible con Ollama.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Asistente de documentacion de Fabric: el modelo recibe una pregunta del usuario, lanza busquedas y lecturas sobre la documentacion y responde citando lo encontrado, lo que reduce respuestas inventadas en comparacion con un modelo generalista sin herramientas.
- Generacion de T-SQL en produccion: dado el esquema de un lakehouse o warehouse, produce consultas listas para revision; encaja en pipelines donde un humano o un linter valida antes de ejecutar.
- Generacion de DAX para modelos semanticos: a partir de tablas, columnas y medidas, propone expresiones DAX que pueden probarse contra un modelo de demostracion antes de desplegarse.
- Planificacion de paginas de Power BI: recibe una peticion y el esquema del modelo y devuelve un plan JSON con visuales, medidas, granularidad y filtros que un checker valida y ejecuta sobre los datos.
- Automatizacion de operaciones de solo lectura en Fabric: dentro de un bucle de agente, ejecuta comandos `fab`/`az` de consulta para responder preguntas sobre el estado de un workspace.
- Formacion y soporte interno: al ser local y ligero, puede desplegarse en el portatil de un analista como asistente de consulta sin enviar datos a la nube.
- Prototipado de agentes de BI: sirve como componente de bajo coste para validar flujos de tool calling antes de escalar a modelos mayores como el hermano fabric-local-9b.

## Benchmarks y rendimiento

Resultados publicados por el autor (v8, Q4_K_M en Ollama, temperatura 0). Los planes de pagina se puntuan con un checker: el plan debe parsear, ajustarse al esquema y todas las consultas de los visuales deben ejecutarse sobre los datos.

| Conjunto de prueba | Casos | v8 | v7 |
|---|---|---|---|
| Held-out: datasets Ofcom, nunca en entrenamiento | 99 | 69,7% | 65,7% |
| Peticiones dificiles | 264 | 70,1% | 71,6% |
| Eval | 350 | 92,0% | 92,9% |
| Fresh: tres datasets sinteticos nuevos | 90 | 100% | 97,8% |

Uso de herramientas de Fabric (30 tareas held-out del conjunto v3, sin inicio de sesion en Fabric, por lo que los comandos `fab`/`az` no podian ejecutarse):

| Modelo | Respondio | Uso herramienta | Fundamentado | Fundamentado con comandos |
|---|---|---|---|---|
| v8 | 97% | 100% | 83% | 6/10 |
| v4 | 100% | 100% | 80% | 6/12 |

Resultados de la v4 (con inicio de sesion en Fabric, comandos ejecutables; no comparables con la tabla anterior):

| Conjunto de prueba | Modelo | Respondio | Uso herramienta | Fundamentado |
|---|---|---|---|---|
| 30 tareas held-out (v3) | v4 | 100% | 100% | 100% |
| | v3 | 77% | 97% | 77% |
| | profesor (DeepSeek v4.1 flash) | 100% | 100% | 87% |
| 89 tareas held-out nuevas | v4 | 100% | 100% | 96% |
| | v3 | 90% | 100% | 83% |
| | profesor | no disponible | no disponible | 84% |

De las 119 tareas de prueba, 76 corresponden a skills no vistas en entrenamiento (v4: 72/76 fundamentadas; v3: 59/76). Solo 26 respuestas de v4 contenian comandos o rutas de API, y 22 de ellas estaban totalmente fundamentadas. Tiempo mediano por tarea en una RTX 4090: 16-24 segundos.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa unos 2,5 GB en disco; con overhead de contexto y KV cache, alrededor de 3-4 GB para 8.192 tokens.
- GPU de consumo: funciona en una GPU de 4 GB con offload parcial a CPU; es notablemente mas rapido con 6 GB o mas.
- GPU recomendadas: RTX 4090 (referencia del autor, 16-24 s por tarea), RTX 3060/4060 con 8-12 GB para uso comodo; A100/H100 no son necesarias para este tamano.
- Despliegue: Ollama es la via principal (el repo incluye plantilla de chat y parametros); tambien es compatible con llama.cpp y otros runners GGUF.
- Latencia y throughput: tiempo mediano de 16-24 s por tarea de agente en RTX 4090; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fabric-local-4b (este) | 4.022 M | 8.192 | Fabric, Power BI, T-SQL, DAX, tool calling | Apache 2.0 | GGUF en Hugging Face |
| fabric-local-9b | no disponible | no disponible | Mismo nicho, planificacion de paginas mas precisa | no disponible | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | Generalista con tool calling | Apache 2.0 | Pesos completos y GGUF |
| DeepSeek v4.1 flash (profesor) | no disponible | no disponible | Generalista usado como profesor | no disponible | no disponible |

El modelo supera a su profesor en fundamentacion en el conjunto v3 (100% frente a 87%) y en el conjunto nuevo (96% frente a 84%), a costa de ser mucho menor. Frente a Qwen3-4B-Instruct-2507 sin ajustar no hay comparacion publicada en la model card.

## Limitaciones y advertencias

- Es un modelo de 4B: puede inventar comandos o nombres de columna; hay que verificar cualquier cosa que sugiera ejecutar.
- Rinde mejor dentro de un bucle de herramientas que le proporcione la documentacion; sin herramientas recurre a lo memorizado.
- Idiomas: solo ingles; no se ha validado su comportamiento en castellano.
- No es un producto oficial de Microsoft; el soporte depende del autor.
- El contexto esta configurado en 8.192 tokens en Ollama; peticiones que requieran mas documentacion pueden truncarse.
- Los benchmarks son del autor y con checkers propios; los resultados de v4 y v8 no son directamente comparables entre si por diferencias en el entorno (inicio de sesion en Fabric).
- Riesgo de alucinacion en nombres de columnas, medidas y rutas de API, especialmente fuera de los dominios cubiertos por el entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la calidad en dominios ajenos a Fabric/Power BI no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tauseefau/fabric-local-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Hermano mayor (9B): https://huggingface.co/tauseefau/fabric-local-9b-GGUF
- Codigo: https://github.com/tauseefau/fabric-local
- Dataset: https://huggingface.co/datasets/tauseefau/fabric-agent-data
- Apoyo al proyecto: https://buymeacoffee.com/fabriclocal
