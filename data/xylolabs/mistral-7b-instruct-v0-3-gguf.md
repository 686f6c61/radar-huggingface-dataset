# Xylolabs/Mistral-7B-Instruct-v0.3-GGUF

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-GGUF es una recopilacion de cuantizaciones GGUF del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, preparada por Xylolabs para su ejecucion con llama.cpp en CUDA, Metal o CPU. El modelo original es un transformer denso de 7.248 millones de parametros, afinado para instrucciones, con una ventana de contexto ampliada respecto a versiones anteriores de Mistral 7B (hasta 32.000 tokens en el modelo base). Esta release no reentrena el modelo: convierte los pesos originales a formato GGUF y los cuantiza, ofreciendo variantes Q5_K_M, Q4_K_M, IQ4_XS y IQ4_XS con imatrix.

El interes practico de esta ficha es que documenta la accuracy diferencial de cada cuantizacion respecto a la referencia BF16 medida con llama-perplexity sobre WikiText-2 y texto reservado, lo que permite elegir el compromiso tamano-calidad para un despliegue concreto. Se distribuye bajo licencia Apache 2.0, con un repositorio de 17,4 GB que agrupa los distintos niveles de cuantizacion. Es relevante para desarrolladores que necesitan ejecutar un modelo conversacional de 7B en GPU de consumo (por ejemplo, una GPU de 12 GB con Q5_K_M y 32K de contexto) sin depender de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral 7B, cuantizado a GGUF) |
| Parametros totales | 7.248.023.552 (7.248 millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 32.000 tokens segun la documentacion del modelo base; el autor cita 32K para Q5_K_M |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS (sin imatrix), IQ4_XS con imatrix |
| Idiomas soportados | en, ko (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder-only denso de 7.248 millones de parametros desarrollado por Mistral AI y afinado para seguir instrucciones. La version v0.3 amplia la ventana de contexto respecto a v0.2 y anade soporte de tool calling y de tokens especiales adicionales para conversacion. No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni la tecnica de alineacion (RLHF/DPO) empleada por Mistral AI.

Xylolabs no modifica la arquitectura: realiza la conversion de pesos a GGUF y la cuantizacion en los niveles indicados. Las variantes con sufijo "_imat" emplean una matriz de importancia (imatrix) para reducir la perdida de calidad durante la cuantizacion a 4 bits. Segun las mediciones del autor frente a la referencia BF16 (llama-perplexity con -ngl 99, WikiText-2 80x512 y texto reservado 40x512), Q5_K_M alcanza una KL media de 0,00665 con 96,36% de coincidencia top-1; Q4_K_M obtiene 0,01916 y 93,99%; IQ4_XS sin imatrix, 0,02416 y 93,11%; e IQ4_XS con imatrix, 0,01906 y 93,79%.

## Capacidades

- Generacion de texto conversacional en ingles y coreano (segun metadatos).
- Razonamiento y generacion de codigo mediante el modelo base Mistral 7B Instruct.
- Soporte de tool calling / function calling, heredado de Mistral-7B-Instruct-v0.3, con uso de plantillas Jinja via `--jinja` en llama-cli y llama-server.
- Capacidad de conversacion multi-turno con contexto largo (hasta 32K en el modelo base).
- Compatible con servidores de inferencia estilo OpenAI (`endpoints_compatible`).
- Capacidades multilingues limitadas a los idiomas declarados (en, ko).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Chatbot de atencion al cliente: con Q5_K_M y contexto de 32K, el modelo puede mantener conversaciones multi-turno con historial extenso en una GPU de 12 GB, reduciendo la necesidad de truncar contexto.
- Generacion de codigo en local: el soporte de tool calling permite integrarlo en asistentes que invocan herramientas (ejecucion de scripts, consultas a APIs) desde llama-server con la API compatible con OpenAI.
- Asistente de documentacion tecnica en coreano y ingles: los idiomas declarados en el repositorio cubren tareas de traduccion y resumen bilingue en esos dos idiomas.
- Prototipado rapido en CPU sin GPU: las cuantizaciones IQ4_XS (3,91-3,95 GB) permiten ejecutar el modelo en equipos modestos con llama-cli, util para pruebas de concepto y desarrollo de prompts antes de pasar a produccion.
- Clasificacion y extraccion de informacion en pipelines de datos: el modelo puede procesar lotes de texto para etiquetado, resumen o normalizacion de registros, aprovechando el formato GGUF con llama-server para exponer una API HTTP.
- Evaluacion de calidad bajo presupuesto de hardware: las tablas de KL y coincidencia top-1 del autor permiten seleccionar la cuantizacion que cumple un umbral de calidad dado (por ejemplo, Q4_K_M con 93,99% de coincidencia top-1) para comparar costes en produccion.

## Benchmarks y rendimiento

El autor publica metricas de accuracy de cuantizacion, no de tareas de razonamiento o codigo. Las disponibles son:

| Variante | Tamano | KL media vs BF16 | Coincidencia top-1 vs BF16 |
|---|---:|---:|---:|
| Q5_K_M | 5,14 GB | 0,00665 | 96,36% |
| Q4_K_M | 4,37 GB | 0,01916 | 93,99% |
| IQ4_XS (sin imatrix) | 3,95 GB | 0,02416 | 93,11% |
| IQ4_XS con imatrix | 3,91 GB | 0,01906 | 93,79% |

Mediciones realizadas con llama-perplexity (-ngl 99), WikiText-2 80x512 y texto reservado 40x512, frente a la referencia BF16 GGUF.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Q5_K_M (5,14 GB): cabe en una GPU de 12 GB con contexto de 32K, segun el autor.
- Q4_K_M (4,37 GB), IQ4_XS (3,91-3,95 GB): candidatos para GPU de consumo de 6-8 GB con contexto moderado.
- GPU recomendadas: no se especifican modelos concretos en la informacion; llama.cpp con `-ngl 99` descarga todas las capas a GPU en CUDA o Metal.
- Ejecucion en CPU: soportada por llama.cpp; las variantes de ~4 GB son las mas adecuadas para portatiles y equipos sin GPU.
- Despliegue: llama-cli y llama-server (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con flags `--jinja -c 8192 -ngl 99`; interfaz compatible con servidores de endpoints estilo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-GGUF | 7.248M | Hasta 32K (modelo base) | GGUF | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.248M | Hasta 32K | safetensors | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7,2B | 32K en documentacion base, frente a la ampliacion de v0.3 | safetensors / GGUF de terceros | Apache 2.0 | Hugging Face |
| Mistral 7B base | 7,3B | 8K (version inicial) | safetensors | Apache 2.0 | Hugging Face |

La presente release es equivalente en capacidades al modelo oficial de Mistral AI, diferenciandose en el formato GGUF y en las metricas de cuantizacion publicadas. No se dispone de comparativas de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y alucinaciones propios del modelo base Mistral 7B Instruct; la cuantizacion anade ademas perdida de accuracy, mayor en Q4_K_M e IQ4_XS (93-94% de coincidencia top-1 frente a 96% de Q5_K_M).
- La longitud efectiva de contexto puede degradarse en cuantizaciones bajas y con contextos largos; el autor no reporta pruebas especificas de atencion a 32K en todas las variantes.
- Idiomas declarados solo en y ko; no hay evidencia de calidad garantizada en castellano.
- Licencia Apache 2.0 permite uso comercial, pero recomendable revisar la documentacion del modelo base de Mistral AI para especificaciones de contexto y tool calling.
- El modelo card indica usar un commit concreto de llama.cpp; versiones anteriores podrian no interpretar correctamente la plantilla Jinja y el soporte de tool calling.
- No se han publicado benchmarks de tareas estandar; las unicas metricas disponibles son de fidelidad de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-gguf/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/accuracy-by-size.csv
- Gráficos de accuracy: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/resolve/main/accuracy-top1-dark.png
