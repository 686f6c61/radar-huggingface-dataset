# Xylolabs/granite-3.0-8b-instruct-GGUF

## Resumen

Xylolabs/granite-3.0-8b-instruct-GGUF es un conjunto de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) del modelo ibm-granite/granite-3.0-8b-instruct de IBM, publicadas por Xylolabs para su uso con llama.cpp. Cubre un rango de cuantizaciones que va desde IQ1_S (1,836 GB) hasta Q8_0 (8,684 GB), permitiendo desplegar el modelo en hardware muy diverso, desde GPUs de gama alta hasta GPUs de consumo de 12 GB o Apple Silicon.

El modelo base es un transformer decoder-only de 8.170.848.256 parametros (aproximadamente 8,2 mil millones), con licencia Apache 2.0, orientado a generacion de texto conversacional y ajustado para instrucciones. La relevancia de esta publicacion radica en que ofrece una matriz de calibracion propia (granite-3.0-8b-instruct-imat.imatrix) y datos publicados de divergencia KL y acuerdo top-1 frente a la referencia BF16/F16 para cada nivel de cuantizacion, lo que permite elegir el compromiso tamano-precision de forma informada.

El repositorio ocupa 71,6 GB en total y acumula 14.287 descargas. La cuantizacion Q4_K_M (4,943 GB) se presenta como la opcion por defecto en el quickstart, y la Q8_0 (8,684 GB) permite mantener hasta 32K de contexto en GPUs de 12 GB o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base granite-3.0-8b-instruct) |
| Parametros totales | 8.170.848.256 (aproximadamente 8,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0 en GPU de 12 GB o superior) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es ibm-granite/granite-3.0-8b-instruct, un transformer decoder-only de 8,2 mil millones de parametros. Esta publicacion no aporta informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de IBM y no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se han generado cuantizaciones GGUF calibradas con una matriz de importancia (`granite-3.0-8b-instruct-imat.imatrix`), lo que mejora la fidelidad de los formatos de baja precision (especialmente los IQ). La model card publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16/F16 medidas con `-ngl 99 -c 512` sobre WikiText-2 (80 chunks de calibracion, 40 chunks held-out), lo que permite comparar objetivamente cada nivel de cuantizacion.

## Capacidades

- Generacion de texto conversacional y ajuste a instrucciones (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones en formato chat, heredado del modelo base instruct.
- Capacidades de codigo y matematicas: no se detallan en la informacion disponible, aunque son capacidades tipicas del modelo base; no hay datos especificos en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (vision, audio, modo thinking): no disponible; el modelo es exclusivamente de texto.
- Ejecucion local via llama.cpp con soporte de offload completo a GPU (`-ngl 99`).

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con Q4_K_M (4,943 GB) o Q5_K_M (5,797 GB) el modelo cabe en GPUs de consumo de 8-12 GB y ofrece respuestas de chat con buena fidelidad (93,32% de acuerdo top-1 en Q4_K_M), adecuado para prototipos y uso personal sin dependencia de la nube.
- Despliegue en Apple Silicon: la model card indica que la Q8_0 (8,684 GB) cabe en Macs con Apple Silicon manteniendo hasta 32K de contexto, lo que permite usar el modelo como asistente local en portatiles y equipos de sobremesa.
- Servicio de generacion de texto en servidor con vLLM o llama.cpp server: la cuantizacion Q8_0 ofrece una divergencia KL de 0,0016 y 98,11% de acuerdo top-1 frente a BF16, suficiente para tareas de produccion donde se prioriza la precision sobre el ahorro de memoria.
- Evaluacion comparativa de cuantizaciones: el repositorio publica curvas de KL y top-1 por tamano, lo que lo convierte en un banco de pruebas para estudiar el compromiso precision-memoria en modelos de 8B y decidir que cuantizacion usar en cada restriccion de hardware.
- Generacion de texto en entornos con VRAM muy limitada: las variantes IQ2_XXS (2,266 GB) o IQ1_M (1,997 GB) permiten ejecutar el modelo en GPUs de 4 GB o menos, aceptando una perdida notable de calidad (55,47% y 38,60% de acuerdo top-1 en held-out respectivamente).
- Integracion en pipelines de CI/CD o herramientas de desarrollo local: al ser un GGUF compatible con llama.cpp y con endpoints compatibles (tag endpoints_compatible), puede conectarse a clientes que hablan la API de OpenAI para tareas de generacion, resumen o clasificacion de texto.
- Fine-tuning o destilacion sobre el modelo base: al estar bajo Apache 2.0 y derivar de granite-3.0-8b-instruct, puede servir como punto de partida para ajustes posteriores o para generar datos sinteticos en proyectos comerciales.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a BF16/F16) sobre WikiText-2, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,684 GB | 0,0016 | 98,11% | 0,0019 | 97,84% |
| Q6_K | 6,705 GB | 0,0044 | 97,21% | 0,0048 | 96,68% |
| Q5_K_M | 5,797 GB | 0,0096 | 96,02% | 0,0092 | 95,25% |
| Q4_K_M | 4,943 GB | 0,0295 | 93,32% | 0,0285 | 91,69% |
| Q4_K_S | 4,686 GB | 0,0344 | 92,62% | 0,0328 | 91,14% |
| IQ4_NL | 4,672 GB | 0,0433 | 92,10% | 0,0394 | 90,51% |
| IQ4_XS | 4,428 GB | 0,0442 | 92,00% | 0,0404 | 90,50% |
| Q3_K_M | 3,997 GB | 0,1076 | 87,69% | 0,1109 | 84,91% |
| IQ3_M | 3,739 GB | 0,1138 | 87,30% | 0,1195 | 84,30% |
| IQ3_S | 3,615 GB | 0,1412 | 86,34% | 0,1281 | 83,85% |
| IQ3_XXS | 3,201 GB | 0,2229 | 82,75% | 0,2132 | 79,50% |
| Q2_K | 3,104 GB | 0,3079 | 79,88% | 0,3644 | 73,52% |
| IQ2_M | 2,837 GB | 0,3881 | 76,36% | 0,4034 | 72,00% |
| IQ2_S | 2,622 GB | 0,4689 | 73,93% | 0,5757 | 66,91% |
| IQ2_XS | 2,501 GB | 0,6051 | 70,60% | 0,7220 | 63,00% |
| IQ2_XXS | 2,266 GB | 0,8424 | 65,69% | 1,0303 | 55,47% |
| IQ1_M | 1,997 GB | 1,3333 | 56,23% | 2,0360 | 38,60% |
| IQ1_S | 1,836 GB | 1,8146 | 49,57% | 3,1417 | 28,18% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,8 GB (IQ1_S) y 8,7 GB (Q8_0) solo para pesos; hay que sumar el espacio de la cache KV, que crece con el contexto.
- GPU recomendadas: la model card indica que la Q8_0 cabe en GPUs de 12 GB o superiores (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) usando hasta 32K de contexto.
- Cabe en GPU de consumo: si. Las cuantizaciones Q4_K_M (4,943 GB) y Q5_K_M (5,797 GB) caben en GPUs de 8 GB; las variantes IQ3 e IQ2 caben en GPUs de 4-6 GB; las IQ1 caben en GPUs de 2-3 GB.
- Apple Silicon: la model card confirma compatibilidad con Macs con Apple Silicon usando Q8_0 hasta 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por la tag endpoints_compatible, clientes compatibles con la API de OpenAI. No se mencionan vLLM, TGI ni Ollama en la informacion disponible, aunque el formato GGUF es compatible con Ollama y otros runners de llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Comando de inicio rapido: `llama-cli -hf Xylolabs/granite-3.0-8b-instruct-GGUF:Q4_K_M`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-GGUF | 8,2B | hasta 32K | Apache 2.0 | GGUF (18 cuantizaciones) | Cuantizaciones imatrix con metricas KL/top-1 publicadas |
| ibm-granite/granite-3.0-8b-instruct | 8,2B | no disponible en esta ficha | Apache 2.0 | safetensors (modelo original) | Modelo base sin cuantizar; requiere GPU de mayor VRAM |
| Llama 3.1 8B Instruct (cuantizado GGUF) | 8,0B | 128K | Llama 3.1 Community License | GGUF | Contexto mayor, pero licencia con restricciones comerciales |
| Qwen2.5 7B Instruct (cuantizado GGUF) | 7,6B | 128K | Apache 2.0 | GGUF | Alternativa Apache 2.0 con contexto mayor |

La comparativa con Llama 3.1 8B y Qwen2.5 7B se ofrece como referencia de categoria (modelos instruct de 7-8B), pero no se dispone de datos de rendimiento de tareas para comparar directamente; los datos de benchmarks de tareas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de un modelo de IBM, hereda los sesgos del dataset de entrenamiento original, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo de 8B, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto maximo documentado es de 32K con Q8_0 en GPU de 12 GB, y puede reducirse en cuantizaciones mayores o con menos VRAM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el copyright indicado es de Jiyong Youn (hletrd) y Xylolabs Inc. (2026). Al derivar de granite-3.0-8b-instruct, se deben respetar tambien las condiciones de la licencia del modelo base (Apache 2.0).
- Caveats para produccion: las cuantizaciones por debajo de Q4_K_M pierden calidad de forma notable (Q3_K_M baja al 84,91% de acuerdo top-1 en held-out; IQ2_XXS al 55,47%; IQ1_S al 28,18%), por lo que no se recomiendan para tareas sensibles a la precision. Las metricas publicadas son de fidelidad frente a BF16 sobre WikiText-2, no de rendimiento en tareas; no sustituyen a una evaluacion propia en el dominio de uso.
- El repositorio ocupa 71,6 GB, por lo que descargar todas las cuantizaciones requiere espacio en disco considerable; conviene descargar solo el archivo necesario.
- No se documentan capacidades de tool calling ni de agentes; si el caso de uso las requiere, debe verificarse empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF/blob/main/accuracy-by-size.csv
