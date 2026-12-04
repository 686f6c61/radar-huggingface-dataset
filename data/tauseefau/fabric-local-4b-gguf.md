# tauseefau/fabric-local-4b-GGUF

## Resumen

fabric-local-4b es un ajuste fino de Qwen3-4B-Instruct-2507 orientado a tareas de Microsoft Fabric: responder preguntas sobre la plataforma invocando herramientas (busqueda en documentacion, lectura de documentos, grep y ejecucion de comandos de solo lectura `fab`/`az`) y generar T-SQL y DAX a partir de un esquema dado. Lo desarrolla el usuario independiente tauseefau y se distribuye en formato GGUF con licencia Apache 2.0, lo que facilita su despliegue local sin dependencias de servicios en la nube.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales, y se ha especializado mediante LoRA en bf16 sobre un corpus de transcripciones de uso de herramientas generadas por un modelo profesor contra un espacio de trabajo de demostracion de Fabric. La ventana de contexto declarada en la configuracion de Ollama es de 8192 tokens, coherente con la longitud maxima usada durante el entrenamiento.

Su relevancia actual reside en el nicho: un asistente pequeno (2,5 GB en Q4_K_M) que cabe en GPUs de consumo y que prioriza la fidelidad al output de las herramientas frente a la memorizacion, con una metrica explicita de "groundedness" (cada comando, ruta de API o flag de la respuesta debe aparecer en lo que devolvieron las herramientas). Es, por tanto, un ejemplo de ajuste fino de bajo coste para agentes de dominio cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (configurado en Ollama; max length de entrenamiento 8192) |
| Tipos de cuantizacion | GGUF; se distribuye Q4_K_M (aproximadamente 2,5 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (plantilla de chat y parametros de Qwen incluidas en el repo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507 y se ha adaptado con un LoRA en bf16, longitud maxima de 8192 tokens, 2 epocas y aproximadamente 2 horas de entrenamiento en una unica RTX 4090 alquilada. No se trata de un MoE ni de una arquitectura hibrida: es un ajuste fino de instrucciones sobre un modelo base denso de 4B.

Los datos de la version v4 combinan 690 transcripciones de uso de herramientas registradas por un modelo profesor (DeepSeek v4.1 flash) contra un espacio de trabajo de demostracion de Fabric, conservadas solo cuando la respuesta estaba fundamentada en el output de las herramientas, mas 805 filas de ejemplos de T-SQL, DAX, enrutamiento de skills y respuesta documental. El dataset es publico en tauseefau/fabric-agent-data. La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline de filtrado por groundedness: se descartan las trayectorias del profesor que no se apoyan en evidencia devuelta por las herramientas, lo que explica que el alumno de 4B supere al profesor en esa metrica en los conjuntos de evaluacion.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Qwen y formato de tool calling compatible con Ollama.
- Tool calling / function calling para busqueda en documentacion, lectura de documentos, grep y ejecucion de comandos de solo lectura `fab` y `az`.
- Razonamiento multi-paso dentro de un bucle de agente: invocar herramienta, leer resultado y responder a partir de el.
- Generacion de T-SQL y DAX a partir de un esquema proporcionado.
- Enrutamiento de skills dentro del dominio de Microsoft Fabric (seleccion de la habilidad o documento adecuado).
- Respuesta documental: sintesis de contenido recuperado de la documentacion de Fabric.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Asistente de operaciones de Microsoft Fabric: el modelo recibe una pregunta del usuario, invoca la busqueda de documentacion o comandos `fab` de solo lectura y responde citando lo devuelto, lo que reduce comandos inventados en comparacion con un modelo generico de 4B.
- Generacion de T-SQL sobre un esquema conocido: se le pasa el DDL de las tablas y produce consultas; util en equipos de analitica que trabajan sobre un lakehouse o warehouse de Fabric.
- Generacion de medidas DAX: a partir de un modelo tabular descrito en el prompt, redacta medidas para informes de Power BI integrados en Fabric.
- Agente local en estaciones de trabajo con GPU modesta: con Q4_K_M (2,5 GB) funciona en una GPU de 4 GB con offload parcial a CPU y de forma notablemente mas rapida con 6 GB o mas, lo que permite desplegarlo en portatiles de desarrollo.
- Automatizacion de soporte interno sobre documentacion propia: el patron de busqueda, lectura y respuesta fundamentada es reutilizable para cualquier base documental si se reentrena o se adapta el conjunto de herramientas.
- Evaluacion de pipelines de agentes: al publicar el dataset y las metricas de groundedness, sirve como referencia para comparar estrategias de filtrado de datos en ajustes finos de tool calling.
- Prototipado rapido con Ollama: el repo incluye plantilla de chat y parametros (temperatura 0, num_ctx 8192), de modo que `ollama pull` deja el modelo listo para pruebas sin configuracion adicional.

## Benchmarks y rendimiento

Resultados publicados por el autor (v4, bucle de agente sobre los documentos de skills de Fabric, Q4_K_M en Ollama, temperatura 0). "Grounded" significa que todo comando, ruta de API y flag de la respuesta aparece en lo que devolvieron las herramientas.

| Conjunto de prueba | Modelo | Respondidas | Uso de herramienta | Grounded |
|---|---|---|---|---|
| 30 tareas reservadas (set v3) | v4 | 100% | 100% | 100% |
| 30 tareas reservadas (set v3) | v3 | 77% | 97% | 77% |
| 30 tareas reservadas (set v3) | profesor (DeepSeek v4.1 flash) | 100% | 100% | 87% |
| 89 tareas nuevas reservadas | v4 | 100% | 100% | 96% |
| 89 tareas nuevas reservadas | v3 | 90% | 100% | 83% |
| 89 tareas nuevas reservadas | profesor | no disponible | no disponible | 84% |

Datos adicionales: 76 de las 119 tareas de prueba corresponden a skills no vistas en entrenamiento (v4: 72/76 grounded; v3: 59/76). Solo 26 respuestas de v4 contenian comandos o rutas de API, y 22 de ellas estaban totalmente fundamentadas. Tiempo mediano por tarea en una RTX 4090: 16-24 s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa aproximadamente 2,5 GB en disco y en memoria; con overhead de contexto de 8192 tokens conviene reservar 3,5-4 GB.
- GPU de consumo: funciona en una GPU de 4 GB con offload parcial a CPU; el autor indica que es mucho mas rapido con 6 GB o mas. Una RTX 4090 ejecuta el bucle de agente completo en 16-24 s medianos por tarea.
- GPU de datacenter: A100 o H100 no son necesarias para este tamano; cualquier GPU con 8 GB o mas permite mantener el modelo entero en VRAM.
- Despliegue: Ollama es la via documentada (`ollama pull hf.co/tauseefau/fabric-local-4b-GGUF:Q4_K_M`). Al ser GGUF, tambien es compatible con llama.cpp; vLLM y TGI requeririan convertir los pesos a safetensors, no incluidos en el repo.
- Latencia y throughput: no se han publicado mediciones de tokens por segundo; el unico dato disponible es el tiempo mediano por tarea del bucle de agente en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fabric-local-4b (este) | 4,02B | 8192 | Tool calling especializado en Microsoft Fabric, T-SQL y DAX | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible en la informacion | Instrucciones generales y tool calling generico | Apache 2.0 | safetensors y GGUF |
| Qwen3-4B-Instruct-2507 sin ajuste en bucle de agente | 4,02B | no disponible en la informacion | Mismo modelo base sin datos de Fabric | Apache 2.0 | safetensors y GGUF |
| Modelo profesor (DeepSeek v4.1 flash) | no disponible | no disponible | Generacion de trayectorias de herramienta de alta calidad | no disponible | servicio propietario |

La comparacion relevante es contra el modelo base: el ajuste no cambia el tamano ni el contexto, sino la tasa de respuestas fundamentadas en el dominio de Fabric (100% y 96% en los dos conjuntos frente a 77% y 83% de la version anterior v3, y 87%/84% del profesor). No se dispone de comparaciones con otros ajustes de 4B para Fabric en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de 4B: puede inventar comandos o nombres de columna. El propio autor recomienda verificar cualquier cosa que indique ejecutar.
- Rinde mejor dentro de un bucle de herramientas que le proporcione la documentacion; sin herramientas recurre a lo memorizado y baja la calidad.
- Idioma limitado al ingles segun la model card; no se declara soporte de castellano.
- Contexto de 8192 tokens: insuficiente para esquemas muy grandes o documentacion extensa sin trocear.
- No es un producto oficial de Microsoft; el nombre "fabric" no implica respaldo de la compania.
- Licencia Apache 2.0, igual que el modelo base, por lo que el uso comercial esta permitido con las obligaciones habituales de atribucion y aviso de licencia.
- Riesgo de alucinacion en rutas de API y flags cuando la herramienta no devuelve evidencia; la metrica de groundedness no es del 100% en el conjunto de 89 tareas nuevas (96%).
- El repo no incluye pesos en safetensors, solo GGUF, lo que limita el despliegue en servidores de inferencia que no aceptan ese formato sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tauseefau/fabric-local-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo: https://github.com/tauseefau/fabric-local
- Dataset de entrenamiento: https://huggingface.co/datasets/tauseefau/fabric-agent-data
