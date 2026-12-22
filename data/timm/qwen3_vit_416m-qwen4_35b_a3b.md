# timm/qwen3_vit_416m.qwen4_35b_a3b

## Resumen

`timm/qwen3_vit_416m.qwen4_35b_a3b` es un codificador de características de imagen (image feature encoder) publicado por el proyecto timm (Ross Wightman) que extrae y reempaqueta el módulo de visión del modelo multimodal Qwen4-35B-A3B de Qwen Team en formato timm. El checkpoint contiene únicamente los pesos del encoder visual, sin el modelo de lenguaje ni cabeza de clasificación entrenada, y está pensado para su uso como extractor de embeddings o como backbone para fine-tuning de tareas visuales.

El modelo tiene 415,0 millones de parámetros, un ancho de backbone de 1152 y opera sobre imágenes de 768 x 768 píxeles (con 1280,1 GMACs y 2993,6 millones de activaciones). La conversión se realizó sin entrenamiento adicional: se promedian las características de los patches y se aplica una LayerNorm sin parámetros afines. Su relevancia radica en que permite reutilizar el encoder de un modelo frontera multimodal en pipelines de visión pura con la API estándar de timm, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con Conv3d temporal, MLP GELU-tanh, posiciones absolutas interpoladas y RoPE axial 2D |
| Parametros totales | 415,0 M (415.006.704 en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE; el modelo base Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | No aplica (encoder de imagen); entrada de 768 x 768 píxeles, dimensiones rectangulares válidas si son múltiplos de 16 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | No disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato timm) |
| Ancho del backbone | 1152 |
| GMACs | 1280,1 |
| Activaciones | 2993,6 M |
| Tamaño del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer derivado del encoder visual de Qwen4-35B-A3B. La backbone emplea MLPs con activación GELU-tanh, posiciones absolutas interpoladas y RoPE axial 2D. El bloque temporal original usa una convolución Conv3d; para imágenes fijas, la suma del kernel temporal en una Conv2d reproduce la operación original sobre dos fotogramas idénticos. La conversión a timm se hizo sin entrenamiento adicional y sin cabeza de clasificación: `forward_features()` devuelve los patches en bruto con layout NHWC y `forward()` devuelve los embeddings de imagen tras promediar los patches y aplicar una LayerNorm sin parámetros afines.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que el checkpoint publicado es únicamente una conversión de pesos. La transformación estándar de timm normaliza las entradas RGB con media y desviación estándar de 0,5 por canal.

## Capacidades

- Extracción de características de imagen: devuelve embeddings globales de dimensión 1152 por imagen.
- Mapas de características intermedios: `forward_intermediates()` permite obtener mapas con layout NCHW (por ejemplo, (1, 1152, 48, 48) para una entrada de 768 x 768).
- Fine-tuning de clasificación: se puede instanciar con `num_classes=N` para entrenar una cabeza lineal nueva sobre el backbone congelado o ajustado.
- Entradas rectangulares: soporta imágenes con ambas dimensiones múltiplos de 16.
- Reproducción de la operación temporal original sobre imágenes fijas mediante la suma del kernel Conv3d en Conv2d.
- No incluye generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un encoder visual.

## Casos de uso

- Búsqueda y recuperación de imágenes (image retrieval): usar los embeddings de 1152 dimensiones como índice vectorial para búsqueda por similitud en catálogos, archivos fotográficos o bases de datos de producto.
- Clasificación de imágenes con fine-tuning: inicializar el backbone con `num_classes=N` y entrenar una cabeza lineal sobre un dataset propio (por ejemplo, 45 clases en el ejemplo de la model card) aprovechando los pesos preentrenados del encoder de Qwen4-35B-A3B.
- Detección y segmentación como backbone: extraer mapas de características intermedios con `forward_intermediates()` para alimentar cabezas de detección o segmentación que requieran representaciones espaciales (48 x 48 patches).
- Moderación de contenido visual: calcular embeddings de imágenes entrantes y compararlos contra prototipos de contenido no permitido mediante distancia coseno en un pipeline de filtrado.
- Sistemas de recomendación visual: generar representaciones vectoriales de imágenes de producto para alimentar modelos de recomendación o de ranking por similitud.
- Preprocesamiento para modelos multimodales: sustituir o comparar el encoder visual en pipelines de visión-lenguaje que necesiten un extractor de características ligero (415 M de parámetros) y con licencia permisiva.
- Análisis de imágenes médicas o industriales: fine-tuning de la cabeza de clasificación sobre datasets de dominio específico, con la ventaja de partir de un encoder entrenado como parte de un modelo frontera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 1,7 GB en el repositorio (safetensors); en fp32 serían unos 1,66 GB de pesos más activaciones. Con las 2993,6 M de activaciones indicadas para 768 x 768, se recomienda al menos 8-12 GB de VRAM para inferencia en fp32 con batch pequeño; en fp16/bf16 el requisito baja a unos 4-6 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia por lotes a gran escala; RTX 4090 o RTX 3090 para uso individual con margen amplio.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) usando fp16/bf16 y batch reducido.
- Opciones de despliegue: timm (`timm.create_model('hf-hub:timm/qwen3_vit_416m.qwen4_35b_a3b', pretrained=True)`), PyTorch con `torch.inference_mode()`, exportación a ONNX o TensorRT no documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| timm/qwen3_vit_416m.qwen4_35b_a3b | 415 M | Imagen 768 x 768 (múltiplos de 16) | Apache 2.0 | Hugging Face (timm) |
| Encoder visual de Qwen4-35B-A3B (original) | No disponible por separado | No disponible | Apache 2.0 (según fuente) | Incluido en el modelo multimodal |
| Otros encoders ViT de timm (familia RADIO v3/v4, NaFlexViT) | Variable | Variable / aspect ratio variable | Variable | Hugging Face (timm) |

La comparativa detallada con alternativas concretas de la misma categoría (mismo tamaño o misma tarea) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no incluye el modelo de lenguaje ni una cabeza de clasificación entrenada; no sirve para generación de texto ni para tareas multimodales sin añadir componentes.
- Al ser una conversión de pesos sin entrenamiento adicional, el rendimiento en tareas visuales depende de cómo se haya entrenado el encoder original dentro de Qwen4-35B-A3B; no hay benchmarks publicados que lo validen de forma aislada.
- La LayerNorm aplicada tras el promedio de patches es sin parámetros afines, lo que puede limitar la expresividad de los embeddings en comparación con cabezas de pooling entrenadas.
- Las entradas rectangulares solo funcionan si ambas dimensiones son múltiplos de 16; no se documenta soporte para resoluciones arbitrarias.
- No se dispone de información sobre sesgos del encoder visual ni sobre el dataset de entrenamiento original.
- Riesgo de alucinación: no aplica directamente al ser un encoder, pero los embeddings pueden reflejar sesgos del modelo base subyacente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B en la revisión citada (c93e56b88723044caa5fb44d752795e41f7a0cc8) por si impone condiciones adicionales.
- El modelo tiene muy pocas descargas (233) y ningún like en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/timm/qwen3_vit_416m.qwen4_35b_a3b
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Documentación de timm: https://timm.fast.ai/
- Perfil de timm en Hugging Face: https://huggingface.co/timm
- Paquete timm en PyPI: https://pypi.org/project/timm/
