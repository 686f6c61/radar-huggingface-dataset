# prithivMLmods/nvidia-Qwen4-35B-NVFP4-GGUF

## Resumen

nvidia-Qwen4-35B-NVFP4-GGUF es una conversión a formato GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba, cuantizado en NVFP4 (W4A4) con NVIDIA Model Optimizer (ModelOpt) para GPUs NVIDIA Blackwell. El checkpoint original en BF16 ocupa 113,65 GB y esta versión lo reduce a 46,88 GB manteniendo, según el autor, una precisión prácticamente idéntica en los benchmarks evaluados con `reasoning_effort=xhigh`.

El modelo es un Mixture-of-Experts multimodal con 56.376.752.001 parámetros totales según los metadatos del Hub (la model card menciona 35B en el nombre y una tabla de embeddings de 20,5B parámetros en FP8 E4M3). Admite entradas de texto e imagen con una ventana de contexto de hasta 1.048.576 tokens y soporta decodificación especulativa mediante Multi-Token Prediction (MTP) integrada en los propios pesos del GGUF.

Esta ficha se centra en la versión GGUF publicada por prithivMLmods, pensada para inferencia local con llama.cpp (llama-cli, llama-server) en hardware Blackwell (RTX Pro 6000, RTX 50-series, B200, B300). Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con vision encoder y Qwen Sparse Attention (QSA) |
| Parametros totales | 56.376.752.001 (metadatos Hub); nombre comercial 35B-A3B |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) para pesos y activaciones de expertos enrutados; FP8 E4M3 para la tabla de embeddings; BF16 para el resto de capas; mmproj en BF16 y Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con MTP integrado) + mmproj GGUF para visión |
| Tamano del repo | 47,5 GB |
| Modelo base | nvidia/Qwen4-35B-NVFP4 (a su vez derivado de Qwen/Qwen4-35B-A3B) |
| Descargas | 2656 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal con enrutamiento de expertos y atención dispersa Qwen Sparse Attention (QSA), además de un vision encoder para comprensión de imágenes. La cuantización NVFP4 se aplica a los pesos y activaciones de los expertos MoE enrutados (W4A4), mientras que la tabla de embeddings n-gram de 20,5B parámetros se almacena en FP8 E4M3 con una escala compartida entre 128 shards, y el resto de capas en punto flotante se mantiene en BF16. Esto reduce el checkpoint de 113,65 GB a 46,88 GB.

La versión GGUF añade Multi-Token Prediction (MTP) repacking: cabezas de predicción adicionales integradas en la arquitectura que permiten decodificación especulativa sin necesidad de un modelo draft separado. El modelo fue cuantizado con llama.cpp por prithivMLmods a partir del checkpoint NVFP4 de NVIDIA. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de esfuerzo de razonamiento configurable (`reasoning_effort=xhigh` en las evaluaciones).
- Comprensión de imágenes y entradas imagen-texto (pipeline `image-text-to-text`), mediante el vision encoder y los ficheros mmproj.
- Razonamiento matemático y científico (evaluado en GPQA Diamond, SciCode).
- Generación y edición de código, con evaluación en Terminal-Bench 2.1 y SciCode.
- Seguimiento de instrucciones (evaluado en IFBench).
- Recuperación y razonamiento sobre contexto largo (evaluado en AA-LCR, con ventana de hasta 1.048.576 tokens).
- Decodificación especulativa mediante MTP integrado en los pesos GGUF.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- No se menciona soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Inferencia local de un MoE multimodal en estaciones de trabajo con GPU Blackwell (RTX Pro 6000, RTX 50-series): el formato NVFP4 reduce el checkpoint a 46 GB, lo que permite cargar el modelo completo en GPUs de 48-96 GB de VRAM con llama-server.
- Análisis de documentos con imágenes y texto largo: con 1.048.576 tokens de contexto y soporte de imagen, el modelo puede procesar informes extensos, capturas de pantalla y tablas en una sola pasada.
- Asistente de razonamiento científico y técnico: los resultados en GPQA Diamond (86,70%) y SciCode (46,27%) lo hacen adecuado para consultas de dominio STEM en entornos con privacidad de datos, al ejecutarse localmente.
- Automatización de tareas de terminal y código: Terminal-Bench 2.1 (85,67%) indica capacidad para flujos de trabajo de línea de comandos y scripting, integrable en pipelines locales de desarrollo.
- Evaluación y prototipado de cuantización: útil para investigadores que comparan el rendimiento de NVFP4 frente al BF16 original en tareas de razonamiento y visión.
- Servicio de chat multimodal con baja latencia: la decodificación especulativa MTP integrada acelera la generación sin necesidad de gestionar un modelo draft adicional.
- Despliegue comercial bajo licencia Apache 2.0: permite integrar el modelo en productos sin restricciones de licencia, siempre que se cumplan los requisitos de hardware Blackwell.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con `reasoning_effort=xhigh` frente al baseline BF16:

| Benchmark | NVFP4 | BF16 |
|---|---|---|
| GPQA Diamond | 86,70% | 86,53% |
| Terminal-Bench 2.1 | 85,67% | 83,71% |
| AA-LCR | 82,44% | 82,41% |
| MMMU-Pro | 73,36% | 73,66% |
| IFBench | 52,58% | 51,90% |
| SciCode | 46,27% | 45,58% |

No se han publicado en la información disponible comparaciones con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada: el fichero NVFP4 principal ocupa 46 GB; con los ficheros mmproj (614 MB en Q8_0 o 903 MB en BF16) y los buffers de contexto, se recomienda un mínimo de 48 GB de VRAM para el modelo completo, y más para contextos muy largos.
- GPUs recomendadas: NVIDIA Blackwell, específicamente RTX Pro 6000, RTX 50-series, B200 y B300 (arquitecturas sm120 y gb202). El formato NVFP4 está diseñado para estas GPU.
- GPU de consumo: cabe en GPUs de 48 GB o superiores; no cabe en GPUs de consumo de 24 GB sin técnicas adicionales de offload no documentadas en la información disponible.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) para la versión GGUF; vLLM con expert parallelism sobre Blackwell para el checkpoint NVFP4 original. También se menciona text-generation-inference en las etiquetas.
- Latencia y throughput: no disponibles cifras concretas; la model card indica que la decodificación especulativa MTP acelera significativamente la inferencia local.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. Los únicos datos de comparación disponibles son frente al propio baseline BF16 del mismo modelo (ver sección de benchmarks).

## Limitaciones y advertencias

- Idiomas: solo inglés según el campo `language` de la model card; no se garantiza rendimiento en castellano u otros idiomas.
- Hardware: el formato NVFP4 requiere GPUs NVIDIA Blackwell para aprovechar la aceleración; en hardware anterior el rendimiento puede degradarse o no ser compatible.
- Tamaño: 46 GB de pesos exigen GPUs de gama alta (48 GB o más), lo que limita el despliegue en equipos de consumo.
- Precisión: las métricas publicadas son del autor de la model card; no se han verificado de forma independiente en la información disponible.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial; no obstante, conviene revisar las condiciones del modelo base de Alibaba y de NVIDIA por si añaden restricciones adicionales.
- Modelo cuantizado por terceros: esta conversión GGUF la realiza prithivMLmods, no NVIDIA ni Alibaba; la calidad de la cuantización depende del proceso de llama.cpp aplicado.
- No se documenta soporte de tool calling, agentes ni capacidades de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/nvidia-Qwen4-35B-NVFP4-GGUF
- Fichero NVFP4: https://huggingface.co/prithivMLmods/nvidia-Qwen4-35B-NVFP4-GGUF/blob/main/nvidia-Qwen4-35B.NVFP4.gguf
- Fichero mmproj BF16: https://huggingface.co/prithivMLmods/nvidia-Qwen4-35B-NVFP4-GGUF/blob/main/nvidia-Qwen4-35B.mmproj-bf16.gguf
- Fichero mmproj Q8_0: https://huggingface.co/prithivMLmods/nvidia-Qwen4-35B-NVFP4-GGUF/blob/main/nvidia-Qwen4-35B.mmproj-q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/prithivMLmods
