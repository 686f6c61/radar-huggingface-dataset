# strangelab/siglip2-base-patch16-naflex-vision-fp16

## Resumen

SigLIP 2 NaFlex Base es un codificador de imágenes derivado de google/siglip2-base-patch16-naflex, desarrollado originalmente por Google DeepMind y repaquetado por Strange Lab en este checkpoint. Se trata de una extracción del codificador visual del modelo multimodal original: se ha eliminado el codificador de texto y se han redondeado los pesos de FP32 a FP16, reduciendo el peso del repositorio a 185,9 MB frente a los 1.501,0 MB del checkpoint conjunto de Google (un 87,6% menos de descarga). El resultado es un modelo de 92,9 millones de parámetros que produce un vector pooled de 768 dimensiones por imagen.

El modelo resuelve tareas de extracción de características visuales: indexación de imágenes, búsqueda por similitud y comparación de imágenes nuevas contra embeddings almacenados. La arquitectura NaFlex (native flexible resolution) permite procesar imágenes preservando su relación de aspecto, con un presupuesto de hasta 256 parches por defecto. Es relevante para pipelines de recuperación visual porque elimina la dependencia del codificador de texto cuando solo se necesita el lado imagen, manteniendo la compatibilidad con los embeddings de texto del modelo original de Google.

El checkpoint se distribuye bajo licencia Apache 2.0, usa la librería Transformers y el pipeline `image-feature-extraction`. Requiere cargarse con `AutoImageProcessor` y `Siglip2VisionModel`; las consultas de texto necesitan vectores del codificador de texto original, que no está incluido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer NaFlex (SigLIP 2, solo codificador visual) |
| Parámetros totales | 92.930.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); hasta 256 parches por imagen por defecto |
| Tipos de cuantización | FP16 (almacenamiento); FP32 en memoria; variantes externas ONNX FP16 y 4-bit |
| Idiomas soportados | no disponible (modelo sin capacidades lingüísticas propias) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo NaFlex con parches de 16x16, extraído de SigLIP 2. La innovación principal de la familia SigLIP 2 es el procesamiento a resolución nativa flexible: en lugar de redimensionar la imagen a una resolución fija, el procesador conserva la relación de aspecto y ajusta el número de parches hasta un presupuesto configurable (256 por defecto). La salida es un vector pooled de 768 dimensiones, normalizable con L2 para similitud coseno.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) corresponden al modelo original de Google DeepMind y no se detallan en la información disponible de este checkpoint. Strange Lab únicamente modificó el empaquetado: eliminó el codificador de texto y redondeó los pesos de FP32 a FP16. El autor indica que la aritmética FP32 produce los vectores pooled más cercanos al modelo original de Google, y que cargar en FP32 preserva la descarga reducida expandiendo los parámetros en memoria.

## Capacidades

- Extracción de embeddings de imagen: un vector pooled de 768 dimensiones por imagen.
- Recuperación imagen-texto e imagen-imagen mediante similitud coseno.
- Indexación de imágenes y búsqueda de fotos similares.
- Procesamiento a resolución nativa flexible con preservación de relación de aspecto.
- Compatibilidad con embeddings de texto del modelo original de Google (no incluidos).
- Carga con `AutoImageProcessor` y `Siglip2VisionModel` en Transformers 5.23.0 y 4.57.6.
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Búsqueda visual de imágenes: indexar un catálogo de fotos con los vectores pooled y recuperar las más similares a una consulta mediante similitud coseno, aprovechando la reducción de descarga del 87,6% frente al checkpoint conjunto.
- Deduplicación de imágenes: comparar embeddings de un corpus para detectar fotos repetidas o casi idénticas; el autor reporta similitud coseno mínima de 0,99996 en FP32 entre vectores correspondientes.
- Recuperación texto-imagen: usar los vectores del codificador de texto original de Google junto con este codificador visual para buscar imágenes a partir de descripciones; el autor reporta R@1 de 74,56% en Flickr8k.
- Recuperación imagen-texto: dada una imagen, localizar sus pies de foto en un índice de texto; el autor reporta R@1 de 87,4% en Flickr8k.
- Filtrado y moderación visual: clasificar imágenes por proximidad a un conjunto de referencia etiquetado, sin necesidad de un clasificador supervisado adicional.
- Sistemas de recomendación visual: generar embeddings de producto o contenido para similitud entre ítems en un motor de recomendación.
- Preprocesamiento para pipelines multimodales: producir características visuales que alimenten etapas posteriores, manteniendo compatibilidad con el espacio de embeddings de SigLIP 2.

## Benchmarks y rendimiento

Evaluación de recuperación sobre las 1.000 imágenes de test de Flickr8k contra sus 5.000 pies de foto, con 234 dimensiones distintas y vectores de texto del codificador original de Google. Recall sobre los primeros 1 y 5 resultados:

| Pesos y aritmética | Imagen a texto R@1 | Imagen a texto R@5 | Texto a imagen R@1 | Texto a imagen R@5 |
|---|---:|---:|---:|---:|
| Google FP32, aritmética FP32 | 87,4% | 98,3% | 74,56% | 93,68% |
| Este modelo, aritmética FP32 | 87,4% | 98,3% | 74,56% | 93,68% |
| Este modelo, aritmética FP16 | 87,1% | 98,3% | 74,56% | 93,68% |

En Apple MPS, la similitud coseno mínima entre vectores pooled de imagen correspondientes fue de 0,99996 con aritmética FP32 y 0,99981 con FP16. Los rangos individuales pueden variar: con FP32, un pie de foto menos recuperó su imagen entre los diez primeros resultados. En vectores de parche individuales la divergencia es mayor (coseno observado de hasta 0,939 en FP32 y 0,584 en FP16), por lo que las tareas dependientes de parches deben evaluarse por separado.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 185,9 MB en disco; en memoria como FP32 ocupa aproximadamente 372 MB de parámetros, más activaciones.
- Cabe en cualquier GPU consumer, incluida una GTX 1060 o superior; también funciona en CPU.
- GPU recomendadas: no requiere GPU de datacenter; A100 o H100 solo aportan ventaja en procesamiento por lotes a gran escala.
- Despliegue: Transformers con `Siglip2VisionModel`; existen variantes ONNX (FP16 de unos 186 MB y 4-bit de unos 53 MB) y un checkpoint timm de 371,7 MB en FP32.
- Latencia y throughput: no disponibles en la información proporcionada; el autor reporta una inferencia de ejemplo en CPU con instalación limpia.

## Comparativa con modelos similares

| Modelo | Parámetros | Peso | Contexto / parches | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (strangelab) | 92,9 M | 185,9 MB FP16 | 256 parches por defecto | Apache 2.0 | Hugging Face |
| google/siglip2-base-patch16-naflex | no disponible (conjunto imagen+texto) | 1.501,0 MB | 256 parches por defecto | Apache 2.0 | Hugging Face |
| timm/naflexvit_base_patch16_siglip.v2_webli | no disponible | 371,7 MB FP32 | no disponible | no disponible | Hugging Face |
| onnx-community/siglip2-base-patch16-naflex-ONNX | no disponible | ~186 MB FP16 / ~53 MB 4-bit | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye otros codificadores visuales comparables con datos verificables.

## Limitaciones y advertencias

- No incluye codificador de texto: las consultas textuales requieren vectores del modelo original de Google.
- Solo produce embeddings; no genera texto, no razona y no soporta tool calling.
- La aritmética FP16 introduce divergencias en vectores de parche individuales (coseno mínimo observado de 0,584), lo que afecta a tareas dependientes de parches.
- Los rangos de recuperación pueden cambiar ligeramente incluso con FP32 (un caso menos en el top 10 de Flickr8k).
- La evaluación de recuperación se limita a Flickr8k con el presupuesto de parches por defecto; no hay datos para otras resoluciones o dominios.
- Riesgo de sesgo heredado del dataset de entrenamiento original de SigLIP 2, no documentado en este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución indicada en el fichero NOTICE.
- El plugin de FiftyOne probado por el autor solo acepta nombres de modelo registrados en su zoo; es necesario usar la ruta de Transformers para generar embeddings externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/siglip2-base-patch16-naflex-vision-fp16
- Modelo base de Google: https://huggingface.co/google/siglip2-base-patch16-naflex
- Paper de SigLIP 2: https://arxiv.org/abs/2502.14786
- Documentación de Transformers: https://huggingface.co/docs/transformers/model_doc/siglip2
- Checkpoint timm: https://huggingface.co/timm/naflexvit_base_patch16_siglip.v2_webli
- Grafos ONNX: https://huggingface.co/onnx-community/siglip2-base-patch16-naflex-ONNX
- Plugin de FiftyOne probado: https://github.com/harpreetsahota204/siglip2
- Split de evaluación Flickr8k: https://huggingface.co/datasets/jxie/flickr8k
- Imágenes de ejemplo: https://github.com/pytorch/vision/tree/4174d08e42fb04453a373a1208bb086913347adf/gallery/assets
