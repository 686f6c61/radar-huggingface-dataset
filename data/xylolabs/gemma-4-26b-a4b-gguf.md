# Xylolabs/gemma-4-26B-A4B-GGUF

## Resumen

Gemma 4 26B A4B GGUF es la coleccion de cuantizaciones GGUF del modelo google/gemma-4-26B-A4B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un Gemma 4 de arquitectura Mixture of Experts (MoE) con 25.233.142.046 parametros totales y aproximadamente 4B activos por token (nomenclatura A4B), disenado para tareas de texto e imagen (pipeline image-text-to-text). Esta version cuantizada permite ejecutar el modelo en equipos de consumo con 16, 24 o 32 GB de memoria, algo inviable con los pesos en BF16.

La relevancia de esta ficha es doble. Por un lado, la coleccion GGUF incluye un abanico amplio de cuantizaciones (Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0) con mediciones publicas de divergencia KL y acuerdo top-1 frente a la referencia BF16. Por otro, ofrece sidecars de proyector multimodal (mmproj) e imatrix, lo que permite inferencia multimodal en llama.cpp sin convertir manualmente el modelo.

Su licencia Apache 2.0, el soporte para cuantizacion en contexto largo (hasta 128K en 24 GB) y la disponibilidad via `-hf` en llama.cpp lo convierten en una opcion practica para desplegar un MoE multimodal de ~25B en estaciones de trabajo y hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Gemma 4; multimodal image-text-to-text. Detalle interno (atencion, capas) no disponible |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | No disponible numericamente; la nomenclatura del modelo (A4B) indica ~4B activos por token |
| Longitud de contexto | Hasta 128K segun tabla de hardware (Q4_K_M en 24 GB); 32K en 16 GB y 64K en 32 GB |
| Tipos de cuantizacion | GGUF: Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) y coreano (ko) declarados en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars mmproj Q8_0 (806,41 MB) y BF16 (1,19 GB); imatrix (55,66 MB) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B es un Mixture of Experts con ~25,2B parametros totales y una nomenclatura A4B que sugiere ~4B parametros activos por token. El pipeline de la ficha es image-text-to-text, por lo que integra un codificador de imagen y un proyector multimodal (mmproj) para entradas combinadas de imagen y texto. Los detalles especificos de la arquitectura interna del modelo base (numero de capas, cabezas de atencion, mecanismo de enrutamiento) no estan disponibles en la informacion proporcionada.

En cuanto a entrenamiento y datos, la model card de la cuantizacion no describe el dataset, el numero de tokens ni si hubo RLHF/DPO. Solo hace referencia al Gemma 4 Technical Report (arXiv:2607.02770) y a la release de Google, que serian las fuentes a consultar para esos detalles. En la parte de cuantizacion, Xylolabs aplica una matriz de importancia (imatrix) publicada como sidecar y reporta metrics de fidelidad frente a la referencia BF16 en WikiText-2 (80x512), chat plano (40x512) y texto held-out (40x512).

## Capacidades

- Generacion de texto y razonamiento general sobre el modelo base Gemma 4.
- Entrada multimodal imagen-texto (captioning, VQA, extraccion de informacion de imagenes) mediante el proyector multimodal mmproj y llama-mtmd-cli.
- Soporte de contexto largo hasta 128K tokens con Q4_K_M en 24 GB de memoria.
- Capacidad multilingue limitada a los idiomas declarados: ingles y coreano.
- Uso con plantillas de chat: la model card indica `--jinja --chat-template '...'` para el modelo base.
- Soporte para function calling/agentes: no destacado explicitamente en la model card; el prompt "Quickstart with agents" es una instruccion para agentes de codigo, no una capacidad del modelo.
- Thinking mode, vision/audio avanzados: no detallado en la informacion disponible.

## Casos de uso

- Analisis de documentos escaneados: convertir PDFs o facturas a imagen y usar el proyector mmproj con llama-mtmd-cli para extraer campos estructurados, aprovechando la ventana de 128K en equipos de 24 GB.
- Asistente multimodal local en estaciones de trabajo: desplegar Q4_K_M (16,8 GB) en una GPU de 24 GB para consultas sobre capturas, diagramas tecnicos o codigo en pantalla, con latencia controlada y sin llamadas a la nube.
- Chatbot en coreano e ingles: usar el modelo con su soporte de idiomas declarado (en, ko) para atencion al cliente bilingue, eligiendo Q5_K_M o Q8_0 si la memoria lo permite para maximizar fidelidad (KL 0,0091 y 0,0025 respectivamente).
- Prototipado en equipos sin GPU dedicada: cuantizaciones IQ3_S o Q3_K_M (12-13 GB) en CPU con llama.cpp para pruebas de concepto de clasificacion imagen-texto o generacion asistida.
- Evaluacion comparativa de cuantizaciones: usar las metrics KL/top-1 publicadas para escoger el punto de operacion entre calidad y memoria en produccion (por ejemplo, Q4_K_S a 15,4 GB frente a Q4_K_M a 16,8 GB con mejor fidelidad).
- Generacion de codigo y tareas de razonamiento en un MoE local: aprovechar la eficiencia de un modelo con ~4B activos para inferencia de codigo dentro de pipelines CI/CD con tooling en llama.cpp y prompts estructurados.
- Investigacion en modelos MoE multimodales: servir como referencia cuantizada para reproducir resultados del Gemma 4 Technical Report en hardware de consumo.

## Benchmarks y rendimiento

La model card publica metrics de fidelidad de la cuantizacion (divergencia KL media y acuerdo top-1 frente a la referencia BF16 en llama.cpp `-ngl 99`), no benchmarks estandar de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q2_K | 10,582 GB | 0,468140 | 75,36% |
| IQ3_S | 12,221 GB | 0,129965 | 86,74% |
| IQ3_M | 12,392 GB | 0,107997 | 87,79% |
| Q3_K_M | 13,255 GB | 0,094654 | 88,64% |
| IQ4_XS | 13,915 GB | 0,037479 | 92,42% |
| IQ4_NL | 14,439 GB | 0,036390 | 92,56% |
| Q4_K_S | 15,433 GB | 0,027244 | 93,80% |
| Q4_K_M | 16,783 GB | 0,006907 | 96,99% |
| Q5_K_M | 19,038 GB | 0,009131 | 96,14% |
| Q6_K | 22,543 GB | 0,004758 | 97,34% |
| Q8_0 | 26,765 GB | 0,002474 | 98,16% |

Observacion: Q4_K_M presenta menor KL media que Q5_K_M en las mediciones del autor; la tabla refleja los valores publicados sin reordenar.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM desglosada por la tabla de la model card (incluye KV cache, proyector de imagen y 1 GB de buffers):

| Memoria | Fichero recomendado | Contexto |
|---|---|---:|
| 16 GB | IQ3_M (12,4 GB) | 32K |
| 24 GB | Q4_K_M (16,8 GB) | 128K |
| 32 GB o mas | Q8_0 (26,8 GB) | 64K |

- Caben en GPU de consumo: RTX 4090 de 24 GB con Q4_K_M a 128K de contexto; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con IQ3_M a 32K; GPUs de 32 GB (RTX 5090 o A6000) con Q8_0 a 64K.
- Para datacenter (A100/H100 de 80 GB) se podria usar Q8_0 con contexto amplio, aunque la model card no enumera configuraciones especificas.
- Opciones de despliegue: llama.cpp en CUDA, Metal o CPU (requiere llama.cpp b8730 o superior segun la model card); llama-completion y llama-mtmd-cli para multimodal; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia del Hub.
- Sidecars necesarios para multimodal: mmproj Q8_0 (806,41 MB) o BF16 (1,19 GB).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa con benchmarks frente a modelos como los otros Gemma 4 o MoE multimodales contemporaneos. Se puede comparar a nivel de formato frente al propio modelo base:

| Aspecto | Xylolabs/gemma-4-26B-A4B-GGUF | google/gemma-4-26B-A4B (base) |
|---|---|---|
| Parametros | ~25,2B totales (~4B activos) | ~25,2B totales (~4B activos) |
| Formato | GGUF (11 cuantizaciones) | No especificado en la informacion disponible (pesos completos) |
| Multimodal | Si, via mmproj Q8_0 o BF16 | Si (image-text-to-text) |
| Licencia | Apache 2.0 | No disponible en la informacion; la cuantizacion declara Apache 2.0 |
| Uso | llama.cpp CUDA/Metal/CPU | Otros stacks de inferencia |
| Rendimiento | KL media 0,0025-0,468 segun cuantizacion frente a BF16 | Referencia BF16 |

Comparativa frente a otros modelos MoE/multimodales de tamano similar: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: Q2_K pierde mas de 20 puntos de acuerdo top-1 frente a BF16 (75,36% frente a 98,16% de Q8_0). Para produccion se recomienda Q4_K_M o superior.
- Los idiomas declarados son solo ingles y coreano; el rendimiento en castellano u otros idiomas no esta garantizado ni medido en la model card.
- No se publican benchmarks de tareas del modelo base en la ficha de cuantizacion; los resultados KL/top-1 son fidelidad respecto a BF16, no calidad absoluta del modelo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; para uso en produccion conviene evaluar con un conjunto de prueba propio.
- Requiere versiones especificas de llama.cpp (b8730 o superior en la fecha de la model card) para cargar los ficheros correctamente; versiones anteriores pueden fallar.
- Algunas cuantizaciones (Q4_K_M) fueron reemplazadas el 2026-12-03; verificar hashes si se automatiza la descarga.
- La licencia Apache 2.0 permite uso comercial, pero el model card remite al NOTICE para atribucion y a la licencia del modelo base de Google para condiciones adicionales que no se detallan en la informacion proporcionada.
- El prompt "Quickstart with agents" es instruccion para agentes de codigo, no una garantia de soporte de function calling en el modelo.
- Contexto maximo practico depende de la memoria: 32K en 16 GB, 64K en 32 GB con Q8_0 y 128K en 24 GB con Q4_K_M; no se debe asumir 128K en todas las configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF/blob/main/BENCHMARKS.md
