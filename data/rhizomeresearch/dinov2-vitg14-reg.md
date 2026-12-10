# RhizomeResearch/dinov2-vitg14-reg

## Resumen

DINOv2 ViT-g/14 con registros es un extractor de características visuales basado en un Vision Transformer de 1.136 millones de parámetros, desarrollado originalmente por Meta AI (Facebook Research) y entrenado de forma auto-supervisada sobre 142 millones de imágenes curadas. Este repositorio concreto, publicado por RhizomeResearch, es una conversión independiente de los pesos oficiales de `facebook/dinov2-with-registers-giant` al formato JAX/Equinox de la librería Meristax, almacenada en safetensors.

El modelo resuelve el problema de obtener representaciones visuales de propósito general que funcionen congeladas (sin fine-tuning) en tareas como clasificación, recuperación de imágenes, segmentación semántica y estimación de profundidad. La variante "con registros" incorpora los tokens de registro introducidos en el trabajo *Vision Transformers Need Registers*, que eliminan los artefactos de alta norma en los mapas de características y mejoran la calidad de las representaciones densas.

Es relevante para equipos que trabajan en el ecosistema JAX y necesitan un backbone visual de referencia sin depender de PyTorch. La arquitectura es un transformer puro de visión con parches de 14x14 y 1.136 millones de parámetros, sin ventana de contexto en el sentido de los modelos de lenguaje: procesa una imagen por invocación y la salida es un conjunto de embeddings de parche más un token CLS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-g/14) con tokens de registro, auto-supervisado |
| Parametros totales | 1.136.486.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada configurable, típicamente 518x518) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la conversión admite `dtype=` al cargar) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (heredada del upstream DINOv2) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo "giant" con parches de 14x14, 40 capas, dimensión de embedding de 1536 y 24 cabezas de atención, lo que suma 1.136 millones de parámetros. Sigue el paradigma de auto-destilación auto-supervisada de DINOv2: dos redes (estudiante y profesor) se entrenan con una pérdida de destilación sobre vistas aumentadas de la misma imagen, combinada con pérdidas de image-level y patch-level. El entrenamiento original utilizó 142 millones de imágenes curadas (LVD-142M) sin etiquetas.

La innovación específica de esta variante es la incorporación de tokens de registro: cuatro tokens adicionales que se concatenan a la secuencia de parches y que absorben los artefactos de alta norma que aparecían en los mapas de atención de los ViT auto-supervisados. Esto produce mapas de características más limpios, lo que se traduce en mejor rendimiento en tareas densas como segmentación y estimación de profundidad. Los pesos de este repositorio se convirtieron al layout de parámetros de Meristax (JAX/Equinox) desde un archivo de Equimo 0.2.3, con verificación de integridad SHA-256 de cada fichero descargado.

## Capacidades

- Extracción de características visuales de propósito general a partir de imágenes, con salida de embeddings por parche y token CLS.
- Clasificación de imágenes con el modelo congelado (linear probing o k-NN sobre las características extraídas).
- Recuperación de imágenes (image retrieval) mediante similitud de embeddings.
- Segmentación semántica y estimación de profundidad usando las características densas por parche.
- Detección de correspondencias y tareas de matching visual.
- Funciona como backbone congelado para pipelines de visión por computador sin necesidad de reentrenamiento.
- Compatible con `jax.vmap` para procesar lotes de imágenes en JAX.
- Carga con control de precisión (`dtype=`) y dispositivo (`device=`) para aceleradores.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Búsqueda visual inversa en catálogos de producto: se extraen embeddings de cada imagen del catálogo y del query del usuario; la similitud coseno sobre las características del modelo permite recuperar los productos visualmente más cercanos sin entrenar un clasificador específico.
- Moderación de contenido visual: el modelo congelado sirve como extractor para un clasificador ligero (regresión logística o MLP) que detecta categorías problemáticas; su naturaleza auto-supervisada generaliza bien a dominios no vistos.
- Segmentación semántica en imágenes médicas o de satélite: las características densas por parche alimentan una cabeza de segmentación ligera; los tokens de registro reducen artefactos en las fronteras entre regiones.
- Estimación de profundidad monocular: las representaciones del ViT-g/14 con registros se usan como entrada a un decodificador de profundidad, aprovechando la calidad de los mapas de características limpios.
- Preprocesado en pipelines de visión industrial: extracción de embeddings para detección de anomalías o control de calidad, comparando la distancia de una imagen nueva respecto a la distribución de referencia.
- Backbone para investigación en JAX: equipos que desarrollan modelos multimodales en Equinox pueden usar este checkpoint como torre visual sin salir del ecosistema JAX, evitando la dependencia de PyTorch.
- Indexación y deduplicación de grandes colecciones de imágenes: los embeddings permiten agrupar y eliminar duplicados visuales a escala mediante búsqueda aproximada de vecinos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de rendimiento específicas para esta conversión; los resultados del modelo original pueden consultarse en el paper de DINOv2 (arXiv:2304.07193) y en el paper de registros (arXiv:2309.16588).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 4,5 GB solo para los pesos, más activaciones; en la práctica se recomienda al menos 8-10 GB para una imagen a resolución 518x518.
- En bf16/fp16 la huella de pesos baja a unos 2,3 GB, permitiendo inferencia en GPUs consumer de 8 GB o más.
- GPU recomendadas: A100 (40/80 GB) o H100 para lotes grandes y alta resolución; RTX 4090 (24 GB) para lotes moderados; RTX 3090/4080 (16-24 GB) para inferencia individual.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superior con precisión reducida y lotes pequeños.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía nativa; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que están orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/dinov2-vitg14-reg (este) | 1.136 M | imagen, resolución configurable | Apache 2.0 | safetensors (JAX) | Hugging Face, ecosistema Meristax |
| facebook/dinov2-with-registers-giant | 1.136 M | imagen, resolución configurable | Apache 2.0 | PyTorch (safetensors/bin) | Hugging Face, ecosistema PyTorch |
| facebook/dinov2-giant | 1.136 M | imagen, resolución configurable | Apache 2.0 | PyTorch | Hugging Face |
| google/vit-large-patch16-224 | 307 M | imagen 224x224 | Apache 2.0 | PyTorch | Hugging Face |

La diferencia principal frente al checkpoint oficial de Meta es el formato: este repositorio ofrece los pesos en layout JAX/Equinox para Meristax, mientras que el upstream está pensado para PyTorch. El rendimiento debería ser equivalente al ser una conversión directa, aunque no se han publicado validaciones comparativas en la información disponible.

## Limitaciones y advertencias

- Es un modelo exclusivamente de visión: no genera texto, no procesa lenguaje y no soporta tool calling ni agentes.
- No se han publicado evaluaciones de sesgo para esta conversión; los sesgos del dataset LVD-142M subyacente pueden propagarse a las características extraídas.
- Riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero las características pueden producir predicciones erróneas en dominios muy alejados de la distribución de entrenamiento (por ejemplo, imágenes médicas especializadas o microscopía).
- La licencia Apache 2.0 permite uso comercial, pero es una conversión independiente: no es una release oficial de Meta y no implica endorsement de los autores originales. Los términos pueden cambiar upstream; conviene verificar la versión actual del LICENSE de DINOv2.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la conversión.
- La integración está limitada al ecosistema Meristax/JAX; no hay soporte documentado para PyTorch, ONNX ni otros runtimes.
- La resolución de entrada y el número de tokens de registro deben respetarse según la configuración original; alterarlos puede degradar la calidad de las características.
- No se documentan tipos de cuantización soportados más allá del cambio de `dtype` al cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vitg14-reg
- Modelo upstream: https://huggingface.co/facebook/dinov2-with-registers-giant
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Licencia DINOv2: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
