# tencent/WeMM-Ecom-2B-GPTQ

## Resumen

WeMM-Ecom-2B-GPTQ es la versión cuantizada en GPTQ W4A16 de WeMM-Ecom-2B, un modelo multimodal denso de 2B parámetros desarrollado por WeChat Vision (Tencent) para la comprensión de contenido en el contexto del comercio electrónico de WeChat. El modelo acepta entradas de texto, imagen, multi-imagen y vídeo, y está diseñado para tareas como atributos de producto, moderación de contenido, OCR, recuperación, grounding y razonamiento sobre productos.

La relevancia de esta variante GPTQ radica en que reduce el peso del checkpoint a 2,4 GB manteniendo pesos de 4 bits y activaciones de 16 bits, lo que facilita el despliegue en infraestructura más modesta sin renunciar a la ventana de contexto de 262.144 tokens del modelo base. Forma parte de una familia que incluye variantes de 0,8B, 2B, 4B, 9B y 35B-A3B, con formatos BF16, FP8, GPTQ y GGUF.

El modelo se distribuye bajo licencia Apache 2.0, soporta chino e inglés, e integra un modo de razonamiento híbrido (thinking) además del modo instruct. Su arquitectura se etiqueta como qwen3_5 en los metadatos de Hugging Face, lo que sugiere una base derivada de la familia Qwen 3.5 adaptada al dominio del comercio electrónico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (etiqueta qwen3_5), 2B |
| Parámetros totales | 2.213.241.664 (aproximadamente 2,2B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | GPTQ W4A16 (4 bits pesos, 16 bits activaciones), grupos de 128 con cuantización simétrica; también disponible BF16, FP8 y GGUF en la familia |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en formato compressed-tensors |

## Arquitectura y entrenamiento

WeMM-Ecom-2B-GPTQ es un modelo transformer denso de 2B parámetros con capacidades multimodales (texto, imagen, multi-imagen y vídeo). La model card etiqueta la arquitectura como qwen3_5, lo que indica que parte de una base de la familia Qwen 3.5 adaptada mediante entrenamiento específico para el dominio del comercio electrónico de WeChat. El checkpoint cuantizado emplea GPTQ con pesos de 4 bits y activaciones de 16 bits, agrupación de 128 valores por grupo y cuantización simétrica; el codificador visual, la cabeza de salida y determinadas proyecciones sensibles conservan su precisión original.

No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un informe técnico (arXiv:2611.30662) que presumably contiene estos detalles, pero su contenido no está incluido en la información proporcionada. La evaluación del modelo base se realizó sobre 28 benchmarks de comercio electrónico en ocho escenarios y 64 benchmarks generales en ocho categorías, lo que da una idea de la amplitud del entrenamiento y evaluación.

## Capacidades

- Comprensión de contenido de comercio electrónico: atributos de producto, moderación, OCR, recuperación, grounding, razonamiento y conocimiento de producto.
- Generación de texto y razonamiento multimodal sobre imágenes, multi-imagen y vídeo.
- Modo de razonamiento híbrido: dispone de modo instruct y modo thinking (etiquetas think).
- Comprensión general de imágenes: VQA, documentos y gráficos, razonamiento STEM, comprensión espacial, grounding y conteo, comprensión multi-imagen.
- Seguimiento de instrucciones y tareas centradas en texto.
- Soporte multilingüe limitado a chino e inglés.
- Capacidad de conversación multi-turno gracias a la ventana de contexto de 262.144 tokens.
- No se especifica en la información disponible soporte explícito de tool calling o function calling, ni capacidades de audio.

## Casos de uso

- Moderación de contenido en marketplaces: el modelo puede analizar imágenes y texto de listados para detectar productos prohibidos o contenido inapropiado, aprovechando sus benchmarks específicos de moderación y su contexto largo para revisar descripciones extensas.
- Extracción de atributos de producto: a partir de imágenes y fichas de producto, el modelo puede identificar y estructurar atributos como color, material, talla o categoría, útil para normalizar catálogos de e-commerce.
- OCR y digitalización de etiquetas: permite leer texto en imágenes de productos, etiquetas y embalajes, integrándose en pipelines de catalogación automática.
- Búsqueda y recuperación multimodal: puede generar representaciones o descripciones de productos para sistemas de búsqueda visual y recuperación semántica dentro de un catálogo.
- Asistencia al cliente con contexto largo: con 262.144 tokens de contexto, puede gestionar conversaciones multi-turno que incluyan historial de pedidos, imágenes de productos y consultas detalladas.
- Análisis de vídeo de producto: al aceptar entradas de vídeo, puede analizar demostraciones o reseñas en vídeo para extraer información relevante sobre el producto.
- Despliegue en infraestructura modesta: gracias a la cuantización GPTQ W4A16 y sus 2,4 GB de peso, puede servirse en GPUs de consumo para prototipos y aplicaciones de borde.

## Benchmarks y rendimiento

La model card indica que el checkpoint BF16 de WeMM-Ecom-2B supera a Qwen3.5-2B en 10,59 puntos y a LFM3-VL-2B en 6,16 puntos en la media de benchmarks de comercio electrónico, y en 4,45 y 2,43 puntos respectivamente en la media de benchmarks generales. Sin embargo, los resultados numéricos completos se presentan únicamente como imágenes en la model card y no están disponibles como texto en la información proporcionada.

| Comparación (media de benchmarks) | Diferencia frente a WeMM-Ecom-2B |
|---|---|
| Qwen3.5-2B (e-commerce) | -10,59 puntos |
| LFM3-VL-2B (e-commerce) | -6,16 puntos |
| Qwen3.5-2B (general) | -4,45 puntos |
| LFM3-VL-2B (general) | -2,43 puntos |

No se han publicado resultados de benchmarks numéricos detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint GPTQ W4A16 ocupa 2,4 GB en disco; en inferencia se requiere VRAM adicional para activaciones, caché KV y el codificador visual. Con contexto largo, la caché KV puede crecer significativamente.
- GPU recomendadas: para servir con vLLM se recomienda una GPU con soporte de compressed-tensors, como A100, H100 o L40S; para prototipos, una RTX 4090 o RTX 3090 con suficiente VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8-16 GB de VRAM para contextos moderados, aunque el contexto máximo de 262.144 tokens exigirá mucha más memoria.
- Opciones de despliegue: vLLM (versión >= 0.31.0 según la model card) con backend compressed-tensors; también existen formatos GGUF para llama.cpp/Ollama y FP8 para otras configuraciones.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WeMM-Ecom-2B-GPTQ | 2,2B | 262.144 | Apache 2.0 | Multimodal, especializado en e-commerce, cuantizado GPTQ |
| Qwen3.5-2B | 2B (aproximado) | no disponible | no disponible | Referencia de comparación en la model card; superado por WeMM-Ecom-2B en e-commerce y general |
| LFM3-VL-2B | 2B (aproximado) | no disponible | no disponible | Referencia de comparación; superado por WeMM-Ecom-2B en e-commerce y general |

No se dispone de datos detallados de contexto, licencia ni rendimiento numérico de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- La cuantización GPTQ W4A16 puede introducir una ligera degradación de precisión respecto al checkpoint BF16; la model card no cuantifica esta pérdida.
- El modelo está especializado en comercio electrónico de WeChat; su rendimiento fuera de ese dominio puede ser inferior al de modelos generalistas del mismo tamaño.
- Solo soporta chino e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de razonamiento sobre productos o atributos no presentes en la imagen.
- La ventana de contexto de 262.144 tokens implica un coste elevado de memoria para la caché KV en despliegues con contexto largo.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo LICENSE del repositorio para confirmar los términos exactos de uso comercial.
- No se especifica en la información disponible soporte de tool calling, lo que limita su integración en pipelines de agentes que dependan de function calling.
- El modelo base y sus variantes están desarrollados por Tencent; los sesgos específicos del dominio del comercio electrónico chino pueden estar presentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-2B-GPTQ
- Modelo base: https://huggingface.co/tencent/WeMM-Ecom-2B
- Variante FP8: https://huggingface.co/tencent/WeMM-Ecom-2B-FP8
- Variante GGUF: https://huggingface.co/tencent/WeMM-Ecom-2B-GGUF
- Colección de la familia: https://huggingface.co/collections/tencent/wemm-ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Documentación de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
