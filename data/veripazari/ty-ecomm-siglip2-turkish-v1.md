# veripazari/TY-ecomm-siglip2-turkish-v1

## Resumen

TY-ecomm-siglip2-turkish-v1 es un modelo multimodal de embeddings imagen-texto desarrollado originalmente por Trendyol y archivado en Hugging Face por VeriPazari. Se trata de un fine-tuning de google/siglip2-large-patch16-384 sobre aproximadamente 4,1 millones de pares reales de producto (primera imagen del producto y título del mismo), con el objetivo de servir como backbone para tareas de comprensión de catálogo y moderación en comercio electrónico.

El modelo no es un clasificador autónomo ni un VLM generativo: codifica imágenes y títulos en un espacio vectorial compartido de 1024 dimensiones que puede usarse directamente para retrieval, búsqueda de productos similares, ranking y recomendación, o como extractor de características para cabezas de clasificación ligeras entrenadas aparte (categoría, producto prohibido, contenido inapropiado).

Su relevancia radica en la especialización vertical: frente al SigLIP 2 genérico, este checkpoint está ajustado con vocabulario y taxonomía de e-commerce turco, lo que lo hace especialmente útil para equipos que construyen sistemas de catálogo en turco o en contextos bilingües turco-inglés. La licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 Large (ViT-L/16 @ 384), transformer de dos torres (imagen y texto) con attention pooling |
| Parametros totales | 881.854.466 (~880M, torres de imagen y texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de texto (títulos de producto); imagen de entrada 384x384 RGB |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | turco (mayoritario, ~78% de títulos con caracteres turcos) e inglés (~5% solo inglés; resto mixto o marca-SKU) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 3,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SigLIP 2 de dos torres: un codificador visual ViT-L/16 que procesa imágenes redimensionadas a 384x384 (el procesador estira la imagen sin center-crop ni letterbox) y un codificador de texto que acepta hasta 64 tokens. Ambos producen embeddings de 1024 dimensiones mediante attention pooling multi-cabecera, alineados en un espacio común. La clase de Transformers correcta es `SiglipModel` (config con `model_type: siglip`), no `Siglip2Model`.

El entrenamiento consistió en un fine-tuning contrastivo en dos fases sobre la pérdida sigmoidea de imagen-texto propia de SigLIP, manteniendo `logit_scale` y `logit_bias` entrenables. La fase 1 (warm-up, 5 épocas, LR 2e-6, batch global 1536) congeló la torre visual y entrenó solo texto y proyección; la fase 2 (5 épocas con early stopping sobre validación, LR 2e-7, batch global 1024) ajustó ambas torres. Los datos suman ~4,14M pares (3,46M train, 240k validación, 448k test), con deduplicación por `product_content_id` e `image_url` y negativos duros generados solo a partir de embeddings warm-up del conjunto de train.

## Capacidades

- Generación de embeddings imagen-texto alineados de 1024 dimensiones para retrieval cruzado (texto a imagen y imagen a texto).
- Búsqueda de productos visualmente o textualmente similares.
- Extracción de características para clasificación downstream (categoría, producto prohibido, contenido inapropiado) mediante cabezas ligeras entrenadas aparte.
- Soporte de ranking y recomendación sobre índices ANN construidos con los embeddings.
- Capacidad multilingüe limitada a turco e inglés, con predominio claro del turco.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No incluye modo thinking, visión generativa ni audio.

## Casos de uso

- Moderación de catálogo: usar los embeddings como entrada a un clasificador ligero entrenado con etiquetas propias para detectar productos prohibidos o contenido para adultos, aprovechando que el modelo ya fue expuesto a ejemplos de estas categorías durante el fine-tuning.
- Clasificación de categorías de producto: conectar una cabeza lineal o MLP sobre `image_embeds`/`text_embeds` para asignar taxonomía a nuevos listados, reduciendo el etiquetado manual en catálogos grandes.
- Búsqueda visual de producto: indexar los embeddings de imagen en un motor ANN (FAISS, ScaNN, Qdrant) para que un comprador suba una foto y recupere productos equivalentes del catálogo.
- Búsqueda texto-a-imagen en turco: codificar la consulta del usuario y recuperar los productos cuyos títulos o imágenes sean más cercanos en el espacio vectorial, útil en buscadores de marketplace.
- Deduplicación de listados: comparar embeddings de imagen y título para detectar publicaciones duplicadas o casi duplicadas de un mismo producto por parte de distintos vendedores.
- Recomendación de productos similares: usar la similitud coseno entre embeddings de imagen para poblar carruseles de "productos relacionados" en fichas de producto.
- Enriquecimiento de fichas: generar automáticamente etiquetas de atributos visuales (color, tipo de prenda, categoría) combinando embeddings con cabezas específicas para completar metadatos faltantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,8-2 GB para los pesos (~880M parámetros); en fp32 unos 3,5 GB. El repo completo ocupa 3,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16. Una RTX 3060, RTX 4060 o superior es suficiente; A100/H100 solo necesarias para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070/4080/4090 y equivalentes.
- Opciones de despliegue: transformers con `SiglipModel` y `AutoProcessor`; exportación a ONNX o TensorRT para servir a gran escala; integración en pipelines de indexación batch con Accelerate. No se documenta soporte específico de vLLM, llama.cpp u Ollama (no es un modelo generativo).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto texto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TY-ecomm-siglip2-turkish-v1 | ~880M | 64 tokens | tr, en | CC BY 4.0 | Fine-tune vertical de e-commerce turco |
| google/siglip2-large-patch16-384 | ~880M | 64 tokens | multilingüe | Apache 2.0 (según modelo base) | Modelo base genérico, sin especialización de catálogo |
| google/siglip2-base-patch16-384 | ~375M | 64 tokens | multilingüe | Apache 2.0 | Variante más ligera, menor calidad de embedding |
| openai/clip-vit-large-patch14 | ~428M | 77 tokens | inglés | MIT | Referencia clásica de imagen-texto, sin foco en turco ni e-commerce |

## Limitaciones y advertencias

- No es un clasificador autónomo: no incluye etiquetas de categoría ni de moderación; es necesario entrenar cabezas downstream y mantener revisión humana en decisiones críticas de seguridad.
- Sesgo lingüístico hacia el turco: el rendimiento en inglés o en otros idiomas puede degradarse notablemente.
- Ventana de texto muy corta (64 tokens): no apta para descripciones largas, solo títulos.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en retrieval y clasificación cuando los embeddings se usan fuera de la distribución de catálogo de Trendyol.
- El modelo fue entrenado con datos de catálogo de Trendyol; puede heredar sesgos de esa distribución (marcas, categorías y productos sobrerrepresentados).
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos del modelo base (google/siglip2-large-patch16-384) por si imponen condiciones adicionales.
- El checkpoint archivado por VeriPazari es una copia del original de Trendyol; para producción conviene verificar contra el repositorio oficial.
- No redistribuye los datos de entrenamiento; no es posible auditar la composición exacta del dataset.

## Enlaces

- Hugging Face (copia archivada): https://huggingface.co/veripazari/TY-ecomm-siglip2-turkish-v1
- Repositorio original de Trendyol: https://huggingface.co/Trendyol/TY-ecomm-siglip2-turkish-v1
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-384
- Plataforma VeriPazari: https://veripazari.com.tr
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
