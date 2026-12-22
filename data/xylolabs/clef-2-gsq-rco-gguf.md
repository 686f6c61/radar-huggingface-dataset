# Xylolabs/clef-2-GSQ-RCO-GGUF

## Resumen

clef-2-GSQ-RCO-GGUF es una cuantizacion GGUF de precision mixta no uniforme del modelo Cloudflare/clef-2, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un modelo multimodal de decision (image-text-to-text): recibe un estado (texto, JSON, imagenes o video) junto con un esquema de preguntas tipadas y devuelve, en un unico forward pass, probabilidades sobre las opciones permitidas de cada pregunta, sin generacion libre de texto ni parseo de salida.

El backbone es Qwen/Qwen4-35B-A3B en BF16, una arquitectura MoE de 35.896.231.808 parametros totales, acompanado de un encoder de vision y de una cabeza conjunta de esquema (joint schema head) que lee los estados ocultos finales del backbone y puntua las opciones de todas las preguntas de forma conjunta. La cuantizacion de Xylolabs reduce el backbone a entre 13,386 GB (IQ2_S, 2,75 bpw) y 16,613 GB (IQ3_S, 3,50 bpw), lo que permite desplegar un modelo de 35B en entornos con memoria limitada.

Su relevancia actual radica en que ofrece una alternativa de inferencia local para tareas de decision estructurada (clasificacion, scoring, routing) con entrada multimodal, manteniendo la licencia Apache-2.0 del modelo original y un formato compatible con el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen/Qwen4-35B-A3B) con encoder de vision y joint schema head |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (3,50 bpw), IQ3_XXS (3,25 bpw), Q2_K_XL (3,00 bpw), IQ2_S (2,75 bpw); proyector de vision Q8_0; tablas n-gram compartidas en Q8_0 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas joint_head.safetensors y mmproj-clef-2-Q8_0.gguf |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 se construye sobre el backbone Qwen/Qwen4-35B-A3B en BF16, incluyendo su encoder de vision, al que se anade una joint schema head: una cabeza de tipo transformer que lee los estados ocultos finales del backbone y puntua conjuntamente las opciones de todas las preguntas del esquema. La salida es un logit por opcion permitida; aplicando softmax por pregunta se obtienen las probabilidades. El modelo no genera texto libre ni requiere parseo de la salida.

La version GSQ-RCO de Xylolabs aplica una cuantizacion GGUF de precision mixta no uniforme (asignacion por tensor documentada en `tensor-allocation/`), con tablas n-gram cuantizadas compartidas que se cargan mediante la opcion `--ple` de llama.cpp, un proyector de vision en Q8_0 (0,61 GB) y la cabeza de decision original de Cloudflare (`joint_head.safetensors`, 0,22 GB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Decision estructurada multimodal: recibe texto, JSON, imagenes o video junto con un esquema de preguntas tipadas (tipos `choice`, `noul`, `score`) y devuelve probabilidades por opcion en un unico forward pass.
- Sin generacion libre: la salida es un logit por opcion permitida, lo que elimina la necesidad de parsear respuestas.
- Entrada de imagenes y video mediante el procesador de Qwen4 y el proyector de vision Q8_0.
- Puntuacion conjunta de multiples preguntas mediante la joint schema head.
- Interfaz Python (`load_release_model`, `encode_record`, `collate_records`) y API Jev/SystemOne (`POST /v1/systemone`), con respuestas `choice` (opcion, confianza, probabilidades) y `score` (puntuacion esperada, confianza).
- Compatibilidad con llama.cpp mediante `llama-cli` y soporte de `--ple` para tablas n-gram.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (el modelo no es generativo).

## Casos de uso

- Clasificacion de documentos estructurados: dado un JSON de factura con campos como proveedor, total, moneda y estado, el modelo responde preguntas tipadas ("cual es el estado de la factura", "el total supera 1000 USD") devolviendo probabilidades calibradas, sin necesidad de parsear texto generado.
- Routing de solicitudes en pipelines: con un esquema de preguntas de eleccion, el modelo asigna cada entrada a una categoria o ruta en un solo forward pass, lo que simplifica la integracion en sistemas de enrutamiento.
- Revision de imagenes y video: gracias al encoder de vision y al proyector Q8_0, puede responder preguntas tipadas sobre contenido visual, por ejemplo verificacion de documentos escaneados o clasificacion de fotogramas.
- Scoring y evaluacion automatica: el tipo de pregunta `score` devuelve puntuacion esperada y confianza, util para evaluar respuestas o priorizar casos en colas de revision.
- Despliegue en entornos con memoria limitada: las cuantizaciones de 2,75 a 3,50 bpw (13,4 a 16,6 GB de backbone) permiten ejecutar un modelo de 35B en GPU de consumo o en servidores con VRAM reducida usando llama.cpp.
- Sistemas de decision con multiples preguntas por registro: la joint schema head puntua todas las preguntas de un registro de forma conjunta, adecuada para formularios de validacion con varias preguntas correlacionadas.
- Integracion via API SystemOne: el endpoint `POST /v1/systemone` devuelve respuestas indexadas por ID de pregunta con probabilidades, lo que facilita su uso como servicio en arquitecturas existentes.

## Benchmarks y rendimiento

Datos medidos en NVIDIA H200 con llama.cpp (`59b7165`, `-ngl 99`) y `ngram/clef-2-ngram-Q8_0.gguf` frente a BF16, sobre WikiText-2, chat, texto reservado y un benchmark de decision de 81 preguntas:

| Cuantizacion | Tamano | bpw | Mean KL | Decision KL | Decision top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 16,613 GB | 3,50 | 0,154643 | 0,027059 | 91,36% | 6/7 |
| GSQ-RCO IQ3_XXS | 15,537 GB | 3,25 | 0,186956 | 0,010442 | 95,06% | 6/7 |
| GSQ-RCO Q2_K_XL | 14,462 GB | 3,00 | 0,228851 | 0,010457 | 93,83% | 6/7 |
| GSQ-RCO IQ2_S | 13,386 GB | 2,75 | 0,277169 | 0,017429 | 91,36% | 6/7 |

El tamano indicado corresponde solo al backbone GGUF; debe acompanarse de `ngram/clef-2-ngram-Q8_0.gguf` (21,76 GB) o `ngram/clef-2-ngram-IQ4_NL.gguf` (11,52 GB). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,4 GB (IQ2_S) y 16,6 GB (IQ3_S) para el backbone, mas 21,76 GB (n-gram Q8_0) o 11,52 GB (n-gram IQ4_NL), 0,61 GB del proyector de vision Q8_0 y 0,22 GB de la joint head.
- GPU recomendadas: los datos de precision se midieron en NVIDIA H200 con `-ngl 99`; no se especifican otras GPU recomendadas.
- GPU de consumo: el backbone en IQ2_S o IQ3_XXS cabe en GPU de consumo de 24 GB si se usa la tabla n-gram IQ4_NL (11,52 GB) y se descarga el n-gram a CPU (`offload_ngram_to_cpu=True` en la interfaz Python); no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-cli` con `--ple` y `--mmproj`), interfaz Python de Cloudflare (`joint_schema_model.py`) y API Jev/SystemOne; SGLang aparece como "coming soon".
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-GSQ-RCO-GGUF (Xylolabs) | 35,9B totales (MoE) | no disponible | Decision multimodal con esquema tipado, cuantizado a 2,75-3,50 bpw | Apache-2.0 | GGUF en Hugging Face |
| Cloudflare/clef-2 | 35,9B totales (MoE) | no disponible | Decision multimodal con esquema tipado, BF16 | Apache-2.0 | Safetensors en Hugging Face |
| Cloudflare/clef | no disponible | no disponible | Decision multimodal con esquema tipado, interfaz Python y Jev/SystemOne | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales (MoE) | no disponible | Modelo generativo multimodal base | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento de las alternativas para comparar directamente.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo devuelve probabilidades sobre opciones definidas en un esquema, por lo que no sirve para tareas generativas.
- Las cuantizaciones por debajo de 4,5 bpw estan pensadas para entornos con memoria limitada y degradan la fidelidad respecto a BF16 (Mean KL de 0,155 a 0,277 segun cuantizacion).
- Requiere cargar la tabla n-gram compartida (11,52 o 21,76 GB) ademas del backbone; omitirla invalida el funcionamiento esperado.
- La joint schema head y el loader (`joint_schema_model.py`) se distribuyen como archivos separados en la raiz del repositorio, no integrados en el GGUF.
- El soporte SGLang esta anunciado pero no disponible.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia Apache-2.0 se hereda de Cloudflare/clef-2; no se indican restricciones adicionales para uso comercial.
- El repositorio ocupa 94,1 GB, lo que implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Modelo Clef: https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/clef-2-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-GSQ-RCO-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clef-2-GSQ-RCO-GGUF/blob/main/accuracy-by-size.csv
