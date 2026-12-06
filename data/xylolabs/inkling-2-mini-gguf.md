# Xylolabs/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini GGUF es la distribución cuantizada en formato GGUF del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines y convertido a llama.cpp por Xylolabs. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26.070.390.272 parámetros totales, orientado a tareas image-text-to-text, es decir, comprensión conjunta de imágenes y texto con generación de respuestas conversacionales.

La relevancia de esta ficha radica en que Xylolabs no se limita a una conversión mecánica: aplica su propia importance matrix y, en el caso de IQ3_XXS, un esquema de block GPTQ sobre tipos por tensor de Unsloth, partiendo del fichero NVFP4 original. El repositorio ofrece ocho variantes de pesos (desde NVFP4 de 22,92 GB hasta IQ2_XXS de 8,49 GB) más dos proyectores de visión (mmproj en BF16 y Q8_0), lo que permite desplegar el modelo desde una RTX 4090 de 24 GB hasta configuraciones con 1M de contexto en H100, H200, B200 o Mac Studio con memoria unificada.

El modelo se publica bajo licencia Apache 2.0, con la particularidad de que el uso queda sujeto a la Model Acceptable Use Policy de Thinking Machines. La versión GGUF omite el drafter MTP del modelo original y requiere llama.cpp build b12611 o posterior para manejar correctamente las escalas NVFP4 por experto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal image-text-to-text |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (segun hardware); 32K en 24 GB, 64K en 32 GB, 512K en 48 GB, 1M en 80 GB o mas |
| Tipos de cuantizacion | NVFP4, NVFP4-Lite, NVFP4-XL, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura Mixture of Experts con 26.070 millones de parámetros totales y capacidad multimodal image-text-to-text, según declara el pipeline tag del repositorio. La conversión a GGUF mantiene la estructura MoE e incorpora un proyector de visión separado (mmproj) que debe cargarse junto al modelo principal para tareas multimodales; el drafter MTP del modelo original se omite en esta distribución. Los detalles sobre número de tokens de entrenamiento, composición del dataset, fases de RLHF/DPO y mecanismos de atención no están disponibles en la información proporcionada.

La innovación técnica destacable de esta distribución es el proceso de cuantización: los ficheros IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K e IQ2_XXS usan tipos por tensor de Unsloth, cuantizados desde el fichero NVFP4 con una importance matrix propia de Xylolabs; IQ3_XXS aplica además block GPTQ sobre esos tipos con calibración e importance matrix del autor. El resultado es que IQ3_XXS ocupa el mismo tamaño de datos de tensor que el UD-IQ3_XXS de Unsloth (solo 416 bytes más por metadatos de cabecera). Las variantes NVFP4, NVFP4-Lite y NVFP4-XL conservan el formato de coma flotante de 4 bits con escalas por experto, lo que exige llama.cpp b12611 o superior para no producir salidas incorrectas.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat (etiqueta `chat3` en los ficheros de calibración).
- Comprensión de imágenes y texto combinados (image-text-to-text) mediante el proyector de visión mmproj.
- Razonamiento y respuesta a instrucciones en modo conversacional.
- Soporte de contexto largo, escalable hasta 1M tokens según memoria disponible.
- Ejecución en llama.cpp con soporte de plantillas Jinja (`--jinja`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades específicas de tool calling, function calling, agentes, matemáticas o código: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en local para estaciones de trabajo con RTX 4090 o 3090: cargando NVFP4-XL (17,6 GB) con mmproj BF16 se obtiene un asistente imagen-texto con 32K de contexto que cabe en 24 GB de VRAM, adecuado para análisis de capturas, diagramas y documentos escaneados sin depender de la nube.
- Procesamiento de documentos largos con imágenes intercaladas: en configuraciones de 80 GB o más (H100, H200, B200) el modelo admite 1M de tokens de contexto, lo que permite ingerir manuales, informes o expedientes completos con figuras y tablas en una sola pasada.
- Atención al cliente automatizada multi-turno: el formato chat y la ventana de contexto escalable permiten mantener conversaciones largas con historial extenso, y el despliegue vía llama-server facilita integrarlo detrás de una API compatible con endpoints.
- Análisis de imágenes en pipelines de investigación: el proyector mmproj Q8_0 (345,91 MB) reduce el coste de memoria frente al BF16 (641,81 MB), útil cuando se prioriza VRAM para el modelo principal en GPUs de 24 GB.
- Despliegue en hardware de memoria unificada (DGX Spark, Mac Studio M5 Max/Ultra): con 128 GB o más se puede ejecutar NVFP4 (22,9 GB) con 1M de contexto, lo que habilita asistentes multimodales de escritorio sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: los ficheros imatrix incluidos (IQ3_XXS, chat3, mixed, chat2-full) permiten reproducir y comparar el proceso de cuantización para estudiar la degradación de calidad entre variantes.
- Servicio de inferencia con requisitos de licencia permisiva: al ser Apache 2.0, encaja en productos comerciales que necesiten un modelo multimodal con obligaciones de atribución mínimas, respetando la política de uso aceptable del autor original.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs miden la degradación frente a F32 en WikiText-2, conjunto de chat y conjunto held-out, con KL divergence y top-1 agreement:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0023 | 98,0% | 0,0219 | 97,4% | 0,0021 | 98,1% |
| NVFP4-Lite | 17,63 GB | 0,0030 | 97,6% | 0,0194 | 97,3% | 0,0027 | 97,9% |
| NVFP4-XL | 17,61 GB | 0,0026 | 97,8% | 0,0214 | 97,2% | 0,0024 | 97,9% |
| IQ4_XS | 15,73 GB | 0,0037 | 97,4% | 0,0232 | 96,9% | 0,0035 | 97,5% |
| Q3_K_M | 13,63 GB | 0,0153 | 94,9% | 0,0450 | 95,1% | 0,0134 | 95,3% |
| IQ3_XXS | 11,66 GB | 0,0232 | 93,5% | 0,0473 | 94,7% | 0,0172 | 94,5% |
| Q2_K | 9,14 GB | 0,0857 | 87,9% | 0,1470 | 88,8% | 0,0733 | 89,1% |
| IQ2_XXS | 8,49 GB | 0,1086 | 86,2% | 0,1962 | 87,9% | 0,0900 | 87,8% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para el modelo base ni para estas cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,49 GB (IQ2_XXS) y 22,92 GB (NVFP4) para los pesos de texto, más 0,35 GB (mmproj Q8_0) o 0,64 GB (mmproj BF16) si se usa visión, más overhead de contexto KV.
- GPU consumer compatibles: RTX 4090 y RTX 3090 (24 GB) con NVFP4-XL y 32K de contexto; RTX 5090 (32 GB) con NVFP4 y 64K de contexto.
- GPU profesionales y de datacenter: RTX 6000 Ada o 2 x 24 GB (48 GB) con NVFP4 y 512K de contexto; H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con NVFP4 y 1M de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256/512 GB) con NVFP4 y 1M de contexto.
- Opciones de despliegue: llama.cpp (llama-server) build b12611 o superior; el repositorio está etiquetado como llama-cpp y endpoints_compatible. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini GGUF (Xylolabs) | 26,07B (MoE) | hasta 1M | GGUF | Apache 2.0 | Cuantizaciones propias con imatrix; multimodal image-text |
| Inkling 2 Mini (Thinking Machines, original) | 26,07B (MoE) | no disponible | safetensors/NVFP4 | Apache 2.0 | Modelo base; incluye drafter MTP |
| Unsloth UD-IQ3_XXS de Inkling 2 Mini | 26,07B (MoE) | no disponible | GGUF | Apache 2.0 | Referencia de tamano usada por Xylolabs para IQ3_XXS |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Requiere llama.cpp build b12611 o posterior: versiones anteriores omiten las escalas NVFP4 por experto y generan salidas incorrectas.
- El drafter MTP del modelo original se omite en esta distribución, por lo que no se dispone de decodificación especulativa nativa.
- Las cuantizaciones agresivas (Q2_K, IQ2_XXS) muestran degradación notable: KL de 0,0857 y 0,1086 en WikiText-2 y top-1 del 87,9% y 86,2%, respectivamente, frente al 98,0% de NVFP4.
- El uso está sujeto a la Model Acceptable Use Policy de Thinking Machines además de la licencia Apache 2.0.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe más allá de lo que el modelo base ofrezca.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de producción.
- El contexto máximo de 1M depende del hardware; en GPUs de 24 GB queda limitado a 32K.
- La licencia Apache 2.0 permite uso comercial, pero la política de uso aceptable del autor original puede restringir determinados casos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
