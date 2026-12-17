# yashwant-das/bert-base-uncased-emotion-classifier

## Resumen

`bert-base-uncased-emotion-classifier` es un modelo de clasificación de emociones en texto en inglés, desarrollado por el usuario yashwant-das, que consiste en un ajuste fino de `google-bert/bert-base-uncased` sobre el conjunto de datos `dair-ai/emotion`. Resuelve una tarea de clasificación de etiqueta única en seis categorías emocionales: sadness, joy, love, anger, fear y surprise. Con 109,5 millones de parámetros y una ventana máxima de 512 tokens, es un modelo compacto y ligero pensado para inferencia rápida en entornos con recursos limitados.

Su relevancia radica en que ofrece un rendimiento sólido (90,5 % de accuracy en el split oficial de test del dataset) con un coste computacional muy bajo, lo que lo hace adecuado para pipelines de análisis de sentimiento y emociones en producción. Está publicado bajo licencia Apache 2.0, aunque el dataset de entrenamiento tiene restricciones adicionales para uso comercial. El modelo se distribuye en formato safetensors y es compatible con la librería transformers y con text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder), `BertForSequenceClassification` |
| Parametros totales | 109.486.854 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (vocabulario uncased) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (modelo); el dataset `dair-ai/emotion` restringe su uso a fines educativos y de investigación |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BERT base, un transformer encoder de 12 capas con atención bidireccional, sobre el que se añade una cabeza de clasificación de secuencias (`BertForSequenceClassification`) con seis clases de salida. Se parte de los pesos preentrenados de `google-bert/bert-base-uncased` y se ajusta sobre el split de entrenamiento de `dair-ai/emotion` (16.000 filas), que el autor dividió de forma estratificada en 11.200 ejemplos de entrenamiento (70 %), 1.600 de validación (10 %) y 3.200 de test (20 %).

El ajuste fino se realizó con Hugging Face `Trainer` (transformers 4.57.6, accelerate 1.16.0) sobre Apple MPS, durante 2 épocas (350 pasos globales), con tasa de aprendizaje 2e-5, tamaño de lote de 64, weight decay de 0,01 y evaluación por época. La pérdida final de entrenamiento fue de 0,6494 y el tiempo total de entrenamiento de 112,28 segundos. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa; se trata de un ajuste fino supervisado convencional sobre una tarea de clasificación.

## Capacidades

- Clasificación de emociones en texto en inglés en una de seis categorías: sadness, joy, love, anger, fear y surprise.
- Clasificación de etiqueta única (single-label): el modelo siempre asigna una de las seis emociones, sin opción de "neutral" o "ninguna".
- Procesamiento de textos de hasta 512 tokens con tokenizador uncased (insensible a mayúsculas).
- Inferencia rápida y de bajo coste gracias a su tamaño compacto (109,5 M de parámetros).
- Integración directa con la librería `transformers` mediante `pipeline` o `AutoModelForSequenceClassification`.
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Análisis de sentimiento y emociones en redes sociales: el modelo puede clasificar mensajes cortos de Twitter (dominio del dataset de entrenamiento) en seis emociones, adecuado para monitorización de opinión pública en inglés con latencia muy baja.
- Moderación de contenido en comunidades online: permite detectar mensajes con carga emocional negativa (anger, fear, sadness) para priorizar revisiones humanas, gracias a su ventana de 512 tokens y a su bajo coste de despliegue.
- Enrutamiento de tickets de atención al cliente: clasificar el estado emocional de las consultas entrantes para derivar casos de frustración o enfado a agentes especializados, usando la inferencia rápida del modelo en CPU o GPU pequeña.
- Investigación en psicología computacional: analizar corpus de texto en inglés para estudiar distribuciones emocionales en estudios académicos, aprovechando que el dataset de entrenamiento está restringido a fines educativos y de investigación.
- Análisis de reseñas de productos: extraer la emoción dominante de opiniones de usuarios en inglés para complementar métricas de satisfacción, con la ventaja de que el modelo cabe en cualquier GPU de consumo.
- Preprocesamiento en pipelines de NLP más amplios: usar las predicciones emocionales como característica adicional para modelos de recomendación o sistemas de resumen, integrándolo vía `pipeline` de transformers en un flujo batch.
- Detección de señales de riesgo en foros: identificar mensajes con alta probabilidad de sadness o fear para activar protocolos de intervención, aunque con cautela por la tasa de falsos negativos en emociones raras como surprise.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset / Split | Métrica | Valor |
|---|---|---|
| dair-ai/emotion (validation) | Accuracy | 0,9006 |
| dair-ai/emotion (validation) | Weighted F1 | 0,8988 |
| dair-ai/emotion (test) | Accuracy | 0,905 |
| dair-ai/emotion (test) | Macro F1 | 0,8467 |
| dair-ai/emotion (test) | Weighted F1 | 0,9039 |

Desglose por emoción en el split oficial de test (2.000 mensajes):

| Emoción | Precision | Recall | F1 | Mensajes |
|---|---|---|---|---|
| sadness | 0,951 | 0,943 | 0,947 | 581 |
| joy | 0,931 | 0,929 | 0,930 | 695 |
| love | 0,776 | 0,786 | 0,781 | 159 |
| anger | 0,884 | 0,916 | 0,900 | 275 |
| fear | 0,853 | 0,906 | 0,879 | 224 |
| surprise | 0,783 | 0,545 | 0,643 | 66 |

Evolución durante el entrenamiento en validación (1.600 ejemplos):

| Época | Validation Loss | Accuracy | Weighted F1 |
|---|---|---|---|
| 1 | 0,4690 | 0,8419 | 0,8259 |
| 2 | 0,2784 | 0,9006 | 0,8988 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (109,5 M de parámetros × 4 bytes), alrededor de 0,25 GB en fp16. El tamaño del repositorio es de 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, así como en GPU de datacenter como A100 o H100, aunque estas últimas están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM; también es viable en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline y AutoModel), text-embeddings-inference (según tags del Hub), y servidores de inferencia compatibles con endpoints de Hugging Face. No se documenta soporte explícito de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor reporta un tiempo de entrenamiento de 112,28 segundos en Apple MPS, pero no datos de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `google-bert/bert-base-uncased` comparte arquitectura y tamaño (110 M de parámetros, contexto de 512 tokens, licencia Apache 2.0), pero está preentrenado para tareas generales de lenguaje y no para clasificación de emociones. No se han encontrado en la información disponible comparativas con otros clasificadores de emociones ajustados sobre `dair-ai/emotion`, por lo que no se presenta tabla comparativa con cifras.

## Limitaciones y advertencias

- Rendimiento desigual por emoción: el recall en `surprise` es solo del 54,5 %, frente al 94,3 % en `sadness`; `love` también obtiene métricas inferiores (F1 de 0,781). Las emociones poco representadas en el dataset se detectan peor.
- Sin clase "neutral": el modelo siempre asigna una de las seis emociones, lo que puede forzar clasificaciones erróneas en textos sin carga emocional clara.
- Idioma y dominio: entrenado únicamente con texto en inglés procedente de mensajes de Twitter (`dair-ai/emotion`), con vocabulario uncased. El rendimiento puede degradarse en otros idiomas, en documentos largos que superen los 512 tokens o en dominios con fraseología muy distinta.
- Sesgos heredados: las predicciones pueden reflejar sesgos sociales, culturales o demográficos presentes tanto en el modelo base `google-bert/bert-base-uncased` como en el dataset de entrenamiento.
- Restricción de licencia del dataset: aunque el modelo se publica bajo Apache 2.0, los autores de `dair-ai/emotion` indican que el dataset debe usarse solo con fines educativos y de investigación, lo que condiciona el uso comercial derivado del entrenamiento.
- Solapamiento en el dataset: 11 textos del split de test aparecen literalmente en el split de train, según advierte el propio autor, lo que puede inflar ligeramente las métricas reportadas.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir etiquetas incorrectas con alta confianza en entradas ambiguas o fuera de dominio.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false` en los metadatos del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashwant-das/bert-base-uncased-emotion-classifier
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/dair-ai/emotion
- Información de licencia del dataset: https://huggingface.co/datasets/dair-ai/emotion#licensing-information
