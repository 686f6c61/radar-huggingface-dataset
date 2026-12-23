# Xylolabs/Qwen3-VL-2B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-2B-Instruct-NVFP4 es una cuantización NVFP4 (W4A16, formato `compressed-tensors`, `nvfp4-pack-quantized`) del modelo vision-language Qwen/Qwen3-VL-2B-Instruct, publicada por Xylolabs. El objetivo es reducir el peso del checkpoint a 2,30 GB (un único shard) para facilitar el despliegue en GPUs con soporte de FP4, manteniendo las capas de visión, la capa 0 del decoder, los embeddings, las normalizaciones y el `lm_head` en BF16 para preservar la precisión en las partes más sensibles.

La cuantización se aplica con OBS/GPTQ sobre las capas 1 a 27 del decoder. El modelo hereda la arquitectura y las capacidades de Qwen3-VL-2B-Instruct (pipeline `image-text-to-text`), por lo que sirve para tareas de comprensión de imagen y texto, conversación multimodal y generación de respuestas a partir de entradas imagen-texto. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante ahora porque permite ejecutar un modelo multimodal de 2B parámetros con pesos de 4 bits en hardware con aceleración NVFP4 (por ejemplo, NVIDIA DGX Spark) usando vLLM con `--quantization compressed-tensors`, con una pérdida de calidad medida y documentada frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-language), cuantizado con NVFP4 W4A16 |
| Parametros totales | no disponible (el autor indica que el recuento de parámetros no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el comando de ejemplo con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`, `nvfp4-pack-quantized`); capas 1-27 del decoder en NVFP4, resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2,302 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-2B-Instruct, un modelo vision-language de la familia Qwen3-VL con pipeline `image-text-to-text`. Esta ficha corresponde a una versión cuantizada, no a un entrenamiento nuevo: los pesos del decoder (capas 1 a 27) se cuantizan a NVFP4 mediante OBS/GPTQ, mientras que los pesos de visión (`model.visual.*`), la capa 0 del decoder, los embeddings, las normas y el `lm_head` se mantienen en BF16. El checkpoint ocupa 2,302 GB en un único shard.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que el 22 de diciembre de 2026 se reemplazaron los pesos para que las capas que vLLM fusiona compartan una única escala, corrigiendo una pérdida de precisión significativa en versiones anteriores.

## Capacidades

- Generación de texto y conversación multimodal a partir de entradas imagen-texto.
- Comprensión de imágenes y respuesta a preguntas sobre su contenido (pipeline `image-text-to-text`).
- Conversación multi-turno con contexto de hasta 32.768 tokens.
- Razonamiento y generación de código y matemáticas: no disponible como capacidad verificada en la información proporcionada; depende del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) gracias a su ventana de 32.768 tokens y a su pipeline image-text-to-text.
- Descripción y etiquetado automático de imágenes: generación de descripciones y metadatos a partir de imágenes en pipelines de catálogo o moderación de contenido.
- Asistente de accesibilidad: conversión de imágenes en descripciones textuales para usuarios con discapacidad visual, con despliegue en hardware con soporte NVFP4.
- Extracción de información de documentos escaneados: preguntas y respuestas sobre capturas o páginas de documentos dentro de un flujo de automatización.
- Prototipado e investigación multimodal: evaluación de modelos vision-language de 2B parámetros en un único shard de 2,30 GB, con menor huella de memoria que BF16.
- Despliegue en el borde o en estaciones de trabajo: inferencia con vLLM en GPUs con aceleración NVFP4 (por ejemplo, NVIDIA DGX Spark) para aplicaciones con requisitos de memoria ajustados.
- Generación de código o razonamiento: uso potencial heredado del modelo base, aunque no está verificado en la información disponible.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) sobre 80 ventanas de WikiText-2, 39 de chat y 40 de held-out de 512 tokens, usando las escalas que aplica vLLM.

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,30 GB | 0,03197 | 0,03720 | 0,03888 | 0,03602 | 91,56% | 6/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 19,3 | 15,7 |
| BF16, NVIDIA DGX Spark | - | 18,8 | 15,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Peso del checkpoint: 2,30 GB en un único shard safetensors (NVFP4 W4A16), según el autor.
- VRAM estimada para inferencia: no disponible de forma explícita; el autor no infiere VRAM a partir del recuento de parámetros. El checkpoint ocupa 2,30 GB, a lo que hay que sumar la caché KV y los buffers de ejecución.
- GPU recomendadas: NVIDIA DGX Spark (único hardware donde el autor ha verificado el arranque con vLLM 0.35.0rc1.dev1031). No se informa de otras GPU compatibles.
- Compatibilidad con GPU de consumo: no disponible; requiere soporte de NVFP4 y de `compressed-tensors` en vLLM.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors --max-model-len 32768`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-NVFP4 | no disponible (base 2B) | 32.768 | NVFP4 W4A16 | Apache 2.0 | Hugging Face, 155 descargas |
| Qwen/Qwen3-VL-2B-Instruct (BF16) | 2B (según nombre) | no disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |
| Otros modelos vision-language de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión medible: KL medio de 0,03602 y acuerdo top-1 del 91,56% frente a BF16; la perplejidad en WikiText-2 sube de 18,8 (BF16) a 19,3.
- El recuento de parámetros no está verificado por el autor; no debe inferirse el tamaño ni la VRAM a partir de él.
- Los pesos de visión, la capa 0 del decoder, embeddings, normas y `lm_head` permanecen en BF16, por lo que el checkpoint no es completamente de 4 bits.
- La versión anterior de los pesos tenía una precisión notablemente peor en vLLM; es necesario usar la revisión del 22 de diciembre de 2026.
- Requiere vLLM con soporte de `compressed-tensors` y NVFP4 (verificado en vLLM 0.35.0rc1.dev1031); no se documenta compatibilidad con otros motores de inferencia.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; son riesgos inherentes a los modelos de lenguaje y visión, pero no se documentan específicamente.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones de atribución y avisos habituales (ver LICENSE y NOTICE del repositorio).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
