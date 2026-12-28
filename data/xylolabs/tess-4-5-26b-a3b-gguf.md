# Xylolabs/Tess-4.5-26B-A3B-GGUF

## Resumen

Tess-4.5-26B-A3B-GGUF es la conversion en formato GGUF del modelo migtissera/Tess-4.5-26B-A3B, publicada por Xylolabs. Se trata de una Mixture-of-Experts con capas en bucle (looped MoE): 26.400 millones de parametros totales, 3.400 millones activos por token y diseno de triple pasada sobre las capas centrales, lo que permite ejecutar un modelo de codigo agentico en hardware de consumo. La conversion parte de los pesos NVFP4 del modelo original y se distribuye con cuantizaciones propias (NVFP4, NVFP4-XL e IQ4_XS) calibradas con un imatrix publicado junto al repositorio.

El modelo esta orientado a tareas de codigo agentico, uso de herramientas y razonamiento en contexto largo, con una ventana nativa de 1.048.576 tokens heredada del modelo base. Su relevancia inmediata es practica: permite ejecutar una ventana de 32K en 24 GB de memoria y de 64K en 32 GB con llama.cpp, manteniendo una divergencia KL frente a los pesos F32 de 0,0024 (NVFP4) y una concordancia top-1 del 98 % en WikiText-2.

La ficha separa con cuidado dos conjuntos de responsabilidades: las capacidades y el entrenamiento del modelo base (migtissera/Tess-4.5-26B-A3B) y las decisiones de cuantizacion y compatibilidad de esta publicacion GGUF de Xylolabs, incluida la licencia Apache-2.0 heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con capas en bucle (looped MoE), transformer |
| Parametros totales | 26.070.390.272 (26,4B segun model card) |
| Parametros activos | 3,4B unicos por token; 5,4B efectivos considerando 3 pasadas en bucle |
| Longitud de contexto | 1.048.576 tokens en el modelo base (verificado en LongBench v2 a 1M); en GGUF, hasta 256K con NVFP4-XL en llama.cpp segun la model card, 32K en 24 GB y 64K en 32 GB segun la tabla de hardware |
| Tipos de cuantizacion | NVFP4 (22,92 GB), NVFP4-XL (17,61 GB), IQ4_XS (15,73 GB), Q2_K (9,14 GB); calibracion mediante imatrix |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; los pesos de partida son NVFP4 |

## Arquitectura y entrenamiento

El modelo base es una Mixture-of-Experts con bucle: de sus 24 capas, las 12 centrales se ejecutan tres veces por token, lo que da 48 visitas de capa y un enrutado hacia 8 de 128 expertos. Los parametros activos unicos son 3,4B, aunque el coste efectivo por token corresponde a 5,4B por las tres pasadas. El modelo es multimodal de entrada (pipeline image-text-to-text) y requiere un proyector separado, distribuido en el repositorio como mmproj-Tess-4.5-26B-A3B-Q8_0.gguf.

La receta de post-entrenamiento del modelo base hereda la de Tess-4.5-594B-A17B, con post-entrenamiento sobre sesiones reales de ingenieria; se evalua con el parametro reasoning_effort fijado en xhigh frente a Inkling 2 Mini. El modelo se construye sobre thinkingmachines/Inkling-2-Mini y es un reemplazo directo del mismo en layout de checkpoint, recetas de servicio y hardware. No consta en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Las cuantizaciones GGUF son trabajo de Xylolabs y se validan midiendo divergencia KL media y concordancia top-1 frente a los pesos F32 en llama.cpp, con bloques de 512 tokens de WikiText-2, datos de chat y texto reservado. Los resultados publicados son: NVFP4 0,0024 KL y 98,00 % top-1 en WikiText-2; NVFP4-XL 0,0027 y 97,78 %; IQ4_XS 0,0040 y 97,36 %; Q2_K 0,0842 y 87,87 %. En chat, NVFP4 0,0086 KL y 97,88 % top-1; NVFP4-XL 0,0105 y 97,73 %; IQ4_XS 0,0106 y 97,31 %; Q2_K 0,1095 y 89,31 %.

## Capacidades

- Generacion de texto conversacional y razonamiento previo a la accion, con preservacion del razonamiento entre turnos de un bucle agente.
- Codigo agentico: resolucion de tareas de SWE-Bench Pro v2 Hard (42 de 51 tareas).
- Lectura del directorio de trabajo y de las herramientas realmente disponibles por parte del agente.
- Contexto largo de hasta 1.048.576 tokens en el modelo base, con evaluacion en LongBench v2 a 1M.
- Multimodalidad de entrada imagen-texto a traves de proyector independiente en GGUF (mmproj-Tess-4.5-26B-A3B-Q8_0.gguf).
- Modo de razonamiento configurable mediante el parametro reasoning_effort (las evaluaciones publicadas usan el valor xhigh).
- Idioma limitado a ingles segun los metadatos del repositorio.
- Compatibilidad con endpoints y con el formato de chat de llama.cpp mediante la bandera --jinja.

## Casos de uso

- Agente de codigo en local: el modelo encaja en 24-32 GB de memoria con las cuantizaciones NVFP4-XL y NVFP4, lee el directorio de trabajo y opera con las herramientas del entorno, lo que permite automatizar tareas de desarrollo sin enviar codigo a un servicio externo.
- Resolucion de incidencias de software en produccion: con 82,4 % en SWE-Bench Pro v2 Hard, puede emplearse como agente encargado de diagnosticar y parchear fallos de repositorio con verificacion humana posterior.
- Analisis de repositorio con contexto amplio: la ventana de 32K-64K operativa en GGUF y hasta 256K con 24 GB segun la model card permite procesar arboles de ficheros completos y cadenas de historial de cambios largas.
- Revision de imagenes tecnicas en flujo de trabajo: mediante el proyector Q8_0 se pueden describir o interpretar graficos y diagramas, por ejemplo para extraer informacion de graficas de metricas adjuntas a un informe tecnico.
- Integracion en pipelines de CI/CD: el modelo se sirve con llama-server y API compatible, de modo que un job puede invocar el endpoint para proponer parches o explicar fallos de test de forma determinista y con un coste de hardware fijo.
- Asistente de desarrollo en portatiles con Apple Silicon: con 17,6 GB en NVFP4-XL y 32 GB de memoria unificada, cabe en un Mac y cubre tareas de autocompletado conversacional, explicacion de codigo y refactorizacion asistida.
- Despliegue en entornos con requisitos de licencia permisiva: Apache-2.0 permite uso comercial e incrustacion en productos sin obligaciones de apertura del modelo, lo que resulta adecuado para herramientas internas o distribuidas.

## Benchmarks y rendimiento

Datos de rendimiento de la tarea publicados en la model card (modelo base):

| Benchmark | Tess-4.5-26B-A3B | Referencia indicada |
|---|---:|---|
| SWE-Bench Pro v2 Hard | 82,4 % (42/51) | 77,9 % para el modelo base |
| LongBench v2 a 1M de contexto | 67,2 % (338/503) | 66,9 % para el modelo base |

Accuracy de las cuantizaciones GGUF frente a pesos F32 (llama.cpp, bloques de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22,92 GB | 0,0024 | 98,00 % | 0,0086 | 97,88 % | 0,0022 | 98,12 % |
| Xylolabs NVFP4-XL | 17,61 GB | 0,0027 | 97,78 % | 0,0105 | 97,73 % | 0,0025 | 98,01 % |
| Xylolabs IQ4_XS | 15,73 GB | 0,0040 | 97,36 % | 0,0106 | 97,31 % | 0,0035 | 97,68 % |
| Xylolabs Q2_K | 9,14 GB | 0,0842 | 87,87 % | 0,1095 | 89,31 % | 0,0706 | 88,95 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia segun tamano de fichero: 17,6 GB (NVFP4-XL), 22,9 GB (NVFP4), 15,7 GB (IQ4_XS) y 9,14 GB (Q2_K); a ello se anade la memoria del proyector multimodal y la cache KV del contexto configurado.
- Correspondencia publicada por el autor: 24 GB admiten NVFP4-XL con 32K de contexto; 32 GB admiten NVFP4 con 64K.
- GPU recomendadas: RTX 4090 de 24 GB, RTX 5090, RTX PRO 6000, DGX Spark, H100 y H200; segun la model card del modelo base, el checkpoint fusionado se sirve en una unica GPU de 24-32 GB o superior.
- Equipos de consumo: cabe en RTX 4090 de 24 GB y en Apple Silicon con 32 GB o mas de memoria unificada; con IQ4_XS el margen de memoria es mayor y permite contexto adicional.
- Opciones de despliegue: llama.cpp (version b12611 o posterior) mediante llama-server con --jinja; llama-mtmd-cli para entrada de imagen con --hf-file y --image; vLLM y SGLang para el checkpoint fusionado del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B (modelo base) | 26,4B totales, 3,4B activos | 1.048.576 | 77,9 % SWE-Bench Pro v2 Hard; 66,9 % LongBench v2 a 1M | Apache-2.0 | Hugging Face, checkpoint NVFP4/MXFP8 de 20 GB |
| Tess-4.5-26B-A3B-GGUF (esta ficha) | 26,4B totales, 3,4B activos | Hasta 256K segun model card en llama.cpp; 32K en 24 GB | KL 0,0024 (NVFP4) frente a F32 | Apache-2.0 | Hugging Face, 4 cuantizaciones GGUF |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | Referencia de comparacion en la evaluacion del modelo base, sin cifras en la informacion disponible | No disponible | Hugging Face |
| Tess-4.5-594B-A17B | 594B totales, 17B activos | No disponible | No disponible | Apache-2.0 segun la model card | Hugging Face |

## Limitaciones y advertencias

- Idioma: los metadatos declaran unicamente ingles; no hay garantia de calidad en castellano ni en otros idiomas.
- Cualquier capacidad multimodal depende de descargar y cargar el proyector mmproj-Tess-4.5-26B-A3B-Q8_0.gguf; sin el, la entrada de imagen no funciona.
- Requiere llama.cpp b12611 o posterior; versiones anteriores pueden no cargar la arquitectura MoE con bucle.
- La cuantizacion Q2_K degrada notablemente la fidelidad (KL 0,0842 en WikiText-2, top-1 87,87 %), por lo que no es recomendable para tareas de codigo o razonamiento exigentes.
- La ventana maxima de 1.048.576 tokens no es practica en todas las configuraciones de hardware; las tablas del autor limitan a 32K y 64K segun memoria, y el uso de 256K con 24 GB debe validarse.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas agenticas que modifican ficheros; se recomienda verificar los parches antes de aplicarlos.
- No constan en la informacion disponible datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad, lo que impide valorar su comportamiento en dominios sensibles.
- La licencia Apache-2.0 se hereda del modelo base; la autoria de la conversion corresponde a Xylolabs y conviene mantener la atribucion tanto de Xylolabs como de migtissera y Thinking Machines.
- El repositorio mide 65,8 GB en total porque agrupa todas las cuantizaciones; la descarga individual de un fichero se debe hacer de forma selectiva para no exceder el espacio en disco previsto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-GGUF
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Modelo Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/tess-4.5-26b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina del modelo en Continuity Research: https://continuityresearch.ai/tess-4-5/
- Tess-4.5-594B-A17B: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
- Tess-4.5-27B: https://huggingface.co/migtissera/Tess-4.5-27B
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks y ficheros: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-GGUF/blob/main/BENCHMARKS.md
