# Xylolabs/medgemma-2-E4B-it-NVFP4

## Resumen

medgemma-2-E4B-it-NVFP4 es una cuantización en formato NVFP4 (FP4 E2M1 con grupos de tamaño 16) del modelo multimodal médico google/medgemma-2-E4B-it, publicada por Xylolabs. El modelo base es un modelo de la familia Gemma 4 orientado a dominios sanitarios, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y de mantener conversaciones. La versión cuantizada reduce el peso total a 10,20 GB repartidos en tres shards safetensors, lo que facilita su despliegue en GPUs con memoria limitada manteniendo una fidelidad numérica alta frente al modelo en BF16.

La cuantización se aplicó con ModelOpt NVFP4 mediante OBS/GPTQ sobre las 42 capas del decodificador de texto y la proyección `per_layer_model_projection`. El tower de visión, el tower de audio, los embeddings multimodales, los embeddings de tokens y la `lm_head` permanecen en BF16. Esta decisión conserva la precisión en las partes más sensibles del modelo multimodal, mientras que el decodificador de texto, que concentra la mayor parte de los parámetros, se comprime a 4 bits.

El interés actual de esta ficha radica en que ofrece una alternativa cuantizada de un modelo médico multimodal con licencia restringida (Health AI Developer Foundations), publicada con métricas de fidelidad (KL y top-1 frente a BF16) y con soporte directo en vLLM mediante el flag `--quantization modelopt_fp4`. Los datos de parámetros totales y de longitud de contexto no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con decodificador de texto de 42 capas, tower de visión y tower de audio; detalles completos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16) con OBS/GPTQ en decodificador de texto y `per_layer_model_projection`; BF16 en visión, audio, embeddings y `lm_head` |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | safetensors (3 shards, 10,20 GB totales) |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-E4B-it pertenece a la familia Gemma 4 y es un modelo multimodal de tipo image-text-to-text con capacidad conversacional. La información disponible indica que el decodificador de texto consta de 42 capas y que el modelo incorpora un tower de visión y un tower de audio, además de embeddings multimodales y una `lm_head`. No se dispone de detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica de esta publicación concreta es la cuantización a NVFP4 con ModelOpt. Se aplicó OBS/GPTQ (quantization-aware, con calibración por capa) sobre las 42 capas del decodificador de texto y sobre `per_layer_model_projection`, dejando en BF16 el tower de visión, el tower de audio, los embeddings multimodales, los embeddings de tokens y la `lm_head`. El resultado son pesos FP4 E2M1 con grupos de 16 elementos, compatibles con el modo `modelopt_fp4` de vLLM. La model card reporta métricas de fidelidad frente a BF16 medidas en NVIDIA H200 en dos variantes: W4A16 (pesos 4 bits, activaciones 16 bits) y W4A4 (pesos y activaciones 4 bits).

## Capacidades

- Generación de texto y conversación multi-turno en el dominio sanitario, heredadas del modelo base medgemma-2-E4B-it.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text), con tower de visión y tower de audio presentes en el modelo.
- Razonamiento y respuesta a preguntas sobre contenido clínico y multimodal, según la naturaleza del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): visión y audio presentes por la arquitectura del modelo base; modo thinking no disponible.

## Casos de uso

- Asistencia clínica multimodal en entornos de investigación: el modelo puede recibir una imagen (por ejemplo, una radiografía o una fotografía de una lesión) junto con una pregunta en texto y generar una respuesta descriptiva. Es adecuado porque el tower de visión permanece en BF16, lo que preserva la calidad de la señal visual.
- Triage y resumen de informes médicos: dado un informe extenso en texto, el modelo puede resumirlo y extraer hallazgos relevantes. La cuantización del decodificador reduce el coste de memoria sin afectar a los embeddings ni a la `lm_head`.
- Preguntas y respuestas sobre literatura clínica: el modelo puede responder consultas sobre guías y protocolos dentro de su ventana de contexto (longitud no disponible). Es útil en herramientas de apoyo a la decisión en investigación.
- Prototipado de asistentes sanitarios conversacionales: la naturaleza conversacional del modelo base permite construir chatbots de apoyo al paciente o al profesional en fase de prueba, con despliegue en vLLM usando `--quantization modelopt_fp4`.
- Evaluación de modelos médicos en pipelines de investigación: la publicación incluye métricas de fidelidad (KL y top-1 frente a BF16) que permiten comparar el impacto de la cuantización en tareas de texto y chat, lo que facilita la selección de la variante W4A16 o W4A4 según el presupuesto de cómputo.
- Despliegue en GPUs de gama alta con memoria limitada: al ocupar 10,20 GB en pesos, el modelo cabe en GPUs como H200, A100 de 40 GB o RTX 4090 de 24 GB (sujeto a la memoria de activaciones y al contexto), lo que permite ejecutar un modelo médico multimodal en infraestructura más accesible que la requerida por la versión BF16.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente a BF16 medidas en NVIDIA H200 (PyTorch), comparando la cuantización de Xylolabs con una cuantización RTN NVFP4 del mismo tamaño:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,20 GB | 0,043956 | 91,12% | 0,027556 | 93,99% | 0,036452 | 92,89% | 0,035988 | 7/7 |
| Xylolabs NVFP4 (W4A4) | 10,20 GB | 0,128297 | 85,01% | 0,087171 | 89,20% | 0,110097 | 87,61% | 0,108522 | 7/7 |
| RTN NVFP4 mismo tamano (W4A16) | 10,20 GB | 0,133186 | 84,65% | 0,091330 | 89,03% | 0,106552 | 87,92% | 0,110356 | - |
| RTN NVFP4 mismo tamano (W4A4) | 10,20 GB | 0,225871 | 80,13% | 0,158327 | 85,68% | 0,187458 | 83,62% | 0,190552 | - |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para la versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 10,20 GB en NVFP4. La memoria adicional para activaciones, caché KV y buffers depende del contexto y del batch, datos no disponibles. En la variante W4A16 las activaciones se mantienen en 16 bits; en W4A4 se comprimen a 4 bits.
- GPU recomendadas: NVIDIA H200 (entorno de medida de las métricas reportadas), A100, H100 y GPUs con soporte de instrucciones FP4. La model card no detalla una lista cerrada de GPUs compatibles.
- ¿Cabe en consumer GPU?: por tamaño de pesos (10,20 GB) cabría en RTX 4090 (24 GB) y GPUs con 16 GB o más, siempre que el runtime soporte NVFP4 y haya margen para activaciones y contexto. No se confirma en la información proporcionada.
- Opciones de despliegue: vLLM con `vllm serve Xylolabs/medgemma-2-E4B-it-NVFP4 --quantization modelopt_fp4`. El autor publica además formatos alternativos GGUF, MLX (8, 6, 4 y 3 bits) y Tenstorrent-Tensix.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-NVFP4 | No disponible | No disponible | safetensors NVFP4 (10,20 GB) | health-ai-developer-foundations | Cuantizacion OBS/GPTQ; visión y audio en BF16 |
| google/medgemma-2-E4B-it (base) | No disponible | No disponible | safetensors BF16 | health-ai-developer-foundations | Modelo original sin cuantizar |
| Xylolabs/medgemma-2-E4B-it-GGUF | No disponible | No disponible | GGUF | health-ai-developer-foundations | Variante para llama.cpp y similares |
| Xylolabs/medgemma-2-E4B-it-MLX-8bit / 6bit / 4bit / 3bit | No disponible | No disponible | MLX | health-ai-developer-foundations | Variantes para Apple Silicon |
| Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix | No disponible | No disponible | Tenstorrent | health-ai-developer-foundations | Variante para hardware Tenstorrent |

No se dispone de datos de benchmarks estándar ni de parámetros para comparar con modelos de otras familias; la comparativa se limita a las variantes publicadas por el mismo autor.

## Limitaciones y advertencias

- Licencia restringida: health-ai-developer-foundations (other). El uso comercial y sanitario está sujeto a los términos de Google Health AI Developer Foundations; es imprescindible revisar el enlace de licencia antes de cualquier despliegue en producción.
- Modelo de dominio médico: no está diseñado para diagnóstico ni tratamiento autónomo; cualquier uso clínico requiere supervisión profesional y validación regulatoria.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas; en dominio sanitario el impacto es alto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- La cuantización introduce pérdida de fidelidad frente a BF16: la variante W4A16 reporta un Mean KL de 0,035988 y la W4A4 de 0,108522; la W4A4 degrada más la precisión y debe elegirse solo si el ahorro de cómputo lo justifica.
- El recuento de parámetros del modelo base no está verificado en la información proporcionada; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Compatibilidad de runtime: el formato NVFP4 requiere un runtime que soporte `modelopt_fp4` (vLLM); otros runtimes pueden no cargar los pesos directamente y habría que recurrir a las variantes GGUF o MLX.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Revisión upstream: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Variante GGUF: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
