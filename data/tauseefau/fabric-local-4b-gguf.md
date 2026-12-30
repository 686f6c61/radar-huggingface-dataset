# tauseefau/fabric-local-4b-GGUF

## Resumen

Alkindex 4B (GGUF) es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario tauseefau, orientado a tareas de Microsoft Fabric, Power BI y T-SQL/DAX. El modelo esta disenado para funcionar como asistente local que responde preguntas sobre Fabric llamando a herramientas (busqueda en documentacion, lectura de documentos, grep y comandos de solo lectura `fab`/`az`) y respondiendo a partir de lo recuperado. Desde la version v8 tambien planifica paginas de informes de Power BI generando planes JSON con visuales, medidas, granularidad y filtros.

El modelo se distribuye en formato GGUF con cuantizacion Q4_K_M (aproximadamente 2,5 GB), lo que permite ejecutarlo con Ollama en GPU consumer de 4 GB con descarga parcial a CPU y con mayor velocidad a partir de 6 GB. La version principal del repositorio es la v11, que anade visuales combo, scatter, matrix y map al planificador de paginas. Es relevante para desarrolladores que necesitan un asistente de analitica y BI ejecutable en local, sin depender de APIs en la nube, y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste fino LoRA sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible de forma verificada (modelo base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en `params` de Ollama; entrenado con secuencias de hasta 8192) |
| Tipos de cuantizacion | Q4_K_M (version principal); no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se ajusta mediante LoRA. La version v4 se entreno con LoRA en bf16, longitud maxima de 8192, 2 epocas, en una unica RTX 4090 alquilada durante aproximadamente 2 horas. La version v8 uso LoRA de rango 16 sobre el mismo modelo base, 2 epocas y secuencias de hasta 8192 tokens, con un conjunto de 5555 ejemplos.

Los datos de entrenamiento combinan transcripciones de uso de herramientas (690 transcripciones grabadas por un modelo profesor contra un espacio de trabajo demo de Fabric, conservadas solo cuando la respuesta estaba fundamentada en la salida de las herramientas), 805 filas de T-SQL, DAX, enrutamiento de skills y respuestas sobre documentacion, y planes de pagina generados por el modelo profesor (DeepSeek v4.1 flash) sobre 21 conjuntos de datos abiertos, validados en DuckDB y juzgados por un evaluador, junto con respuestas DAX ejecutadas sobre un modelo semantico de demo. Los conjuntos de evaluacion Ofcom y los conjuntos sinteticos nuevos nunca se usaron para entrenamiento. El dataset es publico en tauseefau/alkindex-agent-data.

## Capacidades

- Generacion de texto conversacional en ingles.
- Uso de herramientas (tool calling) en el formato de tool-call de Qwen, con bucle de agente: busqueda en documentacion, lectura de documentos, grep y ejecucion de comandos de solo lectura `fab`/`az`.
- Planificacion de paginas de informes de Power BI: genera un plan JSON con visuales, medidas, granularidad, filtros y Top N para que un validador lo compruebe y lo ejecute sobre los datos.
- Generacion de T-SQL y DAX a partir de un esquema dado.
- Visuales soportados en la version v11: ademas de los de versiones previas, combo, scatter, matrix y map.
- Razonamiento multi-paso dentro de un bucle de herramientas con salida fundamentada en la documentacion recuperada.
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Asistente de documentacion de Microsoft Fabric en local: el modelo consulta las guias mediante herramientas y responde citando comandos y rutas de API recuperadas, util para equipos que no pueden enviar consultas a la nube.
- Generacion de T-SQL y DAX: a partir del esquema de tablas, columnas y medidas del modelo semantico, produce consultas para informes o validaciones de datos.
- Planificacion automática de paginas de Power BI: recibe la peticion del usuario y el esquema del modelo y devuelve un plan JSON con visuales, granularidad, filtros y Top N que una aplicacion valida y ejecuta en DuckDB.
- Automatizacion de operaciones de solo lectura en Fabric mediante `fab`/`az`: el modelo puede proponer comandos para consultar el estado del espacio de trabajo, integrarse en un bucle de agente que ejecuta y devuelve resultados.
- Evaluacion de visualizaciones en pipelines de analitica: el plan JSON se ejecuta en un validador antes de desplegar un informe, reduciendo errores de esquema y de consulta.
- Asistente local para analistas de datos: ejecutable en un portatil con GPU de 6 GB mediante Ollama, con temperatura 0 y contexto de 8192 tokens para mantener conversaciones sobre esquemas y planes de informe.
- Generacion de contenido DAX verificado: entrenado con respuestas DAX ejecutadas y evaluadas sobre un modelo semantico de demo, apropiado para proponer medidas que luego se comprueban en el motor real.

## Benchmarks y rendimiento

Resultados de la version v11 (Q4_K_M, temperatura 0, evaluados los dias 28 a 30 de diciembre de 2026 con la misma version de la aplicacion Alkindex):

| Conjunto de prueba | Casos | 4B v11 | 4B v8 |
|---|---|---|---|
| Held-out: conjuntos Ofcom nunca en entrenamiento | 99 | 73 (73,7%) | 65 (65,7%) |
| Peticiones dificiles sobre tablas enlazadas | 144 | 118 (81,9%) | 119 (82,6%) |
| Preguntas trampa con respuesta conocida | 49 | 47 | no reevaluado |

Resultados de la version v8 (Q4_K_M en Ollama, temperatura 0, mismo validador para v7 y v8):

| Conjunto de prueba | Casos | v8 | v7 |
|---|---|---|---|
| Held-out: conjuntos Ofcom | 99 | 69,7% | 65,7% |
| Peticiones dificiles | 264 | 70,1% | 71,6% |
| Eval | 350 | 92,0% | 92,9% |
| Fresh: tres conjuntos sinteticos nuevos | 90 | 100% | 97,8% |

Uso de herramientas en Fabric (30 tareas held-out del conjunto v3, sin inicio de sesion en Fabric, por lo que `fab`/`az` no podian ejecutarse):

| Modelo | Respondidas | Uso de herramienta | Fundamentadas | Fundamentadas con comandos |
|---|---|---|---|---|
| v8 | 97% | 100% | 83% | 6/10 |
| v4 | 100% | 100% | 80% | 6/12 |

Resultados de v4 con inicio de sesion en Fabric (bucle de agente sobre documentacion de skills, Q4_K_M en Ollama, temperatura 0):

| Conjunto de prueba | Modelo | Respondidas | Uso de herramienta | Fundamentadas |
|---|---|---|---|---|
| 30 tareas held-out (conjunto v3) | v4 | 100% | 100% | 100% |
| 30 tareas held-out (conjunto v3) | v3 | 77% | 97% | 77% |
| 30 tareas held-out (conjunto v3) | profesor (DeepSeek v4.1 flash) | 100% | 100% | 87% |
| 89 tareas held-out nuevas | v4 | 100% | 100% | 96% |
| 89 tareas held-out nuevas | v3 | 90% | 100% | 83% |
| 89 tareas held-out nuevas | profesor | no disponible | no disponible | 84% |

Nota del autor: la version v9 experimental (77,8% held-out, 50,0% hard, DAX 34/98) puntuo por debajo de v8 y se conserva solo como referencia.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa aproximadamente 2,5 GB; cabe en una GPU de 4 GB con descarga parcial a CPU y es notablemente mas rapida con 6 GB o mas.
- GPU recomendadas: RTX 4090 (medicion del autor en v4: mediana de 16 a 24 segundos por tarea), GPU consumer de 6 GB o mas para ejecucion comoda; GPU de 4 GB como minimo con offload parcial.
- Cabe en GPU consumer: si, en el rango de 4 a 6 GB segun el nivel de descarga a CPU.
- Opciones de despliegue: Ollama (flujo principal, con `template` y `params` incluidos en el repositorio), cualquier runtime compatible con GGUF; no se detallan configuraciones para vLLM o TGI.
- Latencia y throughput: mediana de 16 a 24 segundos por tarea en RTX 4090 para la version v4 en bucle de herramientas; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alkindex 4B (este) | Base Qwen3-4B | 8192 | v11: 73,7% held-out, 81,9% hard, 47/49 trampa | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Alkindex 9B (hermano) | Base de 9B | no disponible | descrito como mas grande y preciso para planificacion de paginas; sin cifras en esta ficha | no disponible | GGUF en Hugging Face (tauseefau/alkindex-9b-GGUF) |
| Qwen3-4B-Instruct-2507 (modelo base) | 4B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelo profesor (DeepSeek v4.1 flash) | no disponible | no disponible | 87% fundamentadas (v4, 30 tareas), 84% (v4, 89 tareas) | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de 4B: puede inventar comandos o nombres de columnas; conviene revisar cualquier comando que proponga.
- Rinde mejor dentro de un bucle de herramientas que le proporcione la documentacion; sin herramientas recurre a conocimiento memorizado y la fundamentacion cae.
- Solo declara ingles como idioma; el rendimiento en castellano no esta documentado.
- La ventana de contexto configurada en Ollama es de 8192 tokens; conversaciones o esquemas mas largos requieren truncado o aumentar `num_ctx` con el coste de memoria correspondiente.
- No es un producto oficial de Microsoft.
- Los benchmarks de v8 se midieron con una version anterior del codigo de la aplicacion, por lo que no son directamente comparables con los de v11.
- La version v9 del repositorio es experimental y obtiene peores resultados que v8; no se recomienda para produccion.
- No hay advertencias de sesgo especificas documentadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tauseefau/fabric-local-4b-GGUF
- Modelo base Qwen/Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Hermano de 9B: https://huggingface.co/tauseefau/alkindex-9b-GGUF
- Repositorio de codigo: https://github.com/tauseefau/alkindex
- Dataset de entrenamiento: https://huggingface.co/datasets/tauseefau/alkindex-agent-data
- Apoyo al autor: https://buymeacoffee.com/fabriclocal
