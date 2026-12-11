# Xylolabs/Qwen3.5-9B-Base-MLX-3bit

## Resumen

Qwen3.5-9B-Base-MLX-3bit es una cuantizacion a 3 bits del modelo base Qwen3.5-9B-Base de Alibaba Qwen, publicada por Xylolabs el 11 de diciembre de 2026. Se distribuye en formato MLX (safetensors), pensado para ejecutar inferencia en hardware Apple Silicon mediante la libreria mlx-lm. El modelo conserva la licencia Apache 2.0 del original y su objetivo es permitir desplegar un modelo de casi 9.000 millones de parametros en equipos con memoria unificada limitada, sacrificando precision numerica a cambio de un tamano de repositorio de 4,0 GB frente a los aproximadamente 18 GB del modelo en BF16.

El modelo base Qwen3.5-9B-Base es un transformer causal con vision encoder, arquitectura hibrida que combina capas Gated DeltaNet (atencion lineal) con capas de atencion completa, 32 capas, dimension oculta de 4096 y un vocabulario de 248.320 tokens. Esta pensado para fine-tuning, experimentos de aprendizaje en contexto y desarrollo de investigaciones, no para interaccion directa. La cuantizacion de Xylolabs aplica tecnicas de Full-Hessian Block-OBS e Intra-Block GPTQ para minimizar la perdida de calidad respecto al modelo de referencia en BF16.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 9B en Macs con 8-16 GB de memoria unificada, con metricas de divergencia KL y acuerdo top-1 publicadas frente al BF16 de referencia, lo que permite evaluar con datos concretos el coste real de bajar a 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + atencion completa, con vision encoder |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se especifica que sea MoE en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (grupo 64 y 128), 4-bit affine (grupo 128) en embeddings y lm_head, 8-bit affine (grupo 64) en proyecciones concretas de atencion lineal, BF16/FP32 en normas y parametros GatedDeltaNet |
| Idiomas soportados | no disponible en la ficha de la cuantizacion; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura hibrida con 32 capas organizadas en un patron de 8 bloques, cada uno compuesto por tres capas de Gated DeltaNet seguidas de una capa de atencion completa (Gated Attention), todas con FFN. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La dimension oculta es 4096 y el vocabulario de embeddings es de 248.320 tokens (padded). El modelo incluye un vision encoder, lo que lo convierte en un modelo vision-lenguaje de fusion temprana.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con aprendizaje por refuerzo escalado a entornos de millones de agentes y cobertura de 201 idiomas. La cuantizacion de Xylolabs aplica un esquema de precision mixta: embeddings y lm_head en 4 bits (grupo 128), proyecciones in_proj_a e in_proj_b de la atencion lineal en 8 bits (grupo 64), proyecciones de atencion y MLP en 3 bits (grupos 64 y 128 respectivamente), y normas y parametros especificos de GatedDeltaNet (A_log, dt_bias, conv1d) en BF16/FP32. El proceso usa Full-Hessian en dos pasadas con reconstruccion por bloques (Block-OBS) e Intra-Block GPTQ, y las metricas se midieron contra la referencia exacta en PyTorch BF16 con control de auto-KL a 0,000000.

## Capacidades

- Generacion de texto y razonamiento en el modelo base, aunque esta cuantizacion es del checkpoint base (pre-entrenado), no del modelo instruido.
- Capacidades de vision y comprension de imagenes heredadas del modelo base multimodal (vision encoder incluido).
- Razonamiento multi-paso y soporte de agentes en el modelo base, segun la model card de Qwen.
- Cobertura multilingue amplia (201 idiomas y dialectos en el modelo base).
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado especificamente en esta cuantizacion).
- Capacidad de fine-tuning y LoRA: los tokens de control fueron entrenados para permitir PEFT eficiente con la plantilla oficial de chat.
- Al ser un checkpoint base, no incluye modo thinking ni plantilla de chat por defecto; requiere fine-tuning o adaptacion para uso conversacional directo.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el modelo ocupa 4,0 GB, por lo que puede ejecutarse en equipos Apple Silicon de 8-16 GB mediante mlx-lm, permitiendo experimentar con un modelo de 9B sin GPU dedicada.
- Prototipado de aplicaciones de vision-lenguaje en local: al conservar el vision encoder del modelo base, sirve para probar pipelines de descripcion de imagenes o VQA en entornos de desarrollo con recursos restringidos.
- Fine-tuning con LoRA en Apple Silicon: el reducido tamano del checkpoint y los tokens de control entrenados permiten adaptar el modelo a dominios concretos con PEFT sin necesidad de infraestructura de GPU.
- Experimentos de investigacion sobre cuantizacion: las metricas de KL y top-1 publicadas frente a BF16 permiten estudiar el impacto de la cuantizacion a 3 bits en tareas de generacion y completado.
- Generacion de texto base para evaluacion de calidad: util para comparar la degradacion de un modelo 3-bit frente a las versiones 4, 6 y 8 bits del mismo autor en tareas de WikiText-2 y prosa reservada.
- Despliegue de bajo coste en entornos de demostracion: para demos internas o pruebas de concepto donde el throughput no es critico y se prioriza el espacio en disco y memoria.
- Base para experimentos de aprendizaje en contexto: el modelo base esta disenado para experimentos de in-context learning y desarrollo, segun la model card de Qwen.

## Benchmarks y rendimiento

Metricas publicadas por Xylolabs contra la referencia exacta en PyTorch BF16, medidas en WikiText-2 (80x512) y prosa reservada (40x512), con decodificacion greedy en mlx-lm:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,963 | 0,086613 | 85,85% | 0,105218 | 85,62% | 7/7 |
| Xylolabs MLX 8-bit | 9,515 | 0,000765 | 97,94% | 0,000736 | 98,19% | no disponible |
| Xylolabs MLX 6-bit | 7,786 | 0,001747 | 97,87% | 0,001935 | 97,92% | 7/7 |
| Xylolabs MLX 4-bit | 5,038 | 0,026754 | 90,88% | 0,032558 | 90,96% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 4,0 GB de pesos, mas overhead de activaciones y cache KV; en la practica requiere al menos 6-8 GB de memoria unificada disponible.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; no es compatible directamente con CUDA sin conversion.
- Cabe en consumer GPU: si, en equipos Apple con 8 GB o mas de memoria unificada; en GPUs NVIDIA consumer requeriria conversion a otro formato (GGUF, GPTQ) no incluido en este repositorio.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), y potencialmente otras herramientas compatibles con MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-MLX-3bit | 8,95B | no disponible | 3-bit mixta | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3.5-9B-Base-MLX-4bit | 8,95B | no disponible | 4-bit mixta | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3.5-9B-Base-MLX-8bit | 8,95B | no disponible | 8-bit mixta | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3.5-9B-Base (original) | 9B | no disponible | BF16 | Apache 2.0 | safetensors (Transformers) |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad respecto a BF16: el acuerdo top-1 baja al 85,85% en WikiText-2 y la KL sube a 0,086613, frente a 97,94% y 0,000765 en la version 8-bit.
- Es un checkpoint base (pre-entrenado), no instruido: no incluye plantilla de chat ni modo thinking por defecto, por lo que no es adecuado para interaccion directa sin fine-tuning.
- El modelo base declara usos previstos de fine-tuning, aprendizaje en contexto e investigacion, no interaccion directa.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la perdida de precision de la cuantizacion.
- Idiomas soportados por la cuantizacion no documentados; la cobertura de 201 idiomas corresponde al modelo base y puede degradarse con la cuantizacion.
- Longitud de contexto no especificada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente compatible con CUDA, vLLM, llama.cpp ni Ollama.
- Las metricas de calidad publicadas se limitan a KL y top-1 en WikiText-2 y prosa reservada; no hay evaluacion en tareas downstream (razonamiento, codigo, matematicas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
