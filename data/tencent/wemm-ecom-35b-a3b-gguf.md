# tencent/WeMM-Ecom-35B-A3B-GGUF

## Resumen

WeMM-Ecom-35B-A3B-GGUF es la edición cuantizada en formato GGUF del modelo multimodal WeMM-Ecom-35B-A3B, desarrollado por WeChat Vision (Tencent) para la comprensión de contenido en el ámbito del comercio electrónico de WeChat. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 34.660.610.688 parámetros totales y aproximadamente 3.000 millones de parámetros activos, lo que permite un coste de inferencia propio de un modelo de 3B pese a contar con la capacidad de uno de 35B.

El modelo combina pesos del modelo de lenguaje en cuantización Q4_K_M con un proyector multimodal en F16, empaquetados para su despliegue con llama.cpp. Soporta modo de razonamiento híbrido (instruct y thinking) y una ventana de contexto de 262.144 tokens, lo que lo hace adecuado para tareas de atención al cliente, catalogación de producto y análisis de documentos extensos.

Su relevancia actual reside en que, según la model card, supera a modelos abiertos de cientos de miles de millones de parámetros en benchmarks de comercio electrónico, manteniendo a la vez capacidades generales comparables a modelos de su tamaño. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia qwen3_5_moe) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | Aproximadamente 3.000 millones (MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) + F16 (proyector multimodal) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) multimodal, identificada en las etiquetas como `qwen3_5_moe`, con 35B parámetros totales y unos 3B activos por token. La parte de lenguaje se distribuye en GGUF con cuantización Q4_K_M, mientras que el proyector multimodal se mantiene en F16 para preservar la calidad de la alineación visión-texto. El modelo base completo está disponible en BF16, FP8 y GPTQ.

Según la model card, el entrenamiento se orienta a la comprensión de contenido de comercio electrónico (atributos de producto, moderación, OCR, recuperación, grounding, razonamiento y conocimiento de producto) y se evalúa sobre 28 benchmarks de e-commerce en ocho escenarios y 64 benchmarks generales en ocho categorías. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo soporta razonamiento híbrido, con modos instruct y thinking.

## Capacidades

- Comprensión de imagen y texto (pipeline image-text-to-text) para contenido de producto.
- Generación de texto conversacional multi-turno.
- Razonamiento en modo thinking (híbrido) e instrucciones directas en modo instruct.
- OCR y extracción de atributos de producto a partir de imágenes.
- Grounding visual y recuperación de información en catálogos.
- Moderación de contenido de comercio electrónico.
- Comprensión de documentos, gráficos y razonamiento STEM en benchmarks generales.
- Comprensión multi-imagen, conteo y seguimiento de instrucciones.
- Capacidades multilingües limitadas a chino e inglés.
- No se especifica en la información disponible soporte explícito de tool calling o function calling.

## Casos de uso

- Catalogación automática de producto: el modelo puede procesar imágenes de producto y extraer atributos (color, material, talla, categoría) para poblar fichas de catálogo, aprovechando su entrenamiento específico en atributos de producto.
- Moderación de listados de e-commerce: análisis de imágenes y texto de anuncios para detectar contenido prohibido o engañoso, usando los benchmarks de moderación del modelo.
- Atención al cliente multimodal: gestión de conversaciones multi-turno con contexto de 262.144 tokens, permitiendo adjuntar capturas de pedidos o imágenes de producto durante la conversación.
- OCR y digitalización de documentación comercial: extracción de texto de facturas, etiquetas y albaranes en chino e inglés.
- Búsqueda visual y grounding en catálogo: localización de productos en imágenes y respuesta a consultas del tipo "encuentra este artículo", gracias a las capacidades de grounding y recuperación.
- Análisis de reseñas con imágenes: interpretación conjunta de opiniones textuales y fotos de clientes para detectar problemas de calidad o devoluciones.
- Asistente de razonamiento sobre documentación: uso del modo thinking para tareas de análisis multi-paso sobre documentos y gráficos extensos.

## Benchmarks y rendimiento

La model card indica que WeMM-Ecom-35B-A3B (checkpoint BF16) supera a modelos comparables, pero los resultados numéricos completos se presentan únicamente en imágenes (tablas en `assets/`) y no en texto extraíble. Los datos textuales disponibles son las diferencias medias:

| Comparación | Diferencia media (puntos, escala 0-100) | Ámbito |
|---|---|---|
| vs. Qwen3.5-35B-A3B | +3,92 | E-commerce |
| vs. Qwen3.6-35B-A3B | +3,36 | E-commerce |
| vs. MiniCPM-V-4.7-35B-A3B | +8,22 | E-commerce |
| vs. Qwen3.5-35B-A3B | +0,17 | General |
| vs. MiniCPM-V-4.7-35B-A3B | +5,60 | General |
| vs. Valley3-32B | +9,13 | General |

Los resultados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) no están disponibles en formato textual en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,1 GB; con Q4_K_M del modelo de lenguaje y proyector F16, se necesita aproximadamente 22-24 GB de VRAM para cargar el modelo completo en GPU.
- GPU recomendadas: A100 40GB/80GB, H100, RTX 4090 (24 GB, ajustado), RTX A6000 (48 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con Q4_K_M, aunque con margen limitado para contexto largo.
- Opciones de despliegue: llama.cpp (revisión concreta `a8f8294c45076538f4509754e4c79fc51a1a486b`), con `llama-cli` y `llama-server` compatible con API OpenAI. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| WeMM-Ecom-35B-A3B | 35B totales / ~3B activos | 262.144 | Apache 2.0 | BF16, FP8, GPTQ, GGUF | Referencia |
| Qwen3.5-35B-A3B | 35B / ~3B activos | no disponible | no disponible | no disponible | -3,92 pts e-commerce, -0,17 pts general |
| Qwen3.6-35B-A3B | 35B / ~3B activos | no disponible | no disponible | no disponible | -3,36 pts e-commerce |
| MiniCPM-V-4.7-35B-A3B | 35B / ~3B activos | no disponible | no disponible | no disponible | -8,22 pts e-commerce, -5,60 pts general |
| Valley3-32B | 32B | no disponible | no disponible | no disponible | -9,13 pts general |

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en extracción de atributos de producto y OCR.
- La cuantización Q4_K_M puede degradar ligeramente la precisión respecto al checkpoint BF16; los benchmarks publicados corresponden al BF16.
- El modelo está especializado en comercio electrónico; puede mostrar sesgos hacia dominios de producto y vocabulario de WeChat.
- No se documentan en la información disponible sesgos específicos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones de los datos de entrenamiento.
- Requiere una revisión concreta de llama.cpp; versiones distintas pueden no cargar correctamente el proyector multimodal.
- El contexto de 262.144 tokens en Q4_K_M sobre GPU de 24 GB es inviable en la práctica; requiere hardware de mayor capacidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B
- Versión FP8: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-FP8
- Versión GPTQ: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GPTQ
- Colección Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Familia GGUF 0.8B: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GGUF
- Familia GGUF 2B: https://huggingface.co/tencent/WeMM-Ecom-2B-GGUF
- Familia GGUF 4B: https://huggingface.co/tencent/WeMM-Ecom-4B-GGUF
- Familia GGUF 9B: https://huggingface.co/tencent/WeMM-Ecom-9B-GGUF
