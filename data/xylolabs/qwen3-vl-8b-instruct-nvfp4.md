# Xylolabs/Qwen3-VL-8B-Instruct-NVFP4

## Resumen

Qwen3-VL-8B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, publicada por Xylolabs. Se trata de una version comprimida con `compressed-tensors` y esquema `nvfp4-pack-quantized`, pensada para reducir el peso en disco y la huella de memoria en inferencia manteniendo una fidelidad alta respecto al modelo original en BF16.

La cuantizacion se aplica a las 36 capas del decodificador mediante GPTQ con correccion OBS, mientras que los pesos de vision (`model.visual.*`), embeddings, normas y `lm_head` se conservan en BF16. El repositorio ocupa 7,550 GB en dos shards de safetensors, lo que facilita el despliegue en GPUs con soporte de FP4 (arquitectura Blackwell y posteriores) o mediante kernels compatibles con `compressed-tensors`.

Su relevancia actual radica en que permite ejecutar un modelo vision-language de 8B con contexto y capacidades conversacionales en entornos donde el BF16 completo resulta costoso, con una divergencia media KL de 0,0183 frente al original y un 94,76% de acuerdo top-1 en las pruebas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language Qwen3-VL (decodificador de 36 capas + torre de vision) |
| Parametros totales | No disponible (el recuento de parametros no ha sido verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (`nvfp4-pack-quantized`, `compressed-tensors`); vision, embeddings, norms y lm_head en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-8B-Instruct) |
| Formato de pesos | safetensors (2 shards, 7,550 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-8B-Instruct, un modelo vision-language de la familia Qwen3-VL con pipeline `image-text-to-text`. La cuantizacion de Xylolabs transforma los pesos lineales del decodificador a NVFP4 con granularidad de grupo y escala de bloque, aplicando GPTQ con correccion OBS capa por capa sobre las 36 capas del decoder. Las partes sensibles a la precision (torre de vision, embeddings, capas de normalizacion y cabeza de salida) permanecen en BF16.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones especificas de decodificacion. La informacion publicada se centra en la metodologia de cuantizacion y en la evaluacion de fidelidad frente al BF16.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text: el pipeline declarado es `image-text-to-text`.
- Conversacion multi-turno (tag `conversational`).
- Procesamiento de imagenes combinadas con instrucciones textuales, gracias a la torre de vision en BF16.
- Capacidades de razonamiento y codigo heredadas del modelo base Qwen3-VL-8B-Instruct (no se detallan en la informacion proporcionada).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas, recibos o imagenes de producto, manteniendo el contexto de la conversacion gracias a su naturaleza conversacional y a la torre de vision en BF16.
- Extraccion de informacion de documentos escaneados: facturas, formularios o tickets pueden enviarse como imagen y el modelo devuelve campos estructurados en texto, con un coste de memoria reducido al estar el decodificador en NVFP4.
- Asistentes de accesibilidad: descripcion de imagenes y respuesta a preguntas sobre el contenido visual en aplicaciones de escritorio o moviles con GPU limitada.
- Moderacion de contenido visual: clasificacion y resumen de imagenes subidas por usuarios en pipelines de plataformas, aprovechando la reduccion de huella de memoria para servir varias instancias por GPU.
- Soporte en entornos de desarrollo: analisis de capturas de pantalla de errores o interfaces para sugerir correcciones, integrdo en herramientas de IDE o chats tecnicos.
- Despliegue en infraestructura Blackwell: servicios de inferencia que ya dispongan de GPUs con soporte nativo FP4 pueden beneficiarse del formato NVFP4 para aumentar el throughput por GPU sin reentrenar.
- Prototipado de agentes visuales: como componente de vision en pipelines de agentes donde el coste de VRAM es el cuello de botella, manteniendo la fidelidad del BF16 en la parte visual.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en NVIDIA H200 con PyTorch y `transformers` (W4A16) frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Tamano | 7,550 GB |
| WikiText-2 KL | 0,017562 |
| Chat KL | 0,019235 |
| Held-out KL | 0,018264 |
| Mean KL | 0,018354 |
| Mean top-1 | 94,76% |
| Answer check | 31/33 |

El autor indica ademas que el baseline `Q4_K_M` estandar obtiene `0,59x` en mean KL respecto a esta cuantizacion, y remite a BENCHMARKS.md y accuracy-by-size.csv para comparativas completas y detalles W4A4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 7,550 GB en dos shards, por lo que el peso en memoria es de ese orden mas el overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones); GPUs con soporte nativo FP4 (Blackwell) son el objetivo natural del formato NVFP4.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada; el formato NVFP4 requiere kernels especificos y no es directamente ejecutable en GPUs sin soporte FP4.
- Opciones de despliegue: `transformers` con `compressed-tensors` (metodo usado en las mediciones); existen releases hermanos en GGUF, MLX (8/6/4/3 bits) y Tenstorrent Tensix para otras plataformas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 | No disponible (base 8B) | No disponible | NVFP4 W4A16, safetensors (7,550 GB) | Apache 2.0 | Mean KL 0,018354 vs BF16; top-1 94,76% |
| Qwen/Qwen3-VL-8B-Instruct | 8B (segun nombre) | No disponible | BF16 safetensors | Apache 2.0 | Modelo base de referencia |
| Xylolabs/Qwen3-VL-8B-Instruct-GGUF | No disponible | No disponible | GGUF | Apache 2.0 | Release hermano para llama.cpp |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit / 6bit / 4bit / 3bit | No disponible | No disponible | MLX | Apache 2.0 | Releases hermanos para Apple Silicon |

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16 (Mean KL 0,018354, top-1 94,76%), por lo que tareas sensibles a precision pueden degradarse.
- El formato NVFP4 esta orientado a GPUs con soporte FP4; en hardware sin ese soporte el rendimiento o la compatibilidad pueden verse comprometidos.
- No se dispone de informacion sobre sesgos del modelo base en esta ficha.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de hallucination para esta cuantizacion.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue sin consultar la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; revisar LICENSE y NOTICE del repositorio.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Release GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Release MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Release MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Release MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Release MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Release Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4/blob/main/MANIFEST
