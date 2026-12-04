# tencent/WeMM-Ecom-2B-FP8

## Resumen

WeMM-Ecom-2B-FP8 es la versión cuantizada en FP8 de WeMM-Ecom-2B, un modelo multimodal denso de 2.213 millones de parámetros desarrollado por WeChat Vision (Tencent) para la comprensión de contenido en el ámbito del comercio electrónico. Forma parte de la familia WeMM-Ecom, que se completa con variantes de 0.8B, 4B, 9B y 35B-A3B, y está construido sobre la arquitectura qwen3_5 según los metadatos del repositorio.

El modelo resuelve el problema de interpretar de forma conjunta texto, imágenes, múltiples imágenes y vídeo en contextos de e-commerce: atributos de producto, moderación de contenido, OCR, recuperación, grounding, razonamiento y conocimiento de producto. Su ventana de contexto alcanza los 262.144 tokens, lo que permite manejar conversaciones multi-turno y documentos visuales extensos.

Esta release FP8 resulta relevante porque reduce el peso del checkpoint a unos 3,1 GB (frente al BF16 original) manteniendo precisión selectiva en el codificador visual, la cabeza de salida y determinadas proyecciones sensibles, lo que facilita el despliegue en GPUs con soporte FP8 y motores de serving como vLLM. La licencia Apache 2.0 y el soporte de los formatos BF16, FP8, GPTQ y GGUF amplían sus opciones de integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base qwen3_5) |
| Parametros totales | 2.213.241.664 (2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 E4M3 block-wise (escala por bloque de 128x128); tambien disponibles BF16, GPTQ y GGUF en la familia |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 E4M3) |

## Arquitectura y entrenamiento

WeMM-Ecom-2B-FP8 es un modelo denso de 2B parámetros con arquitectura transformer multimodal, etiquetada como qwen3_5 en los metadatos. Acepta entradas de texto, imagen, multi-imagen y vídeo, y combina un codificador visual con el tronco lingüístico para tareas de image-text-to-text. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, aunque sí indica que el modelo base fue evaluado sobre 28 benchmarks de e-commerce en ocho escenarios y 64 benchmarks generales en ocho categorías.

La innovación principal de esta release es la cuantización FP8: los pesos se almacenan en FP8 E4M3 con una escala por cada bloque de 128x128, mientras que las activaciones se cuantizan dinámicamente durante la inferencia. El codificador visual, la cabeza de salida y determinadas proyecciones sensibles conservan su precisión original para preservar la calidad. El checkpoint incluye su configuración de cuantización y vLLM la detecta automáticamente. No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto y razonamiento multimodal sobre entradas de imagen, multi-imagen y vídeo.
- Comprensión de e-commerce: atributos de producto, moderación de contenido, OCR, recuperación, grounding y conocimiento de producto.
- Modo híbrido de razonamiento (thinking) e instrucción directa (instruct), con resultados de benchmark publicados para ambos modos.
- Capacidades generales de VQA, comprensión de documentos y gráficos, razonamiento STEM, comprensión espacial, grounding y conteo, comprensión multi-imagen y seguimiento de instrucciones.
- Conversación multi-turno con ventana de contexto de hasta 262.144 tokens.
- Soporte de peticiones en streaming mediante API compatible con OpenAI a través de vLLM.
- Capacidades multilingües limitadas a chino e inglés.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Moderación de contenido en marketplaces: el modelo puede analizar imágenes y texto de anuncios para detectar productos prohibidos, contenido engañoso o material inapropiado, aprovechando sus benchmarks específicos de moderación.
- Extracción de atributos de producto: a partir de fotos y descripciones, generar fichas estructuradas con tallas, materiales, colores y categorías, apoyándose en las capacidades de OCR y grounding.
- Atención al cliente automatizada: gestionar conversaciones multi-turno con contexto largo gracias a los 262.144 tokens de ventana, respondiendo dudas sobre productos con soporte de imágenes adjuntas.
- Búsqueda visual y recuperación: indexar y recuperar productos a partir de consultas en imagen o texto, usando las capacidades de retrieval y multi-imagen evaluadas en el modelo.
- Procesamiento de vídeo promocional: analizar clips de producto para generar descripciones, etiquetas o resúmenes, dado el soporte de entrada de vídeo.
- Automatización de catálogo y documentación: interpretar documentos, gráficos y tablas asociados a productos (facturas, especificaciones) mediante las capacidades de document y chart understanding.
- Despliegue en entornos con recursos limitados: al ocupar unos 3,1 GB en FP8, puede servirse en GPUs de gama media con soporte FP8 para tareas de inferencia a escala moderada.

## Benchmarks y rendimiento

La model card indica que WeMM-Ecom-2B supera a Qwen3.5-2B en 10,59 puntos y a LFM3-VL-2B en 6,16 puntos en la media de benchmarks de e-commerce, y a Qwen3.5-2B en 4,45 puntos y a LFM3-VL-2B en 2,43 puntos en la media de benchmarks generales. Los resultados completos se presentan como imágenes en la model card y no se reproducen como valores numéricos en la información disponible.

| Comparativa (media de benchmarks) | Diferencia frente a WeMM-Ecom-2B |
|---|---|
| E-commerce vs Qwen3.5-2B | +10,59 puntos |
| E-commerce vs LFM3-VL-2B | +6,16 puntos |
| General vs Qwen3.5-2B | +4,45 puntos |
| General vs LFM3-VL-2B | +2,43 puntos |

No se han publicado en la información disponible los valores absolutos por benchmark (MMLU, HumanEval, GSM8K u otros) ni resultados específicos de la versión FP8 frente al checkpoint BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB solo para pesos en FP8; hay que sumar la caché KV para el contexto, que con 262.144 tokens puede ser considerable y depende de la configuración del motor de serving.
- GPU recomendadas: GPUs con soporte de FP8, como las de las familias H100, H200, L40S o B200; en consumer, las RTX 40xx y 50xx con soporte FP8 pueden ejecutar el modelo, aunque el contexto máximo requerirá más memoria.
- Cabe en GPUs de consumo con al menos 8-12 GB de VRAM para contextos moderados; para el contexto completo de 262.144 tokens se necesita hardware de mayor capacidad.
- Opciones de despliegue: vLLM (versión >= 0.31.0 según la guía de inicio rápido) con API compatible con OpenAI; también existen formatos GPTQ y GGUF en la familia para otros motores como llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| WeMM-Ecom-2B-FP8 | 2B | 262.144 | Apache 2.0 | safetensors FP8, BF16, GPTQ, GGUF | Especializado en e-commerce, multimodal |
| Qwen3.5-2B | 2B | no disponible | no disponible | no disponible | Referencia de comparación en la model card; superado en e-commerce y general |
| LFM3-VL-2B | 2B | no disponible | no disponible | no disponible | Referencia de comparación en la model card; superado en e-commerce y general |

No se dispone en la información proporcionada de datos de contexto, licencia ni formatos de los modelos comparados; solo de las diferencias de puntuación publicadas por el autor.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se documenta soporte de castellano ni de otras lenguas.
- Riesgo de alucinación inherente a los modelos generativos multimodales, especialmente en tareas de OCR y grounding sobre imágenes de baja calidad.
- La cuantización FP8 puede introducir degradaciones de precisión frente al checkpoint BF16 en tareas sensibles; el autor mitiga parte del riesgo manteniendo precisión en codificador visual, cabeza de salida y proyecciones seleccionadas, pero no se publican métricas comparativas FP8 vs BF16.
- El modelo está optimizado para dominios de e-commerce; su rendimiento fuera de ese ámbito puede ser inferior al de modelos generalistas del mismo tamaño.
- Requiere GPUs con soporte FP8 y motores de serving con cuantización block-wise; entornos sin estas capacidades deberán recurrir a las variantes BF16, GPTQ o GGUF.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo LICENSE del repositorio para confirmar los términos exactos de uso comercial.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran invocación de funciones.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-2B-FP8
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-2B
- Variante GPTQ: https://huggingface.co/tencent/WeMM-Ecom-2B-GPTQ
- Variante GGUF: https://huggingface.co/tencent/WeMM-Ecom-2B-GGUF
- Colección de la familia en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Documentación de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
- Licencia: https://huggingface.co/tencent/WeMM-Ecom-2B-FP8/blob/main/LICENSE
