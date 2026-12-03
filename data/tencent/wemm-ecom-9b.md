# tencent/WeMM-Ecom-9B

## Resumen

WeMM-Ecom-9B es un modelo multimodal denso de 9B parámetros desarrollado por WeChat Vision (Tencent) dentro de la familia WeMM-Ecom, orientada a la comprensión de contenido para comercio electrónico. Se construye como un fine-tuning del modelo base Qwen/Qwen3.5-9B y está especializado en entender productos, imágenes de catálogo, texto embebido en imágenes (OCR) y contenido de vídeo, manteniendo al mismo tiempo capacidades generales de visión-lenguaje.

El modelo resuelve el problema de la comprensión multimodal específica de dominio en entornos de e-commerce: atributos de producto, moderación de contenido, recuperación visual, grounding de objetos y razonamiento sobre imágenes de producto. Frente a modelos generalistas del mismo tamaño, la model card reporta una mejora media de 5,19 puntos sobre Qwen3.5-9B y de 10,28 puntos sobre Valley3-8B en el conjunto de benchmarks de e-commerce.

Es relevante porque ofrece una ventana de contexto de 262.144 tokens, soporte de modo híbrido de razonamiento (instruct y thinking), entradas de texto, imagen, multi-imagen y vídeo, y despliegue flexible en BF16, FP8, GPTQ y GGUF bajo licencia Apache 2.0. Todo ello lo sitúa como una opción práctica para pipelines de producción en plataformas de comercio electrónico sin renunciar a capacidades generales de VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, FP8, GPTQ, GGUF |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); variantes FP8, GPTQ y GGUF publicadas por separado |

## Arquitectura y entrenamiento

WeMM-Ecom-9B es un modelo denso de 9B parámetros construido sobre Qwen/Qwen3.5-9B, al que se le incorpora la capacidad de procesar entradas multimodales (texto, imagen, multi-imagen y vídeo) mediante un pipeline `image-text-to-text`. El modelo soporta un modo híbrido de razonamiento que alterna entre respuestas directas (instruct) y cadenas de pensamiento explícitas (thinking), con ajustes de muestreo recomendados distintos para cada modo y tipo de tarea.

La model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset, aunque sí indica que la evaluación se realizó sobre 28 benchmarks de e-commerce agrupados en ocho escenarios (atributos de producto, moderación, OCR, retrieval, grounding, razonamiento, benchmarks públicos de e-commerce y conocimiento de producto) y 64 benchmarks generales en ocho categorías. No se especifica en la información disponible si se emplearon técnicas de RLHF o DPO durante el ajuste.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y vídeo.
- Comprensión fina de productos de e-commerce: atributos, categorías, materiales y especificaciones.
- OCR y comprensión de texto embebido en imágenes de producto.
- Recuperación visual (retrieval) y grounding de objetos en imágenes.
- Moderación de contenido visual y textual.
- Razonamiento multi-paso con modo thinking híbrido.
- Comprensión de documentos y gráficos, razonamiento STEM y tareas espaciales (capacidades generales).
- Entrada de múltiples imágenes en una misma consulta.
- Soporte de vídeo como entrada.
- Capacidades multilingües limitadas a chino e inglés.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags del repositorio).

## Casos de uso

- Catalogación automática de productos: el modelo puede extraer atributos (color, material, talla, categoría) a partir de imágenes de producto y texto asociado, aprovechando su especialización en benchmarks de atributos de producto.
- Moderación de listados en marketplace: análisis de imágenes y descripciones para detectar contenido no permitido, apoyándose en los benchmarks de moderación incluidos en su suite de evaluación.
- Búsqueda visual y retrieval: generación de representaciones y descripciones para motores de búsqueda por imagen en catálogos, usando las capacidades de grounding y retrieval evaluadas en el modelo.
- Extracción de texto en imágenes (OCR) para fichas de producto, etiquetas y embalajes, con la ventaja de un contexto de 262.144 tokens que permite procesar lotes grandes de imágenes en una sola sesión.
- Asistencia conversacional al comprador: conversaciones multi-turno con contexto largo sobre productos, comparativas y recomendaciones, en chino o inglés.
- Análisis de vídeo de producto: comprensión de vídeos demostrativos o unboxings para generar descripciones, resúmenes o etiquetas automáticas.
- Automatización de atención al cliente en e-commerce: integración vía endpoint compatible con OpenAI para desplegar el modelo en un servicio de chat con soporte de imágenes enviadas por el usuario.
- Generación de contenido para fichas de producto: redacción de descripciones y respuestas a preguntas frecuentes a partir de imágenes y especificaciones.

## Benchmarks y rendimiento

La model card reporta resultados agregados, pero los valores numéricos completos están en imágenes (`assets/ecommerce-benchmarks.png`, `assets/general-benchmarks.png`) no incluidas en la información proporcionada. Los datos textuales disponibles son:

| Benchmark | WeMM-Ecom-9B vs. Qwen3.5-9B | WeMM-Ecom-9B vs. Valley3-8B |
|---|---|---|
| Media en benchmarks de e-commerce (28 benchmarks, 8 escenarios) | +5,19 puntos | +10,28 puntos |
| Media en benchmarks generales (64 benchmarks, 8 categorías) | +0,83 puntos | +13,02 puntos |

No se han publicado en la información disponible los valores absolutos por benchmark (MMLU, HumanEval, GSM8K u otros). La model card menciona que la familia WeMM-Ecom incluye un modelo 35B-A3B que supera a modelos abiertos de cientos de miles de millones de parámetros, pero no se aportan cifras concretas en el texto disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para inferencia cómoda.
- VRAM estimada en FP8: alrededor de 9-10 GB para pesos, viable en GPUs de 16 GB o superiores.
- VRAM estimada en GPTQ (4 bits): aproximadamente 5-6 GB para pesos, apta para GPUs consumer de 8-12 GB.
- VRAM estimada en GGUF (según cuantización): desde ~5 GB (Q4) hasta ~10 GB (Q8).
- GPUs recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para BF16 en single-GPU; RTX 3090/4080 para FP8 o GPTQ.
- Cabe en GPU consumer: sí, en RTX 4090 en BF16, y en GPUs de 8-12 GB con cuantización GPTQ o GGUF.
- Opciones de despliegue: Transformers (>=5.2.0), endpoints compatibles con OpenAI, y variantes GGUF para llama.cpp/Ollama; la model card menciona opciones de serving compatibles con OpenAI pero no detalla vLLM o TGI explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-9B | 9,4B (denso) | 262.144 tokens | E-commerce multimodal + general | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3.5-9B (base) | 9B (denso) | No disponible en la información | Generalista multimodal | No disponible en la información | Hugging Face |
| Valley3-8B | 8B (denso) | No disponible en la información | Generalista multimodal | No disponible en la información | No disponible en la información |
| WeMM-Ecom-35B-A3B | 35B totales / 3B activos (MoE) | No disponible en la información | E-commerce multimodal + general | Apache 2.0 | Hugging Face, ModelScope |

Según la model card, WeMM-Ecom-9B supera a Qwen3.5-9B y Valley3-8B tanto en benchmarks de e-commerce como en generales, con mejoras medias de +5,19 y +10,28 puntos (e-commerce) y +0,83 y +13,02 puntos (general), respectivamente. No se dispone de cifras absolutas por benchmark para una comparación más granular.

## Limitaciones y advertencias

- Idiomas soportados limitados a chino e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en descripciones de producto o atributos no visibles en la imagen.
- La especialización en e-commerce puede introducir sesgos hacia vocabulario, categorías y convenciones del mercado chino (WeChat E-Commerce).
- No se documentan en la información disponible los datos de entrenamiento, por lo que no es posible evaluar sesgos de composición del dataset.
- El modo thinking puede incrementar la latencia y el consumo de tokens; la model card recomienda ajustes de muestreo distintos por modo y tarea.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar el archivo LICENSE del repositorio por si incluye condiciones adicionales.
- El contexto de 262.144 tokens es amplio, pero el coste de memoria de la caché KV en BF16 puede ser elevado en despliegues con muchas imágenes o vídeos.
- No se han publicado en la información disponible resultados de benchmarks absolutos por tarea, lo que dificulta la comparación fina con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-9B
- Colección WeMM-Ecom en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Variante FP8: https://huggingface.co/tencent/WeMM-Ecom-9B-FP8
- Variante GPTQ: https://huggingface.co/tencent/WeMM-Ecom-9B-GPTQ
- Variante GGUF: https://huggingface.co/tencent/WeMM-Ecom-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelos de la familia: [0.8B](https://huggingface.co/tencent/WeMM-Ecom-0.8B), [2B](https://huggingface.co/tencent/WeMM-Ecom-2B), [4B](https://huggingface.co/tencent/WeMM-Ecom-4B), [35B-A3B](https://huggingface.co/tencent/WeMM-Ecom-35B-A3B)
- Licencia: https://huggingface.co/tencent/WeMM-Ecom-9B/blob/main/LICENSE
