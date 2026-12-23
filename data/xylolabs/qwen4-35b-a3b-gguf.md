# Xylolabs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la colección de cuantizaciones en formato GGUF, publicada por Xylolabs, del modelo Qwen4-35B-A3B de Alibaba Qwen. Está pensada para ejecutar el modelo con llama.cpp (versión b12969 o superior) y cubre un rango muy amplio de precisiones, desde Q8_0 (60,82 GB) hasta IQ1_S (21,86 GB), lo que permite desplegarlo en equipos con 24 GB de VRAM hasta configuraciones de servidor H200.

El modelo base es un transformer híbrido que combina atención lineal y atención dispersa, con una ventana de contexto nativa de 1.000.000 de tokens y embeddings n-gram para mejorar la calidad sin coste adicional de cómputo. La nomenclatura "A3B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parámetros activos sobre un total de 35.000 millones, lo que lo hace especialmente atractivo para inferencia local y autoalojada. Además, el modelo es multimodal (pipeline image-text-to-text) y soporta decodificación especulativa mediante una cabeza MTP (multi-token prediction) embebida en los GGUF principales.

La relevancia actual radica en que ofrece capacidades de agente de largo horizonte y contexto de un millón de tokens con una huella de memoria reducida, y la licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + atención dispersa) con MoE y embeddings n-gram |
| Parámetros totales | 35.000 millones (nomenclatura 35B); pesos completos en metadatos Hub: 20.480.458.752 |
| Parámetros activos | ~3.000 millones (nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens nativos |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; además sidecars MTP (Q8_0, Q6_K, Q4_K_M) y tablas Engram en Q2_0/Q4_0/Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base también en formato Hugging Face Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de atención lineal y atención dispersa, diseñada para reducir la huella de la caché KV y acelerar la inferencia en secuencias largas, lo que permite la ventana nativa de un millón de tokens. Sobre esa base se añaden embeddings n-gram que mejoran la calidad del modelo sin incrementar el coste de cómputo ni la memoria del acelerador. La estructura MoE (35B totales, ~3B activos) reduce el coste por token en inferencia respecto a un modelo denso del mismo tamaño.

La model card del repositorio cuantizado no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada. La innovación destacable en esta ficha es la cuantización: Xylolabs publica 17 niveles de precisión con métricas de divergencia KL frente a BF16 medidas en WikiText-2, chat y texto retenido, e incluye una cabeza MTP (`blk.40.*`) embebida en los 23 GGUF principales para decodificación especulativa (`--spec-type draft-mtp`). También añade presets de VRAM completa con tablas Engram en Q2_0 (24 GB) y Q4_0 (32 GB).

## Capacidades

- Generación de texto y razonamiento con contexto de hasta 1.000.000 de tokens.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con soporte de visión mediante `--mmproj mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Decodificación especulativa nativa mediante cabeza MTP embebida (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Capacidades de agente de largo horizonte, orientadas a flujos de trabajo de conocimiento y tareas multi-paso.
- Compatibilidad con el ecosistema llama.cpp (`llama-cli`, `llama-server`) y, para el modelo base, con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling: no disponible en la información proporcionada para esta ficha; la model card del modelo base menciona herramientas integradas en el servicio Qwen Cloud.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1.000.000 de tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia sin truncar el contexto, usando `llama-server` con cuantización Q4_K_M en una GPU de 48 GB.
- Análisis de documentos largos y contratos: el modelo puede procesar informes completos o expedientes extensos en una sola pasada gracias a la atención lineal y dispersa, con menor consumo de caché KV que un transformer denso equivalente.
- Asistente de código en local: con ~3B parámetros activos y cuantización IQ4_XS (32,54 GB) o Q4_K_M (35,76 GB), puede desplegarse en estaciones de trabajo con GPU consumer de gama alta o servidores de 2×24 GB y usarse para autocompletado y revisión de código.
- Procesamiento de imágenes en pipelines de negocio: la variante con `mmproj` permite extraer texto de capturas, formularios o documentos escaneados y alimentar flujos de extracción de datos estructurados.
- Agentes autónomos de largo horizonte: la combinación de contexto de un millón de tokens y decodificación especulativa MTP lo hace adecuado para agentes que ejecutan tareas multi-paso con historial persistente y llamadas a herramientas.
- Despliegue en equipos de 24 GB: los presets con Engram en Q2_0 permiten ejecutar el modelo en GPUs de 24 GB (por ejemplo, RTX 4090) con cuantizaciones IQ2/IQ1, aceptando la pérdida de fidelidad medida en la tabla de precisión.
- Servicio de inferencia en servidor: con Q8_0 (60,82 GB) en una H200 o A100 80 GB se obtiene top-1 del 94,05 % frente a BF16, adecuado para producción de alta fidelidad.

## Benchmarks y rendimiento

La model card del repositorio cuantizado publica métricas de fidelidad de cuantización frente a BF16 medidas en NVIDIA H200 con llama.cpp (`-ngl 99`). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantización | Tamaño | Wiki KL | Chat KL | Held KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 (2 partes) | 60,82 GB | 0,028744 | 0,013705 | 0,030294 | 94,05 % |
| Q6_K (2 partes) | 52,68 GB | 0,031585 | 0,013721 | 0,032931 | 93,73 % |
| Q5_K_M | 42,96 GB | 0,034533 | 0,018050 | 0,039316 | 93,39 % |
| Q4_K_M | 35,76 GB | 0,045978 | 0,024647 | 0,058253 | 91,85 % |
| Q4_K_S | 34,59 GB | 0,051783 | 0,025724 | 0,063460 | 91,49 % |
| IQ4_NL | 33,55 GB | 0,053540 | 0,027098 | 0,066892 | 91,07 % |
| IQ4_XS | 32,54 GB | 0,060692 | 0,032506 | 0,075309 | 91,17 % |
| Q3_K_M* | 31,44 GB | 0,068516 | 0,033526 | 0,082097 | 90,22 % |
| IQ3_S* | 30,36 GB | 0,080187 | 0,038845 | 0,097043 | 89,48 % |
| IQ3_XXS* | 29,28 GB | 0,094902 | 0,041497 | 0,111441 | 89,01 % |
| Q2_K* | 28,24 GB | 0,117958 | 0,053734 | 0,139842 | 87,29 % |
| IQ2_M* | 27,17 GB | 0,134092 | 0,064952 | 0,161943 | 86,28 % |
| IQ2_S* | 26,10 GB | 0,160142 | 0,076956 | 0,186577 | 85,14 % |
| IQ2_XS* | 25,04 GB | 0,198857 | 0,092359 | 0,219902 | 83,70 % |
| IQ2_XXS* | 23,99 GB | 0,244090 | 0,117616 | 0,279945 | 81,63 % |
| IQ1_M* | 22,91 GB | 0,298541 | 0,151069 | 0,350763 | 79,54 % |
| IQ1_S* | 21,86 GB | 0,372381 | 0,189064 | 0,413606 | 77,12 % |

\* Por debajo de 4,5 bits por peso. Top-1 medido sobre texto retenido.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~22 GB (IQ1_S, 21,86 GB de pesos) hasta ~61 GB (Q8_0, 60,82 GB de pesos), más overhead de contexto y caché KV.
- GPU recomendadas: NVIDIA H200 o A100 80 GB para Q8_0 y Q6_K; A100 40/48 GB o RTX 6000 Ada para Q4_K_M y Q5_K_M; RTX 4090 (24 GB) para IQ2/IQ1 con presets Engram en Q2_0; configuraciones de 32 GB con Engram en Q4_0.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con cuantizaciones IQ2 o IQ1, y en GPUs de 32 GB con cuantizaciones IQ3/IQ4 y presets Engram.
- Opciones de despliegue: llama.cpp (b12969 o superior) mediante `llama-cli` y `llama-server`; el modelo base también es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP y la arquitectura MoE con ~3B activos reducen el coste por token frente a un modelo denso de 35B.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base Qwen4-35B-A3B (formato Transformers, BF16) sería la alternativa natural para entornos con vLLM o SGLang, mientras que esta colección GGUF está orientada a llama.cpp y despliegue local.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | 1.000.000 | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1.000.000 | Apache 2.0 | Transformers |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; en cuantizaciones por debajo de 4,5 bits por peso la divergencia KL frente a BF16 aumenta notablemente (IQ1_S alcanza 0,372 en WikiText-2 y top-1 del 77,12 %), lo que puede degradar la fiabilidad.
- Limitaciones de contexto o idioma: la ventana de un millón de tokens es nativa del modelo base, pero el consumo real de memoria crece con la longitud de la secuencia; los idiomas soportados no están documentados en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: requiere llama.cpp b12969 o superior; la visión necesita pasar `--mmproj mmproj-Qwen4-35B-A3B-Q8_0.gguf`; los GGUF Q8_0 y Q6_K están divididos en dos partes; la cabeza MTP se incluye en los 23 GGUF principales y su precisión varía según el nivel (Q8_0 en Q8_0/Q6_K, Q4_K_M en el resto).
- El repositorio ocupa 820,4 GB en total, por lo que conviene descargar solo las cuantizaciones necesarias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- Puntuaciones en bruto: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
