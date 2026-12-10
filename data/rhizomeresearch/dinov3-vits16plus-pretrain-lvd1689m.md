# RhizomeResearch/dinov3-vits16plus-pretrain-lvd1689m

## Resumen

DINOv3 es una familia de modelos de visión auto-supervisados desarrollada por Meta (Facebook Research) que escala el entrenamiento DINO a un Vision Transformer de 7.000 millones de parámetros y lo destila en una serie de backbones ViT y ConvNeXt más pequeños. Este repositorio concreto, `RhizomeResearch/dinov3-vits16plus-pretrain-lvd1689m`, es una conversión independiente de los pesos oficiales de `facebook/dinov3-vits16plus-pretrain-lvd1689m` al formato JAX/Equinox de la librería Meristax, no una publicación oficial de Meta.

El modelo es un ViT-S/16+ preentrenado de forma auto-supervisada sobre el dataset LVD-1689M (imágenes web curadas, frente a los modelos SAT-493M entrenados con imágenes de satélite). Su función no es generar texto ni imágenes, sino extraer características visuales densas de alta calidad, útiles como backbone para tareas de visión por computador como clasificación, segmentación, detección o recuperación de imágenes.

La relevancia de esta ficha es acotada: se trata de un checkpoint de conversión con cero descargas y cero likes en el momento de la consulta, orientado a usuarios del ecosistema JAX/Equinox que quieran cargar DINOv3 sin salir de Meristax. Para uso en producción con otras librerías (PyTorch, transformers), lo recomendable es acudir al repositorio upstream de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16+), auto-supervisado DINOv3 |
| Parametros totales | 28.697.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16; no se documentan variantes GGUF) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | DINOv3 License (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer con parches de 16 píxeles y la variante "S/16+" (small plus), un tamaño intermedio dentro de la familia DINOv3. El entrenamiento sigue el paradigma auto-supervisado DINO (autodestilación sin etiquetas), heredado del checkpoint upstream `facebook/dinov3-vits16plus-pretrain-lvd1689m`, que a su vez procede del pipeline de destilación de DINOv3 descrito en el paper arXiv:2508.10104. El modelo original se entrena sobre LVD-1689M (imágenes web curadas) y emplea Gram anchoring para preservar la nitidez de las características densas a alta resolución.

Esta conversión concreta no reentrena nada: transforma los pesos originales al layout de parámetros JAX/Equinox de Meristax y los almacena en safetensors. Según la model card, la conversión parte de un archivo Equimo 2.0.0-a1 (repositorio `poiretclement/equimo`) con un SHA-256 documentado, y la carga verifica cada fichero descargado contra su digest SHA-256. No se documentan detalles adicionales sobre el dataset de destilación, número de tokens de imagen ni fases de RLHF/DPO (no aplicables a un modelo de visión auto-supervisado).

## Capacidades

- Extracción de características visuales densas por parche y por imagen (pipeline `image-feature-extraction`).
- Backbone para clasificación de imágenes mediante cabezas lineales o fine-tuning.
- Base para segmentación semántica y de instancias (características densas de alta resolución gracias a Gram anchoring en el modelo original).
- Base para detección de objetos y tareas de visión densa.
- Recuperación de imágenes (image retrieval) mediante embeddings globales.
- Alineamiento visión-lenguaje cuando se combina con un adaptador o cabeza multimodal (no incluido en este checkpoint).
- Soporte de batching mediante `jax.vmap` (los modelos Meristax toman un ejemplo no batcheado).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un encoder visual.

## Casos de uso

- Indexación y búsqueda visual: extraer embeddings globales de un catálogo de imágenes y construir un índice vectorial para búsqueda por similitud; el modelo es adecuado por su entrenamiento auto-supervisado a gran escala y su bajo coste de inferencia (28,7 M de parámetros).
- Segmentación semántica en pipelines de teledetección o imágenes médicas: usar las características densas como backbone congelado y entrenar una cabeza ligera; la resolución alta de las características (parches de 16 px) favorece la localización fina.
- Clasificación de imágenes con pocas etiquetas: congelar el encoder y entrenar un clasificador lineal o una sonda ligera, aprovechando la calidad de las representaciones auto-supervisadas.
- Preprocesado en sistemas de moderación de contenido visual: generar embeddings para detectar duplicados, near-duplicates o contenido similar sin necesidad de etiquetas.
- Investigación en JAX/Equinox: cargar el modelo con `meristax.from_pretrained` para experimentos de visión en el ecosistema JAX, con verificación de integridad de pesos incluida.
- Destilación o inicialización de modelos más pequeños: usar este ViT-S/16+ como profesor o inicialización en pipelines de destilación propios.
- Extracción de características para clustering no supervisado de imágenes (por ejemplo, agrupar un archivo fotográfico por similitud visual).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas (ImageNet, ADE20K, COCO, etc.); para datos de rendimiento del modelo original conviene consultar el paper arXiv:2508.10104 y la model card upstream de `facebook/dinov3-vits16plus-pretrain-lvd1689m`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 28,7 M de parámetros, los pesos en fp32 ocupan aproximadamente 115 MB (coincide con el tamaño del checkpoint, 114,8 MB); en fp16/bfloat16, unos 57 MB. El pico de memoria lo dominan las activaciones, que dependen de la resolución de entrada y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia a resolución moderada; A100/H100 solo necesarias para lotes grandes o entrenamiento de cabezas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso GPUs integradas con soporte JAX).
- Opciones de despliegue: la vía documentada es Meristax (JAX/Equinox) con `jax.vmap` para batching. Para otras rutas (PyTorch, ONNX, TensorRT) hay que usar el checkpoint upstream de Meta, ya que este repositorio solo publica el layout JAX/Equinox.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (DINOv3 ViT-S/16+, Meristax) | 28,7 M | no disponible (vision, parches 16 px) | DINOv3 License | Hugging Face, JAX/Equinox |
| `facebook/dinov3-vits16plus-pretrain-lvd1689m` (upstream) | mismo tamano (ViT-S/16+) | no disponible | DINOv3 License | Hugging Face, PyTorch |
| DINOv2 ViT-S/14 | ~22 M | no disponible | Apache 2.0 (DINOv2) | Hugging Face, PyTorch |
| CLIP ViT-B/32 | ~88 M (vision) | 224 px | MIT (OpenAI CLIP) | Hugging Face, PyTorch |

La comparación con DINOv2 y CLIP es orientativa: este checkpoint es una conversión de pesos, no un modelo nuevo, y su ventaja frente a alternativas es la integración con Meristax y la verificación de integridad, no un rendimiento superior demostrado en esta ficha.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo extrae características visuales.
- Licencia DINOv3 License (etiquetada como `other`): no es Apache 2.0 ni MIT; conviene revisar los términos actuales en el enlace oficial antes de uso comercial, ya que pueden cambiar upstream.
- Conversión independiente: no es una release oficial de Meta y no implica endorsement por parte de los autores originales.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria documentada; la única garantía de integridad es la verificación SHA-256 de la carga.
- Dependencia del ecosistema Meristax/JAX: no se publican pesos en formato PyTorch ni GGUF; para otros frameworks hay que recurrir al repositorio upstream.
- Sesgos: al entrenarse sobre imágenes web curadas (LVD-1689M), puede heredar sesgos de representación del dataset original; no se documentan análisis de sesgo en esta ficha.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las características pueden ser poco fiables en dominios muy alejados de la distribución de entrenamiento (por ejemplo, imágenes médicas o satelitales; para satélite existen los modelos SAT-493M).
- Sin capacidades multilingües ni de contexto textual: la fila de idiomas no aplica.
- Caveat de producción: al ser un checkpoint de 28,7 M de parámetros, la calidad de las características densas es inferior a la de los modelos DINOv3 más grandes; para tareas exigentes conviene evaluar variantes mayores de la familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov3-vits16plus-pretrain-lvd1689m
- Modelo upstream: https://huggingface.co/facebook/dinov3-vits16plus-pretrain-lvd1689m
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Repositorio oficial DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
