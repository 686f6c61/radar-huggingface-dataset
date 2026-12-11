# Xylolabs/gemma-4-E2B-it-NVFP4

## Resumen

gemma-4-E2B-it-NVFP4 es una versión cuantizada a NVFP4 del modelo multimodal google/gemma-4-E2B-it, publicada por Xylolabs. Se trata de un checkpoint de tipo image-text-to-text que conserva las capacidades de visión, audio y texto del modelo original, pero con las 35 capas del decodificador de texto y la proyección por capa comprimidas a FP4 E2M1 en grupos de 16, mientras que la torre de visión, la torre de audio, los embeddings multimodales, los embeddings de tokens y el `lm_head` permanecen en BF16 bit-exacto.

La relevancia de esta ficha radica en que demuestra una cuantización agresiva a 4 bits con una pérdida de calidad medida y acotada: según la model card, la variante W4A16 reduce el KL medio un 44,93% frente a una cuantización RTN NVFP4 del mismo tamaño, y la variante W4A4 mantiene una concordancia top-1 del 71,20% en WikiText-2. El checkpoint ocupa 7,52 GB en tres shards de safetensors y está pensado para servirse con vLLM mediante el backend `modelopt_fp4`.

El modelo base tiene 5.123.178.051 parámetros totales según los safetensors del repositorio, y la model card no documenta la longitud de contexto, los idiomas soportados ni los detalles de entrenamiento del modelo original. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión, torre de audio y decodificador de texto; cuantización NVFP4 en el decodificador |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible (la model card no indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) en grupos de 16 para pesos del decodificador; W4A16 y W4A4; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 7,52 GB en total) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo google/gemma-4-E2B-it en la revisión `4adf15748de9`. La arquitectura subyacente es un transformer multimodal con decodificador de texto, torre de visión y torre de audio. La cuantización afecta a las 35 capas del decodificador de texto y a `per_layer_model_projection`, que se almacenan en ModelOpt group-16 NVFP4 con los tensores `weight`, `weight_scale`, `weight_scale_2` e `input_scale`. Los 1.411 tensores restantes (torre de visión, torre de audio, embeddings multimodales, embeddings de tokens y `lm_head`) se mantienen en BF16 bit-exacto.

El proceso de cuantización descrito en la model card combina Full-Hessian Block-OBS, GPTQ intra-bloque de 16 columnas ordenado por activaciones, refit de escalas FP8 E4M3 y descenso por coordenadas con Hessiano completo, sobre 128 x 1024 tokens de calibración bilingües limpios. Según el autor, esto produce una reducción del 83,12% en el MSE Full-H respecto a RTN. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional e instrucciones, al ser una variante `-it` del modelo base.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión conservada en BF16.
- Procesamiento de audio, con torre de audio conservada en BF16 según la model card.
- Capacidades multimodales combinadas mediante embeddings multimodales en BF16.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la calibración se describe como bilingüe, pero no se detallan los idiomas soportados.

## Casos de uso

- Descripción y análisis de imágenes en producción: el modelo puede recibir una imagen y generar texto descriptivo o responder preguntas sobre ella, ya que la torre de visión se mantiene en BF16 y no sufre la pérdida de la cuantización.
- Transcripción y comprensión de audio: la torre de audio en BF16 permite integrar el modelo en pipelines de procesamiento de voz sin degradación por cuantización en esa rama.
- Asistentes conversacionales multimodales: el decodificador de texto cuantizado a NVFP4 reduce el peso del modelo a 7,52 GB, lo que facilita desplegar un asistente que acepte imagen, audio y texto en infraestructura con memoria limitada.
- Servicio de inferencia con vLLM: el checkpoint está preparado para `vllm serve Xylolabs/gemma-4-E2B-it-NVFP4 --quantization modelopt_fp4`, lo que permite integrarlo en un servidor OpenAI-compatible para aplicaciones existentes.
- Evaluación de cuantización en pipelines de investigación: los datos de KL y concordancia top-1 publicados permiten usar el checkpoint como referencia para comparar técnicas de cuantización NVFP4 en modelos multimodales.
- Despliegue en entornos con GPUs de memoria ajustada: al ocupar 7,52 GB en pesos, el modelo puede caber en GPUs consumer de gama alta con suficiente VRAM, a diferencia del checkpoint BF16 completo.
- Prototipado de aplicaciones image-text-to-text: la licencia Apache 2.0 y el formato transformers facilitan experimentar sin restricciones comerciales adicionales.

## Benchmarks y rendimiento

Los datos publicados en la model card miden la fidelidad de la cuantización frente al checkpoint BF16 completo en tres textos de evaluación (WikiText-2, Chat y Held-out), en las posiciones 256..510.

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,52 GB | 0,236578 | 82,38% | 0,141511 | 88,95% | 0,186179 | 86,42% | 0,188089 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 7,52 GB | 0,644825 | 71,20% | 0,396943 | 81,13% | 0,526326 | 77,20% | 0,522698 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 7,52 GB | 0,379788 | 76,71% | 0,271833 | 84,09% | 0,334541 | 81,60% | 0,328721 | no disponible |
| RTN NVFP4 mismo tamano (W4A4) | 7,52 GB | 0,743420 | 68,08% | 0,510675 | 78,76% | 0,615291 | 75,44% | 0,623128 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 7,52 GB; con overhead de activaciones y caché KV, se recomienda al menos 10-12 GB de VRAM para W4A16 y algo más para W4A4.
- GPU recomendadas: A100, H100, L40S y GPUs con soporte de operaciones FP4/ModelOpt en vLLM; la model card solo documenta el despliegue con `modelopt_fp4`.
- GPU consumer: el tamaño de pesos permite que quepa en GPUs consumer de gama alta con 12 GB o más de VRAM, aunque el soporte de NVFP4 en vLLM puede limitar la compatibilidad a arquitecturas recientes.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; también existen variantes GGUF, MLX (8, 6, 4 y 3 bits) y Tenstorrent-Tensix publicadas por el mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-NVFP4 | 5.123.178.051 | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face, vLLM |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E2B-it-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E2B-it-MLX-4bit | no disponible | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye modelos alternativos de otros autores con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de fidelidad respecto al BF16: el KL medio de W4A16 es 0,188089 y el de W4A4 asciende a 0,522698, con una concordancia top-1 de 71,20% en WikiText-2 para W4A4.
- La variante W4A4 degrada notablemente más la calidad que W4A16; para producción se recomienda evaluar W4A16 salvo que el throughput sea crítico.
- Los benchmarks publicados solo miden fidelidad de cuantización (KL y top-1), no capacidades de tarea como razonamiento, código o matemáticas.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se debe revisar el archivo NOTICE del repositorio por posibles atribuciones adicionales.
- El soporte de NVFP4 depende de vLLM y del backend `modelopt_fp4`; otros runtimes pueden no cargar el checkpoint correctamente.
- La model card no detalla la longitud de contexto ni los idiomas soportados del modelo base, lo que limita la planificación de despliegues con requisitos específicos.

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
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
