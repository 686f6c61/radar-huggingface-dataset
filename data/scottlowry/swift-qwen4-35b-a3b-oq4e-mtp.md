# scottlowry/Swift-Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ4e-mtp es una cuantización mixta en formato MLX del modelo base ukisai/Swift-Qwen4-35B-A3B, un modelo de arquitectura MoE (mixture of experts) con 35.038B de parámetros lógicos en el language model y 0.859B en un head MTP (multi-token prediction). La cuantización la ha realizado el usuario scottlowry mediante la herramienta oQ (oMLX v0.8.6rc1), que aplica precisión mixta por tensor: la mayoría de los pesos quedan en 4 bits afín con grupo 64, mientras que ciertas capas sensibles se mantienen en 6 u 8 bits, y la tabla de embeddings N-gram se almacena en 4 bits afín con grupo 32.

El checkpoint completo ocupa 32.797 GiB (35.215 GB) y promedia 4.958 bits por peso, o 4.934 bits/peso excluyendo la tabla de embeddings N-gram. Incluye además un módulo de visión de 0.447B de parámetros en BF16, lo que sugiere capacidades multimodales en el modelo base. Es relevante ahora porque permite ejecutar un modelo MoE de gran tamaño en hardware Apple Silicon con memoria unificada, manteniendo un equilibrio entre compresión y calidad mediante cuantización selectiva en lugar de una cuantización uniforme a 4 bits.

La información pública disponible es escasa: no se documentan datos de entrenamiento, benchmarks, licencia ni idiomas soportados en la model card del repositorio de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con head MTP y módulo de visión; formato MLX |
| Parametros totales | 56.823B lógicos (35.038B language model, 20.480B embeddings N-gram, 0.447B visión, 0.859B MTP head) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 4-bit grupo 64, afín 6-bit grupo 64, afín 8-bit grupo 64 y 128, N-gram afín 4-bit grupo 32, BF16; media efectiva 4.958 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantización mixta oQ |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE con un head adicional de multi-token prediction (MTP), que permite predecir varios tokens por paso y se usa habitualmente para decodificación especulativa. El checkpoint cuantizado incluye cuatro componentes diferenciados: language model (35.038B lógicos, 19.569 GiB), tabla de embeddings N-gram (20.480B lógicos, 11.921 GiB), módulo de visión (0.447B, 0.832 GiB en BF16) y head MTP (0.859B, 0.475 GiB). La tabla N-gram, típica de esquemas de predicción especulativa o de modelos con memoria de n-gramas, representa el 36% de los pesos lógicos pero solo el 36% del almacenamiento gracias a su cuantización a 4 bits con grupo 32.

La cuantización se realizó con oQ (oMLX v0.8.6rc1), que asigna bits por tensor según su sensibilidad: el 58.1% de los pesos lógicos quedan en 4 bits afín grupo 64 (4.50 bits/peso efectivos), el 3.9% en 8 bits grupo 64, el 0.9% en 6 bits grupo 64, el 0.2% en 8 bits grupo 128 y el 0.8% en BF16 sin cuantizar. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en el language model de 35B lógicos.
- Capacidades multimodales por la presencia del módulo de visión (0.447B en BF16), aunque no se detallan las tareas concretas soportadas.
- Predicción multi-token mediante el head MTP, orientada a acelerar la inferencia con decodificación especulativa.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de 32.797 GiB permiten ejecutar el modelo en Macs con memoria unificada de 64 GB o superior usando el runtime de MLX, sin necesidad de GPUs dedicadas.
- Generación de texto asistida con decodificación especulativa: el head MTP incluido en el checkpoint puede aprovecharse para predecir varios tokens por paso y reducir la latencia en tareas de generación larga.
- Procesamiento de documentos con componente visual: el módulo de visión permite integrar el modelo en pipelines que combinen texto e imágenes, siempre que el runtime MLX exponga esa capacidad.
- Prototipado de aplicaciones multimodales en local: útil para desarrolladores que quieran evaluar un MoE de 35B con visión sin depender de APIs externas ni de infraestructura cloud.
- Investigación sobre cuantización mixta: el checkpoint sirve como referencia para estudiar el impacto de asignar 4, 6 y 8 bits por tensor en un MoE con embeddings N-gram, comparando calidad frente a cuantizaciones uniformes.
- Evaluación de modelos MoE en entornos con memoria limitada: con 32.797 GiB de almacenamiento y 4.958 bits/peso efectivos, es adecuado para probar el equilibrio entre compresión y rendimiento en hardware de consumo de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 32.797 GiB en disco; en inferencia se necesita al menos esa cantidad más overhead de activaciones y KV cache, por lo que se recomienda memoria unificada de 48-64 GB en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (series M2/M3/M4 Max y Ultra) con memoria unificada suficiente; el formato MLX no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Macs con 64 GB o más de memoria unificada; no en GPUs consumer con 24 GB o menos.
- Opciones de despliegue: runtime MLX (librería mlx); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ4e-mtp | 56.823B lógicos (35.038B LM) | no disponible | no disponible | no disponible | Hugging Face, formato MLX |
| ukisai/Swift-Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser una cuantización de un modelo base sin ficha pública detallada, los sesgos del modelo original se heredan sin control.
- Riesgo de alucinación: no evaluado en la información disponible; la cuantización a 4 bits en la mayoría de capas puede degradar ligeramente la fidelidad respecto al modelo en BF16.
- Limitaciones de contexto e idioma: no disponibles; no se puede confirmar la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no está indicada, por lo que no se puede asumir uso comercial permitido sin consultar el modelo base ukisai/Swift-Qwen4-35B-A3B.
- El recuento de parámetros no está verificado por el autor del repositorio y no debe usarse para inferir tamaño de pesos o VRAM.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPUs NVIDIA sin reconversión.
- El módulo de visión está en BF16 y ocupa 0.832 GiB; su funcionalidad real depende de que el runtime MLX y el modelo base la expongan correctamente.
- La cuantización mixta con asignación por tensor puede introducir diferencias de calidad no documentadas frente al modelo base; no hay benchmarks que lo verifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Swift-Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
