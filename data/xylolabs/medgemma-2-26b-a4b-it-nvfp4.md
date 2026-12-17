# Xylolabs/medgemma-2-26B-A4B-it-NVFP4

## Resumen

MedGemma-2-26B-A4B-it-NVFP4 es una cuantización en formato NVFP4 (FP4 de NVIDIA) del modelo multimodal médico google/medgemma-2-26B-A4B-it, publicada por Xylolabs. El modelo base es un transformer de tipo MoE (mixture of experts) con 26.000 millones de parámetros totales y 4.000 millones activos, especializado en tareas de imagen y texto en el ámbito sanitario, con licencia Health AI Developer Foundations de Google.

La cuantización utiliza la librería modelopt de NVIDIA y aplica NVFP4 en dos variantes (W4A4 y W4A16) a los expertos MoE enrutados con grupos de 16, mientras que el codificador de visión, la atención, el MLP compartido, los routers, las normalizaciones y los embeddings se mantienen en BF16. El resultado es un repositorio de 18,8 GB pensado para servir con vLLM, TensorRT-LLM y CUDA, reduciendo el peso respecto al modelo base en BF16 y manteniendo una fidelidad alta medida en KL divergence.

Su relevancia radica en que permite desplegar un modelo médico multimodal de 26B en hardware NVIDIA moderno con menor huella de memoria, manteniendo las capacidades clínicas del modelo original. Las métricas publicadas por el autor muestran una divergencia KL media de 0,218 en W4A16 y 0,291 en W4A4 frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal imagen-texto |
| Parametros totales | 26B (según nombre del modelo base) |
| Parametros activos | 4B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4 y W4A16), expertos MoE en grupos de 16; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (other) |
| Formato de pesos | safetensors (librería modelopt) |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-26B-A4B-it emplea una arquitectura transformer de tipo MoE con 26B parámetros totales y 4B activos por token, orientada a tareas multimodales de imagen y texto en el dominio médico. La versión NVFP4 conserva el codificador de visión, los mecanismos de atención, el MLP compartido, los routers, las capas de normalización y los embeddings en BF16, y cuantiza únicamente los expertos MoE enrutados a NVFP4 con agrupación de 16 elementos.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización se realizó con modelopt de NVIDIA y está optimizada para vLLM, TensorRT-LLM y CUDA.

## Capacidades

- Generación de texto y razonamiento en el dominio médico.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión en BF16.
- Conversación multi-turno (etiqueta conversational).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Asistencia en interpretación de imágenes médicas: el codificador de visión en BF16 permite procesar radiografías, ecografías o informes con imágenes junto a texto clínico, generando descripciones y resúmenes estructurados.
- Apoyo a la documentación clínica: el modelo puede redactar notas de evolución, resúmenes de historia clínica y respuestas a consultas médicas en conversaciones multi-turno.
- Sistemas de triaje y preguntas frecuentes sanitarias: despliegue con vLLM para atender consultas de pacientes con contexto conversacional, gracias a la reducción de memoria de la cuantización NVFP4.
- Generación de código para pipelines sanitarios: el modelo puede asistir en la escritura de scripts de procesamiento de datos clínicos o integración con APIs FHIR, aunque el soporte de tool calling no está documentado.
- Investigación en NLP médico: evaluación de modelos cuantizados en tareas de razonamiento clínico, con la ventaja de que la variante W4A16 mantiene una divergencia KL baja (0,218) respecto a BF16.
- Despliegue en infraestructura NVIDIA con TensorRT-LLM: la cuantización está optimizada para TensorRT-LLM y CUDA, lo que facilita su integración en entornos de producción con GPUs NVIDIA modernas.
- Fine-tuning o adaptación posterior: al estar en safetensors y con la licencia Health AI Developer Foundations, puede servir de base para ajustes específicos en dominios clínicos concretos, sujeto a los términos de licencia.

## Benchmarks y rendimiento

Resultados publicados por el autor medidos en NVIDIA H200 frente a referencia PyTorch BF16:

| Modo | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans (33+7) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,788 GB | 0,409437 | 0,045684 | 0,198071 | 0,217731 | 87,49% | 33/33 + 7/7 |
| Xylolabs NVFP4 (W4A4) | 18,788 GB | 0,537658 | 0,070901 | 0,264804 | 0,291121 | 84,59% | 33/33 + 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 18,8 GB, lo que orienta el requisito de VRAM para cargar los pesos completos.
- VRAM estimada para inferencia: al menos ~20 GB para los pesos en NVFP4, más overhead de activaciones y KV cache; no se dispone de cifra oficial.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones del autor), H100, B200 y GPUs NVIDIA con soporte NVFP4 (Blackwell y arquitecturas compatibles con TensorRT-LLM/vLLM).
- No cabe en GPUs consumer de gama media; requeriría GPUs de datacenter o consumer de gama alta con suficiente VRAM (no confirmado).
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/medgemma-2-26B-A4B-it-NVFP4 --dtype bfloat16`), TensorRT-LLM y CUDA. Existen formatos alternativos del mismo autor en GGUF, MLX (8/6/4/3 bits) y Tenstorrent Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-26B-A4B-it-NVFP4 | 26B totales / 4B activos | no disponible | NVFP4 (W4A4/W4A16) | Health AI Developer Foundations | Hugging Face |
| google/medgemma-2-26B-A4B-it | 26B totales / 4B activos | no disponible | BF16 (original) | Health AI Developer Foundations | Hugging Face |
| Xylolabs/medgemma-2-26B-A4B-it-GGUF | 26B totales / 4B activos | no disponible | GGUF | Health AI Developer Foundations | Hugging Face |
| Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit/6bit/4bit/3bit | 26B totales / 4B activos | no disponible | MLX (8/6/4/3 bits) | Health AI Developer Foundations | Hugging Face |

No se dispone de información sobre otros modelos médicos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia respecto al modelo BF16 (Mean KL de 0,218 en W4A16 y 0,291 en W4A4), lo que puede afectar a tareas sensibles en el dominio clínico.
- La variante W4A4 presenta mayor divergencia que W4A16; para aplicaciones críticas se recomienda evaluar W4A16 o el modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en contexto médico.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia Health AI Developer Foundations impone restricciones de uso; es necesario revisar los términos antes de un uso comercial o clínico.
- El modelo no sustituye el juicio clínico profesional; su uso en producción sanitaria requiere validación y supervisión humana.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.
- Requiere hardware NVIDIA compatible con NVFP4 (Blackwell o arquitecturas soportadas por TensorRT-LLM/vLLM); no es portable a GPUs sin ese soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Tenstorrent Tensix: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- tt-model: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
