# Xylolabs/Qwen3.6-27B-NVFP4

## Resumen

Qwen3.6-27B-NVFP4 es una cuantizacion de precision mixta del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs. El resultado es un checkpoint de 21,9 GB que combina capas en NVFP4 (W4A16, grupo de tamano 16) con capas en FP8 por canal y tensores que permanecen en BF16, todo empaquetado con el formato `compressed-tensors` para su uso directo en vLLM sobre hardware CUDA (arquitectura Blackwell o superior para FP4 nativo).

El modelo base es multimodal (pipeline `image-text-to-text`) y emplea una arquitectura hibrida: atencion completa combinada con capas Gated DeltaNet (atencion lineal). La cuantizacion preserva el codificador de vision completo en BF16, asi como las proyecciones `in_proj_a`/`in_proj_b`, `conv1d`, las normalizaciones y los embeddings, lo que reduce el riesgo de degradacion en las partes mas sensibles del modelo.

Es relevante porque demuestra una ruta practica para servir un modelo de ~27B (18.500 millones de parametros reales segun los safetensors) en un solo acelerador con un impacto medido de KL bajo (0,0249 de media) y una tasa de acierto del 94,90% en Top-1 frente a la referencia BF16. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion completa + 48 capas Gated DeltaNet (atencion lineal), con codificador de vision y modulo MTP |
| Parametros totales | 18.519.880.432 (segun safetensors); el nombre comercial indica 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (grupo 16), FP8 por canal, BF16 para capas sensibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), GGUF y MLX disponibles en repositorios separados |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B emplea una arquitectura hibrida en la que conviven capas de atencion completa con 48 capas Gated DeltaNet, un mecanismo de atencion lineal que reduce el coste computacional en secuencias largas. Incluye ademas un codificador de vision (333 tensores en el checkpoint) y 15 tensores correspondientes a un modulo MTP (multi-token prediction), lo que sugiere decodificacion especulativa nativa. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO en la informacion proporcionada.

La aportacion de Xylolabs es la receta de cuantizacion: las proyecciones MLP de las capas 0 a 62 y las 16 proyecciones de atencion completa (253 lineales en total) se cuantizan en NVFP4 con grupo de 16; las 48 capas `linear_attn` de Gated DeltaNet, la MLP de la capa 63 y `lm_head` (148 lineales) se mantienen en FP8 por canal; y los 333 tensores del codificador de vision, los 15 tensores MTP, `in_proj_a`/`in_proj_b`, `conv1d`, las normas y `embed_tokens` permanecen en BF16. Esta asignacion selectiva de precision busca concentrar la compresion donde el impacto en calidad es menor.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Razonamiento y matematicas: capacidades heredadas del modelo base Qwen3.6-27B.
- Generacion de codigo: no se detalla en la informacion disponible, pero es esperable en la familia Qwen3.
- Vision: pipeline `image-text-to-text` con codificador de vision preservado en BF16.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Agentes y razonamiento multi-paso: no confirmado explicitamente; la presencia del modulo MTP es compatible con decodificacion especulativa.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de ~27B en una unica GPU Blackwell: el checkpoint de 21,9 GB cabe en aceleradores de 24-32 GB de VRAM, lo que permite servir vision-lenguaje sin infraestructura multi-GPU.
- Inferencia de alto rendimiento con vLLM: el formato `compressed-tensors` y el soporte NVFP4 nativo permiten aprovechar kernels FP4 para aumentar el throughput en produccion.
- Analisis de documentos e imagenes: el codificador de vision en BF16 mantiene la fidelidad en tareas de OCR, descripcion de imagenes y respuesta a preguntas visuales.
- Procesamiento de contextos largos: las 48 capas Gated DeltaNet reducen el coste cuadratico de la atencion, lo que resulta adecuado para resumen de documentos extensos y analisis de conversaciones largas.
- Sustitucion de un despliegue BF16 por uno cuantizado: con un KL medio de 0,0249 y 94,90% de Top-1, es viable para entornos donde el ahorro de memoria y el throughput priman sobre la fidelidad absoluta.
- Prototipado en estaciones de trabajo con GPU consumer de gama alta (RTX 4090/5090): aunque el soporte FP4 nativo depende de la generacion de GPU, el checkpoint puede servirse con kernels emulados o en FP8/BF16 segun configuracion de vLLM.
- Investigacion en cuantizacion: sirve como referencia reproducible de una receta W4A16 con precision mixta sobre una arquitectura hibrida con atencion lineal.

## Benchmarks y rendimiento

Resultados publicados por el autor frente a la referencia BF16 en NVIDIA H200:

| Modo | Tamano | Wiki KL | Chat KL | Held KL | KL medio | Top-1 | Respuestas (33+7) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,864 GB | 0,021517 | 0,023610 | 0,029493 | 0,024873 | 94,90% | 33/33 + 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~22 GB solo de pesos; con overhead de KV cache y activaciones, prever 24-32 GB para contextos moderados.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 50) para aprovechar FP4 nativo; H200/H100 para servir con kernels compatibles; A100 con soporte limitado de FP4.
- Cabe en GPU consumer: si, en modelos con 24 GB o mas (RTX 4090, RTX 5090) siempre que el backend soporte NVFP4; en caso contrario, usar la version GGUF o MLX.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Qwen3.6-27B-NVFP4 --dtype bfloat16`); para otros backends, usar GGUF (llama.cpp/Ollama) o MLX (Apple Silicon).
- Latencia y throughput: no disponibles; el autor solo reporta metricas de calidad (KL y Top-1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-NVFP4 | 18,52B | no disponible | NVFP4 + FP8 + BF16 | Apache 2.0 | HF (este repo) |
| Xylolabs/Qwen3.6-27B-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | HF |
| Xylolabs/Qwen3.6-27B-MLX-8bit/6/4/3 | no disponible | no disponible | MLX | Apache 2.0 | HF |
| Qwen/Qwen3.6-27B (base) | 27B nominales | no disponible | BF16 | Apache 2.0 | HF |

## Limitaciones y advertencias

- La cuantizacion NVFP4 requiere hardware con soporte FP4 nativo (Blackwell) para obtener ventajas reales; en GPUs anteriores el rendimiento puede degradarse o requerir rutas alternativas.
- El KL medio de 0,0249 y el 94,90% de Top-1 implican una perdida pequena pero no nula respecto a BF16; en tareas de alta sensibilidad (codigo, matematicas exactas) conviene validar con evaluaciones propias.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- La longitud de contexto no esta documentada en la informacion disponible; verificar en la model card del modelo base antes de disenar aplicaciones con contextos largos.
- Aunque la licencia es Apache 2.0, conviene revisar `NOTICE` y `LICENSE` del repositorio por si hay atribuciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de los resultados reportados.
- La fecha de creacion (2026-12-13) es posterior a la de muchos modelos de referencia; verificar compatibilidad con la version de vLLM instalada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- GGUF: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
