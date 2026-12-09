# Onic17/indobert-dramabox-sentiment

## Resumen

IndoBERT-dramabox-sentiment es un modelo de clasificación de texto publicado en Hugging Face por el usuario Onic17. Se trata de un fine-tuning de la familia BERT (la etiqueta `bert` y la referencia al paper de BERT, arXiv:1910.09700, así como la arquitectura safetensors de 124.442.882 parámetros, apuntan a IndoBERT, el modelo BERT preentrenado para indonesio). El nombre sugiere que se ha ajustado para análisis de sentimiento sobre contenido relacionado con "DramaBox", una plataforma de series cortas de origen asiático.

El modelo resuelve una tarea concreta: clasificación de texto (pipeline `text-classification`), presumiblemente para determinar la polaridad del sentimiento en reseñas, comentarios o textos asociados a dicha plataforma. Con unos 124 millones de parámetros, es un modelo compacto, adecuado para inferencia de bajo coste y despliegue en CPU o GPU de gama media.

La relevancia de esta ficha es limitada por la escasez de documentación: la model card es la plantilla automática de Hugging Face, sin datos de entrenamiento, licencia, idiomas ni evaluación. No obstante, su tamaño, formato y arquitectura permiten caracterizarlo técnicamente y encuadrarlo en el ecosistema de modelos BERT multilingües/indonesios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), presumiblemente IndoBERT; confirmado por tag `bert` y referencia a arXiv:1910.09700 |
| Parametros totales | 124.442.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los modelos BERT base suelen usar 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | no disponible (por el nombre, probablemente indonesio; no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 0,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT, con 124,4 millones de parámetros, lo que coincide con la configuracion de un BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion). El tag `bert` y la cita a arXiv:1910.09700 (el paper original de BERT, Devlin et al., 2019) confirman esta familia. Por el nombre, el checkpoint base es IndoBERT, el modelo BERT preentrenado sobre corpus en indonesio, y sobre él se habria aplicado un fine-tuning supervisado para clasificacion de sentimiento.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, hiperparametros, ni si se emplearon tecnicas como RLHF o DPO (poco habituales en clasificadores BERT). Tampoco se documenta el numero de clases de salida ni el esquema de etiquetas. La model card es la plantilla autogenerada, con todos los campos marcados como "[More Information Needed]".

## Capacidades

- Clasificacion de texto: etiquetado de sentimiento (polaridad) sobre fragmentos de texto, segun el pipeline `text-classification`.
- Inferencia ligera: 124 M de parametros permiten ejecucion rapida en CPU y GPU modestas.
- Embeddings de texto: al ser un encoder BERT, puede extraerse la representacion del token [CLS] o de la capa oculta para tareas de similitud o clustering.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles (segun tags del repositorio).
- Multilingue: no confirmado; probablemente limitado a indonesio por el checkpoint base.
- Tool calling / function calling: no soportado (no es un modelo generativo).
- Agentes y razonamiento multi-paso: no aplica.
- Vision, audio, thinking mode: no soportado.

## Casos de uso

- Analisis de sentimiento de resenas de series: clasificar comentarios de usuarios sobre capitulos o series de DramaBox para medir satisfaccion y detectar quejas recurrentes.
- Monitorizacion de redes sociales: procesar menciones y comentarios en indonesio (si el idioma se confirma) para detectar sentimentos negativos y priorizar respuestas de atencion al cliente.
- Moderacion de contenido: filtrar comentarios toxicos o negativos en plataformas de streaming de series cortas, usando la salida del clasificador como senal de triaje.
- Analitica de producto: agregar la polaridad de miles de resenas para generar informes de sentimiento por titulo, temporada o region.
- Clasificacion por lotes de bajo coste: al ser un modelo de 124 M, puede procesar grandes volumenes en CPU con latencia aceptable, sin necesidad de GPU.
- Base para fine-tuning adicional: punto de partida para ajustar a dominios vecinos (resenas de otras plataformas, otros idiomas del sudeste asiatico) con pocos datos.
- Extraccion de embeddings para busqueda semantica: usar las representaciones del encoder para indexar resenas y recuperar opiniones similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (accuracy, F1, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,5 GB (124 M parametros x 4 bytes); en fp16, unos 0,25 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100). El modelo no aprovecha GPUs de gama alta por su tamano.
- CPU: viable para inferencia en produccion con throughput moderado; adecuado para despliegues sin GPU.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (segun tags), ONNX Runtime, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput: no disponibles; por el tamano, se espera del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onic17/indobert-dramabox-sentiment | 124,4 M | no disponible | Clasificacion de sentimiento | no disponible | Hugging Face |
| IndoBERT base (indobenchmark/indobert-base-p1) | ~124 M | 512 tokens | Modelo base (fine-tuneable) | no disponible en la informacion | Hugging Face |
| mBERT (bert-base-multilingual-cased) | ~178 M | 512 tokens | Modelo base multilingue | Apache 2.0 (segun el original) | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 tokens | Modelo base multilingue | MIT (segun el original) | Hugging Face |

No hay datos de rendimiento del modelo de Onic17 para comparar metricas; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es la plantilla autogenerada, sin informacion de entrenamiento, evaluacion ni uso previsto.
- Licencia no especificada: no se puede garantizar el uso comercial sin contactar con el autor.
- Idiomas no confirmados: aunque el nombre sugiere indonesio, no hay declaracion oficial; usarlo con otros idiomas puede dar resultados pobres.
- Riesgo de alucinacion: bajo en sentido estricto (es un clasificador, no genera texto), pero puede producir etiquetas erroneas con alta confianza si el dominio de entrada difiere del de entrenamiento.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos de genero, region o contenido.
- Sin datos de calibracion: no se conoce la fiabilidad de las probabilidades de salida.
- Modelo con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por la comunidad.
- Fecha de creacion futura (2026-12-09) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Onic17/indobert-dramabox-sentiment
- Paper de BERT (referenciado en tags): https://arxiv.org/abs/1910.09700
- IndoBERT (modelo base probable): https://huggingface.co/indobenchmark/indobert-base-p1
- Documentacion de text-classification en transformers: https://huggingface.co/docs/transformers/tasks/sequence_classification
