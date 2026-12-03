# tencent/WeMM-Ecom-2B-GGUF

## Resumen

WeMM-Ecom-2B-GGUF es la edición cuantizada en formato GGUF de WeMM-Ecom-2B, un modelo multimodal (image-text-to-text) desarrollado por WeChat Vision, la división de visión por computador de Tencent. Está diseñado específicamente para la comprensión de contenido en el contexto del comercio electrónico de WeChat, aunque mantiene capacidades generales de visión y lenguaje comparables a modelos del mismo tamaño. La familia WeMM-Ecom se presenta como un conjunto de modelos que cubre desde 0,8B hasta 35B-A3B (MoE), y esta variante de 2B es la versión densa intermedia.

El modelo parte de una arquitectura densa de 1.881.825.088 parámetros (aproximadamente 1,88B) con una ventana de contexto de 262.144 tokens, lo que lo sitúa en la gama de modelos pequeños con contexto muy largo. La edición GGUF combina pesos del modelo de lenguaje cuantizados en Q4_K_M con un proyector multimodal en F16, lo que permite desplegarlo con llama.cpp tanto en CLI como en un servidor local compatible con la API de OpenAI.

Su relevancia actual radica en dos factores: por un lado, ofrece un rendimiento en benchmarks de comercio electrónico que supera a Qwen3.5-2B en 10,59 puntos y a LFM3-VL-2B en 6,16 puntos (según la model card); por otro, su formato GGUF y su licencia Apache 2.0 lo hacen accesible para despliegues en hardware de consumo y para integraciones comerciales sin restricciones de licencia propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base Qwen3.5 |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) + F16 (proyector multimodal) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base tambien disponible en BF16, FP8 y GPTQ |
| Tamano del repo | 2,0 GB |
| Pipeline | image-text-to-text |
| Libreria | llama.cpp |
| Fecha de creacion | 2026-11-23 |
| Ultima actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

WeMM-Ecom-2B es un modelo denso de 2B parámetros construido sobre la base Qwen3.5 (según el tag `qwen3_5`), con un proyector multimodal que conecta la torre de visión con el modelo de lenguaje. La edición GGUF mantiene el proyector en F16 para preservar la calidad de la alineación visión-lenguaje, mientras que el modelo de lenguaje se cuantiza a Q4_K_M para reducir el uso de memoria. El modelo soporta "hybrid thinking", es decir, modos de instrucción directa y de razonamiento extendido (thinking mode), tal como se refleja en las tablas de evaluación de la model card (Instruct Mode y Thinking Mode).

Los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO y las innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) no están disponibles en la información proporcionada. La model card remite al informe técnico (arXiv:2611.30662) para esos detalles. La evaluación publicada cubre 28 benchmarks de comercio electrónico en ocho escenarios y 64 benchmarks generales en ocho categorías, con puntuaciones en escala 0-100.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes y texto conjuntamente para responder preguntas, describir productos y razonar sobre contenido visual.
- Comprensión de comercio electrónico: atributos de producto, moderación de contenido, OCR, retrieval, grounding, razonamiento sobre productos y conocimiento de catálogo.
- Modo de pensamiento híbrido (hybrid thinking): permite alternar entre respuestas directas (instruct) y razonamiento extendido (thinking).
- Capacidades generales de visión: VQA general, comprensión de documentos y gráficos, razonamiento STEM, comprensión espacial, grounding y conteo, comprensión multi-imagen e instrucciones seguidas.
- Soporte multilingüe limitado a chino e inglés.
- Despliegue con llama.cpp: inferencia por línea de comandos (`llama-cli`) y servidor local compatible con la API de OpenAI (`llama-server`).
- Procesamiento de imágenes y vídeo (la model card menciona rutas locales de imagen y vídeo en los ejemplos de uso).
- No se dispone de información sobre soporte de tool calling o function calling en la documentación proporcionada.

## Casos de uso

- Moderación de contenido en marketplaces: el modelo puede analizar imágenes de productos y texto asociado para detectar contenido inapropiado, falsificaciones o descripciones engañosas, aprovechando sus benchmarks específicos de moderación y su contexto de 262.144 tokens para revisar lotes de publicaciones.
- Extracción de atributos de producto: a partir de fotos de producto, el modelo identifica categoría, color, material, talla y otras características, lo que permite generar fichas de catálogo automáticamente en flujos de onboarding de vendedores.
- OCR y digitalización de etiquetas: lee texto en imágenes de envases, etiquetas y documentos de envío, útil para logística y verificación de inventario en almacenes.
- Búsqueda visual y retrieval: genera representaciones o descripciones de imágenes de producto para motores de búsqueda visual dentro de la plataforma, mejorando la relevancia de resultados.
- Asistencia al vendedor: un chatbot multimodal que responde preguntas sobre productos a partir de imágenes y fichas, con contexto largo para mantener conversaciones multi-turno con historial extenso.
- Verificación de anuncios y grounding: comprueba que la imagen de un anuncio coincide con la descripción textual y señala discrepancias (grounding y razonamiento sobre productos).
- Análisis de reseñas con imágenes: procesa reseñas de clientes que incluyen fotos para detectar problemas de calidad o devoluciones, clasificando incidencias automáticamente.
- Despliegue en edge o hardware de consumo: al ser un GGUF Q4_K_M de ~2 GB, puede ejecutarse en portátiles o estaciones de trabajo sin GPU dedicada de gama alta, lo que facilita prototipos y demos locales.

## Benchmarks y rendimiento

La model card proporciona comparaciones agregadas contra Qwen3.5-2B y LFM3-VL-2B, pero los valores numéricos completos están en imágenes (tablas) no incluidas en el texto extraído. Los datos agregados disponibles son:

| Benchmark (agregado) | WeMM-Ecom-2B vs Qwen3.5-2B | WeMM-Ecom-2B vs LFM3-VL-2B |
|---|---|---|
| Media en benchmarks de comercio electrónico | +10,59 puntos | +6,16 puntos |
| Media en benchmarks generales | +4,45 puntos | +2,43 puntos |

No se han publicado en la información disponible los valores absolutos por benchmark individual (MMLU, HumanEval, GSM8K, etc.) ni las puntuaciones concretas de los 28 benchmarks de e-commerce y 64 generales, que aparecen únicamente como imágenes en la model card. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M del modelo de lenguaje ocupa aproximadamente 2 GB en disco; el proyector F16 añade un tamaño adicional no especificado. La VRAM necesaria para inferencia completa (modelo + proyector + KV cache) no está indicada en la información disponible; para contexto de 262.144 tokens el KV cache puede ser considerable.
- GPU recomendadas: no especificadas en la model card. Por el tamaño del modelo (2B en Q4_K_M), es plausible su ejecución en GPUs de consumo, pero no se confirma con datos del autor.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño reducido del GGUF sugiere que podría caber en GPUs con 4-8 GB de VRAM, pero es una estimación no verificada.
- Opciones de despliegue: llama.cpp (compilación con CUDA, CPU, Metal, Vulkan u otros backends), con `llama-cli` y `llama-server` (servidor compatible con OpenAI). Se requiere la revisión concreta `a8f8294c45076538f4509754e4c79fc51a1a486b` de llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento relativo |
|---|---|---|---|---|---|
| WeMM-Ecom-2B-GGUF | ~1,88B (denso) | 262.144 | Apache 2.0 | GGUF (Q4_K_M + F16 proyector) | Referencia |
| Qwen3.5-2B | ~2B (según nombre) | No disponible | No disponible | No disponible | Inferior en e-commerce (-10,59) y general (-4,45) según model card |
| LFM3-VL-2B | ~2B (según nombre) | No disponible | No disponible | No disponible | Inferior en e-commerce (-6,16) y general (-2,43) según model card |

La comparativa se limita a los dos modelos citados por el autor en la model card; no se dispone de datos de contexto, licencia ni formato de pesos de los competidores en la información proporcionada. La familia WeMM-Ecom incluye además variantes de 0,8B, 4B, 9B y 35B-A3B (MoE), todas con edición GGUF.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Sesgos: no se documentan sesgos específicos en la información disponible; al estar entrenado para comercio electrónico de WeChat, puede reflejar sesgos del catálogo y de las políticas de moderación de esa plataforma.
- Alucinación: no se proporcionan métricas de fiabilidad ni tasas de alucinación; como modelo de 2B, es esperable una mayor propensión a errores que modelos mayores, aunque no se confirma con datos.
- Contexto: aunque la ventana es de 262.144 tokens, el uso práctico de contextos muy largos puede verse limitado por la memoria disponible y por la degradación de calidad no documentada.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo base.
- Dependencia de versión: requiere una revisión concreta de llama.cpp (`a8f8294c45076538f4509754e4c79fc51a1a486b`); otras versiones pueden no ser compatibles.
- Cuantización: el Q4_K_M introduce pérdida de precisión respecto al BF16; no se documenta la degradación exacta en benchmarks.
- Soporte de tool calling y agentes: no confirmado en la documentación disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-2B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-2B
- Variante FP8: https://huggingface.co/tencent/WeMM-Ecom-2B-FP8
- Variante GPTQ: https://huggingface.co/tencent/WeMM-Ecom-2B-GPTQ
- GGUF 0.8B: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GGUF
- GGUF 4B: https://huggingface.co/tencent/WeMM-Ecom-4B-GGUF
- GGUF 9B: https://huggingface.co/tencent/WeMM-Ecom-9B-GGUF
- GGUF 35B-A3B: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GGUF
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- llama.cpp: https://github.com/ggml-org/llama.cpp
