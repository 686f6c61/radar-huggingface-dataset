# Xylolabs/Surogate3.7-35B-A3B-GGUF

## Resumen

Surogate3.7-35B-A3B es un modelo de lenguaje de tipo mixtura de expertos (MoE) desarrollado por surogate, con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la designacion A3B del nombre lo indica). Esta ficha cubre la version cuantizada en GGUF publicada por Xylolabs, que permite ejecutar el modelo en llama.cpp sobre CUDA, Metal o CPU. El modelo base esta disenado para tareas de agente, uso de herramientas (tool-use) y conversacion, y su pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada de imagen y texto.

La relevancia de esta publicacion radica en que ofrece siete niveles de cuantizacion (desde Q8_0 hasta IQ3_M) con metricas de fidelidad respecto a BF16 publicadas por el autor de la conversion, ademas de un proyector de vision en F16 y una importance matrix para las cuantizaciones IQ. Esto permite desplegar un modelo MoE de 35B en hardware de consumo: la tabla de recomendaciones del autor situa Q3_K_M (17,17 GB) en una RTX 4090 o RTX 3090 de 24 GB con contexto de 64K, y Q8_0 (37,80 GB) en una unica H100 de 80 GB con contexto de 256K.

La licencia es Apache 2.0 tanto para el modelo base como para la conversion. El unico idioma declarado es el ingles. El modelo piensa por defecto y permite desactivar ese modo mediante un parametro de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE), transformer; pipeline image-text-to-text |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3B (segun la designacion A3B del nombre) |
| Longitud de contexto | Hasta 256K segun la tabla de hardware del autor (64K en GPUs de 24 GB, 128K en 48 GB, 256K en 80 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M; proyector de vision en F16 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); un unico archivo por cuantizacion con tokenizer y plantilla de chat incluidos |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mixtura de expertos con 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El pipeline declarado es image-text-to-text, y la publicacion GGUF incluye un proyector de vision independiente (`mmproj-Surogate3.7-35B-A3B-F16.gguf`, 899,28 MB), lo que confirma que el modelo acepta entradas de imagen ademas de texto. El modelo esta orientado a tareas de agente y tool-use, segun los tags del repositorio.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detalla la innovacion tecnica interna del modelo base. La publicacion de Xylolabs se limita a la conversion a GGUF y a la cuantizacion, con una importance matrix (`Surogate3.7-35B-A3B.imatrix.gguf`, 384,36 MB) empleada para las cuantizaciones de tipo IQ. El modelo piensa por defecto, comportamiento que puede desactivarse con `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat integrada en el archivo GGUF.
- Modo de razonamiento ("thinking") activado por defecto, desactivable por parametro de plantilla de chat.
- Entrada multimodal image-text-to-text mediante el proyector de vision F16 incluido en el repositorio.
- Soporte de tool calling y function calling, segun los tags agent y tool-use del repositorio.
- Orientacion a flujos de agente y razonamiento multi-paso.
- Capacidad multilingue limitada al ingles declarado.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp en CUDA, Metal y CPU.

## Casos de uso

- Agentes con uso de herramientas: el modelo puede encadenar llamadas a funciones en flujos multi-paso, y su naturaleza MoE con unos 3B de parametros activos reduce el coste por token en comparacion con un modelo denso de 35B, lo que abarata las iteraciones de agente.
- Despliegue en estacion de trabajo con GPU de consumo: con Q3_K_M (17,17 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con 64K de contexto, lo que permite prototipar agentes localmente sin infraestructura de servidor.
- Procesamiento de documentos con imagen y texto: gracias al proyector de vision, puede recibir capturas, diagramas o formularios escaneados junto con instrucciones textuales para extraccion o resumen.
- Servicio de conversacion con contexto largo: con Q8_0 en una H100 de 80 GB admite hasta 256K de contexto, adecuado para asistentes que deben mantener historiales extensos o analizar repositorios de documentacion completos.
- Backend de inferencia en llama.cpp: al ser un GGUF unico por cuantizacion con tokenizer y plantilla incluidos, se integra directamente en `llama-server` y en despliegues con endpoints compatibles, sin pasos adicionales de conversion.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y top-1 publicadas por el autor permiten elegir el nivel de cuantizacion segun el presupuesto de memoria y la perdida de fidelidad aceptable, por ejemplo Q4_K_M (21,71 GB, 91,868% de top-1 en WikiText-2) frente a Q5_K_M (25,35 GB, 94,181%).
- Ejecucion en hardware unificado: en Mac Studio con memoria unificada de 128 GB o superior, o en DGX Spark, el autor recomienda Q8_0 con contexto de 256K, lo que habilita desarrollo local en Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor de la conversion si publica metricas de fidelidad de cada cuantizacion respecto a BF16, medidas sobre WikiText-2, un conjunto de chat y un conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 37,80 GB | 0,009392 | 96,216% | 0,005175 | 97,884% | 0,009576 | 96,167% |
| Q6_K | 29,21 GB | 0,012814 | 95,147% | 0,007485 | 97,519% | 0,014325 | 95,627% |
| Q5_K_M | 25,35 GB | 0,017372 | 94,181% | 0,010720 | 97,009% | 0,020506 | 94,775% |
| Q4_K_M | 21,71 GB | 0,036291 | 91,868% | 0,021849 | 95,066% | 0,044122 | 91,941% |
| IQ4_XS | 19,18 GB | 0,042241 | 91,049% | 0,025082 | 94,966% | 0,051119 | 91,667% |
| Q3_K_M | 17,17 GB | 0,107141 | 86,098% | 0,065813 | 91,819% | 0,135335 | 86,804% |
| IQ3_M | 15,81 GB | 0,101532 | 86,010% | 0,058655 | 92,038% | 0,123596 | 86,961% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 15,81 GB (IQ3_M) hasta 37,80 GB (Q8_0) para los pesos; el proyector de vision anade 899,28 MB si se usa entrada de imagen.
- GPU recomendadas por el autor segun memoria: RTX 4090 o RTX 3090 (24 GB) con Q3_K_M y 64K de contexto; RTX 5090 (32 GB) con Q5_K_M y 64K; RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con Q8_0 y 256K.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 segun la tabla del autor.
- Hardware de memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB) con Q8_0 y 256K de contexto.
- Opciones de despliegue: llama.cpp (probado con el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con soporte de CUDA, Metal y CPU; tag endpoints_compatible para servicios con API compatible.
- Parametros de inferencia sugeridos por el autor: `--jinja -ngl 99 -c 32768 --temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, la categoria de MoE con unos 3B de parametros activos y 35B totales se situa en el rango de modelos dispersos de gama media-alta orientados a agentes y tool-use, pero no se dispone de especificaciones de alternativas concretas para comparar parametros, contexto, rendimiento, licencia y disponibilidad.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surogate3.7-35B-A3B (GGUF) | 35,5B | ~3B | hasta 256K | Apache 2.0 | Hugging Face, llama.cpp |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El unico idioma declarado es el ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion en la informacion disponible; en produccion conviene aplicar filtros y validacion de salidas.
- El modo de razonamiento esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente con `--chat-template-kwargs '{"enable_thinking":false}'`.
- La perdida de fidelidad crece de forma marcada por debajo de Q4_K_M: Q3_K_M e IQ3_M caen a aproximadamente el 86% de top-1 en WikiText-2 y held-out, frente al 91,8% de Q4_K_M, por lo que no son recomendables para tareas sensibles a la precision.
- El contexto maximo de 256K depende del hardware; en GPUs de 24 GB el autor limita la recomendacion a 64K.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversion solo declara haber convertido y cuantizado los pesos; conviene verificar la licencia y las condiciones del modelo base en su repositorio.
- El repositorio tiene un numero muy bajo de likes (2) y fue creado en noviembre de 2026; se trata de una publicacion reciente y poco validada por la comunidad.
- La tabla de hardware incluye modelos de GPU y de Apple Silicon anunciados o de gama muy alta; la disponibilidad real de ese hardware condiciona el contexto maximo alcanzable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Licencia: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF/blob/main/LICENSE
- Codigo de llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
