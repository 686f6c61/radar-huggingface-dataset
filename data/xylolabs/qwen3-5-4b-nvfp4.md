# Xylolabs/Qwen3.5-4B-NVFP4

## Resumen

Xylolabs/Qwen3.5-4B-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal Qwen/Qwen3.5-4B de Qwen (Alibaba), publicada por Xylolabs. El modelo base es un transformer multimodal de tipo image-text-to-text con 32 capas en el decodificador de texto y un codificador de vision, capaz de procesar imagenes y texto de forma conjunta. La cuantizacion se ha realizado con OBS/GPTQ sobre un corpus de calibracion bilingue, almacenando todas las proyecciones lineales del decodificador de texto en formato ModelOpt NVFP4 (E2M1, grupo 16).

La relevancia de esta variante radica en que reduce el peso del checkpoint a 4,19 GB manteniendo una fidelidad medida frente al checkpoint BF16 original: KL medio de 0,0241 en W4A16 y 0,0705 en W4A4, con tasas de coincidencia top-1 del 92,2 % y el 87,1 % respectivamente. Esto permite desplegar un modelo multimodal de 4B en GPUs consumer o en entornos con VRAM limitada, a costa de una degradacion controlada y medible. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 32 capas + codificador de vision); incluye tensores MTP |
| Parametros totales | No disponible (etiqueta de 4B en el nombre; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt, E2M1, grupo 16) en 248 proyecciones lineales del decodificador de texto; vision encoder, embed_tokens, lm_head, normas FP32 de linear-attention y 15 tensores MTP en precision original |
| Idiomas soportados | No disponible (corpus de calibracion bilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); otras variantes del autor en GGUF y MLX (8/6/4/3 bits) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal con un decodificador de texto de 32 capas y un codificador de vision (`model.visual`). La variante NVFP4 conserva intactos los 297 tensores del codificador de vision, `embed_tokens`, `lm_head`, las normas FP32 de la atencion lineal (`A_log`/`norm`) y los 15 tensores MTP (multi-token prediction), mientras que las 248 proyecciones lineales del decodificador de texto se almacenan en NVFP4 con escalas por grupo de 16 (`weight`, `weight_scale`, `weight_scale_2`, `input_scale`).

La cuantizacion se realizo con OBS/GPTQ sobre un corpus de calibracion bilingue, lo que segun la model card mejora la fidelidad frente a una cuantizacion RTN del mismo tamano: KL medio de 0,0241 frente a 0,0536 en W4A16, y 0,0705 frente a 0,1005 en W4A4. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato image-text-to-text.
- Procesamiento de imagenes y texto de forma conjunta (pipeline image-text-to-text).
- Razonamiento y generacion de codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (calibracion bilingue, idiomas no declarados).
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Prediccion multi-token (MTP): los 15 tensores MTP se conservan sin cuantizar, lo que sugiere soporte de decodificacion especulativa en el modelo base.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones en las que el usuario adjunta capturas o imagenes junto con texto, manteniendo el contexto de la conversacion; la cuantizacion NVFP4 reduce el coste de despliegue en infraestructura con VRAM limitada.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando el codificador de vision con el decodificador de texto, con el checkpoint de 4,19 GB como opcion ligera.
- Asistentes de accesibilidad: descripcion de imagenes y respuesta a preguntas sobre contenido visual en tiempo real, aprovechando el menor tamano del checkpoint para despliegue en GPUs consumer.
- Clasificacion y moderacion de contenido visual-textual: etiquetado de publicaciones que combinan imagen y texto en pipelines de moderacion, donde la fidelidad top-1 del 92 % en W4A16 es suficiente para tareas de clasificacion.
- Prototipado rapido de aplicaciones multimodales: evaluacion de flujos image-text-to-text en entornos de desarrollo con una sola GPU, usando `vllm serve` con `--quantization modelopt_fp4`.
- Despliegue en hardware de borde o Apple Silicon: el autor publica variantes MLX de 8, 6, 4 y 3 bits y GGUF, lo que permite ejecutar el modelo en Mac o en CPUs con llama.cpp cuando NVFP4 no esta disponible.
- Investigacion sobre cuantizacion: el checkpoint incluye curvas de KL y top-1 frente a RTN y BF16, util como referencia para estudiar el impacto de NVFP4 en modelos multimodales.

## Benchmarks y rendimiento

Datos de fidelidad frente al checkpoint BF16 publicados en la model card (posiciones 256..510):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,19 GB | 0,029575 | 92,21 % | 0,017307 | 94,58 % | 0,025445 | 92,81 % | 0,024109 | 5/7 |
| Xylolabs NVFP4 (W4A4) | 4,19 GB | 0,077390 | 87,11 % | 0,054234 | 90,36 % | 0,079863 | 87,08 % | 0,070496 | 5/7 |
| RTN NVFP4 (W4A16) | 4,19 GB | 0,059711 | 89,01 % | 0,043225 | 91,56 % | 0,057976 | 88,45 % | 0,053638 | no disponible |
| RTN NVFP4 (W4A4) | 4,19 GB | 0,105790 | 84,93 % | 0,081744 | 88,44 % | 0,113934 | 83,89 % | 0,100489 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 4,19 GB; con overhead de activaciones y KV cache se puede estimar en torno a 5-8 GB, aunque el dato exacto no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; NVFP4 (FP4 E2M1) requiere GPU con soporte de FP4, como las de la generacion Blackwell, para ejecutarse de forma nativa.
- GPU consumer: el tamano del checkpoint permite encajar en GPUs consumer de gama alta (24 GB o mas), pero la ejecucion nativa de NVFP4 depende del soporte de hardware; el dato concreto no esta disponible.
- Opciones de despliegue: vLLM con `vllm serve Xylolabs/Qwen3.5-4B-NVFP4 --quantization modelopt_fp4`; el autor ofrece ademas variantes GGUF (llama.cpp/Ollama) y MLX (Apple Silicon) y una variante Tenstorrent-Tensix.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-NVFP4 | 4B (no verificado) | no disponible | KL medio 0,0241 (W4A16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (BF16) | 4B (no verificado) | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-GGUF | 4B (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros para comparar con otros modelos de 4B multimodales.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL medio de 0,0241 en W4A16 y 0,0705 en W4A4 frente al BF16, con top-1 del 92,2 % y el 87,1 % respectivamente.
- El recuento de parametros no esta verificado; el tamano de 4B procede del nombre del modelo y no debe inferirse de el el tamano de pesos ni la VRAM.
- La ejecucion nativa de NVFP4 requiere hardware con soporte FP4; en GPUs sin ese soporte puede ser necesario recurrir a las variantes GGUF o MLX.
- No se declaran los idiomas soportados; el corpus de calibracion es bilingue pero no se especifica cuales.
- No hay informacion sobre sesgos, riesgo de alucinacion ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio por si Xylolabs anade condiciones adicionales.
- El modelo base y la cuantizacion estan orientados a image-text-to-text; no hay evidencia publicada de rendimiento en tareas de codigo, matematicas o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision upstream: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
