# Theyoyo84/dinov2-large

## Resumen

`Theyoyo84/dinov2-large` es una réplica de pesos del codificador visual ViT-Large entrenado con el método DINOv2 (aprendizaje autosupervisado sin etiquetas), publicado originalmente por Meta AI en el paper *DINOv2: Learning Robust Visual Features without Supervision* (Oquab et al., 2023). El repositorio pertenece a un usuario particular (Theyoyo84) y redistribuye el modelo bajo licencia Apache 2.0; la model card procede de la versión de Hugging Face del modelo original y no incluye cabezas de clasificación afinadas, solo el tronco del codificador.

El modelo resuelve el problema de obtener representaciones visuales de propósito general sin supervisión: convierte una imagen en una secuencia de parches embebidos y produce un vector de características por imagen (token `[CLS]`) reutilizable en clasificación, segmentación, recuperación o detección mediante una cabeza ligera o mediante vecinos más cercanos. Con 304,4 millones de parámetros, es la variante *large* de la familia DINOv2 (junto a *small*, *base* y *giant*), y su relevancia radica en que ofrece características transferibles competitivas con modelos supervisados y auto-supervisados de su categoría sin necesidad de ajuste fino extensivo.

No es un modelo generativo de texto ni un modelo multimodal: es un codificador de visión puro sin cabecera de lenguaje, por lo que sus usos se limitan a extracción de características, visión por computador clásica y tareas descendentes sobre representaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo encoder, preentrenado con DINOv2 (autosupervisado, sin cabezas afinadas) |
| Parametros totales | 304.368.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de patentes; DINOv2-large usa 518×518 píxeles con parches de 14×14 en la configuración estándar, aunque no consta en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de visión, sin capacidades de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (también con soporte PyTorch según tags) |
| Tamano del repositorio | 2,4 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer (ViT) con estructura de codificador tipo BERT. Cada imagen se divide en parches de tamaño fijo que se incrustan linealmente y se tratan como una secuencia de tokens, a la que se añade un token especial `[CLS]` al inicio y embeddings posicionales absolutos antes de pasar por las capas del codificador Transformer. La salida del token `[CLS]` funciona como representación global de la imagen, mientras que el resto de tokens codifican información local de cada parche.

El entrenamiento se realizó de forma autosupervisada con el método DINOv2, que combina destilación auto-distilada y objetivos de tipo iBOT sobre un gran corpus de imágenes sin etiquetas; el paper original describe el conjunto de datos y los detalles del procedimiento, pero la model card disponible no reproduce números concretos de tokens ni la composición del dataset. El repositorio no contiene cabezas afinadas ni ajuste por RLHF/DPO (no aplica, al no ser un modelo de lenguaje). En esta copia concreta no constan detalles adicionales de entrenamiento más allá de los del paper citado.

## Capacidades

- Extracción de características visuales de propósito general a partir de imágenes en formato RGB.
- Representaciones globales por imagen (token `[CLS]`) exportables como vectores para búsqueda, recuperación y comparación por similitud.
- Representaciones por parche (tokens locales) útiles para tareas densas como segmentación o correspondencia entre imágenes.
- Base para clasificación lineal o con cabeza ligera sobre las características extraídas, sin necesidad de reentrenar el tronco.
- Uso como backbone en tareas descendentes de visión por computador tras ajuste fino.
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades de agente ni modo de pensamiento.
- No dispone de capacidades multilingües ni de procesamiento de audio.

## Casos de uso

- Búsqueda y recuperación de imágenes por similitud: se extrae el vector `[CLS]` de cada imagen y se indexa en un motor vectorial; la ventana de parches del ViT permite representar la escena completa con 304M de parámetros y latencia de inferencia baja.
- Clasificación de imágenes con pocas etiquetas: se congela el tronco y se entrena una regresión logística o una cabeza lineal sobre las características extraídas, lo que reduce el coste de anotación frente a entrenar desde cero.
- Segmentación semántica de imágenes médicas o satelitales: los tokens por parche se usan como entrada de cabezas de segmentación o modelos de correspondencia densa tras ajuste fino.
- Sistemas de control de calidad industrial: detección de defectos mediante comparación de representaciones entre imágenes de referencia y nuevas capturas, sin necesidad de grandes conjuntos etiquetados por defecto.
- Indexación y deduplicación de grandes catálogos visuales: cálculo de embeddings por lotes con un modelo de 2,4 GB en disco y vector de 1024 dimensiones (no disponible en la información proporcionada; conviene verificar la dimensión en la configuración del modelo) para agrupar imágenes cercanas.
- Backbone para modelos de visión-lenguaje o pipelines de detección: integración como codificador visual congelado en etapas previas a un módulo de lenguaje o a un detector (por ejemplo, en cadenas de captioning o grounding).
- Análisis de similitud entre productos o rostros (con las cautelas legales y de sesgo correspondientes): comparación de embeddings entre pares de imágenes para tareas de verificación o agrupamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa de un ViT-Large de 304M parámetros en fp32 y safetensors, la inferencia por lotes pequeños en torno a 1,5–2,5 GB de VRAM es consistente con el tamaño del repositorio (2,4 GB), aunque no se ha confirmado en la ficha.
- GPU recomendadas: no disponible; el modelo es compatible con GPU NVIDIA con al menos ~8 GB de VRAM para lotes pequeños en precisión mixta (estimación orientativa, no confirmada).
- Compatibilidad con GPU de consumo: previsiblemente cabe en tarjetas tipo RTX 3060/4090 en lotes moderados, aunque no consta un dato verificado en la información disponible.
- Opciones de despliegue: inferencia estándar con `transformers` (PyTorch) y `AutoModel`; no consta soporte verificado para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Theyoyo84/dinov2-large | 304.368.640 | no disponible | apache-2.0 | Hugging Face (copia de usuario) | Réplica del DINOv2-large original |
| facebook/dinov2-large | no disponible | no disponible | apache-2.0 (según repositorio original) | Hugging Face | Modelo original de Meta AI; referencia natural de comparación |
| facebook/dinov2-base | no disponible | no disponible | apache-2.0 | Hugging Face | Variante base, menor coste y menor capacidad de representación |
| facebook/dinov2-giant | no disponible | no disponible | apache-2.0 | Hugging Face | Variante giant, mayor coste computacional |

Los datos de parámetros y de rendimiento de las alternativas no están confirmados en la información proporcionada; se recomienda verificar los repositorios oficiales de `facebook/dinov2-*` antes de elegir una variante.

## Limitaciones y advertencias

- Al ser una copia de usuario (`Theyoyo84/dinov2-large`), no se garantiza que los pesos coincidan exactamente con los del repositorio oficial `facebook/dinov2-large`; conviene verificar el hash o la integridad antes de usarlos en producción.
- El modelo no incluye cabezas de clasificación ni pipeline declarado, por lo que requiere cabezas adicionales o ajuste fino para tareas concretas.
- No es un modelo de lenguaje: no se le pueden pedir respuestas textuales, razonamiento ni generación de código.
- Riesgo de sesgo heredado de los datos de imágenes empleados en el preentrenamiento de DINOv2 (no detallados en esta ficha), con posibles efectos en la calidad de las representaciones para determinados dominios.
- La licencia Apache 2.0 permite uso comercial con atribución y sin garantías; no obstante, el autor de la copia no es el equipo original de DINOv2, lo que debe tenerse en cuenta en la trazabilidad de uso.
- No consta información sobre idiomas, cuantización ni requisitos de hardware en el repositorio; cualquier estimación de despliegue debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Theyoyo84/dinov2-large
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Repositorio oficial DINOv2: https://github.com/facebookresearch/dinov2
- Modelo oficial de referencia (mencionado en la model card): https://huggingface.co/facebook/dinov2-large
