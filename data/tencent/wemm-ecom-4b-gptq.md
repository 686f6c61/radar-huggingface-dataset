# tencent/WeMM-Ecom-4B-GPTQ

## Resumen

WeMM-Ecom-4B-GPTQ es la versión cuantizada en GPTQ W4A16 del modelo multimodal WeMM-Ecom-4B, desarrollado por WeChat Vision en Tencent. Se trata de un modelo denso de aproximadamente 4.500 millones de parámetros orientado a la comprensión de contenido multimodal para comercio electrónico, con capacidad para procesar texto, imágenes, múltiples imágenes y vídeo. La versión cuantizada reduce el peso del repositorio a 3,8 GB manteniendo la ventana de contexto de 262.144 tokens del checkpoint original en BF16.

El modelo se apoya en la arquitectura Qwen3.5 (según la etiqueta `qwen3_5` de la model card) y añade un modo de razonamiento híbrido (instruct y thinking) junto con capacidades específicas de dominio: atributos de producto, moderación de contenido, OCR, recuperación, grounding y razonamiento sobre conocimiento de producto. La familia WeMM-Ecom cubre tamaños de 0,8B, 2B, 4B, 9B y 35B-A3B, y según el autor el modelo de 4B supera a Qwen3.5-4B en 6,47 puntos de media en benchmarks de comercio electrónico y en 0,40 puntos en benchmarks generales.

La relevancia de esta ficha reside en que ofrece un checkpoint cuantizado listo para servir con vLLM mediante el backend `compressed-tensors`, con licencia Apache 2.0, lo que facilita su adopción en producción sin necesidad de infraestructura de gran escala. Está disponible en chino e inglés y se distribuye en formato safetensors empaquetado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (etiqueta `qwen3_5`), con encoder de visión |
| Parámetros totales | 4.539.265.536 (aproximadamente 4,5B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | GPTQ W4A16 (4 bits en pesos, 16 bits en activaciones), grupos de 128 valores, cuantización simétrica; también existen versiones BF16, FP8 y GGUF del modelo base |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetado en formato `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de 4,5B parámetros que combina un encoder de visión con un decodificador de lenguaje basado en la familia Qwen3.5. Acepta entradas de texto, imagen, múltiples imágenes y vídeo, y genera respuestas de texto. La cuantización GPTQ aplica 4 bits a los pesos con activaciones en 16 bits, agrupando 128 valores por grupo con cuantización simétrica; el encoder de visión, la cabeza de salida y determinadas proyecciones sensibles conservan su precisión original para no degradar la calidad.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí indica que el entrenamiento se orienta a la comprensión de comercio electrónico de WeChat y que se evalúa sobre 28 benchmarks de comercio electrónico en ocho escenarios y 64 benchmarks generales en ocho categorías. El modelo incorpora un modo de razonamiento híbrido (instruct y thinking) que permite alternar entre respuestas directas y cadenas de razonamiento extendidas. No se especifica en la información disponible si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes, múltiples imágenes y vídeo.
- Comprensión de comercio electrónico: atributos de producto, moderación de contenido, OCR, recuperación, grounding y conocimiento de producto.
- Modo de razonamiento híbrido con modos instruct y thinking (etiquetas think para el razonamiento extendido).
- Comprensión de documentos y gráficos, razonamiento STEM, comprensión espacial, grounding y conteo.
- Comprensión multi-imagen y seguimiento de instrucciones.
- Capacidades multilingües limitadas a chino e inglés.
- Soporte de conversaciones multi-turno y streaming a través de la API compatible con OpenAI de vLLM.
- No se especifica en la información disponible soporte explícito de tool calling o function calling.

## Casos de uso

- Moderación de contenido en marketplaces: el modelo puede analizar imágenes y texto de anuncios para detectar productos prohibidos o contenido inapropiado, apoyándose en sus benchmarks de moderación y en el contexto largo de 262.144 tokens para revisar lotes de publicaciones.
- Extracción de atributos de producto: a partir de imágenes y descripciones, el modelo identifica categorías, materiales, tallas y colores, lo que permite poblar fichas de catálogo de forma automatizada.
- OCR y digitalización de etiquetas: procesa imágenes de envases y etiquetas para extraer texto estructurado, útil en logística y control de inventario.
- Búsqueda visual y grounding: dado un producto y una consulta, localiza el artículo en imágenes de escaparate o catálogo, habilitando recuperación visual en motores de búsqueda internos.
- Asistencia al vendedor: genera descripciones de producto y respuestas a preguntas frecuentes a partir de fotos, con modo thinking para casos que requieren razonamiento sobre especificaciones técnicas.
- Análisis de vídeo de producto: con soporte de entrada de vídeo, resume demostraciones o reseñas audiovisuales para generar fichas y resúmenes.
- Despliegue en producción con vLLM: al ser un checkpoint GPTQ W4A16 compatible con el backend `compressed-tensors`, puede servirse con una API compatible con OpenAI y reducir los requisitos de VRAM frente al BF16.

## Benchmarks y rendimiento

La model card indica que WeMM-Ecom-4B supera a Qwen3.5-4B en 6,47 puntos de media en benchmarks de comercio electrónico y en 0,40 puntos en benchmarks generales, sobre escalas de 0 a 100. Los resultados detallados se presentan en imágenes dentro de la model card y no se han transcrito como cifras numéricas en la información disponible.

| Comparación | Diferencia media reportada |
|---|---|
| WeMM-Ecom-4B frente a Qwen3.5-4B (comercio electrónico) | +6,47 puntos |
| WeMM-Ecom-4B frente a Qwen3.5-4B (general) | +0,40 puntos |

No se han publicado resultados numéricos desglosados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio cuantizado ocupa 3,8 GB, por lo que la inferencia en W4A16 requiere del orden de 5 a 6 GB de VRAM para pesos y overhead, aunque el contexto largo de 262.144 tokens incrementa notablemente el consumo de memoria KV.
- GPU recomendadas: A100 o H100 para servir con contexto completo y concurrencia; RTX 4090 o GPUs con 24 GB para escenarios de contexto moderado.
- Cabe en GPU de consumo: sí, en GPUs con 8-12 GB o más para contextos cortos; el contexto máximo requiere GPUs de centro de datos.
- Opciones de despliegue: vLLM (versión 0.31.0 o superior) con backend `compressed-tensors`; también existen versiones GGUF del modelo base para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Ecom-4B-GPTQ | 4,5B (denso) | 262.144 | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3.5-4B | 4B (denso) | No disponible | No disponible | No disponible |
| WeMM-Ecom-9B | 9B (denso) | No disponible | Apache 2.0 | Hugging Face |
| WeMM-Ecom-35B-A3B | 35B totales (MoE) | No disponible | Apache 2.0 | Hugging Face |

La comparación con Qwen3.5-4B se basa en los datos aportados por el autor del modelo; no se dispone de resultados independientes. Los datos de contexto y licencia de Qwen3.5-4B no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de conocimiento de producto y OCR con imágenes de baja calidad.
- La cuantización GPTQ W4A16 puede introducir una degradación leve de precisión frente al checkpoint BF16, aunque el autor preserva en alta precisión el encoder de visión y proyecciones sensibles.
- El contexto de 262.144 tokens exige una gestión cuidadosa de la memoria KV en producción; no se recomienda usar el contexto máximo en GPUs de consumo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio para confirmar condiciones.
- No se especifica en la información disponible soporte de tool calling, lo que limita su integración en pipelines de agentes que dependan de function calling.
- El modelo está especializado en comercio electrónico; su rendimiento en dominios ajenos puede ser inferior al de modelos generalistas del mismo tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-4B-GPTQ
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-4B
- Versión FP8: https://huggingface.co/tencent/WeMM-Ecom-4B-FP8
- Versión GGUF: https://huggingface.co/tencent/WeMM-Ecom-4B-GGUF
- Colección WeMM-Ecom en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Licencia: https://huggingface.co/tencent/WeMM-Ecom-4B-GPTQ/blob/main/LICENSE
- Documentación de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
