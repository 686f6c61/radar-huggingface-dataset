# Xylolabs/Ornith-1.5-9B-NVFP4

## Resumen

Ornith-1.5-9B-NVFP4 es una versión cuantizada en NVFP4 (W4A16) del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`), por lo que se trata de un transformer de 9.000 millones de parámetros con capacidad de imagen-texto-a-texto, es decir, entrada de imágenes y texto y salida de texto. La cuantización usa el formato ModelOpt FP4 para pesos lineales, manteniendo la visión y los pesos MTP (multi-token prediction) en BF16.

El problema que resuelve es el de servir un modelo de 9B en hardware de gama alta de consumo o en los SoC de NVIDIA para inferencia de datos: los pesos ocupan 7,91 GB frente a los aproximadamente 18 GB que requeriría el BF16 equivalente, con una mediana de KL de 0,04558 y un 91,01 % de coincidencia top-1 frente a BF16 sobre 159 ventanas de 512 tokens. Es relevante porque permite ejecutar el modelo con vLLM en una sola GPU de 16 GB, incluida la NVIDIA DGX Spark.

La licencia es MIT tanto en el modelo base como en la cuantización. El repo de pesos pesa 7,9 GB y la model card prescribe `--quantization modelopt_fp4` y una ventana máxima de 32.768 tokens en vLLM 0.35.0rc1.dev499.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con pesos de visión en BF16 y pesos MTP (multi-token prediction) en BF16 |
| Parametros totales | 9B (según el nombre del modelo base; recuento oficial de parámetros no verificado en la información disponible) |
| Parametros activos | No aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de referencia de vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 / FP4 (W4A16, pesos 4 bits, activaciones 16 bits generadas con NVIDIA ModelOpt); visión y MTP en BF16. Existen además versiones GGUF, MLX 8/6/4/3 bits y Tenstorrent Tensix |
| Idiomas soportados | No disponible (la etiqueta de idiomas no está informada; la model card no documenta cobertura lingüística) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Hugging Face / transformers), con 2 shards de pesos en el repo de 7,9 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización de pesos, no un entrenamiento nuevo: se parte de los pesos oficiales de ornith-ai/Ornith-1.5-9B en el commit `489cb97981b8` y se aplica cuantización NVFP4 (FP4 de NVIDIA) mediante ModelOpt. Los pesos lineales del transformer se cuantizan como W4A16, mientras que los módulos de visión y los pesos MTP se mantienen en BF16, de modo que las capas visuales conservan la precisión original. La model card no detalla la arquitectura interna del modelo base ni sus datos de entrenamiento (tokens, composición del dataset, RLHF/DPO), por lo que esos datos figuran como no disponibles.

Lo destacable del trabajo de Xylolabs es la metodología de validación y los arreglos de inferencia: la model card indica que dos shards de pesos se reemplazaron el 2026-12-23 para que las capas que vLLM fusiona compartan una única escala (simplificación de eliminación de escalas redundantes), y publica métricas de divergencia KL frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con la escala que aplica vLLM. La inferencia se recomienda con vLLM usando `--quantization modelopt_fp4`. Existe un formato GGUF y variantes MLX de 8, 6, 4 y 3 bits para Apple Silicon, además de una variante Tenstorrent Tensix.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline `conversational`, `image-text-to-text`).
- Entrada multimodal: acepta imágenes junto con texto y genera respuestas de texto (los módulos de visión se mantienen en BF16).
- Decodificación multitoken (MTP) en BF16, lo que habilita decodificación especulativa cuando el backend la soporta.
- Soporte de tool calling / function calling no documentado explícitamente en la model card; la familia Qwen3.5 suele soportar function calling, pero no se confirma para esta cuantización.
- Capacidades multimodales (visión) heredadas del modelo base; no se documentan tareas concretas como OCR o grounding.
- Capacidad multilingüe no documentada.
- Modo de razonamiento extendido (pensamiento con etiquetas think) no documentado en la model card.

## Casos de uso

- Servicio de un modelo multimodal de 9B en una sola GPU de 16 GB: con 7,9 GB de pesos y 1,1 GB de caché para 32K, cabe en una RTX 4080/4090, en una L4 de 24 GB o en una DGX Spark, lo que abarata la inferencia de entrada de imágenes y texto en entornos de laboratorio o edge.
- Chat con imágenes en producción: clasificación y describición de capturas, extracción de texto de capturas de pantalla o documentos escaneados mediante preguntas en lenguaje natural, aprovechando la ventana de 32K para documentos largos con múltiples imagen.
- Automatización de atención al cliente con adjuntos: el modelo puede gestionar conversaciones multi-turno donde el usuario sube capturas o fotos de facturas/recibos y preguntas de seguimiento, con 32K de contexto para mantener la historia.
- Asistente de desarrollo en local: integración vía vLLM con `--quantization modelopt_fp4` para un endpoint compatible con OpenAI; útil en pipelines de CI/CD o entornos de desarrollo en una sola DGX Spark o GPU de 16-24 GB, siempre que se confirme soporte de tool calling en pruebas propias.
- Análisis de imágenes en flujos de control de calidad: subir fotografías de producto y pedir descripciones estructuradas o detección de defectos básicos, con la ventaja de que el modelo es MIT y de 9B, fácil de desplegar junto a la línea de producción.
- Prototipado de agentes multimodales de bajo coste: la variante GGUF (`Xylolabs/Ornith-1.5-9B-GGUF`) permite ejecutar el modelo en CPU o GPUs consumer con llama.cpp para prototipos offline sin licencias de pago.
- Despliegue en Apple Silicon: las variantes MLX de 8, 6, 4 y 3 bits permiten ejecutar el modelo en Mac con memoria unificada en el rango de 8-16 GB, útil para asistentes de escritorio con visión.

## Benchmarks y rendimiento

Métricas publicadas por Xylolabs frente a BF16, usando las escalas que aplica vLLM y sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out (todas de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,91 GB | 0,05269 | 0,03735 | 0,04671 | 0,04558 | 91,01 % |

Perplejidad en una DGX Spark:

| Modelo servido en vLLM | Ponderacion | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos, Redondeado | 13,1 | 16,6 |
| BF16 | - | 12,9 | 16,5 |

La model card advierte además que si también se cuantizan las activaciones a 4 bits, la perplejidad en la DGX Spark pasa a ser 13,7 y 17,3 (frente a 13,1 y 16,6). No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU) en la información disponible.

## Requisitos de hardware

- VRAM: los pesos ocupan 7,91 GB y la caché de una ventana de 32K ocupa 1,1 GB. La model card recomienda planificar con una GPU de 16 GB, ya que los buffers de vLLM se suman a estas cifras (la command de referencia usa `--gpu-memory-utilization 0.8`).
- GPU recomendadas: NVIDIA DGX Spark es el entorno de validación oficial. Cualquier GPU NVIDIA con Tensor Cores/FB4 nativo y al menos 16 GB (RTX 4080, RTX 4090, RTX 5090, L4, L40S, A100, H100) es candidata; las GPU sin soporte nativo de FP4 suelen necesitar emulación y pierden la ventaja de memoria.
- GPU de consumo: sí, cabe en una RTX 4080/4090/5090 de 16-24 GB. No cabe en GPU de 8-12 GB salvo recurriendo a las variantes GGUF o MLX de menor tamaño.
- Opciones de despliegue: vLLM (probado en 0.35.0rc1.dev499) con `--quantization modelopt_fp4`; GGUF para llama.cpp; MLX de 8, 6, 4 y 3 bits para Apple Silicon; build específico Tenstorrent-Tensix.
- Latencia y throughput: no disponibles (la model card no publica tokens/s).

## Comparativa con modelos similares

No hay una comparativa directa publicada en la información aportada sobre otros modelos de 9B multimodales. La comparación más relevante es entre formatos del mismo modelo:

| Version | Tamano | Formato | Complejo de ejecucion |
|---|---:|---|---|
| Ornith-1.5-9B-NVFP4 (esta) | 7,91 GB | safetensors NVFP4 W4A16 | vLLM en GPU NVIDIA con FP4; gestión de KV en 1,1 GB a 32K |
| Ornith-1.5-9B (BF16 original) | ~18 GB (estimado, no disponible oficialmente) | safetensors BF16 | vLLM/torch; requiere >16 GB de VRAM |
| Ornith-1.5-9B-GGUF | No disponible | GGUF | llama.cpp en CPU o GPU consumer mixta |
| Ornith-1.5-9B-MLX-8/6/4/3bit | No disponible | MLX | Apple Silicon |
| Ornith-1.5-9B-Tenstorrent-Tensix | No disponible | pesos Tenstorrent Tensix | Hardware Tenstorrent (no afiliado) |

## Limitaciones y advertencias

- Alucinación: como todo modelo de 9B, puede inventar contenido; se recomienda verificación de la salida de texto y refusal en escenarios críticos.
- Idiomas: no se documenta el conjunto de idiomas soportados; no asumir una cobertura multilingüe amplia sin probarla.
- Riesgo de regresión por cuantización: la coincidencia top-1 con BF16 es del 91,01 % y la perplejidad sube de 12,9 a 13,1 en WikiText-2 (0,2 puntos), pero en tareas largas o de código puede acumularse deriva; usar benchmarks propios antes de producción.
- Restricción de hardware: el formato NVFP4 está pensado para aceleradores NVIDIA con soporte FP4; en otras GPU el rendimiento puede degradarse y con activaciones NVFP4 la perplejidad empeora (13,7/17,3 en la DGX Spark).
- Dos shards de pesos fueron reemplazados el 2026-12-23 para que las capas fusionadas por vLLM compartan escala. Descargas anteriores a esa fecha deben repetirse; ver `BENCHMARKS.md#replaced-files`.
- Licencia MIT del modelo y de la cuantización; el repo incluye `LICENSE` y `NOTICE`. No hay afiliación con Tenstorrent Inc. (Xylolabs es un proyecto comunitario independiente).
- La cuantización solo afecta a pesos (W4A16); no optimiza activaciones, por lo que la ventaja de memoria es en pesos, no en el pico de memoria de activación.
- No se documentan sesgos específicos de esta versión cuantizada; heredar los del modelo base no es posible siquiera de forma cuantitativa por falta de datos en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Ornith-1.5-9B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B (commit fijado: `489cb97981b8`)
- GGUF: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- MLX 8 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- MLX 6 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- MLX 4 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- MLX 3 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de la metodología: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del repo: `BENCHMARKS.md` y `accuracy-by-size.csv` (en la raíz del repo de Hugging Face)
