# Xylolabs/KV1-1.2B-MLX-8bit

## Resumen

KV1-1.2B-MLX-8bit es una conversión a formato MLX con cuantización de pesos a 8 bits del modelo klein-ml/KV1-1.2B, un modelo de lenguaje de 1.170 millones de parámetros derivado a su vez de LiquidAI/LFM2.5-1.2B-Instruct. Lo publica Xylolabs, un tercero que no es el autor original del modelo base, y su aportación principal es empaquetar los pesos en formato MLX (Apple Silicon y CUDA 12) con cuantización de 8 bits, manteniendo una fidelidad muy alta respecto al checkpoint BF16 de referencia.

El modelo emplea la arquitectura LFM2 (tag `lfm2` en el repositorio) y está pensado para generación de texto y conversación. La particularidad técnica del checkpoint original es que fue entrenado con *quantization-aware training* para una caché KV de 2 bits; sin embargo, mlx-lm estándar no implementa ese tipo de caché, por lo que esta conversión ejecuta los pesos con los tipos de caché propios de mlx-lm.

Es relevante ahora porque ofrece una vía práctica de ejecutar un modelo conversacional de 1.2B parámetros en hardware de consumo (Apple Silicon, RTX 4090, etc.) con un tamaño de archivo de 1.24 GB y una degradación de calidad mínima (KL de 0.001219 frente a BF16 en WikiText-2, con 98.02% de acuerdo top-1). La licencia LFM Open v1.0 impone restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, tag `lfm2`) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (este repo); el ecosistema incluye 4-bit MLX y GGUF Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licensor: Liquid AI, Inc.) |
| Formato de pesos | safetensors (MLX), 1.244 GB |

## Arquitectura y entrenamiento

El modelo base es klein-ml/KV1-1.2B, derivado de LiquidAI/LFM2.5-1.2B-Instruct mediante entrenamiento con *quantization-aware training* orientado a una caché KV de 2 bits. La arquitectura es LFM2, la familia de modelos de Liquid AI, con 1.170 millones de parámetros totales. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica destacable es la cuantización de la caché KV a 2 bits durante el entrenamiento, que reduce el coste de memoria en contextos largos. No obstante, mlx-lm estándar no implementa ese tipo de caché: esta conversión de Xylolabs ejecuta los pesos con los tipos de caché propios de mlx-lm, por lo que el beneficio de la caché de 2 bits solo se obtiene con el runtime específico descrito en la model card de klein-ml. Xylolabs se limita a convertir el checkpoint a MLX y cuantizar los pesos a 8 bits, sin reentrenamiento adicional.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento general y respuesta a instrucciones, heredado de LFM2.5-1.2B-Instruct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución en Apple Silicon (MLX nativo) y en Linux con CUDA 12 mediante `mlx-lm[cuda12]`.

## Casos de uso

- Asistente conversacional local en Apple Silicon: con 1.24 GB de pesos y soporte nativo de MLX, el modelo cabe holgadamente en la memoria unificada de un Mac moderno y permite conversaciones multi-turno sin conexión, con contexto de hasta 32K tokens.
- Clasificación y resumen de documentos en el dispositivo: el contexto de 32K permite procesar artículos o informes completos en una sola pasada en hardware de consumo, útil para herramientas de productividad offline.
- Prototipado rápido de aplicaciones de chat: el tamaño reducido y la alta fidelidad del 8-bit (98% de acuerdo top-1 con BF16) permiten iterar sobre prompts y flujos conversacionales sin infraestructura de GPU dedicada.
- Generación de texto en pipelines de bajo coste: para tareas de redacción asistida, reescritura o generación de borradores donde un modelo de 1.2B es suficiente y se prioriza latencia y huella de memoria mínima.
- Educación y experimentación: sirve como base para estudiar los efectos de la cuantización de pesos y de la caché KV cuantizada, comparando el 8-bit MLX con las variantes GGUF y 4-bit publicadas por el mismo autor.
- Despliegue en entornos con CUDA 12: mediante `mlx-lm[cuda12]` puede ejecutarse en GPUs NVIDIA (RTX 4090, H100, etc.), lo que facilita integrarlo en servidores existentes con requisitos de memoria muy bajos.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente a la referencia BF16 de cada formato) sobre fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Formato | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (este repo) | 1.244 GB | 0.001219 | 98.020% | 0.000999 | 98.618% | 0.001056 | 98.137% |
| GGUF BF16 | 2.343 GB | 0.000045 | 99.598% | 0.000032 | 99.725% | 0.000038 | 99.745% |
| GGUF Q8_0 | 1.246 GB | 0.000844 | 98.402% | 0.000539 | 99.039% | 0.000835 | 98.333% |
| GGUF Q6_K | 0.963 GB | 0.004100 | 96.446% | 0.002398 | 97.892% | 0.003592 | 96.902% |
| GGUF Q4_K_M | 0.731 GB | 0.032203 | 90.147% | 0.022258 | 93.127% | 0.030316 | 91.176% |
| MLX 4-bit | 0.659 GB | 0.104739 | 82.402% | 0.067397 | 88.000% | 0.099935 | 82.941% |
| GGUF Q2_K | 0.483 GB | 0.489100 | 65.603% | 0.364506 | 73.882% | 0.530517 | 65.275% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.24 GB solo para los pesos en 8 bits; el consumo real depende de la caché KV y del contexto utilizado (hasta 32K tokens).
- GPU recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, holgadamente; cualquier GPU con más de 2 GB libres puede alojar los pesos, y el contexto determina el consumo adicional.
- Apple Silicon: Mac Studio M5 Max (128 GB unificada) y M5 Ultra (256/512 GB unificada) listados en la model card; en la práctica cualquier Mac con memoria unificada suficiente puede ejecutarlo.
- Opciones de despliegue: mlx-lm 0.32.2 o superior (Apple Silicon nativo; en Linux con CUDA 12 mediante `mlx-lm[cuda12]`). Para GGUF, las variantes publicadas por Xylolabs permiten usar llama.cpp u otros runtimes compatibles.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| KV1-1.2B-MLX-8bit (este) | 1.17B | 32K | MLX safetensors 8-bit | LFM Open v1.0 | Conversion de tercero; alta fidelidad (98% top-1) |
| KV1-1.2B-MLX-4bit | 1.17B | 32K | MLX safetensors 4-bit | LFM Open v1.0 | Menor tamano (0.66 GB), fidelidad mas baja (82.4% top-1) |
| KV1-1.2B-GGUF (Q8_0) | 1.17B | 32K | GGUF | LFM Open v1.0 | Compatible con llama.cpp; tamano similar (1.25 GB) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | no disponible | safetensors | LFM Open v1.0 | Modelo original sin la cuantizacion de cache KV |

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 permite uso comercial solo si los ingresos anuales de la entidad son inferiores a 10 millones de dólares; por encima de ese umbral se requiere licencia adicional de Liquid AI, Inc.
- El modelo base fue entrenado para una caché KV de 2 bits, pero mlx-lm estándar no implementa ese tipo de caché: esta conversión no reproduce el comportamiento completo del checkpoint original en cuanto a gestión de contexto.
- Es una conversión de tercero (Xylolabs), no una publicación oficial de Liquid AI ni de klein-ml; la responsabilidad sobre la fidelidad recae en el conversor.
- Riesgo de alucinación inherente a modelos de 1.2B parámetros; no se han publicado evaluaciones de fiabilidad factual.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Sesgos conocidos: no documentados en la información disponible.
- Sin datos publicados de benchmarks de tareas (MMLU, HumanEval, GSM8K), solo métricas de fidelidad de cuantización.
- El contexto de 32K indicado en la tabla de hardware debe validarse empíricamente con el runtime concreto, dado que la caché KV cuantizada no está implementada en mlx-lm estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante GGUF: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/LICENSE
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
