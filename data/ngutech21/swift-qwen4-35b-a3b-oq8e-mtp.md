# ngutech21/Swift-Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ8e-mtp es una cuantización mixta en formato MLX de un modelo MoE (Mixture of Experts) de la familia Qwen4, con 35.038B de parámetros lógicos en el modelo de lenguaje, 20.480B adicionales en una tabla de embeddings N-gram, 0.447B en un codificador de visión y 0.859B en una cabeza MTP (multi-token prediction). El autor, ngutech21, ha aplicado la herramienta oQ de oMLX (v0.8.6rc2) para generar un checkpoint de precisión mixta con una media efectiva de 8.736 bits por peso en el conjunto completo.

El propósito de esta publicación es ofrecer una versión optimizada para inferencia en Apple Silicon mediante el framework MLX, reduciendo el peso de almacenamiento a 57.792 GiB (62.053 GB) frente a los ~113 GB que ocuparía el mismo modelo en BF16. La inclusión de una cabeza MTP sugiere soporte para decodificación especulativa o predicción multi-token, y la presencia de un módulo de visión indica capacidades multimodales.

La relevancia de esta ficha radica en que documenta una cuantización de tercera parte (no oficial de Alibaba/Qwen) con un esquema de bits heterogéneo poco habitual: mezcla grupos de 128, 64 y 32 bits con precisión afín de 8 bits, BF16 para capas sensibles y una tabla N-gram de 20.480B parámetros cuantizada a 9 bits/peso. Es un caso representativo de las técnicas de cuantización mixta que buscan preservar calidad en modelos MoE grandes para hardware con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con cabeza MTP y módulo de visión; formato MLX |
| Parametros totales | 56.823B lógicos (35.038B LM + 20.480B N-gram embedding + 0.447B visión + 0.859B MTP head) |
| Parametros activos | no disponible (el identificador sugiere 3B activos, pero no está confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 8-bit (group 128), affine 8-bit (group 64), BF16, I64, N-gram affine 8-bit (group 32); media efectiva 8.736 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 57.792 GiB / 62.053 GB de almacenamiento |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE de la familia Qwen4, con 35.038B de parámetros lógicos en el modelo de lenguaje. La cuantización añade dos componentes singulares: una tabla de embeddings N-gram de 20.480B parámetros (36.042% del total de pesos lógicos) almacenada en affine 8-bit con grupo 32 y 9.00 bits/peso efectivos, y una cabeza MTP de 0.859B parámetros. También incluye un módulo de visión de 0.447B parámetros en BF16, lo que confirma que el modelo base es multimodal.

La distribución de bits de la cuantización oQ es la siguiente: 60.779% de los pesos lógicos en affine 8-bit grupo 64 (8.50 bits/peso), 36.042% en la tabla N-gram affine 8-bit grupo 32 (9.00 bits/peso), 2.351% en affine 8-bit grupo 128 (8.25 bits/peso) y 0.827% en BF16 (16.00 bits/peso, presumiblemente capas norm y proyecciones sensibles). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

La cabeza MTP (multi-token prediction) es una innovación relevante: permite predecir varios tokens por paso y suele emplearse para decodificación especulativa, acelerando la generación en modelos grandes. La tabla N-gram de gran tamaño sugiere una arquitectura híbrida que combina atención con recuperación de n-gramas, aunque no se detalla su mecanismo exacto.

## Capacidades

- Generación de texto y razonamiento en el modelo de lenguaje base (Qwen4).
- Procesamiento de imágenes mediante el módulo de visión de 0.447B parámetros incluido en el checkpoint.
- Predicción multi-token (MTP) para decodificación especulativa y generación acelerada.
- Recuperación de n-gramas mediante la tabla de embeddings N-gram de 20.480B parámetros.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Modo thinking: no disponible en la información.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en formato MLX está diseñado para ejecutarse en Macs con memoria unificada (M-series), aprovechando el backend MLX para cargar un MoE de ~58 GiB cuantizado sin necesidad de GPU dedicada.
- Generación de texto multimodal en local: el módulo de visión permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados en un entorno de escritorio sin conexión.
- Aceleración mediante decodificación especulativa: la cabeza MTP permite predecir varios tokens por paso, útil en aplicaciones interactivas donde la latencia de generación es crítica (chat, autocompletado, asistentes).
- Prototipado de aplicaciones MoE en investigación: investigadores que necesitan experimentar con un MoE de 35B activos en hardware de consumo pueden usar esta cuantización para validar pipelines antes de escalar a clústeres.
- Evaluación de técnicas de cuantización mixta: el esquema oQ con grupos heterogéneos (128/64/32) y BF16 selectivo sirve como referencia para estudiar el impacto de la cuantización en calidad frente a cuantizaciones uniformes de 8 bits.
- Despliegue en estaciones de trabajo con memoria unificada de 64-128 GB: el tamaño de 57.792 GiB cabe en equipos con 64 GB (con margen ajustado) o 128 GB, permitiendo servir el modelo a equipos pequeños sin infraestructura cloud.
- Generación de código y tareas de razonamiento en local: si el modelo base Qwen4 conserva sus capacidades de código y matemáticas, esta versión permite ejecutarlas en un portátil o Mac Studio sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el checkpoint ocupa 57.792 GiB (62.053 GB) en disco; en memoria unificada se necesita al menos esa cantidad más overhead de KV cache y activaciones, por lo que se recomienda un mínimo de 64 GB y cómodamente 96-128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Ultra 64/128/192 GB, M3 Ultra, M4 Max 128 GB). No está pensado para GPUs NVIDIA/AMD porque el formato es MLX.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB (RTX 4090) ni 48 GB; requiere hardware Apple Silicon de gama alta o GPUs profesionales con ≥80 GB si se convirtiera el formato.
- Opciones de despliegue: MLX (mlx-lm / mlx-vlm), oMLX; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ8e-mtp | 56.823B lógicos (35.038B LM + 20.480B N-gram + 0.447B visión + 0.859B MTP) | no disponible | no disponible | MLX safetensors (8.736 bits/peso) | Hugging Face, 3100 descargas |
| Qwen4-35B-A3B (base, BF16) | ~35B LM (estimado) | no disponible | no disponible | safetensors BF16 | no confirmado en la información |
| Cuantizaciones GGUF Q4/Q5 del mismo modelo | ~35B | no disponible | no disponible | GGUF | no confirmado en la información |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoría; las alternativas más directas serían el checkpoint original en BF16 y cuantizaciones GGUF del mismo Qwen4-35B-A3B, pero no hay información proporcionada sobre ellos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen4 antes de desplegar en producción.
- Es una cuantización de tercera parte (ngutech21), no oficial de Alibaba/Qwen; la calidad puede diferir del checkpoint original y no hay benchmarks publicados que la validen.
- La cuantización mixta a ~8.7 bits/peso introduce pérdida de precisión frente a BF16, especialmente en tareas sensibles a la cuantización (matemáticas, código, razonamiento largo).
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA/AMD ni a servidores x86 con CUDA sin reconversión.
- El tamaño de 57.792 GiB exige hardware con memoria unificada de al menos 64 GB; no cabe en portátiles convencionales ni en GPUs de consumo.
- La tabla N-gram de 20.480B parámetros es un componente no estándar; su comportamiento y su impacto en la calidad no están documentados.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del inglés/chino del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks ni evaluación publicada, no se puede acotar.
- La model card indica que el modelo se recuantizó el 2026-12-13 con oMLX v0.8.6rc2 y recomienda volver a descargar copias anteriores; versiones previas pueden tener comportamiento distinto.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él; los datos de almacenamiento provienen de la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/ngutech21/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
