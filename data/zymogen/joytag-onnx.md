# zymogen/joytag-onnx

## Resumen

JoyTag (ONNX) es una réplica sin modificaciones del modelo JoyTag original de fancyfeast, publicada por zymogen con el objetivo de disponer de una fuente estable de descarga para Zymogen Studio. Se trata de un modelo de clasificación de imágenes orientado al etiquetado automático (image tagging), exportado en formato ONNX para su uso en inferencia directa sin necesidad de PyTorch.

El modelo original está pensado para predecir un conjunto amplio de etiquetas descriptivas sobre una imagen, con un vocabulario de etiquetas definido en el fichero auxiliar `top_tags.txt` (76.752 bytes). El artefacto principal, `model.onnx`, ocupa 366.116.154 bytes (aproximadamente 349 MiB), lo que lo sitúa en un rango de tamaño manejable para despliegue en CPU o GPU de gama media.

La relevancia de este repositorio es operativa: al ser una copia fiel con hashes SHA-256 documentados, permite reproducir pipelines de etiquetado con garantías de integridad. No obstante, la model card no aporta detalles sobre arquitectura interna, datos de entrenamiento, número de parámetros ni protocolo de evaluación, por lo que esta ficha debe tratarse como una descripción del artefacto disponible y no como una evaluación técnica del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de imágenes; no se detalla backbone) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible (se distribuye un único `model.onnx`; no se indican variantes cuantizadas) |
| Idiomas soportados | no disponible (las etiquetas de `top_tags.txt` están en inglés, según el uso habitual de image tagging, no confirmado en la documentación) |
| Licencia | Apache 2.0, heredada del modelo original |
| Formato de pesos | ONNX (`model.onnx`) más fichero de etiquetas `top_tags.txt` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo: no se indica si es un CNN, un transformer de visión (ViT) o un modelo híbrido, ni el número de parámetros o capas. Tampoco se documenta el conjunto de datos de entrenamiento, el número de imágenes o tokens de entrenamiento, ni si se aplicaron técnicas de ajuste como fine-tuning supervisado o preferencias.

Lo único verificable es la procedencia del artefacto: `model.onnx` y `top_tags.txt` son copias exactas de los ficheros publicados en `fancyfeast/joytag` en el commit `6b7f16331a6ccf0fdce37d5a9564715f6e772b22`, con hashes SHA-256 registrados (`f85b7130...e1097` para el modelo y `32b1963a...e01d0` para las etiquetas). Cualquier análisis de arquitectura o entrenamiento debe remitirse al repositorio original de fancyfeast.

## Capacidades

- Clasificación y etiquetado de imágenes: el pipeline declarado es `image-classification` con la etiqueta `image-tagging`.
- Predicción de múltiples etiquetas descriptivas por imagen, usando el vocabulario definido en `top_tags.txt`.
- Ejecución mediante ONNX Runtime, sin dependencia de PyTorch para la inferencia.
- Uso en CPU y GPU compatible con ONNX Runtime (según los providers disponibles en el entorno).
- No se documentan capacidades de generación de texto, visión-lenguaje, tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del etiquetado.

## Casos de uso

- Etiquetado masivo de bibliotecas de imágenes: procesar lotes de imágenes y asignar etiquetas automáticamente para facilitar la búsqueda y organización en un gestor de medios o DAMS.
- Moderación y filtrado de contenido: usar las etiquetas predichas para marcar o filtrar imágenes en flujos de subida de usuarios, combinando varias etiquetas con reglas de negocio.
- Indexación semántica de catálogos de producto: generar etiquetas descriptivas que alimenten un motor de búsqueda o un sistema de recomendaciones basado en atributos visuales.
- Preprocesado para entrenamiento de modelos de difusión: obtener etiquetas de imágenes para construir datasets etiquetados de forma automática antes de un ajuste fino.
- Clasificación automática en archivos personales o corporativos: categorizar fotografías por contenido sin depender de metadatos EXIF ni de descripciones manuales.
- Integración en servicios con requisitos de despliegue ligeros: al estar en ONNX, puede empaquetarse en contenedores compactos o en entornos con ONNX Runtime y sin stack de PyTorch, reduciendo el tamaño de la imagen de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio es una nota de redistribución y no incluye métricas de precisión, recall, F1, mAP ni comparaciones con otros modelos.

## Requisitos de hardware

- Tamaño del artefacto: `model.onnx` ocupa 366.116.154 bytes (aproximadamente 349 MiB), lo que da una cota inferior del orden de 350 MB de memoria para los pesos en precisión del fichero.
- VRAM estimada para inferencia: no disponible en la documentación; como referencia práctica, debe esperarse un consumo del orden del tamaño del fichero más los buffers de activación, que dependen de la resolución de entrada y del batch.
- GPU recomendadas: no indicadas por el autor. El tamaño reducido permite plantear GPU de gama media y consumer (por ejemplo, RTX 3060, RTX 4070, RTX 4090) siempre que el soporte ONNX Runtime y la VRAM disponible cubran el modelo y el batch.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del fichero; no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime (CPU o GPU con los execution providers correspondientes), servidores de inferencia compatibles con ONNX y contenedores ligeros con el runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de clasificación de imágenes de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Tamaño del artefacto | Contexto / entrada | Notas |
|---|---|---|---|---|---|
| zymogen/joytag-onnx | ONNX | Apache 2.0 | 366.116.154 bytes (`model.onnx`) | no disponible | Copia sin cambios de fancyfeast/joytag |
| fancyfeast/joytag | original (no especificado en la información disponible) | Apache 2.0 según la nota de copia | no disponible | no disponible | Repositorio original; fuente de los ficheros |
| Otros modelos de image tagging | no disponible | no disponible | no disponible | no disponible | No se aportan comparativas en la documentación |

No se dispone de datos de rendimiento de ninguno de los modelos citados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo ni del vocabulario de etiquetas; el etiquetado automático puede heredar sesgos del dataset de entrenamiento original, no descrito en esta información.
- Riesgo de alucinación de etiquetas: al ser un clasificador multietiqueta, puede asignar etiquetas plausibles pero incorrectas; conviene aplicar umbrales de confianza y validación por muestreo.
- No hay información sobre resolución de entrada, normalización esperada ni umbrales recomendados; deben consultarse en el repositorio original.
- El vocabulario de etiquetas está fijado en `top_tags.txt`; el modelo no puede predecir etiquetas fuera de ese conjunto.
- Licencia Apache 2.0 heredada del proyecto original: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia. El autor de esta copia pide explícitamente citar y enlazar el trabajo original de fancyfeast en lugar de este repositorio.
- Este repositorio es una réplica de terceros; para correcciones, soporte o documentación actualizada debe acudirse a `fancyfeast/joytag`.
- No se han publicado métricas de evaluación en esta información, por lo que no es posible avalar su calidad en producción sin una evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zymogen/joytag-onnx
- Repositorio original: https://huggingface.co/fancyfeast/joytag
- Fichero `model.onnx` original (commit `6b7f16331a6ccf0fdce37d5a9564715f6e772b22`): https://huggingface.co/fancyfeast/joytag/resolve/6b7f16331a6ccf0fdce37d5a9564715f6e772b22/model.onnx
- Fichero `top_tags.txt` original (mismo commit): https://huggingface.co/fancyfeast/joytag/resolve/6b7f16331a6ccf0fdce37d5a9564715f6e772b22/top_tags.txt
- Perfil del redistribuidor: https://huggingface.co/zymogen
