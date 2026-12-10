# ronke21/HEntailment-multilingual-e5-large

## Resumen

HEntailment-multilingual-e5-large es un encoder XLM-RoBERTa afinado para inferencia de lenguaje natural (NLI) en hebreo, con tres etiquetas: implicación, contradicción y neutralidad. Lo desarrolla Ron Keinan en el marco de una investigación con Reut Tsarfaty, y parte del modelo base intfloat/multilingual-e5-large, sobre el que se aplica un ajuste fino completo con cabeza de clasificación. El modelo resuelve la tarea de determinar la relación lógica entre un par (premisa, hipótesis) en hebreo, un idioma con escasa cobertura en recursos NLI.

La relevancia del modelo radica en su evaluación sobre cinco conjuntos de test en hebreo, con resultados de macro-F1 que van desde 0,969 en HeQ hasta 0,360 en LCHAIM traducido. El checkpoint publicado corresponde a la semilla 42 de una configuración entrenada con tres semillas; el artículo compara la media de las tres ejecuciones. Con 559,9 millones de parámetros, es un modelo de tamaño medio que cabe en GPUs de consumo con cuantización.

El modelo se distribuye con licencia Apache 2.0, aunque la licencia del modelo base también aplica. Está pensado como componente de clasificación en pipelines de NLP en hebreo, no como modelo generativo: no produce texto, sino una etiqueta por par de frases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa con cabeza de clasificación de secuencias |
| Parámetros totales | 559.893.507 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del tokenizador del modelo base; no especificado en la model card) |
| Tipos de cuantización | no disponible (no se documentan en la model card; al ser safetensors, admite cuantización posterior con herramientas externas) |
| Idiomas soportados | hebreo (he); el modelo base es multilingüe |
| Licencia | Apache 2.0 (aplica también la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa derivado de intfloat/multilingual-e5-large, con una cabeza de clasificación para tres clases. Se realizó un ajuste fino completo (full fine-tuning) con tasa de aprendizaje 2e-5, tamaño de lote 32 y hasta 20 épocas, seleccionando el mejor checkpoint por macro-F1 en el conjunto de desarrollo, con semilla 42. La entrada es un par de frases (premisa, hipótesis) y las etiquetas son 0 para implicación, 1 para contradicción y 2 para neutralidad.

El entrenamiento se hizo sobre el dataset HEntailment, agrupando las cinco fuentes en 15.000 filas balanceadas por clase. La model card no detalla la composición exacta del dataset ni el número de tokens de entrenamiento. El artículo asociado (arXiv:2611.37176) describe la configuración y la evaluación sobre múltiples semillas, pero la información disponible no incluye detalles sobre RLHF, DPO ni innovaciones arquitectónicas adicionales.

## Capacidades

- Clasificación de pares de frases en hebreo en tres clases: implicación, contradicción y neutralidad.
- Inferencia de lenguaje natural (NLI) sobre premisa e hipótesis.
- Evaluación sobre cinco conjuntos de test en hebreo: HeQ, QASem, HeSum, HebSummaries y Hebrew-Paraphrase, además de dos conjuntos traducidos (HebNLI y LCHAIM).
- Soporte multilingüe heredado del modelo base, aunque el ajuste fino se centra en hebreo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de contradicciones en textos en hebreo: dado un par de frases, el modelo devuelve la etiqueta de contradicción, útil para verificación de hechos y control de coherencia en documentos.
- Filtrado de pares pregunta-respuesta en sistemas de QA en hebreo: se puede comprobar si una respuesta candidata implica la pregunta o la contradice antes de mostrarla al usuario.
- Evaluación de resúmenes automáticos en hebreo: comparar el resumen generado con el texto original para detectar implicación o contradicción, usando los conjuntos HeSum y HebSummaries como referencia.
- Detección de paráfrasis en hebreo: el modelo rinde bien en Hebrew-Paraphrase (0,929 de macro-F1), por lo que sirve para agrupar o deduplicar textos similares.
- Moderación de contenido y coherencia en foros o comentarios: comprobar si una respuesta contradice la premisa de un hilo.
- Componente en pipelines de extracción de información: clasificar relaciones entre pares de entidades o frases en documentos hebreos.
- Investigación en NLI multilingüe: servir como baseline o punto de comparación para experimentos de transferencia entre tareas e idiomas.

## Benchmarks y rendimiento

Resultados de macro-F1 en test según la model card. La columna "este modelo" corresponde al checkpoint con semilla 42; la columna "artículo" es la media ± desviación estándar sobre las semillas 42, 43 y 44.

| Conjunto de test | Este modelo (semilla 42) | Artículo (media ± SD) |
|---|---:|---:|
| HeQ | 0,969 | 0,974 ± 0,002 |
| QASem | 0,905 | 0,901 ± 0,008 |
| HeSum | 0,823 | 0,843 ± 0,002 |
| HebSummaries | 0,792 | 0,803 ± 0,005 |
| Hebrew-Paraphrase | 0,929 | 0,934 ± 0,002 |
| HebNLI (traducido) | 0,388 | 0,437 ± 0,022 |
| LCHAIM (traducido) | 0,360 | 0,330 ± 0,009 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (559,9 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- VRAM estimada en fp16/bf16: alrededor de 1,1 GB para pesos.
- VRAM estimada en int8: alrededor de 0,6 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 no son necesarias pero ofrecen mayor throughput en lotes grandes.
- Cabe en GPUs de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores con 6-8 GB de VRAM.
- Opciones de despliegue: transformers con AutoModelForSequenceClassification, ONNX Runtime, TorchScript, o servidores de inferencia como TGI (con soporte de clasificación) y pipelines de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronke21/HEntailment-multilingual-e5-large | 559,9 M | no disponible | NLI en hebreo (3 clases) | Apache 2.0 | Hugging Face |
| intfloat/multilingual-e5-large (base) | 559,9 M | no disponible | Embeddings multilingües | MIT (según el modelo base) | Hugging Face |
| Modelos NLI multilingües tipo XLM-R large | ~560 M | no disponible | NLI multilingüe | variable según autor | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos con otros modelos NLI específicos para hebreo, por lo que la comparativa de rendimiento se limita a los datos del artículo citado.

## Limitaciones y advertencias

- El rendimiento cae de forma notable en conjuntos traducidos: HebNLI traducido obtiene 0,388 y LCHAIM traducido 0,360, lo que indica poca robustez ante texto traducido automáticamente.
- El modelo está ajustado específicamente para hebreo; su uso en otros idiomas no está validado y puede degradarse.
- Es un clasificador, no un generador: no produce texto ni razona de forma multi-paso.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en pares ambiguos o con negaciones complejas.
- La licencia Apache 2.0 se aplica junto con la del modelo base, por lo que conviene revisar las condiciones de intfloat/multilingual-e5-large para uso comercial.
- Solo se ha publicado un checkpoint (semilla 42); la variabilidad entre semillas es pequeña en la mayoría de conjuntos, pero mayor en los traducidos (SD de 0,022 en HebNLI).
- El dataset de entrenamiento tiene 15.000 filas balanceadas; el tamaño reducido puede limitar la generalización a dominios muy distintos.
- No se documentan sesgos específicos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-multilingual-e5-large
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Artículo: https://arxiv.org/abs/2611.37176
- Dataset: https://huggingface.co/datasets/ronke21/HEntailment
