# Xylolabs/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B, una publicacion de Xylolabs que empaqueta el modelo base de Nanbeige para su uso con llama.cpp. El modelo subyacente es un transformer compacto de tipo "Looped Transformer" con 3.000 millones de parametros no de embedding (4.169.800.704 parametros totales segun los metadatos del Hub), disenado como modelo agentico para codigo, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento.

La relevancia de esta version radica en que permite ejecutar el modelo en hardware de consumo mediante cuantizaciones que van de Q8_0 a IQ3_M, con mapas de precision por tensor e imatrix, y con soporte nativo en llama.cpp para las dos pasadas en bucle sobre sus 22 capas de transformer. El autor publica mediciones de divergencia KL frente a BF16 en WikiText-2, chat y texto reservado, lo que permite elegir el compromiso entre tamano y fidelidad numerica de forma informada.

La ficha se centra en la version GGUF, pero incluye los datos disponibles del modelo base Nanbeige4.3-3B, ya que la model card de Xylolabs incorpora la del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura Looped Transformer (22 capas de transformer con dos pasadas en bucle) |
| Parametros totales | 4.169.800.704 (metadatos del Hub); 3B parametros no de embedding segun la model card del modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y emplea una arquitectura Looped Transformer: 22 capas de transformer que se ejecutan en dos pasadas en bucle, lo que aumenta la profundidad efectiva de computo sin incrementar el numero de parametros. La version GGUF de Xylolabs implementa ambas pasadas de forma nativa en llama.cpp, lo que exige una version del runtime igual o posterior al commit `1579b025`.

El entrenamiento del modelo base combina SFT y RL, con una etapa intermedia de On-Policy Distillation (OPD) desde Nanbeige4.3-33B. La OPD empareja alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta, y centra la curacion de datos en turnos criticos, dificiles y propensos a error donde el profesor destaca y el estudiante aun falla. El numero de tokens de entrenamiento y la composicion del dataset no estan disponibles en la informacion proporcionada. La model card menciona un modo "Non-Thinking" rapido para flujos locales, aunque no se detallan los detalles de su implementacion.

## Capacidades

- Generacion de texto conversacional y razonamiento.
- Programacion y generacion de codigo, segun la model card del modelo base.
- Uso de herramientas (tool use) y comportamiento agentico.
- Trabajo de oficina profesional y tareas de investigacion profunda.
- Tareas de horizonte largo y de alta dificultad ("hard long-horizon tasks").
- Modo Non-Thinking para respuestas rapidas en entornos locales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o terminales mediante llama-server, aprovechando su entrenamiento en programacion y tool use para autocompletar, explicar y refactorizar codigo sin salir de la maquina del desarrollador.
- Agentes de automatizacion de escritorio: con 3B parametros no de embedding y soporte de tool calling, es viable ejecutar agentes que orquesten tareas de oficina (hojas de calculo, documentos, correo) en portatiles con GPU de consumo.
- Investigacion profunda asistida: el modelo esta entrenado para tareas de deep research y razonamiento de horizonte largo, por lo que puede encadenar busquedas, sintesis y verificacion en pipelines multi-paso.
- Despliegue en entornos con memoria limitada: las cuantizaciones Q3_K_M e IQ3_M (por debajo de 4,5 bits por peso) permiten ejecutar el modelo en equipos con poca VRAM o incluso en CPU, a costa de mayor divergencia KL frente a BF16.
- Servicio de chat conversacional autoalojado: con llama-server y `-ngl 99` se expone una API compatible con endpoints en localhost, adecuada para prototipos y demos internas.
- Evaluacion comparativa de cuantizaciones: los datos de KL y de aciertos publicados por Xylolabs permiten seleccionar la cuantizacion optima segun el presupuesto de memoria y el requisito de fidelidad en un pipeline de CI.

## Benchmarks y rendimiento

La model card de Xylolabs publica mediciones de divergencia KL frente a BF16 en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto reservado, junto con el numero de respuestas correctas en dos conjuntos de evaluacion (33 y 7 preguntas):

| Cuantizacion | Bytes | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Aciertos |
|---|---:|---:|---:|---:|---:|---|
| Q8_0 | 4.434.786.880 | 0,008232 | 0,003208 | 0,008309 | 0,006583 | 26/33 + 6/7 |
| Q6_K | 3.424.529.600 | 0,022754 | 0,010169 | 0,029544 | 0,020822 | 23/33 + 6/7 |
| Q5_K_M | 2.986.579.136 | 0,043774 | 0,021923 | 0,051387 | 0,039028 | 27/33 + 5/7 |
| Q4_K_M | 2.574.390.464 | 0,086346 | 0,054876 | 0,126961 | 0,089394 | 25/33 + 6/7 |
| IQ4_NL | 2.490.193.088 | 0,095328 | 0,063469 | 0,126649 | 0,095149 | 26/33 + 5/7 |
| IQ4_XS | 2.378.003.648 | 0,099032 | 0,070198 | 0,161883 | 0,110371 | 27/33 + 5/7 |
| Q3_K_M | 2.165.046.464 | 0,192053 | 0,149633 | 0,276922 | 0,206203 | 22/33 + 5/7 |
| IQ3_M | 2.081.819.840 | 0,247320 | 0,185166 | 0,384907 | 0,272464 | 24/33 + 5/7 |

Las cuantizaciones Q3_K_M e IQ3_M estan marcadas por el autor como destinadas a configuraciones con memoria limitada. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version GGUF; la model card del modelo base menciona que supera a todas las lineas base de 4B o menos en 41 benchmarks y lidera frente a modelos de 9B y 15B, pero sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GB para Q8_0, 3,4 GB para Q6_K, 3,0 GB para Q5_K_M, 2,6 GB para Q4_K_M, 2,5 GB para IQ4_NL, 2,4 GB para IQ4_XS, 2,2 GB para Q3_K_M y 2,1 GB para IQ3_M, segun el tamano en bytes de cada archivo.
- GPU recomendadas: cualquier GPU con al menos 4-5 GB de VRAM libre para Q8_0; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 (estas ultimas usadas por el autor para las mediciones de KL).
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas para Q4_K_M y superiores; las cuantizaciones de 3 bits permiten incluso GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y cualquier runtime compatible con GGUF; requiere llama.cpp `1579b025` o posterior para ejecutar las dos pasadas en bucle.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (Xylolabs) | 4,17B totales / 3B no embedding | No disponible | Apache-2.0 | GGUF | Cuantizaciones de Q8_0 a IQ3_M con metricas KL publicadas |
| Nanbeige4.3-3B (base) | 3B no embedding | No disponible | Apache-2.0 | Safetensors | Modelo original; referencia BF16 |
| Nanbeige4.3-33B | No disponible | No disponible | No disponible | No disponible | Profesor usado en la destilacion OPD; escala 33B |
| Nanbeige4.2-3B | No disponible | No disponible | No disponible | No disponible | Generacion anterior sobre la que se construye 4.3-3B |

No se dispone en la informacion proporcionada de comparativas con otros modelos de 3B de terceros (por ejemplo, de las familias Qwen o Llama) en terminos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de lenguaje de 3B, puede generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento o investigacion profunda.
- Cuantizaciones agresivas: Q3_K_M e IQ3_M presentan una divergencia KL media de 0,206 y 0,272 respectivamente, muy superior a Q8_0 (0,0066); su uso en produccion debe valorarse con cuidado.
- Compatibilidad de runtime: la ejecucion de las dos pasadas en bucle exige llama.cpp `1579b025` o posterior; versiones anteriores pueden no cargar o ejecutar el modelo correctamente.
- Longitud de contexto e idiomas: no disponibles en la informacion proporcionada, por lo que no se puede garantizar el rendimiento en contextos largos ni en castellano.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar los archivos LICENSE y NOTICE del repositorio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo base esta orientado a tareas agenticas y de razonamiento; su modo Non-Thinking puede sacrificar precision a cambio de velocidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Generacion anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de cuantizaciones: BENCHMARKS.md, accuracy-by-size.csv y MANIFEST en el repositorio GGUF
