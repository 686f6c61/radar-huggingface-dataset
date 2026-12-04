# pompompom/siglip2-base-patch16-224-onnx

## Resumen

SigLIP 2 base (patch16, 224) en formato ONNX es una exportación del modelo multimodal de Google `google/siglip2-base-patch16-224`, publicada por el usuario pompompom. El modelo original se describe en el paper SigLIP 2 (arXiv:2502.14786) y pertenece a la familia de modelos de visión-lenguaje de tipo contraste, sucesores de CLIP y SigLIP. Este repositorio concreto no reentrena ni cuantiza: convierte los pesos PyTorch en dos grafos ONNX independientes (uno para visión, otro para texto) en fp32, pensados para inferencia en CPU sin dependencia de torch.

La relevancia práctica de esta conversión es la eliminación de la pila PyTorch en producción: basta con onnxruntime, tokenizers y Pillow/numpy para generar embeddings de imagen y de texto, calcular similitudes y hacer clasificación zero-shot. El repositorio incluye una validación frente a `transformers` con cosenos superiores a 0,999999 en visión y texto, lo que lo hace útil como componente de pipelines ligeros de búsqueda visual o etiquetado.

El modelo base tiene 768 dimensiones de embedding, procesa imágenes de 224×224 píxeles con parches de 16×16 y se distribuye bajo licencia Apache 2.0. El tamaño del repositorio es de 1,5 GB, correspondiente a los dos grafos ONNX en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (visión y texto) con objetivo de contraste tipo SigLIP; exportado a ONNX |
| Parametros totales | no disponible (el repositorio no declara el recuento; el tamaño de los grafos es de 372 MB visión + 1,13 GB texto en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (padding y truncación fijos a 64); imagen de 224×224 con parches de 16×16 |
| Tipos de cuantizacion | no disponible; los pesos exportados son fp32 (opset 17) |
| Idiomas soportados | multilingüe (etiqueta del autor); lista concreta de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos grafos: `onnx/vision_model.onnx` y `onnx/text_model.onnx`) |

## Arquitectura y entrenamiento

El modelo base es SigLIP 2, una evolución de SigLIP que combina un codificador de visión tipo ViT (parches de 16×16 sobre imágenes de 224×224) con un codificador de texto transformer, entrenados con una función de pérdida sigmoidea sobre pares imagen-texto en lugar del softmax contrastivo de CLIP. La exportación ONNX conserva esa estructura de dos torres independientes: cada grafo se puede cargar por separado y produce embeddings de 768 dimensiones no normalizados, con batch dinámico.

No hay reentrenamiento ni ajuste fino en esta conversión: el autor indica explícitamente que solo se han convertido los pesos PyTorch a ONNX (torch 2.15.0, transformers 5.24.1), sin cuantización. La innovación técnica relevante aquí es la exportación limpia con preprocesado reproducible sin torchvision (redimensionado bilineal a 224×224, normalización (x−0,5)/0,5, formato CHW float32) y tokenización con padding fijo a 64 tokens, requisito del cabezal de texto que agrega la última posición. La similitud imagen-texto se calcula como `sigmoid(cos × 112,6689 − 16,7717)` usando el `logit_scale` y `logit_bias` del modelo original.

## Capacidades

- Generación de embeddings de imagen (768 dimensiones) y de texto (768 dimensiones) para búsqueda y similitud semántica.
- Clasificación zero-shot de imágenes mediante comparación de embeddings con etiquetas textuales.
- Recuperación multimodal imagen-texto y texto-imagen (image retrieval, text-to-image search).
- Capacidades multilingües según la etiqueta del autor; el modelo base SigLIP 2 se entrena con datos multilingües, aunque la lista exacta de idiomas no está disponible en esta ficha.
- Inferencia en CPU sin torch mediante onnxruntime, tokenizers y Pillow/numpy.
- Carga independiente de cada torre, lo que permite usar solo el codificador de imagen o solo el de texto según el caso.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no un modelo generativo de instrucciones.
- No dispone de modo thinking ni de salidas de audio.

## Casos de uso

- Búsqueda visual en catálogos: indexar embeddings de imágenes de producto con la torre de visión y consultar con descripciones textuales usando la torre de texto; la similitud coseno permite recuperar los productos más relevantes sin entrenamiento adicional.
- Etiquetado automático de imágenes: clasificación zero-shot comparando el embedding de cada imagen con un conjunto de etiquetas textuales candidatas, útil para moderación de contenido o organización de bibliotecas fotográficas.
- Deduplicación y clustering de imágenes: calcular embeddings de un lote de imágenes y agrupar por similitud para detectar duplicados o near-duplicates en almacenes de medios.
- Filtrado de datasets multimodales: puntuar pares imagen-texto con la similitud sigmoidea para descartar pares mal alineados antes de entrenar otros modelos.
- Búsqueda semántica en archivos documentales escaneados: combinar OCR con la torre de texto y la torre de visión para recuperar páginas por contenido visual y textual.
- Despliegue en entornos sin GPU: al ser ONNX fp32 y funcionar con onnxruntime en CPU, encaja en servicios contenerizados ligeros, funciones serverless o dispositivos edge donde no se puede instalar PyTorch.
- Sistemas de recomendación visual: generar embeddings de imágenes de usuario y de ítems para calcular afinidad y alimentar un ranker posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una validación de equivalencia frente a PyTorch: coseno mínimo de 0,9999998 en visión y 0,9999999 en texto sobre 20 imágenes sintéticas y 20 textos en francés e inglés, con diferencia absoluta máxima de 1,2e-7 en el preprocesado y tokens idénticos al tokenizador de HF en 20/20 textos.

## Requisitos de hardware

- VRAM estimada: los dos grafos suman aproximadamente 1,5 GB en fp32; la torre de visión ocupa unos 372 MB y la de texto unos 1,13 GB. En CPU, la RAM necesaria es del orden de 2-3 GB incluyendo el runtime y los buffers.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria libre puede ejecutar ambos grafos; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 aportan margen, aunque el modelo es pequeño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante con memoria suficiente), y también en CPU.
- Opciones de despliegue: onnxruntime (CPU o CUDA), con tokenizers y Pillow/numpy para el preprocesado. No se proporcionan artefactos para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; el autor no publica mediciones. Al ser fp32 y batch dinámico, el rendimiento dependerá del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| pompompom/siglip2-base-patch16-224-onnx | no disponible (768 dims de embedding) | 64 tokens de texto; imagen 224×224 | Apache 2.0 | ONNX fp32 | Exportación sin torch, validada frente a PyTorch |
| google/siglip2-base-patch16-224 | no disponible (768 dims de embedding) | 64 tokens de texto; imagen 224×224 | Apache 2.0 | safetensors (PyTorch) | Modelo original de Google, requiere transformers y torch |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens de texto; imagen 224×224 | MIT (pesos con condiciones de uso) | PyTorch, ONNX comunitario | Referencia clásica de contraste imagen-texto, menor resolución de parche |
| SigLIP base (versión anterior) | ~203 M | 64 tokens de texto; imagen 224×224 | Apache 2.0 | PyTorch | Predecesor de SigLIP 2; SigLIP 2 mejora el entrenamiento multilingüe y la pérdida |

## Limitaciones y advertencias

- Es un modelo de embeddings, no un generador: no produce texto libre ni responde a instrucciones; su uso previsto es similitud y clasificación.
- El texto se trunca y se rellena a exactamente 64 tokens; descripciones más largas pierden información y el padding es obligatorio para que el cabezal de texto funcione correctamente.
- La puntuación sigmoidea es una similitud comprimida, no una probabilidad calibrada; no debe interpretarse como confianza absoluta en producción.
- Sesgos conocidos: no se documentan en el repositorio; al heredar el modelo base de Google, puede reproducir sesgos de los datos de entrenamiento originales, no auditados aquí.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas con alta similitud si las etiquetas textuales son ambiguas.
- Idiomas: la etiqueta indica multilingüe, pero no se detalla la cobertura real; la validación del autor solo cubre francés e inglés.
- Licencia Apache 2.0, que permite uso comercial con atribución y sin garantías; conviene conservar el archivo LICENSE incluido.
- El repositorio tiene muy poca tracción (21 descargas, 0 likes) y fue creado en diciembre de 2026; no hay garantía de mantenimiento ni de actualizaciones.
- Los resultados de búsqueda web proporcionados no están relacionados con el modelo (corresponden a eventos y marcas homónimas), por lo que no aportan información técnica adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pompompom/siglip2-base-patch16-224-onnx
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Resultados de búsqueda web: no relevantes para el modelo (eventos y marcas homónimas en paris.fr, Facebook, INRAE y pompompom.fr).
