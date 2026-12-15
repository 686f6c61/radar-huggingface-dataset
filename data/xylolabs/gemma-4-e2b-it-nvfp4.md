# Xylolabs/gemma-4-E2B-it-NVFP4

## Resumen

`Xylolabs/gemma-4-E2B-it-NVFP4` es una cuantización en formato NVFP4 (FP4 E2M1 con grupos de 16) del modelo multimodal `google/gemma-4-E2B-it`, publicada por Xylolabs. El modelo original es un modelo de la familia Gemma 4 de Google, con arquitectura de decodificador de texto y torres de visión y audio, capaz de procesar entradas de imagen y texto (pipeline `image-text-to-text`). La cuantización reduce el checkpoint a 7,52 GB en tres ficheros safetensors.

La relevancia de esta versión radica en que mantiene en BF16 exacto las 1.411 tensores de las torres de visión y audio, los embeddings multimodales, los embeddings de tokens y el `lm_head`, mientras cuantiza a NVFP4 las 35 capas del decodificador de texto y la proyección por capa. Esto permite servir el modelo con menor huella de memoria en hardware compatible con FP4 (por ejemplo, GPUs Blackwell) mediante vLLM con el backend `modelopt_fp4`, a cambio de una pérdida de fidelidad medida frente al checkpoint BF16.

La model card reporta métricas de divergencia (KL) y acuerdo top-1 frente al original en WikiText-2, un conjunto de chat y textos reservados, así como una comparación con cuantizaciones RTN del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 35 capas + torre de visión + torre de audio), segun la model card del modelo base |
| Parametros totales | no disponible (el recuento de parametros del repo figura sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupos de 16) en capas del decodificador de texto y `per_layer_model_projection`; BF16 exacto en torres de visión/audio, embeddings y `lm_head` |
| Idiomas soportados | no disponible (la calibración se hizo con un corpus bilingüe, sin detallar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 ficheros, 7,52 GB totales) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B-it` es un modelo multimodal de la familia Gemma 4 que combina un decodificador de texto de 35 capas con torres de visión y audio y embeddings multimodales. Esta versión de Xylolabs no reentrena el modelo: aplica cuantización OBS/GPTQ con ModelOpt sobre un corpus de calibración bilingüe. Las 35 capas del decodificador de texto y la `per_layer_model_projection` se almacenan en NVFP4 con escala por grupo de 16 y los tensores auxiliares (`weight_scale`, `weight_scale_2`, `input_scale`). Los 1.411 tensores restantes (torres de visión y audio, embeddings multimodales, embeddings de tokens y `lm_head`) permanecen en BF16 bit-exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni si hubo RLHF/DPO, más allá de lo que pueda figurar en la model card original de Google, que no se ha proporcionado. La innovación técnica destacable de esta versión es la cuantización selectiva: solo se cuantiza el decodificador de texto, preservando la fidelidad de las partes multimodales y de la cabeza de salida.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`, variante `-it`).
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de visión en BF16 exacto.
- Procesamiento de audio, con torre de audio en BF16 exacto.
- Razonamiento y matemáticas: no disponible de forma explícita en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no listados).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir texto e imágenes (por ejemplo, capturas de pantalla o fotos de productos) y responder en conversación; al mantener la torre de visión en BF16, la calidad de la percepción visual no se degrada por la cuantización.
- Descripción y etiquetado de imágenes en pipelines de datos: servir el modelo en vLLM con `--quantization modelopt_fp4` para generar descripciones o metadatos a partir de imágenes, con menor consumo de memoria que el checkpoint BF16.
- Asistentes de voz o transcripción con contexto visual: la torre de audio en BF16 permite integrar audio en flujos conversacionales junto con imagen y texto.
- Despliegue en GPUs con soporte FP4 (por ejemplo, Blackwell): reducir la huella del decodificador de texto a FP4 permite servir el modelo con menos VRAM y mayor densidad de instancias por GPU.
- Evaluación comparativa de cuantizaciones: usar las métricas KL y top-1 reportadas para decidir entre W4A16 y W4A4 según la tolerancia a pérdida de fidelidad en una aplicación concreta.
- Integración en aplicaciones de transformers: al publicarse en safetensors con `library_name: transformers`, puede cargarse en pipelines estándar de Hugging Face para prototipado de aplicaciones imagen-texto.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente al checkpoint BF16 (posiciones 256..510) para dos modos de cuantización y dos líneas base RTN del mismo tamaño:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,52 GB | 0,236578 | 82,38% | 0,141511 | 88,95% | 0,186179 | 86,42% | 0,188089 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 7,52 GB | 0,644825 | 71,20% | 0,396943 | 81,13% | 0,526326 | 77,20% | 0,522698 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 7,52 GB | 0,379788 | 76,71% | 0,271833 | 84,09% | 0,334541 | 81,60% | 0,328721 | - |
| RTN NVFP4 mismo tamano (W4A4) | 7,52 GB | 0,743420 | 68,08% | 0,510675 | 78,76% | 0,615291 | 75,44% | 0,623128 | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 7,52 GB en NVFP4; la VRAM real depende de la longitud de contexto, el tamaño de lote y los buffers de activación, no disponibles en la información proporcionada.
- GPU recomendadas: hardware con soporte nativo FP4 para aprovechar NVFP4 (por ejemplo, GPUs Blackwell); la model card no detalla GPUs concretas.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño de pesos (7,52 GB) es compatible con GPUs de consumo de 12 GB o más, pero no se confirma en la información proporcionada.
- Opciones de despliegue: vLLM con `vllm serve Xylolabs/gemma-4-E2B-it-NVFP4 --quantization modelopt_fp4`; también disponible en transformers (safetensors). Existen variantes GGUF, MLX (8/6/4/3 bits) y Tenstorrent-Tensix publicadas por el mismo autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-NVFP4 | no disponible | no disponible | NVFP4 (W4A16/W4A4), safetensors | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | BF16, safetensors | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E2B-it-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E2B-it-MLX-8bit / 6bit / 4bit / 3bit | no disponible | no disponible | MLX | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent-Tensix | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, salvo la comparación interna con RTN NVFP4 del mismo tamaño incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad frente al checkpoint BF16: en modo W4A16 el acuerdo top-1 baja a 82,38% en WikiText-2 y 88,95% en chat; en W4A4 baja a 71,20% y 81,13% respectivamente.
- El modo W4A4 presenta una divergencia KL notablemente mayor (Mean KL 0,522698 frente a 0,188089 en W4A16), por lo que conviene evaluar su idoneidad antes de usarlo en producción.
- El recuento de parámetros del repositorio figura sin verificar; no se debe inferir el tamaño del modelo ni la VRAM a partir de él.
- No se detallan los idiomas soportados ni la composición del corpus de calibración (solo se indica que es bilingüe).
- Riesgo de alucinación: no se reportan evaluaciones específicas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0, con ficheros LICENSE y NOTICE en el repositorio; se recomienda revisar el NOTICE por las modificaciones de Xylolabs.
- El uso de NVFP4 requiere hardware y software compatibles (vLLM con `modelopt_fp4`); en entornos sin soporte FP4 puede ser necesario recurrir a las variantes GGUF o MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Revisión upstream: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Variante GGUF: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
