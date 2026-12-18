# Xylolabs/gemma-4-E4B-it-NVFP4

## Resumen

Xylolabs/gemma-4-E4B-it-NVFP4 es una cuantización a NVFP4 (formato FP4 E2M1 con grupo de 16) del modelo multimodal google/gemma-4-E4B-it, realizada por Xylolabs mediante ModelOpt. El modelo base es un modelo de Google capaz de procesar texto e imagen (pipeline image-text-to-text) y esta cuantización reduce el peso del checkpoint a 10,20 GB manteniendo el resto de componentes (torres de visión y audio, embeddings multimodales, embeddings de tokens y lm_head) en BF16 bit-exacto.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue de bajo peso para hardware compatible con FP4 (fundamentalmente GPUs Blackwell de NVIDIA), con métricas de fidelidad frente al checkpoint BF16 publicadas por el autor (KL media de 0,082651 en W4A16 y 0,219942 en W4A4 sobre WikiText-2, Chat y textos held-out).

La cuantización afecta a las 42 capas del decodificador de texto y a la proyección por capa del modelo, mientras que los 1.411 tensores de visión, audio, embeddings y lm_head permanecen sin cuantizar. El modelo se distribuye bajo licencia Apache 2.0 y se ejecuta con vLLM usando `--quantization modelopt_fp4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 42 capas + torres de visión y audio), cuantizado a NVFP4 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo de 16) en capas de texto; BF16 en visión, audio, embeddings y lm_head. Variantes W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), 10,20 GB |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it (revisión 4ecc2ba63bca) es un modelo multimodal de tipo image-text-to-text con un decodificador de texto de 42 capas, torre de visión, torre de audio y proyecciones multimodales. Xylolabs aplica cuantización OBS/GPTQ con ModelOpt NVFP4 E2M1 sobre las 42 capas del decodificador de texto y la proyección por capa del modelo; el resto de tensores (1.411 en total entre torres de visión y audio, embeddings multimodales, embeddings de tokens y lm_head) se conservan en BF16 bit-exacto.

La cuantización se ofrece en dos configuraciones de activaciones: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4). El autor publica métricas de fidelidad frente al checkpoint BF16 en WikiText-2, Chat y textos held-out (posiciones 256..510), comparando además contra cuantizaciones RTN NVFP4 del mismo tamaño. No se dispone de información sobre el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (entrada de imagen y texto).
- Procesamiento de audio mediante torre de audio dedicada (los tensores de audio permanecen en BF16).
- Conversación multi-turno (etiqueta `conversational` en el repo).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir imágenes (capturas, fotos de producto) junto con texto y mantener conversaciones multi-turno, aprovechando la torre de visión en BF16 para no degradar la percepción visual.
- Análisis de documentos con imagen: extracción de información de capturas, formularios o gráficos combinando entrada visual y textual en un único pipeline image-text-to-text.
- Transcripción y comprensión de audio: la torre de audio en BF16 permite tareas de comprensión de audio sin la pérdida de precisión que supondría cuantizarla.
- Despliegue en GPUs Blackwell con vLLM: el checkpoint de 10,20 GB con `--quantization modelopt_fp4` permite servir el modelo en entornos con soporte FP4 nativo, reduciendo huella de memoria frente al BF16.
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL y top-1 frente a BF16, lo que permite usar este checkpoint como referencia en estudios de fidelidad de cuantización W4A16 frente a W4A4.
- Prototipado con transformers: al usar `library_name: transformers` y safetensors, se integra en flujos estándar de Hugging Face para pruebas de concepto.
- Investigación en cuantización: las variantes GGUF, MLX (8/6/4/3 bits) y Tenstorrent-Tensix publicadas por el mismo autor permiten comparar formatos de cuantización sobre el mismo modelo base.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor frente al checkpoint BF16 (WikiText-2, Chat y textos held-out, posiciones 256..510):

| Build | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,20 GB | 0,106436 | 86,57% | 0,059273 | 91,62% | 0,082244 | 89,97% | 0,082651 | 7/7 |
| Xylolabs NVFP4 (W4A4) | 10,20 GB | 0,272135 | 78,78% | 0,170355 | 86,20% | 0,217335 | 82,82% | 0,219942 | 6/7 |
| RTN NVFP4 mismo tamaño (W4A16) | 10,20 GB | 0,269891 | 78,81% | 0,171824 | 86,08% | 0,224545 | 83,28% | 0,222087 | - |
| RTN NVFP4 mismo tamaño (W4A4) | 10,20 GB | 0,442548 | 73,64% | 0,282602 | 81,85% | 0,350624 | 79,37% | 0,358591 | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint: 10,20 GB en disco (safetensors).
- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint de 10,20 GB sirve como cota inferior de memoria de pesos, a la que hay que sumar KV cache, activaciones y buffers de runtime.
- GPU recomendadas: hardware con soporte NVFP4 (FP4 E2M1), típicamente GPUs NVIDIA Blackwell. El autor indica el comando `vllm serve Xylolabs/gemma-4-E4B-it-NVFP4 --quantization modelopt_fp4`.
- Compatibilidad con consumer GPU: no disponible; NVFP4 requiere soporte de hardware específico, por lo que no se garantiza en GPUs consumer sin esa capacidad.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; también existen variantes GGUF, MLX (8/6/4/3 bits) y Tenstorrent-Tensix publicadas por el mismo autor para otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-NVFP4 | no disponible (checkpoint 10,20 GB) | no disponible | NVFP4 + BF16 (safetensors) | Apache 2.0 | Hugging Face (96 descargas) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | BF16 | Apache 2.0 (según repo derivado) | Hugging Face |
| Xylolabs/gemma-4-E4B-it-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E4B-it-MLX-8bit/6bit/4bit/3bit | no disponible | no disponible | MLX | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent-Tensix | Apache 2.0 | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks de tareas para establecer una comparativa cuantitativa con modelos de otras familias.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de fidelidad frente al BF16: la KL media pasa de referencia a 0,082651 (W4A16) y 0,219942 (W4A4), con top-1 de 86,57% y 78,78% respectivamente en WikiText-2.
- La variante W4A4 degrada notablemente más que W4A16 (KL media 0,219942 frente a 0,082651) y solo responde 6/7 preguntas frente a 7/7 en W4A16.
- Requiere hardware con soporte NVFP4 (FP4 E2M1); no es un checkpoint portable a GPUs sin esa capacidad.
- Los tensores de visión, audio, embeddings y lm_head permanecen en BF16, por lo que la reducción de memoria se limita al decodificador de texto y a la proyección por capa.
- El recuento de parámetros del repo no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación ni límites de contexto en la documentación proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repo para condiciones adicionales del autor.
- El modelo base es de Google; conviene consultar la model card upstream para restricciones y avisos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revisión upstream: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- MLX-8bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- MLX-6bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-6bit
- MLX-4bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- MLX-3bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Tenstorrent-Tensix: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
