# orpe42/deberta_MP_dynamic

## Resumen

deberta_MP_dynamic es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de microsoft/deberta-v3-large, publicado por el usuario orpe42 en Hugging Face. Se trata de un checkpoint derivado generado automáticamente con la librería Trainer de transformers, orientado a una tarea de clasificación multietiqueta cuyo conjunto de datos de entrenamiento no ha sido documentado por el autor. El modelo conserva la arquitectura DeBERTa-v2 del modelo base y cuenta con 435.100.710 parámetros totales en formato safetensors.

El modelo resuelve el problema genérico de clasificación de texto, presumiblemente en un escenario multietiqueta, a juzgar por las métricas reportadas en la model card (Macro F1, Micro F1, Exact Match Ratio y Macro ROC AUC). Su relevancia es limitada en el ecosistema actual: se trata de un experimento de ajuste fino con muy poca tracción (10 descargas y 0 likes en el momento de la consulta) y sin documentación sobre el dataset, los idiomas o los casos de uso previstos.

La información disponible es escasa y en gran parte autogenerada. La model card indica explícitamente "More information needed" en las secciones de descripción, usos previstos y datos de entrenamiento. Cualquier evaluación de su idoneidad para producción debe partir de esta base: es un checkpoint de investigación sin validación externa conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder, modelo base microsoft/deberta-v3-large) |
| Parametros totales | 435.100.710 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo base DeBERTa-v3-large admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-large, un encoder transformer de la familia DeBERTa-v2 con 435 millones de parámetros. DeBERTa introduce atención desacoplada (disentangled attention), donde la representación de cada token se descompone en contenido y posición, y una máscara de atención mejorada. El ajuste fino se realizó con la librería Trainer de transformers, lo que produce un modelo de clasificación con una cabeza sobre el encoder.

Los hiperparámetros documentados son: learning rate de 3e-05, batch size de entrenamiento de 8 con acumulación de gradientes de 4 (batch efectivo de 32), optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler coseno con warmup del 10 por ciento, semilla 42 y 1000 épocas configuradas. La tabla de resultados de entrenamiento muestra pasos hasta al menos 12.000, con épocas efectivas superiores a 300, lo que sugiere un conjunto de datos muy pequeño (del orden de decenas de ejemplos por paso de acumulación) y un entrenamiento prolongado con riesgo de sobreajuste. No se documenta el dataset, la composición de los datos, ni si hubo RLHF, DPO u otra fase de alineamiento; en un modelo de clasificación estos elementos no aplican del mismo modo, pero la ausencia de información sobre etiquetas y distribución de clases es una laguna importante.

## Capacidades

- Clasificación de texto multietiqueta: la presencia de Exact Match Ratio y Macro ROC AUC en las métricas sugiere un problema con múltiples etiquetas por instancia, aunque el autor no lo confirma.
- Extracción de representaciones: al ser un encoder DeBERTa-v3-large ajustado, puede emplearse para obtener embeddings de texto, aunque no está optimizado ni validado para ello.
- Clasificación de una sola etiqueta: compatible con el pipeline text-classification de transformers.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el modelo base DeBERTa-v3 está orientado principalmente al inglés, pero no se confirma en esta ficha.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Generación de texto: no aplica; es un modelo encoder de clasificación, no un modelo generativo.

## Casos de uso

- Moderación de contenido en un dominio concreto: si el ajuste se realizó sobre un corpus de comentarios o publicaciones, el modelo podría clasificar instancias según categorías de toxicidad o spam; sin embargo, la falta de documentación del dataset impide garantizar la transferencia a dominios distintos del de entrenamiento.
- Etiquetado automático de tickets de soporte: un encoder de 435 millones de parámetros es adecuado para clasificar tickets en categorías múltiples con baja latencia en CPU o GPU modesta, siempre que se valide previamente sobre datos propios.
- Clasificación de documentos en pipelines de ingesta: puede integrarse como etapa de filtrado o enrutamiento en sistemas de gestión documental, aprovechando su tamaño moderado y su formato safetensors para despliegue con transformers o Text Embeddings Inference.
- Análisis de sentimiento o intención en conversaciones: utilizable como clasificador de intención en asistentes conversacionales, aunque la ausencia de métricas por clase y de información sobre el dominio de entrenamiento obliga a una evaluación exhaustiva antes de producción.
- Detección de duplicados o similitud semántica: las representaciones del encoder pueden alimentar un clasificador binario de pares de textos, pero el modelo no está entrenado específicamente para ello.
- Investigación académica sobre ajuste fino de DeBERTa: sirve como referencia de un proceso de entrenamiento con hiperparámetros documentados y curva de validación completa, útil para estudiar dinámicas de sobreajuste en datasets pequeños.
- Clasificación multietiqueta de textos cortos: la combinación de Macro ROC AUC cercana a 0,90 con Exact Match Ratio bajo (0,076) indica que el modelo ordena bien las probabilidades por etiqueta pero rara vez acierta el conjunto exacto, lo que lo hace más apto para ranking o umbralización que para predicción exacta.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación (datos del autor, sin comparación con otros modelos):

| Metrica | Valor |
|---|---|
| Loss | 0,1315 |
| Macro F1 | 0,6518 |
| Micro F1 | 0,6962 |
| Macro Precision | 0,6229 |
| Macro Recall | 0,6869 |
| Micro Precision | 0,6614 |
| Micro Recall | 0,7348 |
| Exact Match Ratio | 0,0764 |
| Macro ROC AUC | 0,9035 |

La tabla de entrenamiento muestra la evolución hasta el paso 12.000 (época 307,7), con Macro F1 en torno a 0,64 y Micro F1 en torno a 0,69, valores coherentes con los finales. El Exact Match Ratio se mantiene por debajo de 0,07 durante todo el entrenamiento, lo que indica que el modelo rara vez predice correctamente el conjunto completo de etiquetas de una instancia.

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SuperGLUE u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1,7 GB solo para pesos (435 millones de parámetros × 4 bytes), más activaciones y overhead; en fp16, alrededor de 0,9 GB. Con batch pequeño, cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para alto throughput, A10G, L4 o A100 con batch grande.
- Cabe en GPU consumer: sí, en todas las gamas medias y altas; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline text-classification), Text Embeddings Inference (el tag text-embeddings-inference está presente), vLLM no aplica de forma nativa a encoders de clasificación, ONNX Runtime para optimización en CPU, y endpoints compatibles según el tag endpoints_compatible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orpe42/deberta_MP_dynamic | 435 M | no disponible | Clasificación multietiqueta | MIT | Hugging Face, 10 descargas |
| microsoft/deberta-v3-large | 435 M | 512 tokens (modelo base) | Encoder preentrenado | MIT | Hugging Face, ampliamente usado |
| microsoft/deberta-v3-base | 86 M | 512 tokens (modelo base) | Encoder preentrenado | MIT | Hugging Face, ampliamente usado |
| roberta-large | 355 M | 512 tokens | Encoder preentrenado | MIT | Hugging Face, ampliamente usado |

La comparación con los modelos base es directa en arquitectura y tamaño, pero no en rendimiento de la tarea específica, ya que no existen resultados públicos de deberta_MP_dynamic fuera de su propio conjunto de evaluación. Frente a deberta-v3-base, este modelo triplica el número de parámetros y, por tanto, el coste de inferencia, sin que haya evidencia pública de que la mejora en la tarea justifique esa diferencia.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: la model card indica "unknown dataset" y "More information needed" en las secciones de descripción, usos y datos, lo que impide evaluar la representatividad y los sesgos del modelo.
- Riesgo de sobreajuste: 1000 épocas configuradas con un dataset aparentemente muy pequeño (más de 300 épocas efectivas) y una loss de validación que se estabiliza alrededor de 0,13 mientras la loss de entrenamiento sigue bajando.
- Exact Match Ratio muy bajo (0,076): el modelo rara vez acierta el conjunto completo de etiquetas, por lo que no es adecuado para decisiones que requieran la predicción exacta de todas las etiquetas de una instancia.
- Idiomas no declarados: no se especifica el idioma ni la cobertura lingüística; el modelo base está orientado al inglés, pero no se confirma.
- Sin benchmarks estándar: no hay resultados en MMLU, GLUE ni otros conjuntos públicos que permitan comparar con alternativas.
- Licencia MIT: permite uso comercial y modificación, pero al derivar de microsoft/deberta-v3-large conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Sin validación externa: 10 descargas y 0 likes indican que el modelo no ha sido adoptado ni auditado por la comunidad.
- Tamaño del repositorio desproporcionado (1270,6 GB) para un modelo de 435 millones de parámetros: probablemente contiene checkpoints intermedios de entrenamiento; conviene revisar qué archivos se descargan antes de usar el modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orpe42/deberta_MP_dynamic
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Paper de DeBERTa (He et al., 2020): https://arxiv.org/abs/2006.03654
- Paper de DeBERTa-v3 (He et al., 2021): https://arxiv.org/abs/2111.09543
- Documentación de transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
