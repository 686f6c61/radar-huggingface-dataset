# Xylolabs/Surogate3.7-35B-A3B-GGUF

## Resumen

Surogate3.7-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por surogate, del que Xylolabs publica una coleccion de cuantizaciones GGUF para su uso con llama.cpp en CUDA, Metal y CPU. El modelo completo cuenta con 35.505.251.456 parametros totales y 3.000 millones de parametros activos por token (de ahi el sufijo A3B), lo que lo situa en la categoria de modelos grandes con coste de inferencia reducido. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Esta publicacion concreta no contiene los pesos originales en safetensors, sino siete cuantizaciones GGUF (desde Q8_0 hasta IQ3_M) mas un proyector de vision en F16 y una importance matrix. El pipeline declarado es image-text-to-text, lo que indica que el modelo base incorpora capacidades multimodales de imagen y texto. La model card documenta con detalle la perdida de precision de cada cuantizacion frente a BF16 mediante divergencia KL y acuerdo top-1, un dato poco habitual y muy util para decidir que fichero desplegar.

El modelo esta orientado a agentes y uso de herramientas (tags agent, tool-use, moe), con modo de razonamiento activado por defecto. Su relevancia practica reside en que ofrece un modelo de 35B con solo 3B activos en formato GGUF listo para llama.cpp, con contexto declarado de hasta 256K en hardware de gama alta y opciones que caben en GPUs de consumo de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | 3B (sufijo A3B) |
| Longitud de contexto | Hasta 256K segun la tabla de hardware de la model card (64K en 24 GB, 128K en 48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M; proyector de vision F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision GGUF F16; importance matrix GGUF |
| Tamano del repositorio | 167,5 GB |
| Version minima de llama.cpp | cd959bae99ff4bed22bef2604f45241c09bbb8c8 o superior |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo base es una arquitectura Mixture of Experts con 35,5B parametros totales y 3B activos por token, lo que implica un enrutamiento disperso que reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone de datos sobre el numero de expertos, el numero de capas, el tipo de atencion ni la composicion del dataset de entrenamiento en la informacion proporcionada. El pipeline image-text-to-text y la presencia de un proyector de vision F16 indican que el modelo incorpora un encoder o adaptador visual para entrada de imagenes junto a texto.

El modelo incorpora un modo de razonamiento ("thinking") activado por defecto, que puede desactivarse mediante `--chat-template-kwargs '{"enable_thinking":false}'` en llama.cpp. No se han publicado en la informacion disponible detalles sobre el proceso de alineacion (RLHF, DPO), el numero de tokens de entrenamiento ni innovaciones tecnicas especificas mas alla del enrutamiento MoE y la capacidad multimodal. La publicacion de Xylolabs se limita a la conversion a GGUF y a la cuantizacion, documentando la fidelidad de cada nivel de compresion.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida en cada fichero GGUF.
- Razonamiento explicito mediante modo thinking activado por defecto, desactivable por parametro.
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector de vision F16 separado.
- Uso de herramientas y function calling (tags tool-use y agent en la model card).
- Flujos de agente y razonamiento multi-paso, segun los tags declarados por el autor.
- Capacidades multilingues limitadas al ingles segun el campo language.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.

## Casos de uso

- Agentes autonomos con uso de herramientas: el modelo declara soporte de tool-use y razonamiento multi-paso, por lo que puede integrarse en bucles de agente que invocan APIs, consultan bases de datos o ejecutan comandos, con el modo thinking activado para planificacion.
- Asistente conversacional de atencion al cliente en ingles: con contexto de hasta 64K en una RTX 4090 o 256K en una H100, puede mantener historiales largos de conversacion y documentacion de producto en la misma ventana.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o formularios escaneados junto a texto explicativo, usando el proyector mmproj en F16.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q3_K_M (17,17 GB) cabe en 24 GB de VRAM con contexto de 64K, lo que permite ejecutar un modelo de 35B en hardware asequible.
- Procesamiento por lotes en CPU o Apple Silicon: las cuantizaciones IQ3_M y Q3_K_M permiten inferencia en CPU y en memoria unificada de Mac Studio, util para pipelines offline de clasificacion o resumen.
- Prototipado de aplicaciones multimodales con llama.cpp: el servidor `llama-server` con `--jinja` y el proyector de vision permite levantar una API compatible con OpenAI para pruebas de integracion.
- Evaluacion de cuantizaciones en produccion: la tabla de divergencia KL y acuerdo top-1 frente a BF16 permite elegir el nivel de compresion segun la tolerancia a perdida de calidad del caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona metricas de fidelidad de cuantizacion frente a BF16:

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

- Q8_0 (37,80 GB): requiere 48 GB o mas; recomendado en RTX 6000 Ada, 2 x 24 GB, H100 80 GB, RTX PRO 6000 Blackwell 96 GB, DGX Spark 128 GB, Mac Studio M5 Max/Ultra, H200 141 GB, B200 192 GB o B300 288 GB. Contexto de 128K a 256K segun la tabla del autor.
- Q5_K_M (25,35 GB): RTX 5090 de 32 GB con contexto de 64K.
- Q3_K_M (17,17 GB): RTX 4090 o RTX 3090 de 24 GB con contexto de 64K; es la opcion de mayor compresion recomendada por el autor para 24 GB.
- IQ3_M (15,81 GB) e IQ4_XS (19,18 GB): alternativas de menor tamano; IQ4_XS ofrece mejor fidelidad que Q3_K_M con 19,18 GB.
- Proyector de vision: 899,28 MB adicionales en F16 para entrada de imagenes.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli`), con soporte CUDA, Metal y CPU; compatible con endpoints (tag endpoints_compatible). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento rigurosa. A nivel estructural, el modelo se situa en la categoria de MoE de aproximadamente 35B totales con 3B activos, comparable en orden de magnitud a otras arquitecturas MoE dispersas, pero no se dispone de datos verificables de parametros, contexto, licencia ni disponibilidad de esas alternativas en esta ficha.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Surogate3.7-35B-A3B (esta ficha) | 35,5B | 3B | hasta 256K | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el campo language declara unicamente ingles; el rendimiento en castellano no esta verificado y no se recomienda para produccion en otros idiomas sin evaluacion previa.
- Perdida de calidad por cuantizacion: Q3_K_M e IQ3_M caen a aproximadamente 86% de acuerdo top-1 frente a BF16 en WikiText-2, con divergencia KL de 0,10-0,13; para tareas sensibles a la precision conviene Q5_K_M o superior.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan analisis de sesgos en la model card.
- Modo thinking por defecto: incrementa la latencia y el consumo de tokens; es necesario desactivarlo explicitamente con `--chat-template-kwargs '{"enable_thinking":false}'` si no se desea razonamiento.
- Dependencia de version: requiere llama.cpp en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior; versiones anteriores pueden no cargar correctamente el modelo o el proyector de vision.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE y las condiciones del modelo base en su repositorio original.
- Esta publicacion es una cuantizacion de terceros (Xylolabs); la responsabilidad sobre el modelo original recae en surogate.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Licencia: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF/blob/main/LICENSE
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
