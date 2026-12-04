# obergy/finetuning-sentiment-model-3000-sample-lr_wd

## Resumen

`finetuning-sentiment-model-3000-sample-lr_wd` es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de `distilbert-base-uncased`, la versión destilada de BERT desarrollada originalmente por Hugging Face. Lo publica el usuario obergy en Hugging Face y está orientado a análisis de sentimiento, aunque la model card no explicita el dataset de entrenamiento ni las etiquetas exactas del clasificador. El nombre del repositorio sugiere un experimento de ajuste fino sobre una muestra de 3000 ejemplos con una tasa de aprendizaje y weight decay concretos.

Se trata de un modelo pequeño (66,9 millones de parámetros, ~0,5 GB de repositorio) que hereda la arquitectura transformer encoder de DistilBERT: 6 capas, 12 cabezas de atención y embeddings de 768 dimensiones. Su relevancia es práctica más que investigadora: sirve como ejemplo reproducible de pipeline de fine-tuning con la librería Transformers y como base ligera para tareas de clasificación binaria o multiclase de sentimiento en entornos con recursos limitados.

El modelo declara métricas de evaluación razonables (accuracy 0,85, F1 0,8352) sobre un conjunto de evaluación no especificado, lo que limita la interpretación de los resultados. No hay información sobre idiomas soportados más allá del vocabulario uncased en inglés de DistilBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, 12 cabezas, hidden size 768 |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 millones de parámetros obtenido por destilación de BERT-base. Sobre esa base se ha añadido una cabeza de clasificación de secuencias (`text-classification`) y se ha ajustado con el `Trainer` de Transformers. Los hiperparámetros declarados son: learning rate 4e-05, batch size de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-08), scheduler lineal y 2 épocas.

No se especifica el dataset de entrenamiento (la model card indica "unknown dataset"), ni el número de tokens, ni si hubo técnicas de alineación como RLHF o DPO (no aplicables en un clasificador de este tipo). Tampoco se detalla la composición del conjunto de evaluación. Las versiones de framework declaradas son Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se documenta ninguna innovación técnica adicional (atención lineal, decodificación especulativa, etc.); es un fine-tuning estándar de clasificación.

## Capacidades

- Clasificación de texto: asigna una etiqueta de sentimiento (presumiblemente positiva/negativa, aunque no se confirma) a una secuencia de entrada.
- Análisis de sentimiento sobre textos cortos o medios en inglés, dado el vocabulario uncased del modelo base.
- Inferencia rápida en CPU y GPU de gama baja gracias a su tamaño reducido (66,9M parámetros).
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face (según tags del repositorio).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni capacidades de agente.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Capacidades multilingües no documentadas; el modelo base está orientado a inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de productos: el modelo puede clasificar reseñas cortas en inglés en positivas o negativas, aprovechando su entrenamiento específico para clasificación y su bajo coste de inferencia.
- Moderación de comentarios en foros: integrado como filtro previo para detectar tono negativo en publicaciones, con latencia baja incluso en CPU.
- Monitorización de opiniones en redes sociales: procesamiento por lotes de tuits o comentarios en inglés para generar métricas agregadas de sentimiento.
- Clasificación de tickets de soporte: etiquetado automático de la urgencia o el tono del cliente para priorizar colas de atención.
- Pipeline educativo o de experimentación: sirve como ejemplo reproducible de fine-tuning de DistilBERT con hiperparámetros documentados, útil para formación o pruebas de concepto.
- Pre-etiquetado en anotación humana: generar etiquetas preliminares que los anotadores revisan, reduciendo el coste de proyectos de etiquetado de sentimiento.
- Clasificación en dispositivos edge: su tamaño (0,5 GB en fp32, menos con cuantización) permite desplegarlo en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (composición no especificada):

| Metrica | Valor |
|---|---|
| Loss | 0,6188 |
| Accuracy | 0,85 |
| Precision | 0,8444 |
| Recall | 0,8261 |
| F1 | 0,8352 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SST-2, etc.) en la información disponible. El `model-index` del repositorio no contiene resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9M parámetros); aproximadamente 0,3-0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, T4, etc.); también funciona en CPU con latencia aceptable.
- Cabe holgadamente en cualquier GPU consumer e incluso en sistemas embebidos o Raspberry Pi para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference` (según tags), endpoints de Hugging Face, ONNX Runtime para optimización en CPU. No se documenta soporte nativo de vLLM o llama.cpp (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| obergy/finetuning-sentiment-model-3000-sample-lr_wd | 66,9M | no disponible | apache-2.0 | Fine-tuning específico de sentimiento, métricas declaradas accuracy 0,85 |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9M | 512 tokens | apache-2.0 | Fine-tuning estándar de referencia para sentimiento en inglés (SST-2) |
| roberta-base | 125M | 512 tokens | mit | Mayor capacidad, más coste computacional; requiere fine-tuning para sentimiento |
| bert-base-uncased | 110M | 512 tokens | apache-2.0 | Modelo base original, más parámetros y latencia que DistilBERT |

No se dispone de comparativas de rendimiento directas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado ("unknown dataset"), lo que impide evaluar la representatividad y posibles sesgos del modelo.
- Métricas reportadas sobre un conjunto de evaluación no especificado; no son comparables directamente con benchmarks estándar como SST-2.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas en textos ambiguos, irónicos o fuera de dominio.
- Idiomas soportados no documentados; el vocabulario uncased de DistilBERT está orientado al inglés, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Longitud de contexto no confirmada en la model card; se asume el límite de 512 tokens del modelo base, pero no está verificado.
- Licencia apache-2.0 permite uso comercial, pero al ser un experimento sin documentación, se recomienda validar el modelo en el dominio objetivo antes de producción.
- Sin información sobre sesgos conocidos; al derivar de DistilBERT, puede heredar sesgos de género, raza o edad presentes en los corpus de preentrenamiento.
- Modelo con 26 descargas y 0 likes: baja validación comunitaria, lo que reduce la confianza en su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/obergy/finetuning-sentiment-model-3000-sample-lr_wd
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
