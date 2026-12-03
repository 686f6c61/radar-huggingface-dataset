# tencent/WeMM-Ecom-4B-GGUF

## Resumen

WeMM-Ecom-4B-GGUF es la edición cuantizada en formato GGUF de WeMM-Ecom-4B, un modelo multimodal de tipo image-text-to-text desarrollado por WeChat Vision (Tencent) para la comprensión de contenido en el contexto del comercio electrónico de WeChat. El modelo resuelve tareas de entendimiento de producto, moderación de contenido, OCR, recuperación, grounding, razonamiento y conocimiento de producto, y mantiene además capacidades generales de visión-lenguaje comparables a modelos del mismo tamaño.

La arquitectura es un modelo denso de 4B parámetros (4.205.751.296 según los pesos en safetensors) con una ventana de contexto de 262.144 tokens, construido sobre la familia Qwen3.5 según las etiquetas del repositorio. Esta edición GGUF combina los pesos del modelo de lenguaje en cuantización Q4_K_M con un proyector multimodal en F16, lo que permite desplegarlo con llama.cpp tanto en CLI como en un servidor local compatible con la API de OpenAI.

Su relevancia actual radica en que ofrece un rendimiento específico de dominio (e-commerce) superior al de Qwen3.5-4B en 6,47 puntos de media en el conjunto de benchmarks de comercio electrónico, y 0,40 puntos en benchmarks generales, todo ello con un peso de repositorio de 3,4 GB y licencia Apache 2.0, lo que facilita su adopción en producción sin grandes requisitos de infraestructura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base Qwen3.5 |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q4_K_M (modelo de lenguaje); proyector multimodal en F16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (WeMM-Ecom-4B-GGUF.gguf y mmproj-F16.gguf) |

## Arquitectura y entrenamiento

WeMM-Ecom-4B es un modelo denso de 4B parámetros con arquitectura transformer multimodal, orientado a la comprensión conjunta de imagen y texto. La edición GGUF mantiene el proyector multimodal en F16 para preservar la calidad de la representación visual, mientras que el modelo de lenguaje se cuantiza a Q4_K_M para reducir el uso de memoria. El modelo soporta modo híbrido de razonamiento (thinking), con resultados de evaluación reportados tanto en modo instruct como en modo thinking.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona un informe técnico (arXiv:2611.30662) que documenta la familia WeMM-Ecom, incluyendo una evaluación sobre 28 benchmarks de comercio electrónico en ocho escenarios y 64 benchmarks generales en ocho categorías, con puntuaciones en escala 0-100. Para detalles de entrenamiento debe consultarse dicho informe.

## Capacidades

- Comprensión de imágenes y texto (image-text-to-text) con soporte de conversación multiturno.
- Entendimiento de producto: atributos, conocimiento de producto y razonamiento sobre catálogo.
- Moderación de contenido para entornos de comercio electrónico.
- OCR sobre imágenes de producto y documentos.
- Recuperación (retrieval) y grounding visual.
- Razonamiento multimodal y respuesta a preguntas sobre imágenes.
- Comprensión de documentos y gráficos, razonamiento STEM, comprensión espacial, conteo y grounding.
- Comprensión multi-imagen e instrucciones complejas.
- Modo de razonamiento híbrido (thinking) e instruct.
- Capacidades multilingües limitadas a chino e inglés.
- No se documenta en la información disponible soporte explícito de tool calling o function calling.

## Casos de uso

- Moderación de contenido en marketplace: el modelo puede analizar imágenes y texto de anuncios para detectar contenido no permitido, apoyándose en su entrenamiento específico en moderación de e-commerce y su ventana de 262.144 tokens para revisar lotes de publicaciones.
- Catalogación automática de producto: extracción de atributos (color, material, talla, categoría) a partir de imágenes y descripciones, usando el modo instruct para respuestas estructuradas.
- OCR de etiquetas y fichas técnicas: lectura de texto en imágenes de producto, envases y documentos para poblar bases de datos de catálogo.
- Búsqueda visual y grounding: localización de elementos en imágenes de producto y respuesta a consultas del comprador sobre regiones concretas de la imagen.
- Asistente de atención al cliente multimodal: conversaciones multiturno donde el usuario adjunta fotos de producto o capturas de pedido, con contexto largo para historiales extensos.
- Análisis de reseñas con imágenes: razonamiento sobre reseñas que incluyen fotos para clasificar quejas, verificar defectos o resumir opiniones.
- Despliegue en local con llama.cpp: servidor compatible con la API de OpenAI para integrar el modelo en pipelines internos sin depender de servicios en la nube, gracias al formato GGUF y a la licencia Apache 2.0.

## Benchmarks y rendimiento

La model card reporta comparaciones agregadas frente a Qwen3.5-4B, pero los resultados detallados se presentan únicamente como imágenes en el repositorio (tablas de e-commerce y generales en modo instruct y thinking), no como cifras textuales. Los datos agregados disponibles son:

| Comparación | Diferencia media frente a Qwen3.5-4B |
|---|---|
| Benchmarks de comercio electrónico (28 benchmarks, 8 escenarios) | +6,47 puntos |
| Benchmarks generales (64 benchmarks, 8 categorías) | +0,40 puntos |

No se han publicado en la información disponible los valores absolutos por benchmark (MMLU, HumanEval, GSM8K u otros) en formato textual; deben consultarse las tablas gráficas del repositorio o el informe técnico arXiv:2611.30662.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 3,4 GB; con Q4_K_M para el modelo de lenguaje y proyector F16, la inferencia cabe holgadamente en GPUs de consumo con 8 GB o más, y en CPU con suficiente RAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090); en centros de datos, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, gracias a la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (compilación con `-DGGML_CUDA=ON` para NVIDIA, build CPU con `-ngl 0` y `--no-mmproj-offload`, o backends Metal/Vulkan), con `llama-cli` para línea de comandos y `llama-server` para servidor compatible con OpenAI. Se requiere la revisión `a8f8294c45076538f4509754e4c79fc51a1a486b` de llama.cpp según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-4B-GGUF | 4,2B (denso) | 262.144 | Multimodal e-commerce | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B | 4B (denso) | No disponible | Multimodal general | No disponible | No disponible |
| WeMM-Ecom-2B-GGUF | 2B (denso) | No disponible | Multimodal e-commerce | Apache 2.0 | GGUF en Hugging Face |
| WeMM-Ecom-9B-GGUF | 9B (denso) | No disponible | Multimodal e-commerce | Apache 2.0 | GGUF en Hugging Face |

La model card sitúa a WeMM-Ecom-4B por delante de Qwen3.5-4B tanto en benchmarks de e-commerce (+6,47) como generales (+0,40). Para el resto de alternativas de la familia (0.8B, 2B, 9B, 35B-A3B) no se detallan en la información disponible sus parámetros de contexto ni resultados comparativos individuales.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Dominio: el ajuste está orientado a comercio electrónico; en tareas generales la ventaja frente a Qwen3.5-4B es marginal (+0,40 puntos), por lo que no debe asumirse una superioridad amplia fuera de dominio.
- Alucinación: no se documentan medidas específicas de mitigación en la información disponible; como todo modelo generativo, puede producir atributos o descripciones incorrectas de producto.
- Sesgos: no se detallan sesgos conocidos en la model card proporcionada.
- Contexto: aunque la ventana es de 262.144 tokens, el rendimiento efectivo en contextos muy largos no está cuantificado en la información disponible.
- Cuantización: la edición GGUF usa Q4_K_M, lo que puede introducir una degradación de calidad frente al checkpoint BF16; los benchmarks reportados corresponden al modelo BF16, no a esta cuantización.
- Dependencia de versión: requiere una revisión concreta de llama.cpp; versiones distintas pueden no cargar correctamente el proyector multimodal.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse el fichero LICENSE del repositorio y las condiciones de los datos de entrenamiento no documentadas aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-4B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-4B
- Versión FP8: https://huggingface.co/tencent/WeMM-Ecom-4B-FP8
- Versión GPTQ: https://huggingface.co/tencent/WeMM-Ecom-4B-GPTQ
- GGUF 0.8B: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GGUF
- GGUF 2B: https://huggingface.co/tencent/WeMM-Ecom-2B-GGUF
- GGUF 9B: https://huggingface.co/tencent/WeMM-Ecom-9B-GGUF
- GGUF 35B-A3B: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GGUF
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guía de compilación de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
