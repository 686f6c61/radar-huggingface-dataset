# RhizomeResearch/siglip2-vitso400m14-224

## Resumen

SigLIP 2 es una familia de codificadores vision-lenguaje desarrollada por Google Research que extiende el preentrenamiento imagen-texto con pérdida sigmoide de SigLIP incorporando preentrenamiento basado en captioning, autodestilación y predicción enmascarada. El resultado son representaciones con mejor comprensión semántica, localización y características densas, lo que los hace útiles tanto para clasificación y retrieval como para tareas que requieren mapas de activación precisos (segmentación, detección de objetos guiada por texto).

Esta ficha concreta corresponde a `RhizomeResearch/siglip2-vitso400m14-224`, una conversión no oficial de los pesos del codificador de imagen `google/siglip2-so400m-patch14-224` al formato JAX/Equinox de la librería Meristax. No es un modelo generativo ni un modelo multimodal completo: es exclusivamente un extractor de características visuales (pipeline `image-feature-extraction`) con 412 millones de parámetros, parches de 14x14 píxeles y resolución de entrada de 224x224.

Su relevancia es de nicho: permite usar los pesos de SigLIP 2 dentro del ecosistema JAX/Equinox sin depender de PyTorch, algo útil para equipos que ya trabajan con JAX, TPU o pipelines diferenciables en ese framework. Al ser una conversión independiente, conviene tratar la reproducibilidad y el soporte como responsabilidad del conversor, no de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), variante SigLIP 2 (so400m, patch 14, resolución 224) |
| Parametros totales | 412.442.352 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el layout JAX/Equinox; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible en esta ficha (el modelo base SigLIP 2 es multilingüe, pero la model card de esta conversión no lo detalla) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (layout JAX/Equinox, librería `meristax`) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de la familia SigLIP 2 en tamaño "so400m", con parches de 14x14 y entrada de 224x224 píxeles. SigLIP 2 parte del preentrenamiento original de SigLIP con pérdida sigmoide imagen-texto y lo amplía con tres ingredientes adicionales descritos en el paper: preentrenamiento basado en captioning, autodestilación y predicción enmascarada. Estos cambios buscan mejorar la comprensión semántica global, la localización espacial y la calidad de las características densas, que son las que se aprovechan en tareas de segmentación o grounding.

No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO; esos datos pertenecen al paper y a la model card de Google, no a esta conversión. Lo que sí documenta esta ficha es el proceso de conversión: los pesos se transformaron al layout de parámetros JAX/Equinox de Meristax y se almacenaron como safetensors, partiendo de un archivo de Equimo 0.2.3 (`poiretclement/equimo`, revisión `8add307d...`) con SHA-256 `9773cc0d9e40042067cfff7b124812197b17c9e40cdf1c31805818d67bd08e0f`. La carga en Meristax construye el modelo sin asignar pesos aleatorios y verifica cada archivo descargado contra su digest SHA-256.

## Capacidades

- Extracción de características visuales: genera embeddings de imagen adecuados para retrieval, clasificación zero-shot y clustering.
- Comprensión semántica imagen-texto: al derivar de SigLIP 2, los embeddings son comparables con embeddings de texto en el mismo espacio (si se dispone del codificador de texto correspondiente, que no forma parte de este repositorio).
- Características densas: útiles para tareas de localización, segmentación guiada por texto y grounding, según las mejoras que el paper atribuye a SigLIP 2.
- Procesamiento por lotes mediante `jax.vmap` (Meristax procesa un ejemplo no batcheado por llamada).
- Carga en distintas precisiones y dispositivos mediante los argumentos `dtype=` y `device=`.
- No incluye generación de texto, tool calling, razonamiento multi-paso, visión-lenguaje generativa ni modo "thinking"; es un codificador, no un modelo de lenguaje.

## Casos de uso

- Búsqueda visual y retrieval multimodal: indexar un catálogo de imágenes con los embeddings del codificador y recuperar por similitud semántica; encaja porque SigLIP 2 está optimizado para alineación imagen-texto.
- Clasificación zero-shot de imágenes: comparar el embedding de la imagen con embeddings de descripciones textuales de clases, sin reentrenamiento, aprovechando la pérdida sigmoide del preentrenamiento.
- Segmentación y grounding guiado por texto: usar las características densas del ViT para localizar regiones descritas en lenguaje natural, una de las mejoras declaradas de SigLIP 2.
- Moderación de contenido visual: extraer embeddings y entrenar un clasificador ligero encima para detectar categorías de contenido; el coste de inferencia es bajo frente a un modelo generativo.
- Pipelines de investigación en JAX/TPU: integrar el codificador en un stack JAX/Equinox existente sin introducir PyTorch, lo que simplifica el despliegue en aceleradores Google.
- Deduplicación y clustering de imágenes a gran escala: calcular embeddings una vez y agrupar por similitud para limpiar datasets de entrenamiento.
- Sistemas de recomendación visual: representar ítems y consultas en un espacio común para ranking por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas propias ni comparaciones; los resultados de SigLIP 2 publicados por Google corresponden al modelo base y no se han verificado para estos pesos convertidos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 412 millones de parámetros ocupan aproximadamente 1,65 GB solo en pesos; con activaciones y overhead de JAX, un lote pequeño cabe holgadamente en 8 GB. En bf16/fp16 el peso baja a unos 0,83 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB para inferencia en fp32 con lotes moderados; A100, H100 o TPU para throughput alto y lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que el stack JAX/CUDA esté correctamente instalado.
- Opciones de despliegue: la librería `meristax` (JAX/Equinox) es la vía documentada; no se mencionan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RhizomeResearch/siglip2-vitso400m14-224 (esta ficha) | 412 M | imagen 224x224, patch 14 | Apache 2.0 | Hugging Face, JAX/Equinox |
| google/siglip2-so400m-patch14-224 | ~400 M (so400m) | imagen 224x224, patch 14 | Apache 2.0 | Hugging Face, PyTorch (oficial) |
| google/siglip2-base-patch16-256 | ~90 M (base) | imagen 256x256, patch 16 | Apache 2.0 | Hugging Face, PyTorch (oficial) |
| google/siglip-so400m-patch14-384 (SigLIP 1) | ~400 M | imagen 384x384, patch 14 | Apache 2.0 | Hugging Face, PyTorch (oficial) |

La comparación relevante es contra el modelo base oficial: misma arquitectura y mismos pesos de origen, pero distinto framework (JAX/Equinox frente a PyTorch) y distinto nivel de soporte (conversión comunitaria frente a release oficial). Las cifras exactas de parámetros del modelo base no se detallan en la información disponible; el dato de 412.442.352 corresponde a esta conversión.

## Limitaciones y advertencias

- Es una conversión no oficial: no está respaldada por Google y la reproducibilidad depende del conversor y de la revisión de Equimo citada.
- No es un modelo generativo: no produce texto ni respuestas; solo embeddings visuales.
- No incluye el codificador de texto de SigLIP 2, por lo que las tareas imagen-texto requieren obtener ese componente por separado.
- Sesgos: al heredar el preentrenamiento de SigLIP 2, puede reproducir sesgos presentes en los datos web de entrenamiento; no se documentan análisis de sesgo específicos para esta conversión.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas fuera de distribución.
- Limitaciones de idioma: la model card de esta conversión no documenta idiomas; la naturaleza multilingüe del modelo base no está verificada aquí.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso del autor indica que los términos pueden cambiar upstream y que debe consultarse la versión vigente; se requiere atribución según el archivo NOTICE.
- En producción: la verificación SHA-256 y la ausencia de benchmarks propios aconsejan validar el rendimiento en la tarea concreta antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitso400m14-224
- Modelo base oficial: https://huggingface.co/google/siglip2-so400m-patch14-224
- Paper de SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio de big_vision (Google Research): https://github.com/google-research/big_vision
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo de origen Equimo: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
