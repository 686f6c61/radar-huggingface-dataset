# tauseefau/alkindex-4b-GGUF

## Resumen

Alkindex 4B es un ajuste fino de Qwen3-4B-Instruct-2507 orientado a tareas de Microsoft Fabric, Power BI, T-SQL y DAX. Lo desarrolla el usuario independiente tauseefau y se distribuye en formato GGUF bajo licencia Apache 2.0. El modelo está entrenado para operar dentro de un bucle de herramientas: consultar documentación, leer ficheros, ejecutar comandos de solo lectura de `fab` y `az`, y responder a partir de lo encontrado. Desde la versión v8 también genera planes de página de informes de Power BI en JSON (visuales, medidas, granularidad, filtros, top N) para que un validador los compruebe y ejecute sobre los datos.

El modelo resuelve un nicho muy concreto: asistentes locales para equipos que trabajan con el stack de datos de Microsoft y necesitan respuestas ancladas en documentación real en lugar de conocimiento memorizado. Con 4.022 millones de parámetros y una ventana de contexto configurada de 8.192 tokens, está pensado para ejecutarse en hardware modesto: el cuantizado Q4_K_M ocupa unos 2,5 GB y funciona en una GPU de 4 GB con offload parcial a CPU.

Es relevante para desarrolladores que quieran un agente pequeño, desplegable en local y con licencia permisiva, especializado en tool calling sobre Fabric. No es un modelo de propósito general: su valor está en el ajuste fino sobre transcripciones de uso de herramientas y en la publicación abierta de sus datos de entrenamiento y de las puntuaciones de cada versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (configurado en `num_ctx` por defecto; el modelo base admite más) |
| Tipos de cuantizacion | GGUF, con Q4_K_M como referencia publicada (unos 2,5 GB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,5 GB con varias cuantizaciones) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.000 millones de parámetros, y se ajusta mediante LoRA. La versión v4 usó LoRA en bf16 con longitud máxima de 8.192 tokens, 2 épocas y una RTX 4090 alquilada durante unas 2 horas. La versión v8 emplea LoRA de rango 16 sobre el mismo modelo base, 2 épocas y secuencias de hasta 8.192 tokens, con 5.555 ejemplos.

El conjunto de datos combina varias fuentes: 690 transcripciones de uso de herramientas grabadas por un modelo profesor (DeepSeek v4.1 flash) contra un workspace de Fabric de demostración, conservadas solo cuando la respuesta estaba anclada en la salida de las herramientas; 805 filas de ejemplos de T-SQL, DAX, enrutamiento de skills y respuesta sobre documentación; y, para v8, planes de página generados por el profesor sobre 21 datasets abiertos, retenidos únicamente si validaban y se ejecutaban en DuckDB y un juez consideraba que respondían a la petición. Los conjuntos de evaluación de Ofcom y los datasets sintéticos frescos nunca se usaron en entrenamiento. Los datos son públicos en el repositorio `tauseefau/alkindex-agent-data`.

La innovación principal no está en la arquitectura, sino en el pipeline de curación de datos: filtrado por anclaje en la salida de herramientas y validación ejecutable de los planes generados antes de incorporarlos al entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas ancladas en documentación recuperada mediante herramientas.
- Tool calling en formato Qwen: búsqueda en documentación, lectura de documentos, grep y ejecución de comandos de solo lectura de `fab` y `az`.
- Razonamiento multi-paso dentro de un bucle de agente: llamar a una herramienta, leer el resultado y decidir la siguiente acción.
- Generación de T-SQL y DAX a partir de un esquema dado.
- Planificación de páginas de informes de Power BI: produce JSON con visuales, medidas, granularidad, filtros y top N para validación automática.
- Enrutamiento de skills dentro del conjunto de herramientas de Fabric.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente local para consultas de Microsoft Fabric: el modelo recibe una pregunta, busca en la documentación con la herramienta de búsqueda y responde citando lo encontrado. Adecuado porque su entrenamiento prioriza respuestas ancladas en salida de herramientas frente a conocimiento memorizado.
- Generación de consultas DAX sobre un modelo semántico: dado el esquema de tablas, columnas y medidas, produce medidas DAX que se ejecutan y validan contra un modelo de demostración. Útil para analistas que iteran sobre medidas complejas.
- Escritura de T-SQL en pipelines de datos: traduce peticiones en lenguaje natural a consultas T-SQL usando el esquema proporcionado, con validación posterior en el motor.
- Planificación automática de páginas de Power BI: a partir de una petición y del esquema del modelo, genera un plan JSON que un checker valida y ejecuta sobre los datos. Encaja en flujos de creación asistida de informes.
- Agente de soporte interno sobre documentación técnica: integrado en un bucle de herramientas con acceso a los docs de Fabric, responde dudas operativas sin salir del entorno local.
- Enrutamiento de tareas en un asistente mayor: por su tamaño, puede actuar como clasificador de intención o router de skills antes de delegar en un modelo mayor como alkindex-9b.
- Despliegue en estaciones de trabajo con GPU modesta: con Q4_K_M (unos 2,5 GB) corre en 4 GB de VRAM con offload parcial y de forma notablemente más rápida con 6 GB o más, lo que permite uso offline en portátiles.

## Benchmarks y rendimiento

Resultados publicados por el autor para la versión v8, con Q4_K_M en Ollama y temperatura 0. Los planes de página se puntúan con un checker que exige que el plan parsee, encaje en el esquema y que cada consulta de visual se ejecute sobre los datos.

| Conjunto de prueba | Casos | v8 | v7 |
|---|---|---|---|
| Held-out: datasets de Ofcom, nunca en entrenamiento | 99 | 69,7% | 65,7% |
| Peticiones difíciles | 264 | 70,1% | 71,6% |
| Eval | 350 | 92,0% | 92,9% |
| Fresco: tres datasets de negocio sintéticos nuevos | 90 | 100% | 97,8% |

Uso de herramientas de Fabric (30 tareas held-out del conjunto v3, sin inicio de sesión en Fabric, por lo que los comandos `fab`/`az` no podían ejecutarse y las respuestas debían salir de la documentación):

| Modelo | Respondió | Usó herramienta | Anclado | Anclado con comandos en la respuesta |
|---|---|---|---|---|
| v8 | 97% | 100% | 83% | 6/10 |
| v4 | 100% | 100% | 80% | 6/12 |

Resultados de la versión v4 (con inicio de sesión en Fabric, por lo que los comandos sí podían ejecutarse; no comparables con la tabla anterior):

| Conjunto de prueba | Modelo | Respondió | Usó herramienta | Anclado |
|---|---|---|---|---|
| 30 tareas held-out (conjunto v3) | v4 | 100% | 100% | 100% |
| | v3 | 77% | 97% | 77% |
| | profesor (DeepSeek v4.1 flash) | 100% | 100% | 87% |
| 89 tareas held-out nuevas | v4 | 100% | 100% | 96% |
| | v3 | 90% | 100% | 83% |
| | profesor | no disponible | no disponible | 84% |

De las 119 tareas de prueba, 76 corresponden a skills no vistas en entrenamiento (v4 ancló 72 de 76; v3, 59 de 76). Solo 26 respuestas de v4 contenían comandos o rutas de API, y 22 de ellas estaban completamente ancladas. Tiempo mediano por tarea en una RTX 4090: 16-24 segundos.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa unos 2,5 GB en disco; con contexto de 8.192 tokens conviene reservar entre 3 y 4 GB de VRAM.
- Cabe en GPU de consumo: funciona en una GPU de 4 GB con offload parcial a CPU y es notablemente más rápida con 6 GB o más.
- GPU recomendadas: RTX 4090 para el mejor rendimiento (16-24 s por tarea en el benchmark del autor); cualquier GPU consumer con 6-8 GB o más es suficiente para uso interactivo.
- Despliegue: Ollama es la vía documentada (`ollama pull hf.co/tauseefau/alkindex-4b-GGUF:Q4_K_M`), con plantilla de chat y parámetros (temperatura 0, `num_ctx` 8192) incluidos en el repo. Al ser GGUF, también es compatible con llama.cpp y otros runners GGUF; vLLM y TGI requerirían los pesos en safetensors, no incluidos en este repo.
- Latencia y throughput: mediana de 16-24 s por tarea de agente en RTX 4090; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alkindex 4B (v8) | 4,02B | 8.192 configurados | Fabric, Power BI, DAX, tool calling | Apache 2.0 | GGUF en HF, Ollama |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | Mayor que 8.192 (no detallado en la información) | Propósito general | Apache 2.0 | HF, safetensors y GGUF |
| Alkindex 9B | No disponible | No disponible | Fabric, planificación de páginas (hermano mayor) | No disponible en la información | GGUF en HF |

El modelo base Qwen3-4B-Instruct-2507 es la alternativa natural para tareas generales; Alkindex 4B sacrifica generalidad por un ajuste específico en Fabric y tool calling, con datos y evaluaciones publicados. Alkindex 9B es la opción del mismo autor para planificación de páginas con mayor precisión.

## Limitaciones y advertencias

- Es un modelo de 4B: puede inventar comandos o nombres de columnas. Cualquier comando que sugiera debe revisarse antes de ejecutarlo.
- Rinde mejor dentro de un bucle de herramientas que le proporcione la documentación; sin herramientas recurre a lo memorizado y baja el anclaje.
- Solo soporta inglés según la model card.
- La ventana configurada por defecto es de 8.192 tokens; no se documentan en la información proporcionada pruebas por encima de ese valor.
- Los benchmarks son del autor, con conjuntos de prueba propios y un checker propio; no son comparables con evaluaciones estándar tipo MMLU o HumanEval, que no se publican.
- No es un producto oficial de Microsoft.
- Licencia Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- El rendimiento en tareas de Fabric depende de la disponibilidad de las herramientas y de la documentación indexada; los resultados v4 y v8 no son directamente comparables por diferencias en el entorno de prueba (con y sin inicio de sesión en Fabric).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tauseefau/alkindex-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo hermano mayor: https://huggingface.co/tauseefau/alkindex-9b-GGUF
- Código: https://github.com/tauseefau/alkindex
- Datos de entrenamiento: https://huggingface.co/datasets/tauseefau/alkindex-agent-data
- Apoyo al proyecto: https://buymeacoffee.com/fabriclocal
