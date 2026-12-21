# Xylolabs/LingSante-3.1-air-VL-NVFP4

## Resumen

LingSante-3.1-air-VL-NVFP4 es una cuantización en NVFP4 (formato FP4 de 4 bits con escalado por grupo) del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por Xylolabs. El modelo base es un transformer de tipo MoE (mixture of experts) con arquitectura `bailing_moe_v3_vl` que acepta entradas de imagen y texto y produce texto, por lo que su pipeline es `image-text-to-text`. La cuantización reduce los pesos a 76,08 GB repartidos en 16 shards, lo que facilita su despliegue en GPUs con soporte nativo de FP4.

La relevancia de esta ficha radica en que se trata de una cuantización de precisión muy baja (4 bits) orientada a servidores Blackwell o equivalentes con aceleración FP4, manteniendo los módulos críticos (encoder de visión, capas densas 0-1, atención, expertos compartidos, routers, embeddings y `lm_head`) en BF16 para preservar la calidad. El autor publica métricas de divergencia KL frente al checkpoint original en BF16, lo que permite evaluar la pérdida de precisión de forma cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (transformer MoE multimodal, vision-language) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, FP4 grupo-16; W4A16 y W4A4 en expertos MoE; resto en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, 76,08 GB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `bailing_moe_v3_vl`, un transformer de mezcla de expertos con capacidad multimodal (visión y texto). En esta versión cuantizada, los expertos enrutados de las capas 2 a 41 se almacenan en FP4 con agrupación de 16 elementos, tanto para pesos (W4) como para activaciones (A4 o A16). Las capas densas 0 y 1, el encoder de visión, la atención, los expertos compartidos, los routers, los embeddings y la cabeza de salida (`lm_head`) permanecen en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta cuantización remite a la del modelo original sin detallarlo. El proceso de cuantización emplea `compressed-tensors` con el esquema `nvfp4-pack-quantized`, y el autor compara su resultado con una cuantización RTN (round-to-nearest) del mismo tamaño para demostrar la mejora de calidad.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) y por texto puro.
- Razonamiento multimodal: descripción de imágenes, respuesta a preguntas visuales y diálogo sobre contenido gráfico.
- Arquitectura MoE con enrutamiento de expertos, lo que permite activar solo una fracción de parámetros por token (aunque el número exacto de parámetros activos no está disponible).
- Capacidad conversacional multi-turno (tag `conversational`).
- Soporte de cuantización NVFP4 para inferencia acelerada en hardware compatible.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión de vídeo, audio ni modo de razonamiento extendido.

## Casos de uso

- **Atención al cliente multimodal**: el modelo puede gestionar conversaciones en las que el usuario adjunta capturas de pantalla, facturas o fotografías de productos, respondiendo con texto. La cuantización NVFP4 reduce el coste de servir el modelo en GPUs con soporte FP4.
- **Extracción de información de documentos escaneados**: procesar imágenes de formularios, tickets o contratos y devolver campos estructurados en texto, aprovechando la entrada image-text-to-text.
- **Descripción automática de imágenes en catálogos**: generar descripciones y etiquetas para productos a partir de fotografías, integrable en pipelines de e-commerce.
- **Asistente de accesibilidad**: convertir imágenes en descripciones textuales para usuarios con discapacidad visual, desplegado en servidores con vLLM.
- **Moderación de contenido visual**: clasificar y describir imágenes subidas por usuarios para detectar contenido inapropiado, usando el modelo como primer filtro.
- **Investigación en cuantización de modelos MoE**: servir como referencia reproducible para estudiar el impacto de NVFP4 en modelos de mezcla de expertos, dado que el autor publica métricas KL y top-1 frente al BF16.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al checkpoint BF16 (posiciones 256..510) en WikiText-2, Chat y textos held-out:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 76,08 GB | 0,072730 | 91,38 % | 0,023648 | 95,23 % | 0,035247 | 93,47 % | 0,043875 | 7/7 |
| Xylolabs NVFP4 (W4A4) | 76,08 GB | 0,136103 | 88,28 % | 0,041655 | 93,42 % | 0,065250 | 90,42 % | 0,081002 | 7/7 |
| RTN NVFP4 mismo tamano (W4A16) | 76,08 GB | 0,086580 | 90,92 % | 0,030016 | 94,08 % | 0,045153 | 91,75 % | 0,053916 | - |
| RTN NVFP4 mismo tamano (W4A4) | 76,08 GB | 0,147897 | 87,73 % | 0,047137 | 92,84 % | 0,075950 | 89,33 % | 0,090328 | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 76,08 GB en pesos, por lo que la inferencia requiere al menos ~80 GB de VRAM para cargar los pesos, más overhead de activaciones y KV cache.
- **GPU recomendadas**: GPUs con soporte nativo de FP4 (arquitectura Blackwell, como B100/B200 o RTX 50xx) para aprovechar la aceleración; también puede ejecutarse en A100/H100 con kernels de dequantización, aunque sin la ventaja de rendimiento FP4.
- **Consumer GPU**: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en 48 GB; requiere al menos una GPU de 80 GB o reparto multi-GPU.
- **Despliegue**: el autor indica `vllm serve Xylolabs/LingSante-3.1-air-VL-NVFP4 --trust-remote-code` como método recomendado. No se documentan opciones con llama.cpp u Ollama (el formato NVFP4 no es compatible con GGUF).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL-NVFP4 (este) | no disponible | no disponible | NVFP4 safetensors | MIT | Cuantizado 4 bits, 76,08 GB |
| inclusionAI/LingSante-3.1-air-VL (BF16) | no disponible | no disponible | safetensors BF16 | MIT | Modelo base sin cuantizar |
| RTN NVFP4 mismo tamano | no disponible | no disponible | NVFP4 | MIT | Cuantización de referencia, peor KL |

No se dispone de datos suficientes para comparar con otros modelos multimodales de la misma categoría (por ejemplo, Qwen-VL o LLaVA) en parámetros, contexto o benchmarks.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión medible: la variante W4A4 tiene un KL medio de 0,081 frente a 0,044 de W4A16, por lo que W4A16 es preferible cuando la calidad prima sobre el rendimiento.
- El modelo requiere hardware con soporte FP4 para obtener ventajas de rendimiento; en GPUs sin esa capacidad el coste de dequantización puede anular el ahorro de memoria.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento en dominios específicos.
- Riesgo de alucinación inherente a modelos generativos; no hay evaluación publicada de fidelidad factual.
- La licencia MIT permite uso comercial, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base por si hubiera restricciones adicionales.
- El modelo usa `custom_code` y requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código no auditado del repositorio.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-air-VL-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Revisión upstream: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL/tree/1f398c937d6069994a156689636832c47d8c09be
- Guía de ejecución: https://modelzoo.xylolabs.com/m/lingsante-3.1-air-vl-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
