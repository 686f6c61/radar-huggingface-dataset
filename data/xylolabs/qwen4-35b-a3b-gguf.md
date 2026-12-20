# Xylolabs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B, publicada por Xylolabs para su uso con llama.cpp. El modelo base, desarrollado por el equipo Qwen, es un modelo multimodal de tipo image-text-to-text con arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos, disenado para inferencia eficiente en entornos locales y autoalojados.

La relevancia de esta publicacion radica en que ofrece 17 niveles de cuantizacion (desde Q8_0 de 59,89 GB hasta IQ1_S de 21,27 GB) con metricas de divergencia KL medidas frente al modelo BF16 en un H200, junto con proyectores de vision `mmproj`, borradores MTP para decodificacion especulativa y tablas `--ple` de engramas. Esto permite desplegar un modelo de 35B en GPUs de consumo de 24 GB o 32 GB, algo inviable con los pesos en precision completa.

El modelo base emplea una arquitectura hibrida de atencion lineal y atencion dispersa con embeddings de n-gramas, lo que le permite alcanzar una ventana de contexto nativa de 1.000.000 de tokens con una huella de cache drasticamente reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion dispersa (Qwen4), MoE |
| Parametros totales | 35B (20.480.458.752 parametros en los pesos del Hub) |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B) |
| Longitud de contexto | 1.000.000 de tokens (nativo en el modelo base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyectores mmproj en Q8_0 y BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B utiliza una arquitectura Qwen4 que combina atencion lineal con atencion dispersa. Segun la documentacion del modelo base, esta combinacion proporciona una inferencia mas rapida y una huella de cache mucho menor en secuencias largas, lo que habilita la ventana nativa de 1.000.000 de tokens. Ademas, incorpora embeddings de n-gramas (n-gram embeddings) que mejoran la calidad del modelo sin anadir coste computacional ni memoria extra de acelerador. El modelo es de tipo MoE, con 35B parametros totales y aproximadamente 3B activos por token.

La ficha del modelo base menciona que Qwen4 fue entrenado con tecnicas de entrenamiento de la serie Qwen4-Max, el modelo insignia de la familia, orientado a aplicaciones agenticas de horizonte largo. No se dispone en la informacion proporcionada de datos concretos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La version GGUF anade componentes especificos para llama.cpp: proyectores de vision `mmproj` (Q8_0 y BF16), borradores MTP (Multi-Token Prediction) para decodificacion especulativa via `--spec-type draft-mtp`, tablas `--ple` de engramas externas y presets de VRAM. Requiere llama.cpp `b12969` o posterior.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.000.000 de tokens.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), mediante los proyectores `mmproj` incluidos.
- Decodificacion especulativa mediante borradores MTP (`draft-mtp`) para acelerar la generacion.
- Soporte de plantillas Jinja (`--jinja` en llama-cli), lo que facilita el uso de chat templates y tool calling.
- Capacidades agenticas de horizonte largo, segun la documentacion del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: con cuantizaciones IQ4_XS (31,95 GB) o Q4_K_S (34,00 GB) y los presets `24GB/32GB-VRAM-FULL`, el modelo puede ejecutarse en GPUs de 24 GB o 32 GB con offload parcial de embeddings, lo que permite disponer de un modelo de 35B en estaciones de trabajo sin GPU de datacenter.
- Analisis de documentos largos: la ventana nativa de 1.000.000 de tokens permite procesar libros completos, expedientes o repositorios de codigo en una sola pasada sin tecnicas de chunking, con una cache de atencion reducida gracias a la atencion lineal.
- Asistentes multimodales: los proyectores `mmproj` habilitan tareas de imagen a texto (descripcion de imagenes, extraccion de informacion de capturas o diagramas) integradas en el mismo endpoint de llama-server.
- Generacion de codigo en pipelines de CI/CD: el soporte de plantillas Jinja y la compatibilidad con llama-server permiten exponer el modelo como API compatible con OpenAI y usarlo en revisiones de codigo o generacion de tests.
- Agentes de horizonte largo: la arquitectura orientada a tareas agenticas y el contexto de 1M tokens lo hacen adecuado para flujos multi-paso que requieren mantener estado durante muchas interacciones.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso, donde el bajo coste de cache de la atencion lineal reduce la memoria necesaria para sesiones largas.
- Inferencia con decodificacion especulativa: el borrador MTP `mtp-Qwen4-35B-A3B-Q8_0.gguf` permite acelerar la generacion en servidores con `--spec-type draft-mtp`, util en entornos de produccion con requisitos de latencia.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL y acuerdo top-1 frente al modelo BF16, medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto retenido (held-out):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 (2 partes) | 59,89 GB | 0,028744 | 0,013705 | 0,030294 | 94,05% |
| Q6_K (2 partes) | 51,75 GB | 0,031585 | 0,013721 | 0,032931 | 93,73% |
| Q5_K_M | 42,37 GB | 0,034533 | 0,018050 | 0,039316 | 93,39% |
| Q4_K_M | 35,17 GB | 0,045978 | 0,024647 | 0,058253 | 91,85% |
| Q4_K_S | 34,00 GB | 0,051783 | 0,025724 | 0,063460 | 91,49% |
| IQ4_NL | 32,96 GB | 0,053540 | 0,027098 | 0,066892 | 91,07% |
| IQ4_XS | 31,95 GB | 0,060692 | 0,032506 | 0,075309 | 91,17% |
| Q3_K_M* | 30,85 GB | 0,068516 | 0,033526 | 0,082097 | 90,22% |
| IQ3_S* | 29,77 GB | 0,080187 | 0,038845 | 0,097043 | 89,48% |
| IQ3_XXS* | 28,70 GB | 0,094902 | 0,041497 | 0,111441 | 89,01% |
| Q2_K* | 27,65 GB | 0,117958 | 0,053734 | 0,139842 | 87,29% |
| IQ2_M* | 26,58 GB | 0,134092 | 0,064952 | 0,161943 | 86,28% |
| IQ2_S* | 25,52 GB | 0,160142 | 0,076956 | 0,186577 | 85,14% |
| IQ2_XS* | 24,45 GB | 0,198857 | 0,092359 | 0,219902 | 83,70% |
| IQ2_XXS* | 23,40 GB | 0,244090 | 0,117616 | 0,279945 | 81,63% |
| IQ1_M* | 22,32 GB | 0,298541 | 0,151069 | 0,350763 | 79,54% |
| IQ1_S* | 21,27 GB | 0,372381 | 0,189064 | 0,413606 | 77,12% |

Las cuantizaciones marcadas con asterisco estan por debajo de 4,5 bits por peso y estan pensadas para entornos con memoria limitada. Segun la model card, los 17 niveles superan 7/7 prompts. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 21,27 GB (IQ1_S) y 59,89 GB (Q8_0) segun la cuantizacion, mas overhead de contexto y cache KV.
- Presets de VRAM incluidos: `24GB/32GB-VRAM-FULL` (todo en VRAM con `-ngl 99 -lzm off -ot "per_layer_token_embd\.weight=CUDA0,token_embd\.weight=CUDA0"`) y `12/16/24/32GB-VRAM-Q8E` (combinacion de VRAM y RAM con tablas `--ple` externas y `-ot per_layer_token_embd=CPU`).
- GPU recomendadas: NVIDIA H200 para las mediciones de referencia publicadas; GPUs de 24 GB (RTX 3090, RTX 4090) y 32 GB admiten cuantizaciones IQ4_XS o Q4_K_S con los presets mencionados.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o 32 GB con cuantizaciones de 4 bits o inferiores y offload parcial de embeddings.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), version `b12969` o posterior; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta publicacion concreta es GGUF para llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada, salvo la aceleracion por decodificacion especulativa con `--spec-type draft-mtp` y `--spec-draft-n-max 3`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria (MoE de ~35B con vision y contexto de 1M tokens) que permitan una comparativa numerica. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (esta ficha) | 35B totales, ~3B activos | 1.000.000 tokens | Apache-2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | 1.000.000 tokens | Apache-2.0 | Transformers |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) degradan notablemente la fidelidad: IQ1_S llega a un top-1 del 77,12% y una KL de 0,37 en WikiText-2, lo que puede provocar alucinaciones y perdida de coherencia en produccion.
- La divergencia KL medida no sustituye a evaluaciones de tareas reales; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.
- Los idiomas soportados no estan documentados en la informacion proporcionada; no se puede garantizar el rendimiento multilingue.
- Riesgo de alucinacion inherente a los modelos de lenguaje; con cuantizaciones agresivas el riesgo aumenta.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B y cualquier dependencia de terceros.
- Requiere llama.cpp `b12969` o posterior; versiones anteriores pueden no soportar los proyectores `mmproj`, los borradores MTP o las tablas `--ple`.
- El tamano del repositorio es de 902,8 GB, lo que implica una descarga considerable si se quieren todos los niveles de cuantizacion; conviene descargar solo el archivo necesario.
- El uso de `--ple` con tablas externas o el preset `12/16/24/32GB-VRAM-Q8E` implica offload a CPU y, por tanto, mayor latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Vision general de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
