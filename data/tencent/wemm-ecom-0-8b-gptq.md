# tencent/WeMM-Ecom-0.8B-GPTQ

## Resumen

WeMM-Ecom-0.8B-GPTQ es la versión cuantizada en GPTQ W4A16 del modelo multimodal WeMM-Ecom-0.8B, desarrollado por WeChat Vision en Tencent. Se trata de un modelo denso de aproximadamente 853 millones de parámetros orientado a la comprensión de contenido multimodal en el ámbito del comercio electrónico, con capacidad para procesar texto, imágenes, múltiples imágenes y vídeo. Forma parte de una familia que abarca desde 0.8B hasta 35B-A3B y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema del análisis fino de productos y contenido comercial: atributos de producto, moderación, OCR, recuperación, grounding, razonamiento y conocimiento de catálogo. Según la model card, supera a Qwen3.5-0.8B en 16,43 puntos y a MiniCPM-V-4.7-1B en 13,03 puntos en la media de benchmarks de comercio electrónico, manteniendo además capacidades generales competitivas.

La relevancia de esta variante concreta reside en su formato cuantizado a 4 bits, que reduce el peso del repositorio a 1,0 GB y facilita el despliegue en infraestructura modesta, manteniendo una ventana de contexto de 262.144 tokens y un modo de razonamiento híbrido (instruct y thinking). Está pensado para servir con vLLM mediante el backend `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje), familia qwen3_5 |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GPTQ W4A16 (4 bits pesos, 16 bits activaciones), grupos de 128 con cuantización simétrica; también existen BF16, FP8 y GGUF en la familia |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en formato `compressed-tensors` |

## Arquitectura y entrenamiento

WeMM-Ecom-0.8B es un modelo denso de 0,8B parámetros con arquitectura transformer multimodal de la familia qwen3_5, capaz de aceptar entradas de texto, imagen, múltiples imágenes y vídeo. La variante GPTQ aplica cuantización de solo pesos a 4 bits con activaciones en 16 bits (W4A16), agrupando 128 valores por grupo con cuantización simétrica y almacenando los pesos en Safetensors empaquetados mediante `compressed-tensors`. El codificador visual, la cabeza de salida y determinadas proyecciones sensibles conservan su precisión original.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta una evaluación extensa: 28 benchmarks de comercio electrónico repartidos en ocho escenarios y 64 benchmarks generales en ocho categorías, con puntuaciones en escala 0-100 y resultados separados para modo instruct y modo thinking. La innovación destacable es el modo de razonamiento híbrido, que permite alternar entre respuestas directas y cadenas de razonamiento (etiquetas think) según la tarea.

## Capacidades

- Comprensión multimodal de comercio electrónico: atributos de producto, moderación de contenido, OCR, recuperación, grounding y razonamiento sobre catálogo.
- Procesamiento de texto, imagen única, múltiples imágenes y vídeo como entradas.
- Modo de razonamiento híbrido: instruct (respuesta directa) y thinking (razonamiento paso a paso con etiquetas think).
- Comprensión general de imágenes: VQA, documentos, gráficos, razonamiento STEM, comprensión espacial, grounding y conteo.
- Comprensión multi-imagen e instrucciones complejas.
- Tareas centradas en texto (text-centric).
- Conversación multi-turno con contexto largo (262.144 tokens).
- Servicio mediante API compatible con OpenAI a través de vLLM, incluyendo streaming.
- Capacidades multilingües limitadas a chino e inglés.

## Casos de uso

- Catalogación automática de productos: el modelo extrae atributos (color, talla, material, categoría) a partir de imágenes y descripciones, aprovechando su entrenamiento específico en atributos de producto y su ventana de contexto para procesar fichas completas.
- Moderación de listados en marketplaces: analiza imágenes y texto de anuncios para detectar contenido prohibido o engañoso, apoyándose en los benchmarks de moderación incluidos en su suite de evaluación.
- OCR y digitalización de etiquetas: extrae texto de envases, etiquetas y documentos comerciales, útil en logística y control de calidad, gracias a su capacidad OCR evaluada específicamente.
- Búsqueda visual y recuperación: genera representaciones y descripciones para motores de búsqueda por imagen en catálogos, usando las capacidades de retrieval y grounding del modelo.
- Asistente de atención al cliente: gestiona conversaciones multi-turno sobre pedidos, devoluciones y productos con contexto largo, desplegado con vLLM y API compatible con OpenAI.
- Análisis de vídeo promocional: procesa vídeos de producto para generar descripciones, resúmenes o verificar el cumplimiento de políticas de contenido.
- Enriquecimiento de fichas de producto: combina múltiples imágenes de un mismo artículo para generar descripciones coherentes y completas, aprovechando la entrada multi-imagen.
- Despliegue en edge o infraestructura modesta: con solo 1,0 GB de pesos cuantizados, puede servirse en GPUs de gama media para tareas de clasificación y extracción a gran escala.

## Benchmarks y rendimiento

La model card presenta los resultados del checkpoint BF16 (WeMM-Ecom-0.8B) en forma de gráficos e imágenes, no como tablas de texto extraíbles. Los datos numéricos concretos por benchmark no están disponibles en la información proporcionada. Sí se indican los siguientes agregados:

| Comparativa | Diferencia media (puntos, escala 0-100) |
|---|---|
| E-commerce vs Qwen3.5-0.8B | +16,43 |
| E-commerce vs MiniCPM-V-4.7-1B | +13,03 |
| General vs Qwen3.5-0.8B | +6,93 |
| General vs MiniCPM-V-4.7-1B | +1,09 |

No se han publicado en la información disponible los valores absolutos por benchmark (MMLU, HumanEval, GSM8K u otros), por lo que no se presentan cifras individuales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1,0 GB en GPTQ W4A16; con overhead de activaciones, KV cache y codificador visual, se estima un consumo en torno a 2-4 GB para contextos moderados, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores. Para contextos de 262.144 tokens el KV cache exige GPUs con más memoria (A100, H100 o RTX 4090).
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con al menos 4-8 GB de VRAM para contextos cortos.
- Opciones de despliegue: vLLM (>= 0.31.0) con backend `compressed-tensors` es la vía documentada; la familia ofrece también GGUF para llama.cpp/Ollama y FP8/BF16 para otros motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| WeMM-Ecom-0.8B-GPTQ | ~0,85B | 262.144 | Apache 2.0 | GPTQ, BF16, FP8, GGUF | Multimodal especializado en e-commerce |
| Qwen3.5-0.8B | ~0,8B | no disponible | no disponible | no disponible | Referencia de comparación en la model card; superado en +16,43 (e-commerce) y +6,93 (general) |
| MiniCPM-V-4.7-1B | ~1B | no disponible | no disponible | no disponible | Referencia de comparación; superado en +13,03 (e-commerce) y +1,09 (general) |

Los datos de contexto, licencia y formatos de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Modelo de 0,8B parámetros: capacidad de razonamiento general acotada frente a modelos mayores, aunque compensada en el dominio de comercio electrónico.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones de producto o atributos no visibles en la imagen.
- La cuantización GPTQ W4A16 puede introducir degradación de precisión respecto al checkpoint BF16; la model card no cuantifica esta pérdida.
- Sesgos no documentados: no se detallan sesgos conocidos ni procesos de mitigación.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo LICENSE del repositorio para confirmar términos de uso comercial.
- El despliegue cuantizado requiere versiones recientes de vLLM (>= 0.31.0) con soporte de `compressed-tensors`; motores más antiguos pueden no cargar el checkpoint.
- La información de benchmarks se presenta solo como imágenes en la model card, lo que dificulta la verificación numérica independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GPTQ
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-0.8B
- Variante FP8: https://huggingface.co/tencent/WeMM-Ecom-0.8B-FP8
- Variante GGUF: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GGUF
- Familia 2B: https://huggingface.co/tencent/WeMM-Ecom-2B
- Familia 4B: https://huggingface.co/tencent/WeMM-Ecom-4B
- Familia 9B: https://huggingface.co/tencent/WeMM-Ecom-9B
- Familia 35B-A3B: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Documentación de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
