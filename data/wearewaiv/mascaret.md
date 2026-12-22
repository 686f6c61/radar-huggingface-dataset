# wearewaiv/mascaret

## Resumen

Mascaret (`wearewaiv/mascaret`) es un modelo de visión por computador especializado en patología digital, publicado por el equipo de WeAreWaiv. Se trata de un encoder afinado (*finetuned_encoder*) a partir del modelo base `kaiko-ai/midnight`, orientado a la extracción de características de imagen (*image-feature-extraction*) y no a la generación de texto. Su propósito es transformar recortes de imagen de portaobjetos histopatológicos en representaciones vectoriales útiles para tareas downstream como clasificación de tejido, búsqueda por similitud o entrenamiento de modelos predictivos sobre datos de patología.

El modelo cuenta con 1.136.480.768 parámetros (aproximadamente 1,14 mil millones), lo que lo sitúa en la gama de encoders de tamaño medio, manejable en GPUs de consumo con cuantización adecuada. Se distribuye en formato `safetensors` dentro de la librería `transformers` y con código personalizado (`custom_code`), lo que implica que la carga requiere confiar en la implementación remota del repositorio. El acceso está restringido: es necesario aceptar las condiciones de uso en Hugging Face antes de descargar los pesos.

Su relevancia radica en que los encoders específicos de patología son escasos y costosos de entrenar; un modelo afinado sobre un backbone médico como `midnight` permite reutilizar representaciones adaptadas al dominio histológico sin partir de cero, algo valioso para laboratorios y desarrolladores que construyen pipelines de análisis de imagen clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión (transformer de imagen, derivado de `kaiko-ai/midnight`); detalles internos no disponibles |
| Parametros totales | 1.136.480.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de extracción de características de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (modelo de visión, sin interfaz de texto documentada) |
| Licencia | Other (licencia personalizada; acceso restringido con aceptación de condiciones) |
| Formato de pesos | safetensors |
| Pipeline | image-feature-extraction |
| Modelo base | kaiko-ai/midnight |
| Tamano del repositorio | 4,6 GB |
| Libreria | transformers (con `custom_code`) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La información disponible indica que Mascaret es un *finetuned encoder* derivado de `kaiko-ai/midnight`, un modelo base orientado a patología. No se documenta en la ficha del Hub la arquitectura interna concreta (número de capas, dimensión de embeddings, mecanismo de atención, resolución de entrada ni estrategia de parcheo), por lo que estos datos deben considerarse no disponibles. El etiquetado `custom_code` sugiere que el modelo requiere código específico del repositorio para su carga e inferencia, probablemente porque redefine clases o métodos respecto a los modelos estándar de `transformers`.

Tampoco se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset histopatológico, el uso de técnicas de ajuste supervisado o preferencias (RLHF/DPO), ni innovaciones técnicas como atención lineal o decodificación especulativa. Dado que el pipeline declarado es `image-feature-extraction`, el entrenamiento probablemente consistió en un ajuste contrastivo o supervisado sobre pares imagen-etiqueta o imagen-texto de patología, pero esto es una inferencia y no un dato confirmado en la información proporcionada.

## Capacidades

- Extracción de características vectoriales (*embeddings*) a partir de imágenes de patología digital.
- Generación de representaciones de imagen aptas para tareas downstream: clasificación, recuperación por similitud, clustering y regresión sobre tejido.
- Especialización de dominio en imágenes histopatológicas, heredada del backbone `midnight` y reforzada con el ajuste fino.
- Integración con el ecosistema `transformers` mediante `AutoModel` y código personalizado del repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, modo *thinking* ni procesamiento de audio.
- Capacidades multilingües: no aplicables ni documentadas (modelo de visión sin salida textual).

## Casos de uso

- Clasificación de tejido en pipelines de patología digital: el encoder genera embeddings de cada recorte de portaobjetos que alimentan un clasificador ligero (regresión logística o MLP) entrenado para distinguir tipos de tejido o detectar anomalías, aprovechando que las representaciones ya están adaptadas al dominio histológico.
- Búsqueda por similitud de casos: indexar los embeddings de una base de imágenes histopatológicas en un motor vectorial (FAISS, Milvus) para recuperar casos morfológicamente parecidos y apoyar la revisión de diagnósticos previos.
- Preentrenamiento de modelos predictivos con pocas etiquetas: usar los embeddings como entrada congelada de un modelo pequeño cuando el número de muestras etiquetadas es reducido, reduciendo el coste de entrenamiento frente a partir de un backbone genérico.
- Control de calidad y agrupamiento de portaobjetos: agrupar recortes por similitud para detectar artefactos de tinción, duplicados o lotes atípicos antes de alimentar un pipeline de análisis.
- Extracción de características para modelos multimodales de patología: servir como torre visual en arquitecturas que combinan imagen e informes clínicos, sustituyendo encoders generalistas por uno especializado.
- Investigación en representaciones histológicas: generar un banco de embeddings reproducible para estudios de interpretabilidad, análisis de sesgos o comparación de backbones en tareas de patología computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 4,5 GB solo para pesos (1,14 mil millones de parámetros), más memoria para activaciones y lotes de imagen; en fp16/bf16 bajaría a unos 2,3 GB de pesos.
- GPU recomendadas para producción: NVIDIA A100, H100 o L40S si se procesan lotes grandes de recortes de portaobjetos; para desarrollo, una RTX 4090 o RTX 3090 es suficiente.
- Compatibilidad con GPU de consumo: sí, el modelo cabe en GPUs de 8-12 GB en fp16 para lotes pequeños; en fp32 conviene disponer de al menos 12-16 GB.
- Opciones de despliegue: inferencia directa con `transformers` (requiere `trust_remote_code` por el `custom_code`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además están orientadas a modelos de lenguaje y no a encoders de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wearewaiv/mascaret | 1,14 mil millones | No disponible | Extracción de características en patología | Other (gated) | Hugging Face, acceso restringido |
| kaiko-ai/midnight | No disponible | No disponible | Patología (modelo base) | No disponible | Hugging Face |
| Encoders de visión genéricos (p. ej. ViT) | Variable (86 M - 632 M) | No aplica | Extracción de características generales | Variable | Amplia |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; `kaiko-ai/midnight` es el único modelo directamente relacionado documentado, y actúa como base de Mascaret.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado sobre datos de patología, puede heredar sesgos de los conjuntos de imágenes utilizados (tinciones, escáneres, poblaciones).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero los embeddings pueden producir agrupaciones o clasificaciones erróneas si se usan fuera del dominio histológico para el que fueron ajustados.
- Limitaciones de contexto e idioma: no aplicables; el modelo procesa imagen y no texto.
- Restricciones de licencia: licencia "other" con acceso restringido; es obligatorio aceptar las condiciones en Hugging Face y revisar los términos antes de cualquier uso comercial o clínico.
- Código personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de desplegarlo en producción.
- Uso clínico: no se documenta validación regulatoria ni certificación médica; no debe emplearse como herramienta diagnóstica sin evaluación independiente y supervisión profesional.
- Documentación escasa: faltan detalles de arquitectura, entrenamiento y evaluación que impiden reproducir el ajuste fino o estimar su rendimiento de forma fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wearewaiv/mascaret
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Referencia arXiv indicada en los tags: arxiv:2607.22861 (no verificada en la información proporcionada)
