# Xylolabs/medgemma-2-26B-A4B-it-NVFP4

## Resumen

Este repositorio contiene una cuantización NVFP4 del modelo google/medgemma-2-26B-A4B-it, publicada por Xylolabs. Se trata de una versión comprimida en formato FP4 de 4 bits (W4A4 y W4A16) generada con la librería NVIDIA ModelOpt, pensada para su despliegue en vLLM, TensorRT-LLM y GPUs CUDA. El modelo base es un modelo multimodal de imagen y texto orientado al ámbito médico, con arquitectura Gemma 4 de tipo mezcla de expertos (MoE) y aproximadamente 25.800 millones de parámetros totales.

La relevancia de esta ficha radica en que permite ejecutar un modelo médico multimodal de gran tamaño con un peso en disco de 18,8 GB, muy inferior al de la versión BF16, manteniendo las capas críticas (codificador de visión, atención, routers, normas y embeddings) en BF16. Es una opción interesante para laboratorios que quieren probar modelos médicos multimodales en hardware con memoria limitada sin renunciar a la precisión del codificador visual.

No se dispone de información sobre los idiomas soportados en los metadatos del repositorio. La licencia es la de Google Health AI Developer Foundations, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con mezcla de expertos (MoE) |
| Parametros totales | 25.805.936.206 (≈25,8 mil millones) |
| Parametros activos | No disponible (el nombre A4B sugiere ~4 mil millones activos, pero no se confirma en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A4 y W4A16), grupo de tamaño 16, escalas de activación por experto calibradas; capas de visión, atención, routers, normas y embeddings en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (other) |
| Formato de pesos | safetensors (modelopt), 18,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Gemma 4 con arquitectura de mezcla de expertos (MoE). Según la model card, la red contiene 30 capas con 128 expertos enrutados por capa, lo que da un total de 11.520 proyecciones de expertos (30 × 128 × 3). Esta versión cuantizada mantiene en BF16 las 356 tensores del codificador de visión y del proyector, así como las capas de atención, el MLP denso compartido, los routers, las normas y los embeddings ligados. Solo las proyecciones de los expertos enrutados se cuantizan a NVFP4 con tamaño de grupo 16 y escalas de activación calibradas por experto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla si el modelo base incorpora innovaciones como decodificación especulativa o atención lineal. La cuantización se realizó con NVIDIA ModelOpt y está orientada a la inferencia en vLLM y TensorRT-LLM sobre GPUs NVIDIA.

## Capacidades

- Generación de texto y razonamiento en el dominio médico.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el codificador de visión se conserva en BF16, lo que preserva la calidad de las representaciones visuales.
- Conversación multi-turno (etiqueta conversational).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo think, audio): no disponibles. No se mencionan etiquetas think en la model card.

## Casos de uso

- Asistencia clínica multimodal en investigación: el modelo puede recibir una imagen médica junto con una consulta textual y generar una descripción o respuesta conversacional, gracias a su pipeline image-text-to-text y al codificador visual en BF16.
- Despliegue en vLLM con memoria reducida: al ocupar 18,8 GB en disco y usar FP4 en los expertos, permite servir un modelo médico de ~26B en GPUs con menos VRAM que la versión BF16, usando `vllm serve` con `--dtype bfloat16`.
- Evaluación de cuantizaciones en pipelines de investigación: útil para comparar la degradación de precisión entre W4A16 y W4A4 mediante las métricas KL y Top-1 publicadas, antes de adoptar una configuración en producción.
- Prototipado de aplicaciones de salud digital: integración en entornos de demostración o pruebas internas donde se requiere un modelo médico conversacional con entrada de imágenes y no se dispone de clústeres de gran memoria.
- Inferencia en TensorRT-LLM: el formato NVFP4 es compatible con TensorRT-LLM, lo que permite optimizar latencia en GPUs NVIDIA dentro de pipelines de inferencia de baja latencia.
- Investigación sobre eficiencia de modelos MoE cuantizados: el repositorio incluye BENCHMARKS.md con metodología reproducible, lo que facilita estudios comparativos sobre cuantización FP4 en modelos médicos multimodales.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización medidas en NVIDIA H200 frente a una referencia BF16 en PyTorch, sobre WikiText-2, chat y texto reservado (held-out):

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans (33+7) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,788 GB | 0,409437 | 0,045684 | 0,198071 | 0,217731 | 87,49% | 33/33 + 7/7 |
| Xylolabs NVFP4 (W4A4) | 18,788 GB | 0,537658 | 0,070901 | 0,264804 | 0,291121 | 84,59% | 33/33 + 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 18,8 GB en disco; en inferencia hay que sumar la caché KV y los buffers de activación, por lo que se recomienda al menos 24 GB de VRAM para contextos moderados y más para contextos largos (no se especifica la longitud de contexto).
- GPU recomendadas: NVIDIA H200 (usada para las mediciones), así como GPUs con soporte de FP4 (arquitecturas Blackwell) para aprovechar NVFP4 de forma nativa; también puede ejecutarse en GPUs Ampere/Hopper con las rutas de vLLM y TensorRT-LLM compatibles.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) para contextos cortos, aunque no se confirma en la información; el soporte nativo de NVFP4 depende de la generación de GPU.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/medgemma-2-26B-A4B-it-NVFP4 --dtype bfloat16`), TensorRT-LLM y CUDA. El autor ofrece también formatos GGUF y MLX (8/6/4/3 bits) en repositorios separados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-26B-A4B-it-NVFP4 | ≈25,8B (MoE) | No disponible | NVFP4 (W4A4/W4A16) | Health AI Developer Foundations | Hugging Face |
| google/medgemma-2-26B-A4B-it (base) | ≈25,8B (MoE) | No disponible | BF16 | Health AI Developer Foundations | Hugging Face |
| Xylolabs/medgemma-2-26B-A4B-it-GGUF | ≈25,8B (MoE) | No disponible | GGUF (varias) | Health AI Developer Foundations | Hugging Face |
| Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit/6bit/4bit/3bit | ≈25,8B (MoE) | No disponible | MLX cuantizado | Health AI Developer Foundations | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos médicos multimodales en la información proporcionada.

## Limitaciones y advertencias

- La cuantización FP4 introduce degradación respecto a BF16: el KL medio es 0,218 (W4A16) y 0,291 (W4A4), y el Top-1 baja al 87,49% y 84,59% respectivamente. En aplicaciones clínicas esto puede ser relevante.
- Riesgo de alucinación inherente a los modelos de lenguaje; en dominio médico las consecuencias pueden ser graves, por lo que no debe usarse como sustituto del juicio clínico.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; los metadatos no listan idiomas soportados.
- Licencia Health AI Developer Foundations: restringe el uso; es necesario revisar los términos de Google antes de cualquier uso comercial o clínico.
- El soporte nativo de NVFP4 depende de hardware NVIDIA compatible (Blackwell); en otras GPUs el rendimiento puede no ser óptimo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.
- No se especifican requisitos de contexto ni límites de tokens; conviene verificar en la documentación del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Benchmarks: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4/blob/main/BENCHMARKS.md
- Formato GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Formato MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Formato MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Formato MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Formato MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Tenstorrent Tensix: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- tt-model: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
