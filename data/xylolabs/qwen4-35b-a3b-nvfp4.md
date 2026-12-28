# Xylolabs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada en NVFP4 del modelo Qwen4-35B-A3B de Qwen, publicada por Xylolabs el 7 de diciembre de 2026 y actualizada el 28 de diciembre del mismo año. El modelo base es un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos, diseñado para inferencia eficiente en entornos de autohospedaje y aplicaciones agénticas de largo alcance. La cuantización reduce el peso en BF16 de 114 GB a 46,88 GB (46.88 GB en el repositorio), lo que permite ejecutarlo en GPUs con 48 GB de memoria.

La relevancia de esta versión radica en que emplea NVFP4 con escalas de grupo de 16 en los expertos de las 40 capas, mientras que la atención, los expertos compartidos, los embeddings, el `lm_head`, el codificador de visión y el borrador MTP permanecen en BF16. El modelo admite entrada de imagen y texto (`image-text-to-text`), etiquetas think, tool calling y decodificación especulativa mediante MTP. La cuantización está pensada para GPUs Blackwell de NVIDIA, con una degradación medida de KL de 0,06403 en W4A16 y 0,10720 en W4A4, y una concordancia top-1 del 90,74% y 87,86% respectivamente.

La arquitectura Qwen4 combina atención lineal y atención dispersa para reducir la huella de caché y acelerar la inferencia en secuencias largas, con una ventana de contexto nativa de 1.000.000 tokens. La tabla de embeddings n-gram permite mejorar la calidad sin coste adicional de cómputo o memoria en acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal + atención dispersa, embeddings n-gram y decodificador especulativo MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1.000.000 tokens nativos (la configuración de ejemplo limita a 32.768) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4; expertos FP4 con grupo de 16, embeddings n-gram en FP8, resto en BF16; 8-bit en metadatos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang y TensorRT-LLM |

| Otro dato | Valor |
|---|---|
| ID | Xylolabs/Qwen4-35B-A3B-NVFP4 |
| Modelo base | Qwen/Qwen4-35B-A3B (commit e45bb9529f) |
| Tamano del repo | 46,9 GB |
| Tarea | image-text-to-text |
| Descargas / likes | 799 / 2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B pertenece a la serie abierta Qwen4, que extiende la arquitectura Qwen4 introducida con Qwen3.8-Flash-Next. La arquitectura combina atención lineal y atención dispersa para obtener una inferencia más rápida y una caché de menor tamaño en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 tokens. Los embeddings n-gram mejoran la calidad del modelo sin aumentar el cómputo ni la memoria del acelerador. El modelo es MoE con 35.000 millones de parámetros totales y 3.000 millones activos. Se trata de un modelo post-entrenado en formato Hugging Face Transformers, con soporte para vLLM, SGLang y TokenSpeed.

La versión de Xylolabs aplica cuantización NVFP4 con ModelOpt sobre los pesos del modelo base. Los expertos de las 40 capas usan FP4 con grupo de 16 y escalas de activación que aplican las GPUs Blackwell; la tabla de embeddings n-gram se almacena en FP8, y la atención, los expertos compartidos, los embeddings, el `lm_head`, el codificador de visión y el borrador MTP se mantienen en BF16. El modelo incluye un borrador MTP compatible con decodificación especulativa (`--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`). No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo pensamiento (etiquetas think) y parser `--reasoning-parser qwen4`.
- Comprensión de imagen y texto (`image-text-to-text`) mediante codificador de visión en BF16.
- Razonamiento de múltiples pasos y uso en agentes de largo alcance.
- Tool calling y function calling, con `--tool-call-parser qwen4 --enable-auto-tool-choice`.
- Capacidades multilingües: no disponible en detalle.
- Decodificación especulativa mediante borrador MTP integrado.
- Soporte de contexto nativo de hasta 1.000.000 tokens.
- Compatibilidad con vLLM 0.36.0 o nightly, SGLang y TensorRT-LLM.

## Casos de uso

- **Aplicaciones agénticas de largo alcance**: el contexto nativo de 1.000.000 tokens y la arquitectura híbrida de atención permiten mantener estado y planificación en tareas multi-paso extensas, con tool calling integrado.
- **Atención al cliente automatizada**: conversaciones multi-turno con contexto largo, soporte de modo pensamiento para razonamiento interno y parser de herramientas para consultar sistemas internos.
- **Automatización de pipelines de código en CI/CD**: integración en vLLM con tool calling para revisar código, crear parches y orquestar llamadas a herramientas en flujos automatizados.
- **Análisis de documentos e imágenes**: al aceptar entradas de imagen y texto, permite extraer información de capturas, diagramas o documentos escaneados en un flujo único sin modelos auxiliares.
- **Despliegue local en DGX Spark**: el modelo ha sido validado en esta plataforma con texto, imagen y tool calling, con un consumo en GPU de 26,4 GB para los pesos más 0,8 GB de caché para 32K y 20,5 GB de tabla n-gram en memoria del host.
- **Investigación con cuantización NVFP4**: referencia para estudiar el impacto de W4A16 y W4A4 en modelos MoE, con datos de KL y concordancia top-1 publicados por el autor.
- **Razonamiento con contexto extendido en dominios técnicos**: la ventana de 1.000.000 tokens permite procesar repositorios, transcripciones o documentación técnica extensa en una sola pasada.

## Benchmarks y rendimiento

Métricas publicadas por el autor: divergencia KL y concordancia top-1 con BF16 sobre 80 ventanas de WikiText-2, 37 ventanas de chat y 40 ventanas reservadas de 512 tokens, usando las escalas de peso que aplica vLLM.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 46,88 GB | 0,07380 | 0,04381 | 0,07449 | 0,06403 | 90,74% |
| Xylolabs NVFP4 (W4A4) | 46,88 GB | 0,12294 | 0,07276 | 0,12589 | 0,10720 | 87,86% |

Rendimiento en una NVIDIA DGX Spark con vLLM, tokens de salida por segundo:

| Peticiones simultaneas | 1 | 4 | 16 | 64 |
|---|---:|---:|---:|---:|
| Sin MTP | 41,5 | 124 | 281 | 521 |
| Con MTP, 2 tokens | 60,6 | 153 | 349 | 606 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para esta versión cuantizada.

## Requisitos de hardware

- En GPU, los pesos ocupan 26,4 GB y la caché para un contexto de 32K ocupa 0,8 GB; vLLM mantiene la tabla n-gram de 20,5 GB en memoria del host. Con los buffers adicionales, el autor recomienda planificar una GPU de 48 GB.
- Validado en una NVIDIA DGX Spark con vLLM 0.36.0 o nightly y memoria compartida entre CPU y GPU (`--gpu-memory-utilization 0.8`).
- La cuantización NVFP4 está orientada a GPUs Blackwell de NVIDIA, cuyas escalas de activación utiliza.
- No cabe en GPUs de consumo con 24 GB de VRAM sin desbordar a memoria del host.
- Opciones de despliegue: vLLM (recomendado por el autor, versión mínima 0.36.0 o nightly), SGLang y TensorRT-LLM; el modelo incluye configuración de transformers.
- Throughput medido en DGX Spark: de 41,5 a 521 tokens/s según las peticiones simultáneas sin MTP, y de 60,6 a 606 tokens/s con MTP de 2 tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-NVFP4 | 35B / 3B | 1.000.000 nativos | NVFP4, 46,88 GB | Apache 2.0 | Mean KL 0,06403 (W4A16); top-1 90,74% |
| Qwen/Qwen4-35B-A3B | 35B / 3B | 1.000.000 nativos | BF16, 114 GB | Apache 2.0 | Modelo de referencia en BF16 |
| Qwen4-Max | Ultra-esparso (MoE) | no disponible | no disponible | no disponible | Modelo insignia para aplicaciones agénticas de largo alcance |

## Limitaciones y advertencias

- La cuantización NVFP4 requiere GPUs Blackwell de NVIDIA para aprovechar las escalas de activación; en otras GPUs puede no funcionar o degradarse el rendimiento.
- La cuantización introduce pérdida de precisión: KL medio de 0,06403 en W4A16 y 0,10720 en W4A4, con una concordancia top-1 del 90,74% y el 87,86% frente al modelo base en BF16.
- Aunque la ventana nativa es de 1.000.000 tokens, la configuración de ejemplo limita `--max-model-len` a 32.768, y el almacenamiento de la tabla n-gram en host puede suponer cuellos de botella.
- Los archivos de pesos de las shards 7 a 11 fueron reemplazados el 24 de diciembre de 2026; es necesario descargar de nuevo si la copia local es anterior.
- El modelo es una cuantización de terceros, no una versión oficial de Qwen; la precisión y el comportamiento deben validarse en el caso de uso concreto.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El alcance del recuento de parámetros del repositorio no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de ese dato.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse los términos del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs (assets y código): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
