# Xylolabs/Qwen3.5-9B-NVFP4

## Resumen

Xylolabs/Qwen3.5-9B-NVFP4 es una cuantización NVFP4 (FP4 E2M1 en grupos de 16) del modelo multimodal Qwen/Qwen3.5-9B, publicada por Xylolabs. El checkpoint original es un modelo Qwen3.5 de 9B parámetros con capacidad image-text-to-text, es decir, acepta texto e imágenes como entrada y genera texto. Esta versión reduce el peso total a 9,36 GB en dos ficheros safetensors, lo que facilita el despliegue en GPUs con soporte nativo de FP4 (arquitecturas Blackwell y similares) y en entornos con restricciones de memoria.

La cuantización se ha realizado con OBS/GPTQ sobre un corpus de calibración bilingüe, manteniendo sin pérdida todos los tensores del codificador visual (333 tensores de `model.visual`), `embed_tokens`, `lm_head`, las normas FP32 de atención lineal y los 15 tensores MTP. Las 248 proyecciones lineales del decodificador de texto (32 capas) son las únicas cuantizadas. La licencia es Apache 2.0, heredada del modelo base.

Es relevante ahora porque demuestra que es posible cuantizar a FP4 un modelo multimodal de 9B con pérdida mínima de calidad (KL medio de 0,0205 en W4A16 y 0,0542 en W4A4 frente a BF16), ofreciendo una alternativa práctica para servir modelos de visión-lenguaje en infraestructura con aceleración FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 32 capas + codificador visual), con atención lineal y tensores MTP |
| Parametros totales | 9B (según nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupos de 16) con ModelOpt; modos W4A16 y W4A4; cuantización OBS/GPTQ |
| Idiomas soportados | no disponible (corpus de calibración bilingüe, idiomas no especificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 ficheros, 9,36 GB totales); también disponibles GGUF, MLX 8/6/4/3-bit y Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal con pipeline image-text-to-text. Según la model card de la cuantización, el decodificador de texto tiene 32 capas con 248 proyecciones lineales, e incluye atención lineal (con normas `A_log`/`norm` en FP32) y 15 tensores MTP (multi-token prediction). El codificador visual consta de 333 tensores bajo `model.visual`.

La cuantización se aplicó únicamente a las 248 proyecciones lineales del decodificador de texto, almacenadas en formato ModelOpt NVFP4 con los tensores `weight`, `weight_scale`, `weight_scale_2` e `input_scale`. El resto de componentes (visión, embeddings, lm_head, normas de atención lineal y MTP) permanecen bit-exactos respecto al checkpoint BF16. El método de cuantización es OBS/GPTQ sobre un corpus de calibración bilingüe. No se dispone de información sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Razonamiento y conversación multi-turno (etiqueta `conversational`).
- Capacidades de visión heredadas del modelo base Qwen3.5-9B (codificador visual intacto en la cuantización).
- Soporte de cuantización FP4 para inferencia acelerada en hardware compatible.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se dispone de información detallada sobre tool calling, agentes, modo thinking o capacidades multilingües específicas en la información proporcionada.

## Casos de uso

- Servicio de visión-lenguaje en producción con GPUs Blackwell: el checkpoint NVFP4 de 9,36 GB permite servir un modelo multimodal de 9B con aceleración FP4 nativa mediante `vllm serve Xylolabs/Qwen3.5-9B-NVFP4 --quantization modelopt_fp4`, reduciendo la huella de memoria frente al BF16.
- Análisis de documentos e imágenes en pipelines empresariales: al mantener el codificador visual bit-exacto, las tareas de descripción de imágenes, OCR asistido o extracción de información visual conservan la calidad del modelo base.
- Despliegue en entornos con VRAM limitada: con 9,36 GB de pesos, el modelo cabe en GPUs de 16-24 GB (por ejemplo, RTX 4090 o L4) en modo W4A16, facilitando la inferencia local o en edge.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 frente a BF16 permiten a investigadores medir el impacto de FP4 en tareas de visión-lenguaje y comparar W4A16 frente a W4A4.
- Chat multimodal interactivo: gracias a la naturaleza conversacional y al contexto de atención lineal, puede usarse en asistentes que alternan texto e imágenes en una misma conversación.
- Integración en stacks de inferencia alternativos: existen versiones GGUF (llama.cpp), MLX (Apple Silicon) y Tenstorrent-Tensix, lo que permite desplegar el mismo modelo base en hardware heterogéneo según el entorno.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad frente al checkpoint BF16 (WikiText-2, Chat y textos held-out, posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 9,36 GB | 0,028028 | 93,00% | 0,012168 | 95,58% | 0,021303 | 93,28% | 0,020500 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 9,36 GB | 0,064561 | 88,73% | 0,036281 | 92,01% | 0,061846 | 88,81% | 0,054229 | 6/7 |
| RTN NVFP4 (W4A16) mismo tamano | 9,36 GB | 0,050888 | 90,09% | 0,034898 | 92,36% | 0,052048 | 89,74% | 0,045944 | - |
| RTN NVFP4 (W4A4) mismo tamano | 9,36 GB | 0,086086 | 87,21% | 0,059245 | 89,87% | 0,096683 | 86,17% | 0,080671 | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 9,36 GB; con overhead de activaciones y KV cache se recomienda al menos 12-16 GB de VRAM en W4A16.
- GPU recomendadas: GPUs con soporte nativo FP4 (arquitecturas Blackwell, como B200/RTX 50xx) para aprovechar el formato; también puede ejecutarse en GPUs Ampere/Ada con kernels de dequantización, aunque sin aceleración FP4 nativa.
- Cabe en consumer GPU: sí, en GPUs de 16 GB o más (RTX 4090, RTX 4080, RTX 5080) en modo W4A16; en GPUs de 12 GB puede requerir reducir el contexto o usar versiones GGUF/MLX de menor precisión.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (recomendado por el autor); versiones GGUF para llama.cpp/Ollama; versiones MLX para Apple Silicon; versión Tenstorrent-Tensix para hardware Tenstorrent.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-NVFP4 | 9B | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX, Tenstorrent) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-GGUF | 9B | no disponible | GGUF (varias precisiones) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | no disponible | MLX 8-bit | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de benchmarks estándar para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de calidad medible: el KL medio es 0,0205 en W4A16 y 0,0542 en W4A4 frente a BF16, con top-1 de 93,00% y 88,73% respectivamente en WikiText-2.
- El modo W4A4 degrada más la fidelidad que W4A16; para tareas sensibles conviene usar W4A16.
- La aceleración FP4 nativa requiere hardware compatible (Blackwell); en otras GPUs el rendimiento puede no ser óptimo.
- Riesgo de alucinación inherente al modelo base Qwen3.5-9B; no se proporcionan datos específicos de sesgos en la información disponible.
- Idiomas soportados no especificados; el corpus de calibración es bilingüe pero no se detallan los idiomas.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del autor.
- El recuento de parámetros no está verificado en la model card; el tamaño de 9B proviene del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión upstream: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- MLX-8bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- MLX-6bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- MLX-4bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- MLX-3bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
