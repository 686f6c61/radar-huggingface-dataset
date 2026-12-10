# Xylolabs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización de precisión mixta NVFP4 del modelo Qwen4-35B-A3B, publicada por Xylolabs. Se trata de una conversión de pesos que mantiene la arquitectura MoE (mixture of experts) del modelo original de Qwen y reduce el tamaño del repositorio a 46,9 GB (11 shards de safetensors) frente a los aproximadamente 113 GB que ocuparían los pesos en BF16. El objetivo es permitir el despliegue del modelo en GPUs Blackwell (SM100) y Hopper (SM90) con menor huella de memoria y mayor throughput, sin reentrenar.

El modelo base Qwen4-35B-A3B es un transformer MoE con capacidades multimodales (pipeline image-text-to-text), orientado a inferencia eficiente y aplicaciones agénticas. La cuantización de Xylolabs aplica NVFP4 (FP4 E2M1) únicamente a las proyecciones de los expertos enrutados (30.720 proyecciones en 40 capas), dejando atención, atención lineal, expertos compartidos, embeddings, `lm_head`, torre de visión y tensores `mtp.*` en BF16.

La relevancia de esta ficha radica en que documenta una de las primeras cuantizaciones NVFP4 publicadas para la arquitectura Qwen4, con métricas de divergencia KL verificadas contra la base BF16 y compatibilidad declarada con vLLM, SGLang y TensorRT-LLM. Es un artefacto de interés para equipos que quieran servir un MoE de 56.800 millones de parámetros totales en hardware de una sola máquina con aceleración FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, expertos compartidos, hyper-connections y torre de visión (arquitectura Qwen4) |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | 3 B (según la denominación A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas de grupo-16 FP8 E4M3, escalas de tensor FP32) en expertos enrutados; FP8 E4M3 en embeddings PLE; BF16 en el resto. Soporta modo W4A16 y W4A4 |
| Idiomas soportados | no disponible (la model card menciona evaluación en coreano, código y prosa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards), cuantización ModelOpt MIXED_PRECISION |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos: 40 capas con 256 expertos enrutados por capa (30.720 proyecciones en total), además de expertos compartidos, mecanismos de atención lineal, hyper-connections, una torre de visión (`model.visual.*`) y módulos de predicción multi-token (`mtp.*`). La cuantización de Xylolabs no altera la topología: solo modifica la representación numérica de los pesos de los expertos enrutados.

El proceso de cuantización combina Full-Hessian Block-OBS para la calibración, GPTQ intra-bloque de 16 columnas, refit de escalas en FP8 E4M3 y descenso de coordenadas Schur-complement en E2M1. Según la model card, este pipeline logra una reducción del 61,67 % en el error cuadrático medio (Full-H) respecto a la cuantización RTN de ModelOpt. Los 128 shards de embeddings PLE n-gram se cuantizan a FP8 E4M3 con escala escalar global de 0,005127. No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión mantenida en BF16.
- Generación de código y matemáticas (la model card evalúa dominios de código y prosa en las métricas de retención).
- Soporte multilingüe parcial: la evaluación de retención incluye coreano, aunque no se detalla la lista completa de idiomas.
- Capacidades agénticas y de razonamiento multi-paso, coherentes con la orientación de la serie Qwen4 hacia aplicaciones de largo horizonte.
- Predicción multi-token (MTP) mediante los tensores `mtp.*` actualizados a la versión nativa upstream.
- Compatibilidad con tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base se sirve vía Qwen Cloud con herramientas integradas.

## Casos de uso

- Despliegue de inferencia multimodal en GPUs Blackwell: el formato NVFP4 con modo W4A4 aprovecha los tensor cores FP4 de SM100 para servir imagen-texto con menor latencia y huella de memoria que la versión BF16.
- Servicio de chat multi-turno en producción: con vLLM o SGLang y `--quantization modelopt`, el modelo puede atender conversaciones con contexto largo manteniendo una retención top-1 del 90,19 % en WikiText-2 respecto a la base BF16.
- Generación de código asistida: los datos de retención incluyen dominios de código, lo que respalda su uso en asistentes de programación siempre que se validen las salidas con tests automatizados.
- Procesamiento de documentos con imagen: la torre de visión en BF16 permite tareas de extracción y descripción de contenido visual sin degradación por cuantización en esa rama.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas KL y top-1 frente a variantes GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0, útil para equipos que eligen formato según su hardware.
- Investigación en eficiencia de inferencia: sirve como referencia para estudiar el impacto de NVFP4 en modelos MoE con atención lineal y expertos compartidos.
- Despliegue en clústeres Hopper con W4A16: en GPUs SM90 sin soporte FP4 nativo, el modo W4A16 dequantiza a BF16 y mantiene la ventaja de tamaño (46,88 GB) frente a alternativas de mayor precisión.

## Benchmarks y rendimiento

Métricas de retención publicadas por Xylolabs contra la base BF16 (KL divergence y top-1 agreement):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 (W4A16) | 46,88 GB | 0,065372 | 90,19 % | 0,027413 | 0,074712 | 90,84 % | 7/7 |
| NVFP4 (W4A4) | 46,88 GB | 0,108185 | 87,09 % | 0,052129 | 0,123247 | 87,70 % | - |
| GGUF Q8_0 | 59,89 GB | 0,029014 | 93,21 % | 0,014375 | 0,031739 | 93,90 % | 7/7 |
| GGUF Q6_K | 51,75 GB | 0,031585 | 92,77 % | 0,013721 | 0,032931 | 93,74 % | 7/7 |
| GGUF Q5_K_M | 42,37 GB | 0,034533 | 92,40 % | 0,018050 | 0,039316 | 93,39 % | 7/7 |
| GGUF Q4_K_M | 35,17 GB | 0,045978 | 91,76 % | 0,024647 | 0,058253 | 91,85 % | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al menos 47 GB solo para pesos; con overhead de KV cache y activaciones, se recomienda 80 GB para contextos moderados.
- GPUs recomendadas: Blackwell (B200, GB200) para el modo W4A4 nativo; Hopper (H100, H200) para W4A16 con dequantización a BF16.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) sin offloading a CPU o sharding multi-GPU.
- Opciones de despliegue: vLLM (`--quantization modelopt`), SGLang (`--quantization modelopt_fp4`) y TensorRT-LLM, todos con soporte Qwen4 y ModelOpt MIXED_PRECISION NVFP4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-NVFP4 | 56,8 B (3 B activos) | no disponible | NVFP4 safetensors | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-GGUF (Q4_K_M) | 56,8 B (3 B activos) | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B (3 B activos) | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face y Qwen Cloud |

La comparativa con modelos de otros fabricantes (por ejemplo, alternativas MoE de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia respecto a la base BF16: KL de 0,065 en WikiText-2 y top-1 del 90,19 % en W4A16; el modo W4A4 degrada más (KL 0,108, top-1 87,09 %).
- El modo W4A4 solo es aplicable en GPUs Blackwell SM100; en Hopper se usa W4A16 con dequantización a BF16, lo que reduce el ahorro efectivo de memoria en cómputo.
- Requiere versiones de vLLM, SGLang o TensorRT-LLM con soporte específico de Qwen4 y ModelOpt MIXED_PRECISION NVFP4, además de `--trust-remote-code`.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- La lista completa de idiomas soportados no está disponible; la evaluación de retención solo cubre coreano, código y prosa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado en producción.
- El repositorio tiene 97 descargas y 1 like en el momento de la consulta, lo que indica validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variantes GGUF de Xylolabs: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
