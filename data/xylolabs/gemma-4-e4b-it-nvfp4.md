# Xylolabs/gemma-4-E4B-it-NVFP4

## Resumen

Xylolabs/gemma-4-E4B-it-NVFP4 es una cuantización NVFP4 (formato FP4 E2M1 con escalas por grupo de 16, generada con ModelOpt) del modelo multimodal google/gemma-4-E4B-it. El modelo base es un transformer multimodal de Google que procesa texto, imagen y audio, y esta versión cuantizada reduce el peso de los 42 decodificadores de texto y de la proyección por capa a FP4, mientras mantiene en BF16 exacto la torre de visión, la torre de audio, los embeddings multimodales, los embeddings de tokens y el `lm_head`.

El objetivo de esta ficha es ofrecer una alternativa de despliegue con menor huella de memoria (10,20 GB frente a 15,99 GB en BF16) para GPUs NVIDIA con soporte de FP4, manteniendo una degradación de precisión medida y documentada por el autor. Es relevante porque permite ejecutar un modelo multimodal de la familia Gemma 4 en hardware de consumo con capacidad FP4, con un pipeline de cuantización reproducible y métricas de divergencia KL y perplejidad publicadas.

La cuantización está pensada para inferencia con vLLM (backend `modelopt_fp4`), con una longitud de contexto configurada de 32.768 tokens en el ejemplo de ejecución del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio); cuantización NVFP4 sobre el decodificador de texto |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (según el comando de ejemplo con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo de 16) en 42 capas de decodificador de texto y proyección por capa; BF16 exacto en torres de visión y audio, embeddings multimodales, embeddings de tokens y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-E4B-it, es un transformer multimodal que acepta entradas de texto, imagen y audio y produce texto. Esta versión concreta no ha sido reentrenada: es una cuantización post-entrenamiento de los pesos del modelo base (revisión `4ecc2ba63bca`) mediante ModelOpt NVFP4 E2M1 con escalas por grupo de 16. Los 42 decodificadores de texto y la proyección por capa se cuantizan a FP4, mientras que las torres de visión y audio, los embeddings multimodales, los embeddings de tokens y el `lm_head` permanecen en BF16 bit-exacto.

La cuantización es de tipo W4A16 (pesos en 4 bits, activaciones en 16 bits). El autor indica que una variante con activaciones también en 4 bits alcanzaba solo 1,302 de perplejidad frente a 1,219 de la versión W4A16, por lo que se descartó. La actualización del 23 de diciembre de 2026 eliminó las escalas de activación y unificó la escala en las capas que vLLM fusiona, para reducir la pérdida de precisión. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo instrucción (`-it`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de audio, según la descripción de las torres multimodales del modelo base.
- Razonamiento y respuesta a preguntas de chat, con métricas de perplejidad sobre respuestas de chat publicadas por el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Asistente multimodal en local: el modelo acepta imagen y texto, por lo que puede usarse para describir imágenes, responder preguntas sobre capturas o documentos escaneados en un despliegue con vLLM y una única GPU NVIDIA con soporte FP4.
- Atención al cliente automatizada: con 32.768 tokens de contexto configurados, puede gestionar conversaciones multi-turno con historial largo, aunque la calidad multilingüe no está documentada.
- Despliegue en hardware de consumo con FP4: al ocupar 10,20 GB en lugar de 15,99 GB en BF16, cabe en GPUs NVIDIA con capacidad FP4 (por ejemplo, DGX Spark, según el autor) y reduce los requisitos de memoria frente al modelo base.
- Integración en pipelines de transformers: al estar en formato safetensors y usar la librería transformers, puede cargarse en aplicaciones Python existentes que ya consumen modelos Gemma.
- Evaluación de cuantizaciones: el repositorio publica `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles para comparar la degradación de NVFP4 frente a GGUF, MLX y Tenstorrent-Tensix del mismo modelo base.
- Prototipado de aplicaciones de visión y audio: las torres de visión y audio permanecen en BF16 exacto, por lo que las tareas de percepción multimodal no sufren la cuantización aplicada al decodificador de texto.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas retenidas de 512 tokens, usando las escalas de peso que aplica vLLM.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,20 GB | 0,29440 | 0,13737 | 0,26944 | 0,23373 | 83,77% | 7/7 (BF16 7/7) |

Perplejidad sobre las respuestas del propio modelo BF16 a 24 preguntas de chat (4.382 tokens), con vLLM 0.35.0rc1.dev1031 en una NVIDIA DGX Spark:

| Pesos | Tamano | Perplejidad en respuestas de chat | Sobre BF16 |
|---|---:|---:|---:|
| Xylolabs NVFP4 | 10,20 GB | 1,219 | +5,4% |
| BF16 | 15,99 GB | 1,156 | - |

El autor advierte de que la perplejidad en texto plano del modelo BF16 es muy alta (2.445 en WikiText-2 y 730 en el texto retenido), por lo que esa prueba aporta poca información sobre este modelo de chat. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,20 GB de pesos en NVFP4; el autor ejecuta con vLLM en una NVIDIA DGX Spark.
- GPU recomendadas: NVIDIA DGX Spark (validada por el autor); se requiere soporte de FP4 para el backend `modelopt_fp4` de vLLM.
- GPU de consumo: no disponible la lista concreta de GPUs de consumo compatibles con FP4 en la información proporcionada.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando publicado por el autor); el repositorio enlaza formatos alternativos GGUF (para llama.cpp/Ollama), MLX en 8, 6, 4 y 3 bits, y Tenstorrent-Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/gemma-4-E4B-it-NVFP4 | 10,20 GB (NVFP4) | 32.768 tokens (configurado) | Perplejidad 1,219 en chat; KL medio 0,23373 frente a BF16 | apache-2.0 | Hugging Face, vLLM |
| google/gemma-4-E4B-it (BF16) | 15,99 GB | no disponible | Perplejidad 1,156 en chat | no disponible en la información | Hugging Face |
| Xylolabs/gemma-4-E4B-it-GGUF | no disponible | no disponible | no disponible | apache-2.0 (según el repo de esta ficha) | Hugging Face |
| Xylolabs/gemma-4-E4B-it-MLX (8, 6, 4, 3 bits) | no disponible | no disponible | no disponible | apache-2.0 (según el repo de esta ficha) | Hugging Face |

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una degradación medible: +5,4% de perplejidad en respuestas de chat frente a BF16 y un acuerdo top-1 del 83,77%.
- Las métricas de precisión se han medido con vLLM 0.35.0rc1.dev1031 sobre una DGX Spark; otros backends o versiones pueden variar.
- La variante con activaciones en 4 bits (W4A4) fue descartada por pérdida de precisión (perplejidad 1,302).
- Los idiomas soportados no están documentados en la información disponible.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo a partir de él.
- La licencia declarada es apache-2.0, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio, así como la licencia del modelo base google/gemma-4-E4B-it, antes de uso comercial.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revisión upstream: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Formato GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Formatos MLX: https://huggingface.co/models?search=Xylolabs/gemma-4-E4B-it-MLX
- Formato Tenstorrent-Tensix: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Benchmarks: https://huggingface.co/Xylolabs/gemma-4-E4B-it-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/gemma-4-E4B-it-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
