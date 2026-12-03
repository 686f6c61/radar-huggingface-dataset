# tencent/WeMM-Ecom-0.8B

## Resumen

WeMM-Ecom-0.8B es un modelo multimodal denso de 0,8 mil millones de parámetros desarrollado por WeChat Vision (Tencent) como el miembro más pequeño de la familia WeMM-Ecom, orientada a la comprensión de contenido en el ámbito del comercio electrónico de WeChat. Se construye mediante ajuste fino supervisado sobre el modelo base Qwen/Qwen3.5-0.8B y resuelve la necesidad de procesar de forma conjunta texto, imágenes, múltiples imágenes y vídeo en tareas propias de un marketplace: atributos de producto, moderación de contenido, OCR, recuperación, grounding y razonamiento sobre productos.

El modelo combina una comprensión de e-commerce de grano fino con capacidades visuales y de razonamiento de propósito general, e incorpora un modo de pensamiento híbrido (instruct y thinking). Su ventana de contexto alcanza los 262.144 tokens, lo que permite manejar catálogos extensos, conversaciones multi-turno largas o secuencias de vídeo sin truncar la información.

Es relevante ahora porque ofrece, en un tamaño de 0,8B, un rendimiento en benchmarks de e-commerce que supera a modelos comparables de su categoría (según el autor, +16,43 puntos frente a Qwen3.5-0.8B y +13,03 frente a MiniCPM-V-4.7-1B en la media de la suite de e-commerce), con licencia Apache 2.0 y despliegue flexible en BF16, FP8, GPTQ y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (base Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, FP8, GPTQ, GGUF |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); variantes FP8, GPTQ y GGUF publicadas por separado |

## Arquitectura y entrenamiento

WeMM-Ecom-0.8B es un modelo denso de 0,8B parámetros con arquitectura transformer multimodal, construido a partir del modelo base Qwen/Qwen3.5-0.8B mediante ajuste fino. El pipeline declarado es image-text-to-text, lo que significa que acepta entradas de texto e imagen (incluidas múltiples imágenes y vídeo) y genera texto. El checkpoint principal se distribuye en Safetensors en BF16, con variantes cuantizadas en FP8, GPTQ y GGUF.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El autor sí especifica que el modelo se evalúa sobre 28 benchmarks de e-commerce distribuidos en ocho escenarios (atributos de producto, moderación, OCR, recuperación, grounding, razonamiento, benchmarks públicos de e-commerce y conocimiento de producto) y sobre 64 benchmarks generales en ocho categorías. La innovación técnica destacable es el soporte de modo de pensamiento híbrido (instruct y thinking) con ventana de contexto de 262.144 tokens.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes, múltiples imágenes y vídeo.
- Comprensión de e-commerce de grano fino: atributos de producto, moderación de contenido, OCR, recuperación, grounding y razonamiento sobre productos.
- Modo de pensamiento híbrido: modo instruct (respuesta directa) y modo thinking (razonamiento explícito).
- Capacidades generales de VQA, comprensión de documentos y gráficos, razonamiento STEM, comprensión espacial, grounding y conteo, comprensión multi-imagen, seguimiento de instrucciones y tareas centradas en texto.
- Soporte multilingüe limitado a chino e inglés.
- Compatibilidad con endpoints OpenAI a través de las opciones de serving indicadas por el autor.
- No se especifica en la información disponible soporte de tool calling o function calling.
- No se especifica en la información disponible soporte explícito de agentes o multi-step reasoning más allá del modo thinking.

## Casos de uso

- Moderación de contenido en marketplace: el modelo puede analizar imágenes y texto de anuncios para detectar productos prohibidos o contenido inapropiado, aprovechando sus benchmarks específicos de moderación y su ventana de 262.144 tokens para procesar lotes de publicaciones.
- Extracción de atributos de producto: a partir de imágenes y descripciones, el modelo genera fichas estructuradas con atributos (color, material, talla, categoría), adecuado por su entrenamiento específico en atributos de producto.
- OCR y digitalización de catálogo: lectura de texto embebido en imágenes de producto, etiquetas o documentos, con capacidades de OCR evaluadas en la suite de e-commerce.
- Búsqueda y recuperación multimodal: generación de representaciones o descripciones enriquecidas para motores de búsqueda interna del marketplace, apoyándose en las tareas de recuperación evaluadas.
- Asistencia conversacional al comprador: conversaciones multi-turno con contexto largo sobre productos, comparativas y recomendaciones, en chino o inglés.
- Grounding y verificación visual: localización de elementos concretos en imágenes de producto (por ejemplo, defectos o etiquetas) para control de calidad o resolución de disputas.
- Procesamiento de vídeo de producto: análisis de vídeos de demostración o unboxing gracias al soporte de entrada de vídeo.
- Razonamiento sobre conocimiento de producto: respuestas a preguntas técnicas o comparativas apoyadas en el modo thinking.

## Benchmarks y rendimiento

El autor reporta resultados en escala 0-100, pero los valores numéricos concretos no están disponibles en la información proporcionada (se presentan únicamente como imágenes en la model card). Los datos agregados disponibles son:

| Comparación | Diferencia en media (suite e-commerce) | Diferencia en media (suite general) |
|---|---|---|
| WeMM-Ecom-0.8B vs. Qwen3.5-0.8B | +16,43 puntos | +6,93 puntos |
| WeMM-Ecom-0.8B vs. MiniCPM-V-4.7-1B | +13,03 puntos | +1,09 puntos |

Las suites comprenden 28 benchmarks de e-commerce (ocho escenarios) y 64 benchmarks generales (ocho categorías), con modos instruct y thinking evaluados por separado. No se han publicado en la información disponible los valores absolutos por benchmark (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB para los pesos (tamaño del repo), más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB para contexto corto.
- Cuantización FP8: en torno a 0,9 GB de pesos; GPTQ y GGUF permiten reducciones adicionales (GGUF Q4 en el rango de 0,5 GB).
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y superiores, así como en GPUs integradas con suficiente memoria compartida para cuantizaciones GGUF.
- GPU de centro de datos recomendadas para mayor throughput: A100, H100, L40S.
- Opciones de despliegue: Transformers (>=5.2.0), endpoints compatibles con OpenAI según el autor, y formatos GGUF (compatibles con llama.cpp/Ollama, aunque no se confirma explícitamente en la información disponible).
- La ventana de 262.144 tokens incrementa notablemente el consumo de caché KV; para contextos máximos se recomienda GPU de centro de datos.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-0.8B | 0,8B denso | 262.144 | Apache 2.0 | Multimodal e-commerce | Hugging Face, ModelScope, FP8/GPTQ/GGUF |
| Qwen3.5-0.8B | 0,8B | No disponible | No disponible | Multimodal general (base) | Hugging Face |
| MiniCPM-V-4.7-1B | 1B | No disponible | No disponible | Multimodal general | No disponible en la información |
| WeMM-Ecom-2B / 4B / 9B / 35B-A3B | 2B-35B (MoE en 35B-A3B) | 262.144 (familia) | Apache 2.0 | Multimodal e-commerce | Hugging Face, ModelScope |

Según el autor, WeMM-Ecom-0.8B supera a Qwen3.5-0.8B y MiniCPM-V-4.7-1B tanto en la suite de e-commerce como en la general. No se dispone de datos de contexto ni licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de conocimiento de producto o atributos no visibles en la imagen.
- Los benchmarks están orientados al e-commerce de WeChat; el rendimiento en otros dominios o mercados puede diferir.
- La ventana de 262.144 tokens exige recursos de memoria considerables para contextos largos.
- No se documentan en la información disponible sesgos específicos, aunque al entrenarse sobre datos de e-commerce chino puede reflejar sesgos culturales y de catálogo de esa región.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base Qwen3.5-0.8B.
- No se confirma soporte de tool calling ni de flujos agénticos; verificar antes de integrarlo en pipelines que dependan de function calling.
- El modelo requiere Transformers >=5.2.0; versiones anteriores pueden no cargarlo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-0.8B
- Colección WeMM-Ecom en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Variante FP8: https://huggingface.co/tencent/WeMM-Ecom-0.8B-FP8
- Variante GPTQ: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GPTQ
- Variante GGUF: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia: https://huggingface.co/tencent/WeMM-Ecom-0.8B/blob/main/LICENSE
