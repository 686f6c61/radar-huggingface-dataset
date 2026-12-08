# RajeshVijayan/Sentiment_analysis_finetuning

## Resumen

Sentiment_analysis_finetuning es un modelo de clasificacion de texto obtenido mediante fine-tuning de distilbert-base-uncased, publicado por el usuario RajeshVijayan en Hugging Face. Su proposito es la clasificacion de sentimiento, aunque la model card no especifica el conjunto de datos de entrenamiento ni el esquema exacto de etiquetas. Se trata de un modelo derivado de DistilBERT, la version destilada de BERT que reduce el numero de capas de 12 a 6 y conserva aproximadamente el 97 por ciento del rendimiento del modelo original con un coste computacional notablemente menor.

El modelo cuenta con 66.955.010 parametros y un repositorio de 1,1 GB en formato safetensors, lo que refleja pesos en precision completa (fp32). Es relevante por su ligereza y por su compatibilidad con el pipeline de text-classification de Transformers y con text-embeddings-inference, lo que facilita su despliegue en entornos con recursos limitados. No obstante, la documentacion publicada es minima y no detalla el dataset, los idiomas soportados ni las limitaciones de uso.

Al estar construido sobre distilbert-base-uncased, el vocabulario y el preentrenamiento original son en ingles y sin distincion de mayusculas y minusculas, por lo que su uso fiable se restringe en la practica a texto en ingles. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32) |
| Idiomas soportados | no disponible (modelo base preentrenado en ingles, uncased) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo DistilBERT, una version destilada de BERT-base con 6 capas, 66,9 millones de parametros y tokenizador WordPiece sin distincion de mayusculas. El modelo parte de los pesos de distilbert-base-uncased y anade una cabeza de clasificacion sobre la representacion del token especial de clasificacion para producir logits por clase.

El fine-tuning se realizo con el Trainer de Transformers usando AdamW con betas (0,9; 0,999) y epsilon 1e-08, tasa de aprendizaje 2e-05, scheduler lineal, batch de entrenamiento y evaluacion de 16, semilla 42 y 2 epocas (376 pasos en total). El conjunto de datos de entrenamiento no se especifica en la model card ("unknown dataset"). No se documenta el uso de RLHF, DPO ni ninguna tecnica adicional de alineamiento o regularizacion; tampoco se describe ninguna innovacion tecnica mas alla de la propia destilacion del modelo base. Las versiones de framework declaradas son Transformers 5.23.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto para analisis de sentimiento (tarea text-classification).
- Inferencia rapida y de bajo coste gracias a los 66,9 millones de parametros y 6 capas.
- Compatibilidad con el pipeline de Transformers y con text-embeddings-inference (tag endpoints_compatible).
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas ni vision.
- No dispone de tool calling ni function calling.
- No esta orientado a agentes ni a razonamiento multi-turno.
- Capacidad multilingue no documentada; el modelo base esta preentrenado en ingles.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Analisis de resenas de producto: clasificar resenas de comercio electronico en sentimiento positivo o negativo para agregar puntuaciones y detectar productos con problemas de satisfaccion.
- Monitorizacion de redes sociales: procesar grandes volumenes de publicaciones en ingles y clasificar la polaridad para paneles de reputacion de marca, aprovechando el bajo coste por inferencia del modelo.
- Triaje de tickets de soporte: etiquetar automaticamente la tonalidad de las incidencias entrantes para priorizar clientes insatisfechos antes de la atencion humana.
- Moderacion de comentarios: filtrar comentarios negativos o toxicos en plataformas de contenido como primera capa de un sistema de moderacion con revision humana posterior.
- Analisis de encuestas de satisfaccion (NPS): clasificar respuestas abiertas de clientes en ingles y agruparlas por sentimiento para informes periodicos.
- Enriquecimiento de pipelines de datos: integrar el modelo como paso de etiquetado en procesos ETL o de analitica de opinion, ejecutandolo en CPU o GPU de gama baja gracias a su tamano reducido.
- Prototipado academico: servir como linea base de clasificacion de sentimiento en experimentos de investigacion que requieran un modelo ligero y de licencia permisiva.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los declarados por el autor en la model card (conjunto de evaluacion no especificado). El model-index no incluye entradas adicionales.

| Metrica | Epoch 1 (paso 188) | Epoch 2 (paso 376) |
|---|---|---|
| Validation loss | 0,3351 | 0,3522 |
| Accuracy | 0,8567 | 0,8700 |
| F1 | 0,8677 | 0,8746 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SST-2 u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 millones de parametros, unos 268 MB de pesos mas activaciones); en fp16 o int8, menos de 200 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo. Para alto throughput, una A100 o H100 estan sobredimensionadas para este tamano.
- Cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU con latencias aceptables para clasificacion por lotes.
- Opciones de despliegue: pipeline de Transformers, text-embeddings-inference (tag endpoints_compatible), ONNX Runtime y, previa conversion, llama.cpp u Ollama no son el cauce habitual para un encoder de clasificacion; vLLM y TGI estan orientados a generacion y no son la opcion natural.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU y moderado en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sentiment_analysis_finetuning (este modelo) | 66,9 M | 512 tokens (heredado) | apache-2.0 | Hugging Face | Accuracy 0,87 y F1 0,8746 en evaluacion propia no especificada |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | apache-2.0 | Hugging Face | Fine-tuning sobre SST-2, referencia habitual en analisis de sentimiento en ingles |
| bert-base-uncased | 110 M | 512 tokens | apache-2.0 | Hugging Face | Mayor capacidad pero mayor coste; requiere fine-tuning para la tarea |
| roberta-base | 125 M | 514 tokens | mit | Hugging Face | Rendimiento superior en GLUE a costa de mas parametros y contexto similar |

Los datos de rendimiento de los modelos alternativos no se han incluido porque no forman parte de la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el esquema de etiquetas, por lo que se desconoce que clases produce el modelo y como interpretar sus salidas.
- El conjunto de evaluacion no esta identificado; las metricas de accuracy y F1 no son verificables ni comparables con benchmarks publicos.
- El modelo base esta preentrenado en ingles y con tokenizador uncased; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en dominios alejados de los datos de entrenamiento.
- Sesgos inheridos del corpus de preentrenamiento de distilbert-base-uncased (principalmente texto web en ingles), no evaluados por el autor.
- No hay informacion sobre robustez ante texto con errores ortograficos, jerga, sarcasmo o dominios especializados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la ausencia de documentacion desaconseja su uso en produccion sin una evaluacion propia.
- El repositorio tiene 43 descargas y 0 likes, con documentacion generada automaticamente por el Trainer; se recomienda validar el modelo antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RajeshVijayan/Sentiment_analysis_finetuning
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Documentacion de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Documentacion del pipeline de text-classification: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
