# VardaanMaheshwari/rag-poison-detector

## Resumen

rag-poison-detector es un modelo de clasificación de texto publicado en Hugging Face por el usuario VardaanMaheshwari. Por su identificador y su arquitectura, está orientado a detectar contenido envenenado (poisoning) en pipelines de generación aumentada por recuperación (RAG): es decir, identificar fragmentos de texto inyectados maliciosamente en una base de conocimiento vectorial para manipular las respuestas de un LLM. El modelo se distribuye en formato safetensors y es compatible con la librería transformers.

Técnicamente se trata de un derivado de DistilBERT, con 66.955.010 parámetros totales (aproximadamente 67 millones), lo que lo sitúa en la gama de modelos encoder pequeños y rápidos, adecuados para inferencia de baja latencia sobre CPU o GPU modesta. El repositorio ocupa 0,3 GB y la etiqueta arxiv:1910.09700 de la model card apunta al artículo de Lacoste et al. sobre el impacto ambiental del aprendizaje automático, citado en la plantilla estándar de Hugging Face, no a un paper propio del modelo.

La relevancia actual del modelo radica en que aborda un vector de ataque poco cubierto por las herramientas convencionales: la manipulación de la fase de recuperación en sistemas RAG. No obstante, la información pública es muy limitada: la model card es la plantilla autogenerada por Hugging Face, sin datos de entrenamiento, evaluación ni licencia, y el modelo no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de DistilBERT, 6 capas, según la arquitectura base de DistilBERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite 512 tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización dinámica posible vía herramientas estándar de PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo encoder con objetivo de clasificación de texto, coherente con la etiqueta distilbert y el pipeline text-classification. DistilBERT es una destilación de BERT que reduce el número de capas a 6 y los parámetros a unos 66 millones, manteniendo aproximadamente el 97 % del rendimiento de BERT en tareas de comprensión del lenguaje según sus autores originales. El checkpoint aquí descrito tiene 66.955.010 parámetros, cifra consistente con esa arquitectura más una cabeza de clasificación.

No hay información pública sobre el procedimiento de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si se aplicó ajuste fino supervisado, RLHF o DPO. La model card es la plantilla autogenerada por Hugging Face y todos los campos de detalles, datos y evaluación figuran como «More Information Needed». Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.), algo esperable en un encoder de clasificación de este tamaño.

## Capacidades

- Clasificación de texto binaria o multiclase orientada a la detección de contenido envenenado en contextos RAG, según el nombre del modelo.
- Inferencia rápida y de bajo coste gracias a sus ~67 millones de parámetros, apta para CPU.
- Integración con la librería transformers y con text-embeddings-inference (etiqueta endpoints_compatible), lo que permite desplegarlo como endpoint gestionado.
- Compatibilidad con pipelines de Hugging Face para clasificación de texto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un encoder de clasificación, no un modelo generativo).
- Capacidades multilingües: no disponibles; no se especifican idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Filtrado de documentos en pipelines RAG: el modelo se situaría como etapa de verificación entre la recuperación y la generación, clasificando cada fragmento recuperado antes de insertarlo en el prompt del LLM. Su tamaño reducido permite evaluar decenas de fragmentos por consulta sin penalizar la latencia.
- Protección de bases de conocimiento vectoriales: integrado en el proceso de ingesta, podría marcar documentos sospechosos antes de indexarlos, reduciendo el riesgo de envenenamiento persistente.
- Moderación de contenido generado por usuarios en foros o wikis internas: clasificación por lotes de contribuciones para detectar intentos de manipulación dirigidos a asistentes corporativos.
- Auditoría de seguridad de sistemas RAG existentes: análisis retrospectivo de los chunks almacenados para identificar inyecciones previas y priorizar su revisión manual.
- Servicio de clasificación como endpoint HTTP: gracias a la compatibilidad con endpoints y text-embeddings-inference, puede desplegarse como microservicio independiente dentro de una arquitectura de guardarraíles.
- Evaluación comparativa de defensas RAG: uso como línea base en experimentos académicos o de red teaming que midan la eficacia de distintas estrategias de detección de poisoning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, F1 ni comparaciones con otros detectores, y no hay datos públicos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (67 M de parámetros × 4 bytes) y unos 0,15 GB en fp16; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; una RTX 3060, RTX 4090, T4, A10 o A100 son más que suficientes. El modelo está sobredimensionado para estas GPU.
- Cabe holgadamente en GPU de consumo e incluso en CPU: la inferencia en CPU es viable para cargas moderadas.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, exportación a ONNX o TorchScript para optimización, y despliegue como endpoint gestionado de Hugging Face.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, se espera latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rag-poison-detector (este modelo) | 66.955.010 | no disponible | Detección de poisoning en RAG | no disponible | Hugging Face, 0 descargas |
| distilbert-base-uncased | ~66 M | 512 tokens | Clasificación general (base para fine-tuning) | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | ~110 M | 512 tokens | Clasificación general (base para fine-tuning) | Apache 2.0 | Hugging Face, ampliamente usado |
| Detectores de prompt injection genéricos (p. ej. ProtectAI deberta-v3-base-prompt-injection) | ~184 M | 512 tokens | Detección de prompt injection | no disponible / variable | Hugging Face |

La comparación se limita a modelos de la misma familia y tamaño, ya que no se conocen alternativas públicas específicas para detección de poisoning en RAG con métricas verificables. Los datos de rendimiento de este modelo no están publicados, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no haber información sobre el dataset de entrenamiento, no puede evaluarse el sesgo de dominio ni lingüístico.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero existe riesgo de falsos positivos y falsos negativos no cuantificado.
- Limitaciones de contexto o idioma: se desconoce el idioma o idiomas de entrenamiento; la longitud máxima de entrada no está confirmada (DistilBERT base admite 512 tokens).
- Restricciones de licencia para uso comercial: la licencia no está disponible, lo que impide determinar si el uso comercial es legalmente viable; debe contactarse con el autor antes de cualquier despliegue en producción.
- Caveat importante para producción: el modelo tiene 0 descargas y 0 likes, carece de evaluación publicada y su model card es la plantilla autogenerada; no debe considerarse validado para entornos productivos sin una evaluación independiente sobre datos propios.
- Al ser un encoder de clasificación de ~67 M de parámetros, su capacidad para detectar ataques sofisticados o parafraseados es limitada en comparación con clasificadores de mayor tamaño o con LLM como jueces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VardaanMaheshwari/rag-poison-detector
- Artículo citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Documentación de DistilBERT (arquitectura base): https://huggingface.co/distilbert-base-uncased
- Documentación de pipelines de clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
