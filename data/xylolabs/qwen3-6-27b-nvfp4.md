# Xylolabs/Qwen3.6-27B-NVFP4

## Resumen

Qwen3.6-27B-NVFP4 es una cuantizacion mixta en precision NVFP4 del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs con la libreria `compressed-tensors` y orientada a inferencia en vLLM sobre GPU CUDA. El proceso aplica NVFP4 (W4A16, grupo de 16) a los MLP densos y a las capas de atencion completa, mantiene FP8 en la atencion lineal y en `lm_head`, y deja vision, MTP, normalizaciones y embeddings en BF16. El resultado ocupa 21.864 GB en disco y conserva una fidelidad alta respecto al modelo original en BF16, con una divergencia media (KL) de 0.024873 y un 94.90% de Top-1 en las pruebas del autor.

El modelo base es un transformer multimodal de 27B con etiquetas `qwen3_5` y pipeline `image-text-to-text`, lo que indica soporte de entrada de imagen y texto. Esta variante cuantizada resuelve el problema de servir un modelo de ese tamano con menos memoria y mayor rendimiento en hardware NVIDIA moderno, sin necesidad de reentrenar. Es relevante ahora porque permite desplegar un modelo multimodal de 27B en una sola GPU de 24-48 GB con vLLM, y porque el ecosistema de cuantizacion en FP4 nativo (Blackwell/Hopper) se esta consolidando como alternativa estandar a FP8.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial. El repositorio tiene un tamano de 21.9 GB y los metadatos del Hub registran 18.519.880.432 parametros en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3_5`), con capas de atencion completa y atencion lineal |
| Parametros totales | 27B (modelo base); 18.519.880.432 parametros registrados en los pesos del repositorio |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 grupo-16 en MLP densos y atencion completa; FP8 en atencion lineal y `lm_head`; BF16 en vision, MTP, normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (NVFP4/FP8/BF16 mixto); existen variantes GGUF, MLX (8/6/4/3-bit) y Tenstorrent Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer multimodal de 27B parametros que combina capas de atencion completa con capas de atencion lineal, segun se deduce de la descripcion de la cuantizacion (que trata de forma distinta "full-attention layers" y "linear attention"). Incluye un modulo de vision, un modulo MTP (multi-token prediction) y embeddings, todos ellos mantenidos en BF16 en esta variante. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

La innovacion tecnica principal de esta ficha es la cuantizacion mixta: NVFP4 con grupo de 16 para las matrices de los MLP densos y de la atencion completa, FP8 para la atencion lineal y la cabeza de salida, y BF16 para los modulos sensibles (vision, MTP, normas, embeddings). Esta asignacion busca reducir el peso del modelo a ~21.9 GB manteniendo la calidad del modelo original. La evaluacion de fidelidad se realizo en NVIDIA H200 contra la referencia en PyTorch BF16.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagen y texto combinados (vision-language), dado el pipeline multimodal.
- Generacion de codigo y matematicas: no se detalla en la informacion disponible, pero es una capacidad esperada en la familia Qwen3.6; no confirmada explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta cumplimentado).
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Inferencia optimizada para vLLM y CUDA con pesos NVFP4/FP8.

## Casos de uso

- Servicio de chat multimodal en produccion: el modelo acepta imagen y texto y puede desplegarse con `vllm serve Xylolabs/Qwen3.6-27B-NVFP4 --dtype bfloat16` en una GPU NVIDIA con suficiente VRAM, reduciendo el coste por token frente a la version BF16.
- Asistentes con vision para soporte tecnico: analisis de capturas de pantalla, diagramas o fotos de producto en conversaciones multi-turno, aprovechando el modulo de vision en BF16 para preservar calidad.
- Generacion de codigo asistida en IDE: el modelo de 27B puede integrarse en pipelines de autocompletado y revision de codigo; la cuantizacion NVFP4 reduce la latencia de decodificacion en GPU Hopper/Blackwell.
- Procesamiento documental con imagenes: extraccion de informacion de documentos escaneados combinando entrada visual y texto, con el modelo servido via API compatible con OpenAI en vLLM.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL frente a BF16, lo que permite usar esta variante como referencia para medir el impacto de NVFP4 en tareas propias.
- Despliegue en entornos con VRAM limitada: al ocupar 21.864 GB en disco, puede caber en GPUs consumer de gama alta (24 GB) con cuantizacion adicional o en GPUs de datacenter de 48-80 GB sin problemas.
- Investigacion en eficiencia de inferencia: util para estudiar el equilibrio entre precision NVFP4/FP8 y calidad en modelos multimodales de 27B.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en NVIDIA H200 contra referencia PyTorch BF16):

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans (33+7) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21.864 GB | 0.021517 | 0.023610 | 0.029493 | 0.024873 | 94.90% | 33/33 + 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores son de divergencia KL y coincidencia Top-1 frente al modelo base, no de tareas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22-24 GB para los pesos en NVFP4 (21.864 GB en disco) mas la cache KV y activaciones; con contexto largo la VRAM total puede superar los 24 GB.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones), H100, B200/Blackwell (soporte nativo FP4); en Hopper se ejecuta NVFP4 via emulacion/software de vLLM.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) para contextos cortos y con cuidado en la cache KV; en RTX 3090 (24 GB) de forma similar. No cabe en GPUs de 16 GB sin cuantizacion adicional.
- Opciones de despliegue: vLLM (recomendado por el autor, `vllm serve ... --dtype bfloat16`); existen variantes GGUF para llama.cpp/Ollama y MLX para Apple Silicon, aunque esta ficha NVFP4 esta pensada para vLLM/CUDA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-NVFP4 | 27B (18.52B en pesos) | no disponible | NVFP4/FP8/BF16 mixto (compressed-tensors) | Apache 2.0 | Variante cuantizada para vLLM/CUDA, 21.864 GB |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | BF16 | Apache 2.0 | Modelo original multimodal, referencia de calidad |
| Xylolabs/Qwen3.6-27B-GGUF | 27B | no disponible | GGUF | Apache 2.0 | Variante para llama.cpp/Ollama |
| Xylolabs/Qwen3.6-27B-MLX-8bit/6bit/4bit/3bit | 27B | no disponible | MLX | Apache 2.0 | Variantes para Apple Silicon |
| Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix | 27B | no disponible | Tenstorrent | Apache 2.0 | Variante para hardware Tenstorrent |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia medible frente al modelo BF16 (Mean KL 0.024873, Top-1 94.90%); en tareas sensibles a precision puede degradar la calidad respecto al original.
- Riesgo de alucinacion: inherente a los modelos de 27B; no se han publicado evaluaciones especificas de fidelidad factual en la informacion disponible.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue de esta variante.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos sin consultar la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse los terminos del modelo base Qwen/Qwen3.6-27B y los ficheros LICENSE/NOTICE del repositorio.
- Dependencia de hardware: NVFP4 requiere GPU NVIDIA con soporte adecuado (Hopper/Blackwell) y versiones recientes de vLLM; en hardware sin soporte FP4 el rendimiento puede degradarse.
- El modelo esta disenado para vLLM/CUDA; para otros entornos hay que usar las variantes GGUF, MLX o Tenstorrent publicadas por el mismo autor.
- El repositorio tiene solo 49 descargas y 0 likes en el momento de la consulta, lo que indica un uso comunitario limitado y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de benchmarks (referenciada en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
