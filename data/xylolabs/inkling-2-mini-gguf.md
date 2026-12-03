# Xylolabs/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es la distribucion en formato GGUF del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines. La publica Xylolabs, un tercero especializado en cuantizacion, para su ejecucion en llama.cpp. Se trata de un modelo de arquitectura MoE (mixture of experts) con 26.070.390.272 parametros totales, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y generar texto conversacional.

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamano en hardware local o de gama media mediante cuantizacion agresiva (desde NVFP4 de 22,92 GB hasta IQ2_XXS de 8,49 GB), manteniendo una fidelidad alta frente a la version F32 segun las metricas de divergencia KL y acuerdo top-1 publicadas por el autor. La ventana de contexto es especialmente amplia: el autor documenta configuraciones que alcanzan 1M de tokens en GPUs con 80 GB o mas.

La relevancia actual radica en que combina licencia Apache 2.0, soporte de vision mediante un proyector separado, y una matriz de cuantizaciones con metodos avanzados (block GPTQ, importance matrix propia, tipos por tensor de Unsloth) que permiten elegir el equilibrio entre calidad y VRAM. El modelo base es thinkingmachines/Inkling-2-Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; vision projector separado en llama.cpp |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (segun hardware); 32K en 24 GB, 64K en 32 GB, 512K en 48 GB |
| Tipos de cuantizacion | NVFP4, NVFP4-Lite, NVFP4-XL, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS; proyector de vision en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), con 26.070 millones de parametros totales. La distribucion GGUF incorpora un proyector de vision separado (mmproj) para el procesamiento de imagenes, por lo que el pipeline es image-text-to-text. El autor indica que el "MTP drafter" se omite en esta conversion, lo que sugiere que el modelo original incluye un mecanismo de decodificacion especulativa multi-token que no se traslada al formato GGUF.

En cuanto al proceso de cuantizacion, cinco ficheros (IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K e IQ2_XXS) usan los tipos por tensor de Unsloth, cuantizados desde el fichero NVFP4 con una importance matrix propia de Xylolabs. El fichero IQ3_XXS emplea ademas block GPTQ sobre esos tipos con su propia calibracion e importance matrix, y presenta el mismo tamano de datos de tensor que el UD-IQ3_XXS de Unsloth (416 bytes mas por metadatos de cabecera). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat (se usa `--jinja` en llama.cpp).
- Procesamiento de imagenes y texto combinados (image-text-to-text) mediante el proyector de vision incluido.
- Razonamiento y generacion de codigo: no hay datos especificos publicados en la informacion disponible, aunque el pipeline conversacional y el tag `conversational` lo situan como modelo de proposito general.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local con vision: desplegado con `llama-server` y el proyector `mmproj-Inkling-2-Mini-Q8_0.gguf` (345,91 MB), permite conversaciones multi-turno que incluyen imagenes en equipos con 24 GB de VRAM usando el fichero NVFP4-XL (17,61 GB) y 32K de contexto.
- Analisis de documentos largos con imagenes: con 512K de contexto en 48 GB (RTX 6000 Ada o 2 x 24 GB) o 1M en H100/B200, se pueden procesar manuales, informes o expedientes completos que combinen texto e imagenes en una sola ventana.
- Despliegue en estaciones de trabajo con GPU de consumo: el fichero IQ4_XS (15,73 GB) o Q3_K_M (13,63 GB) cabe en una RTX 4090/3090 de 24 GB con margen para contexto adicional, manteniendo un acuerdo top-1 del 97,4% y 94,9% respectivamente frente a F32 en WikiText-2.
- Ejecucion en hardware Apple Silicon: los ficheros NVFP4 (22,92 GB) caben en Mac Studio M5 Max o M5 Ultra con memoria unificada de 128 GB o mas, alcanzando 1M de contexto segun la tabla del autor.
- Prototipado e investigacion con presupuesto de VRAM reducido: el fichero IQ2_XXS (8,49 GB) permite ejecutar el modelo en GPUs de 12 GB, aceptando una perdida de calidad (top-1 del 86,2% en WikiText-2) para tareas exploratorias o de generacion no critica.
- Servicio de inferencia self-hosted en llama.cpp: integrable mediante `llama-server` con API compatible con endpoints, util para entornos donde no se permite enviar datos a APIs externas y se requiere licencia Apache 2.0.
- Evaluacion comparativa de cuantizaciones: los ficheros `.imatrix` incluidos (IQ3_XXS, chat3, mixed, chat2-full) permiten reproducir o ajustar el proceso de cuantizacion para dominios especificos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a F32 (divergencia KL y acuerdo top-1) sobre WikiText-2, un conjunto de chat y un conjunto held-out. No se publican resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0023 | 98,0% | 0,0219 | 97,4% | 0,0021 | 98,1% |
| NVFP4-Lite | 17,63 GB | 0,0030 | 97,6% | 0,0194 | 97,3% | 0,0027 | 97,9% |
| NVFP4-XL | 17,61 GB | 0,0026 | 97,8% | 0,0214 | 97,2% | 0,0024 | 97,9% |
| IQ4_XS | 15,73 GB | 0,0037 | 97,4% | 0,0232 | 96,9% | 0,0035 | 97,5% |
| Q3_K_M | 13,63 GB | 0,0153 | 94,9% | 0,0450 | 95,1% | 0,0134 | 95,3% |
| IQ3_XXS | 11,66 GB | 0,0232 | 93,5% | 0,0473 | 94,7% | 0,0172 | 94,5% |
| Q2_K | 9,14 GB | 0,0857 | 87,9% | 0,1470 | 88,8% | 0,0733 | 89,1% |
| IQ2_XXS | 8,49 GB | 0,1086 | 86,2% | 0,1962 | 87,9% | 0,0900 | 87,8% |

Como referencia, el autor incluye el baseline Q4_K_M de llama.cpp (17,48 GB) con KL de 0,0167 y top-1 del 94,4% en WikiText-2, claramente inferior a las cuantizaciones propias de Xylolabs y Unsloth del mismo orden de tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 8,49 GB (IQ2_XXS) hasta 22,92 GB (NVFP4), mas el proyector de vision (345,91 MB en Q8_0 o 641,81 MB en BF16).
- GPU recomendadas segun el autor:
  - RTX 4090 / RTX 3090 (24 GB): NVFP4-XL (17,61 GB), contexto 32K.
  - RTX 5090 (32 GB): NVFP4 (22,92 GB), contexto 64K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): NVFP4, contexto 512K.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB), B300 (288 GB): NVFP4, contexto 1M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con NVFP4-XL o IQ4_XS, y en GPUs de 12 GB con IQ2_XXS.
- Opciones de despliegue: llama.cpp (release b12611 o posterior; versiones anteriores omiten las escalas NVFP4 por experto y producen salida incorrecta). Uso con `llama-server -m <fichero> --mmproj <proyector> --jinja`. Para uso solo de texto, omitir `--mmproj`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (Xylolabs GGUF) | 26,07 B (MoE) | hasta 1M | Apache 2.0 | GGUF | Vision via mmproj; cuantizaciones desde 8,49 GB |
| Inkling-2-Mini (base, thinkingmachines) | 26,07 B (MoE) | no disponible | Apache 2.0 | no disponible | Modelo original; incluye MTP drafter |
| Cuantizaciones Unsloth de Inkling-2-Mini | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Referencia en la tabla de calidad del autor (UD-Q8_K_XL, UD-Q4_K_XL, UD-IQ3_XXS, etc.) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Requiere llama.cpp release b12611 o posterior; versiones anteriores producen salida incorrecta con estos ficheros al omitir las escalas NVFP4 por experto.
- El MTP drafter del modelo original se omite en esta conversion, por lo que no se aprovecha la decodificacion especulativa multi-token.
- Las cuantizaciones de 2 bits (Q2_K, IQ2_XXS) degradan notablemente la fidelidad: top-1 del 86-88% frente a F32, con KL hasta 0,1962 en el conjunto de chat para IQ2_XXS.
- El uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines, ademas de la licencia Apache 2.0.
- No se declaran idiomas soportados; el rendimiento multilingue es desconocido.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni benchmarks de capacidad (razonamiento, codigo, matematicas).
- El repositorio ocupa 118,1 GB en total; conviene descargar solo los ficheros necesarios.
- Los ficheros NVFP4 requieren hardware compatible con ese formato de cuantizacion; en su defecto, usar IQ4_XS o Q3_K_M.
- El modelo tiene solo 1 like y 42.508 descargas en el momento de la consulta; es una conversion de terceros, no oficial del autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia (copia en el repo): https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/LICENSE
- Model Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
