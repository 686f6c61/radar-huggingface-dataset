# thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T2

## Resumen

Swift-Qwen4-35B-A3B-WSQ-T2 es una cuantización WSQ de nivel T2 del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario thelogicalgate. Se trata de un modelo multimodal de arquitectura Mixture of Experts (MoE) con capacidad de vision, empaquetado en formato MLX para su ejecución en Apple Silicon mediante MLX-Serve. El objetivo es ofrecer una versión de bajo consumo de memoria (19,5 GiB de RAM activa con contexto de 64K) manteniendo la calidad del modelo original en BF16.

La cuantización combina precisión de 3,15 bits en los bancos de expertos MoE enrutados con 8 bits (g64) en capas densas, atención, GDN, expertos compartidos, lm_head y la cabeza de borrador MTP nativa. El codificador de visión se mantiene en BF16 completo (0,89 GB). El repositorio ocupa 31,5 GB en disco, de los cuales 12,8 GB corresponden a una tabla n-gram de 4 bits mapeada en CPU bajo demanda.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de 35B parámetros totales en Macs de 24-32 GB de RAM con un rendimiento declarado de 157-233 tok/s en decodificación y 2.872 t/s en prefill de 16K, lo que lo sitúa como una alternativa práctica para desarrollo local en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal con vision encoder Qwen3-VL ViT y cabeza MTP nativa |
| Parametros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura A3B; recuento sin verificar) |
| Longitud de contexto | 64K (contexto de referencia en las métricas de RAM activa) |
| Tipos de cuantizacion | WSQ-T2: 3,15-bit MoE enrutado, 8-bit g64 denso/atención/MTP, BF16 visión/embeddings/routers/norms, 4-bit g32 tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con tabla n-gram en formato binario propio (ngram_table.bin) |
| Tamano en disco | 31,5 GB (17,8 GB trunk LM + 0,89 GB visión BF16 + 12,8 GB tabla n-gram 4-bit) |
| Biblioteca | mlx |
| Pipeline | image-text-to-text |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B |
| Relación con modelo base | quantized |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 35B parámetros totales con 3B activos, que incluye un codificador de visión Qwen3-VL ViT en BF16 y una cabeza de borrador MTP (Multi-Token Prediction) nativa de 8 bits g64 para decodificación especulativa exacta en MLX-Serve. La cuantización WSQ-T2 preserva en alta precisión las capas sensibles (atención densa, GDN, expertos compartidos, lm_head, MTP, embeddings, routers y norms) y comprime los 120 bancos de expertos MoE enrutados a 3,15 bits. La tabla n-gram de 4 bits (12,8 GB) se mapea en CPU bajo demanda, sin ocupar VRAM de GPU salvo que se active PLE en GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta ficha es el esquema de cuantización WSQ (Weight-Shared Quantization) con niveles T0/T1/T2, que permite ajustar el compromiso entre memoria y calidad, junto con la decodificación especulativa mediante la cabeza MTP incluida.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 64K tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de visión Qwen3-VL ViT en BF16.
- Decodificación especulativa nativa mediante la cabeza MTP incluida en 8 bits g64.
- Soporte de cuantización WSQ con tres niveles (T0, T1, T2) para adaptar el consumo de memoria.
- Ejecución en Apple Silicon mediante MLX-Serve con plugin wsq.dylib.
- Capacidad de desactivar el codificador de visión (--no-vision) para liberar 0,83 GiB de RAM activa.
- Tabla n-gram de 4 bits con mapeo en CPU bajo demanda (opción --ple-gpu para GPU).
- No se dispone de información sobre soporte de tool calling, function calling, agentes o capacidades multilingües específicas.

## Casos de uso

- Desarrollo local en Mac con Apple Silicon: el modelo cabe en Macs de 24-32 GB de RAM con 19,5 GiB de RAM activa a 64K de contexto, lo que permite ejecutar un MoE de 35B en hardware de consumo sin GPU dedicada.
- Asistente multimodal en escritorio: al incluir el codificador de visión BF16, puede procesar imágenes y texto en conversaciones multi-turno con contexto de 64K, adecuado para análisis de capturas, documentos escaneados o diagramas.
- Generación de código en local: con 205-233 tok/s en decodificación usando PLE en GPU, es viable para autocompletado y generación de código en entornos de desarrollo sin conexión a servicios en la nube.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP nativa permite acelerar la generación en MLX-Serve, útil para pipelines de razonamiento multi-paso donde la latencia por token es crítica.
- Evaluación de cuantizaciones en investigación: al ofrecer variantes T0/T1/T2 con métricas de calidad retenida (98,9%-100,1% frente a MLX 8-bit), sirve para estudiar el impacto de la cuantización en modelos MoE multimodales.
- Despliegue en entornos con restricciones de memoria: el nivel T2 con 19,5 GiB activos y la opción --no-vision permiten ejecutar el modelo en Macs de 24 GB, mientras que T0 (15,4 GiB) lo acerca a Macs de 16 GB.
- Servicio de inferencia local con MLX-Serve: el prefill de 2.872 t/s a 16K permite manejar prompts largos en aplicaciones de resumen o análisis de documentos.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del autor de la cuantización, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Metrica | Valor |
|---|---|
| Calidad retenida (376 items, vs MLX 8-bit) | 100,1% (+0,1 pp) |
| Decodificación 1-slot (CPU-PLE) | 157 tok/s |
| Decodificación 1-slot (GPU PLE) | 205-233 tok/s |
| Prefill 16K | 2.872 t/s |
| RAM activa @ 64K (sin visión) | 19,5 GiB |
| RAM activa @ 64K (con visión) | +0,83 GiB adicionales |
| Hardware de referencia | M5 Max 40-GPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM activa estimada: 19,5 GiB a 64K de contexto sin visión; 20,3 GiB con visión BF16 activada.
- Hardware recomendado por el autor: Macs de 24-32 GB o superiores para el nivel T2; Macs de 16-24 GB para T0 (15,4 GiB activos); Macs de 24 GB para T1 (17,4-18,7 GiB activos).
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el modelo está empaquetado en formato MLX para Apple Silicon.
- Opciones de despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin nativo wsq.dylib v1.0.3 (binario precompilado de código cerrado, instalación bajo responsabilidad del usuario).
- Latencia y throughput: 157 tok/s en decodificación con CPU-PLE; 205-233 tok/s con GPU PLE; 2.872 t/s en prefill de 16K, medidos en M5 Max 40-GPU.
- La tabla n-gram de 12,8 GB se mapea en CPU bajo demanda (0 VRAM de GPU salvo que se active --ple-gpu).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs MLX 8-bit | RAM activa @ 64K | Disco | Licencia |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-WSQ-T2 | 35B totales / 3B activos | 64K | 100,1% | 19,5 GiB | 31,5 GB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-T1 | 35B totales / 3B activos | 64K | 98,9% | 18,7 GiB | 29,5 GB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-T0 | 35B totales / 3B activos | 64K | 98,9% | 15,4 GiB | 27,4 GB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-Cal-T2 | 35B totales / 3B activos | 64K | no disponible (16,9% menor KL en held-out) | no disponible | no disponible | Apache-2.0 |
| MLX 8-bit (referencia del autor) | 35B totales / 3B activos | 64K | 100% (referencia) | 38,6 GiB | no disponible | Apache-2.0 |

No se dispone de comparativas con modelos de otras familias (Llama, Mistral, etc.) en la información proporcionada.

## Limitaciones y advertencias

- El plugin wsq.dylib es un binario nativo precompilado de código cerrado, no construido desde fuentes; el autor recomienda verificar su SHA-256, librerías enlazadas e importaciones antes de habilitarlo. Su instalación conlleva riesgo asumido por el usuario.
- Sin el plugin wsq.dylib v1.0.3 correspondiente a la versión de MLX-Serve, el modelo no puede decodificar los bancos de expertos WSQ MoE.
- La cuantización a 3,15 bits en los expertos MoE puede introducir degradación en tareas sensibles a la precisión numérica; el autor reporta 100,1% de calidad retenida frente a MLX 8-bit en 376 items, pero no hay benchmarks estándar publicados.
- El modelo está restringido a Apple Silicon con MLX; no es ejecutable en GPUs NVIDIA ni en entornos Linux estándar con vLLM o llama.cpp.
- El tamaño del repositorio (31,5 GB) y la tabla n-gram (12,8 GB) requieren espacio en disco considerable.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia de un plugin binario cerrado puede plantear dudas de auditoría en entornos de producción.
- Las métricas de rendimiento (157-233 tok/s, 2.872 t/s) se midieron en un M5 Max 40-GPU; en hardware inferior el rendimiento será menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T2
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante calibrada WSQ-Cal-T2: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T2
- Variante WSQ-T1: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T1
- Variante WSQ-T0: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T0
- Repositorio del plugin wsq-mlx-serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Informe VirusTotal del plugin v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
