# strangelab/siglip2-base-patch16-naflex-fp16-storage

## Resumen

SigLIP 2 Base NaFlex es un modelo de visión-lenguaje desarrollado originalmente por Google, diseñado para tareas de clasificación de imágenes zero-shot y emparejamiento imagen-texto. Esta versión concreta, publicada por Strange Lab, es una conversión de almacenamiento que conserva los pesos del checkpoint original de Google pero en formato FP16, reduciendo el tamaño de descarga aproximadamente a la mitad (750,52 MB frente a 1500,99 MB del original). No se trata de un modelo nuevo ni de un reentrenamiento, sino de un empaquetado optimizado para reducir el peso en disco y en red.

El modelo mantiene ambos codificadores (imagen y texto), los escalares de puntuación y el tokenizador y procesador de imágenes originales. Está pensado para desarrolladores que necesitan desplegar clasificación zero-shot de imágenes con un consumo de almacenamiento menor, sin renunciar a la fidelidad respecto al checkpoint de referencia. La arquitectura subyacente es SigLIP 2 con variante NaFlex (procesamiento de parches flexible), con aproximadamente 375 millones de parámetros totales.

La relevancia de esta ficha radica en que documenta una alternativa de despliegue ligera para pipelines de visión, con verificación empírica de que las decisiones de recuperación imagen-texto coinciden al 100% con el modelo original de Google en los conjuntos de prueba empleados. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language dual encoder, variante NaFlex) |
| Parámetros totales | 375.234.050 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (pesos); cálculo en FP32 en el loader de CPU probado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos del checkpoint `google/siglip2-base-patch16-naflex`. SigLIP 2 es una familia de modelos de emparejamiento imagen-texto que emplea dos codificadores independientes (uno visual y otro textual) entrenados con una función de pérdida sigmoidea, en lugar del softmax contrastivo usado en CLIP. La variante NaFlex permite procesar imágenes con resoluciones y número de parches flexibles, lo que mejora la adaptación a distintas relaciones de aspecto.

Esta versión concreta no introduce cambios arquitectónicos ni reentrenamiento: Strange Lab convirtió los pesos existentes de Google a FP16 para almacenamiento. El paquete conserva ambos codificadores, los escalares de puntuación y el tokenizador y procesador de imágenes originales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esos detalles pertenecen al modelo base de Google y no se incluyen en la información proporcionada.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas de texto candidatas a una imagen sin entrenamiento específico.
- Emparejamiento imagen-texto bidireccional: recuperación de la imagen más probable para un texto y del texto más probable para una imagen.
- Procesamiento de imágenes con parches flexibles (NaFlex), adaptable a distintas resoluciones y relaciones de aspecto.
- Uso mediante pipeline de Transformers (`zero-shot-image-classification`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes entrantes contra un conjunto de etiquetas predefinidas (por ejemplo, "contenido seguro", "violencia", "desnudo") sin necesidad de entrenar un clasificador específico, aprovechando la naturaleza zero-shot del modelo.
- Etiquetado automático de catálogos de producto: asignar categorías textuales a imágenes de inventario comparando cada imagen con una lista de etiquetas candidatas, con la ventaja de que el peso de 750 MB reduce los requisitos de almacenamiento en despliegues con muchas réplicas.
- Búsqueda visual en aplicaciones de galería: indexar imágenes por su representación y recuperar la más afín a una consulta textual, usando los codificadores emparejados del paquete.
- Filtrado y organización de archivos multimedia: clasificar lotes de fotos (por ejemplo, "dos gatos", "un avión", "un mando") para organizar bibliotecas personales o repositorios de imágenes.
- Verificación de coincidencia imagen-descripción en pipelines de datos: comprobar si una descripción textual corresponde a una imagen antes de incluirla en un dataset de entrenamiento, aprovechando la coincidencia del 100% con el modelo original en las pruebas de recuperación.
- Despliegue en entornos con restricciones de almacenamiento: servir clasificación zero-shot en contenedores o dispositivos donde el tamaño de la imagen Docker es crítico, ya que el paquete pesa aproximadamente la mitad que el checkpoint original.
- Prototipado rápido de aplicaciones de visión: integrar clasificación de imágenes en demos o pruebas de concepto usando el pipeline de Transformers con una sola llamada, sin necesidad de fine-tuning.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index declarado por el autor. Las métricas miden la concordancia con el checkpoint original de Google, no el rendimiento absoluto del modelo en tareas estándar.

| Métrica | Valor |
|---|---|
| Descarga de pesos (MB) | 750,52 |
| Descarga de pesos de referencia (MB) | 1500,99 |
| Concordancia de la primera imagen y el primer texto, 96 fotos COCO (%) | 100 en cada dirección |
| Concordancia de la primera imagen y el primer texto, 32 fotos Open Images (%) | 100 en cada dirección |

El autor indica que el pipeline estándar eligió la misma etiqueta principal en las 12 pruebas de tres etiquetas. Estas comprobaciones miden la concordancia en las fotos seleccionadas; el rendimiento en tiempo de ejecución en CPU y en otro hardware quedó fuera de los criterios de publicación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 375 millones de parámetros en FP16, los pesos ocupan aproximadamente 750 MB, por lo que caben holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para FP16; el modelo también se ejecuta en CPU (el autor probó el loader de CPU en FP32).
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: pipeline de Transformers, endpoints compatibles; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento en tiempo de ejecución no formó parte de los criterios de publicación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/siglip2-base-patch16-naflex-fp16-storage | 375.234.050 | no disponible | safetensors (FP16) | Apache 2.0 | Hugging Face |
| google/siglip2-base-patch16-naflex | no disponible en la información | no disponible | no disponible | Apache 2.0 (según modelo base) | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- El modelo es una conversión de almacenamiento, no un modelo reentrenado; cualquier limitación del checkpoint original de Google se hereda.
- Las métricas de concordancia (100%) se obtuvieron en paneles reducidos (96 fotos COCO y 32 Open Images) y miden acuerdo con el original, no calidad absoluta.
- El rendimiento en tiempo de ejecución (latencia, throughput) no fue evaluado por el autor y no está disponible.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base de Google.
- El paquete no incluye fotos ni archivos de leyendas de evaluación; los datos de prueba pertenecen a COCO y Localized Narratives.
- Para índices solo de imagen, el autor remite a un codificador visual más pequeño (`siglip2-base-patch16-naflex-vision-fp16`), lo que implica que este paquete incluye ambos codificadores y no es óptimo si solo se necesita el visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/siglip2-base-patch16-naflex-fp16-storage
- Modelo base de Google: https://huggingface.co/google/siglip2-base-patch16-naflex/tree/b53b807d3a2d5e2b3911292f2d69e5341cdc064c
- Codificador visual más pequeño: https://huggingface.co/strangelab/siglip2-base-patch16-naflex-vision-fp16
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/siglip2-base-patch16-naflex-fp16-storage/blob/e148ba6e9ad73f2c035bb7e71be450ca87c7fe8b/README.md
- COCO (referencias de evaluación): https://cocodataset.org/#captions-2015
- Localized Narratives: https://google.github.io/localized-narratives/
