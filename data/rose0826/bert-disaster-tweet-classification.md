# Rose0826/bert-disaster-tweet-classification

## Resumen

`Rose0826/bert-disaster-tweet-classification` es un ajuste fino de `google-bert/bert-base-uncased` para clasificacion binaria de tuits en dos clases: `0` (Not Disaster) y `1` (Disaster). Lo desarrolla el usuario Rose0826 como trabajo de la asignatura "Python Programming and Practice", partiendo del dataset de Kaggle Disaster Tweets (`nlp-getting-started`) con 6.090 ejemplos de entrenamiento y 1.523 de validacion.

El modelo resuelve una tarea concreta de clasificacion de texto corto en ingles: determinar si un tuit describe un desastre real o no. Su interes practico radica en que, ademas de los pesos en PyTorch (`model.safetensors`), incluye exportaciones ONNX en FP32 e INT8 pensadas para inferencia directa en navegador mediante Transformers.js, con una demo publicada en Hugging Face Spaces.

Al tratarse de un ajuste fino de BERT base (109,5 millones de parametros) con contexto maximo de 128 tokens, es un modelo pequeno, rapido y desplegable en CPU, pero de alcance muy limitado: solo ingles, solo clasificacion binaria de una tarea especifica y sin capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | FP32 (ONNX) e INT8 (ONNX quantized) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (FP32 e INT8) |
| Tarea | Clasificacion de texto binaria (2 clases) |
| Modelo base | google-bert/bert-base-uncased |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino estandar de `bert-base-uncased`, un transformer encoder-only de 12 capas con 109,5 millones de parametros y vocabulario WordPiece en minusculas. Sobre la representacion del token `[CLS]` se anade una cabeza de clasificacion de dos clases. No se introducen modificaciones arquitectonicas propias: no hay atencion lineal, decodificacion especulativa ni componentes MoE.

El entrenamiento se realizo sobre el dataset de Kaggle Disaster Tweets con 6.090 ejemplos de entrenamiento y 1.523 de validacion, con longitud maxima de secuencia de 128 tokens, batch de 32 en entrenamiento y 64 en evaluacion, learning rate de 2e-5, warmup ratio de 0,1, weight decay de 0,01 y 3 epocas en precision mixta BF16 sobre una NVIDIA GeForce RTX 5060 Laptop GPU. El mejor checkpoint se selecciono por F1 de validacion en la epoca 2. No se documenta el uso de RLHF, DPO ni tecnicas de destilacion; el procedimiento es un fine-tuning supervisado convencional.

## Capacidades

- Clasificacion binaria de texto corto en ingles: devuelve `0` (Not Disaster) o `1` (Disaster).
- Inferencia en navegador mediante Transformers.js, gracias a las exportaciones ONNX en FP32 e INT8.
- Ejecucion en CPU y en entornos sin GPU, al tratarse de un modelo de 109,5 millones de parametros.
- Compatible con el pipeline `text-classification` de la libreria `transformers`.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (segun las etiquetas del Hub).
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Monitorizacion de redes sociales para alertas tempranas: el modelo clasifica tuits en tiempo real y permite filtrar candidatos a desastre antes de un analisis humano, con una ventana de 128 tokens suficiente para el texto tipico de un tuit.
- Moderacion y triaje de contenido en plataformas: integrado en un pipeline de ingestion, descarta el ruido (tuits no relacionados con desastres) para reducir el volumen que llega a revision manual.
- Demo interactiva en navegador: la exportacion ONNX INT8 permite ejecutar la clasificacion en el cliente mediante Transformers.js sin levantar servidor, util para prototipos y pruebas de concepto.
- Clasificacion por lotes en entornos sin GPU: al ser un modelo de 109,5 millones de parametros, puede procesar miles de tuits por hora en CPU con ONNX Runtime o llama.cpp no aplica; el coste por inferencia es bajo.
- Componente de un sistema de alertas humanitarias: como primera etapa de un pipeline mayor que combine geolocalizacion y fuentes oficiales, el modelo aporta una senal binaria rapida sobre si el texto describe un desastre.
- Investigacion y docencia: sirve como referencia reproducible de fine-tuning de BERT con exportacion ONNX y despliegue en Spaces, documentado con hiperparametros y metricas de validacion.
- Filtrado previo en cuadros de mando de crisis: alimenta paneles que agregan menciones clasificadas por tipo, siempre que el dominio de los tuits se mantenga cercano al del dataset de Kaggle.

## Benchmarks y rendimiento

Metricas de validacion publicadas en la model card (mejor checkpoint, epoca 2):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,8385 |
| F1 Score | 0,8136 |
| Precision | 0,8063 |
| Recall | 0,8211 |
| ROC-AUC | 0,9064 |
| Eval Loss | 0,3812 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (109,5 millones de parametros) y alrededor de 0,15 GB en ONNX INT8, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090 o superiores. Para entrenamiento se uso una RTX 5060 Laptop.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, Transformers.js en navegador, Text Embeddings Inference y endpoints de Hugging Face. llama.cpp, Ollama y vLLM no son aplicables a un modelo encoder-only de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por tamano, la inferencia en CPU deberia estar en el orden de milisegundos por ejemplo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rose0826/bert-disaster-tweet-classification | 109,5 M | 128 tokens | Clasificacion binaria de tuits de desastre | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| google-bert/bert-base-uncased | 109,5 M | 512 tokens | Modelo base preentrenado, sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| DistilBERT base uncased | 66 M | 512 tokens | Modelo base preentrenado, sin cabeza de clasificacion | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad. Frente a `bert-base-uncased`, este modelo anade una cabeza de clasificacion especifica y pesos ONNX listos para navegador, pero reduce la longitud de contexto efectiva a 128 tokens y solo es valido para la tarea de desastres.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre el dataset de Kaggle Disaster Tweets, hereda los sesgos de ese corpus, que mezcla desastres reales con noticias y puede estar desequilibrado geograficamente y por tipo de evento.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos; con precision de 0,8063 y recall de 0,8211, aproximadamente uno de cada cinco positivos reales se escapa y uno de cada cinco positivos predichos es incorrecto.
- Limitaciones de contexto: 128 tokens maximo, suficiente para tuits pero insuficiente para textos largos o hilos completos.
- Limitaciones de idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera pobre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de origen (Kaggle `nlp-getting-started`) tiene sus propias condiciones que conviene revisar antes de un uso productivo.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, fue creado como trabajo academico y no hay evidencia de validacion fuera del split de validacion del dataset; no debe usarse como unico criterio en sistemas de alerta de emergencias.
- No se documenta calibracion de probabilidades ni evaluacion en dominios distintos al de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rose0826/bert-disaster-tweet-classification
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Rose0826/disaster-tweet-classification
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
