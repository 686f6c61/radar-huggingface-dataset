# PoojaDAnchan/sentiment-model

## Resumen

sentiment-model es un modelo de clasificacion de texto obtenido mediante fine-tuning de distilbert-base-uncased sobre el dataset cardiffnlp/tweet_sentiment_multilingual. Lo publica el usuario PoojaDAnchan en Hugging Face y su proposito es asignar una etiqueta de sentimiento a textos cortos, presumiblemente publicaciones de redes sociales, dado el corpus de entrenamiento empleado. Se trata de un modelo pequeno y ligero, pensado para inferencia rapida y despliegue sencillo, no para generacion de texto.

La arquitectura es un transformer encoder tipo BERT destilado, con 66.955.779 parametros totales y un repositorio de apenas 0,3 GB en formato safetensors. Al derivar de DistilBERT, conserva la mitad de las capas del BERT base y prescinde del entrenamiento de representaciones de oracion, lo que reduce el coste computacional a cambio de una perdida moderada de calidad respecto al modelo original.

Su relevancia es practica: es un ejemplo tipico de modelo de clasificacion ajustado con la libreria Trainer de Transformers, util para prototipos de analisis de sentimiento en castellano o multilingue (segun el subconjunto del dataset usado), y publica una licencia Apache 2.0 permisiva. No obstante, la model card esta practicamente vacia y los resultados declarados son modestos (accuracy 0,6598 en evaluacion), por lo que debe considerarse un modelo experimental mas que un componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, derivado de BERT base) |
| Parametros totales | 66.955.779 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite 512 tokens como maximo posicional, dato no declarado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el dataset de entrenamiento es multilingue, pero el autor no detalla que idiomas cubre el modelo final) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilbert-base-uncased, un transformer encoder de 6 capas con atencion multi-cabeza completa, entrenado originalmente por destilacion de BERT base. La cabeza de clasificacion se sustituye por una capa lineal adaptada al numero de etiquetas del dataset cardiffnlp/tweet_sentiment_multilingual. El vocabulario es el de DistilBERT uncased, es decir, sin distincion de mayusculas y orientado a texto en minusculas.

El entrenamiento se realizo con la libreria Transformers 5.16.1 sobre PyTorch 2.11.0+cu128, con 3 epocas, learning rate 2e-05, batch de 32, semilla 42, optimizador AdamW fused y scheduler lineal. El conjunto de validacion muestra una evolucion de la perdida de 0,8737 en la epoca 1 a 0,7117 en la epoca 3, con un pico de accuracy de 0,6975 en la epoca 2 y un descenso a 0,6821 en la epoca 3, lo que sugiere un ligero sobreajuste al final del entrenamiento. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (improcedentes en un modelo de clasificacion).

## Capacidades

- Clasificacion de sentimiento de texto corto: asigna una etiqueta de polaridad a entradas de tipo tweet o frase breve.
- Procesamiento multilingue potencial: el dataset de entrenamiento es multilingue, aunque el autor no especifica que idiomas cubre el modelo resultante.
- Inferencia rapida en CPU: al tratarse de DistilBERT, el coste por inferencia es bajo comparado con BERT base.
- Integracion directa con el pipeline de text-classification de Transformers.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision, audio ni agentes.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Analisis de sentimiento en redes sociales: el modelo se entreno sobre un corpus de tweets multilingue, por lo que encaja en el filtrado y monitorizacion de opiniones en plataformas sociales con textos cortos.
- Moderacion de comentarios: clasificar comentarios de usuarios en positivos, neutros o negativos para priorizar revision humana en foros y comunidades.
- Encuestas de satisfaccion: procesar respuestas abiertas de clientes y agregar la polaridad para obtener metricas de NPS o CSAT de forma automatica.
- Clasificacion por lotes en CPU: al tener 67 millones de parametros, puede ejecutarse en servidores sin GPU para procesar grandes volumenes de textos en pipelines batch.
- Prototipado rapido: servir como linea base en experimentos de NLP antes de invertir en modelos mayores o en anotacion propia.
- Enriquecimiento de datasets: etiquetar automaticamente grandes colecciones de texto para preentrenar o filtrar datos de modelos posteriores.
- Deteccion de crisis reputacionales: monitorizar menciones de marca y disparar alertas cuando la proporcion de sentimiento negativo supera un umbral.

## Benchmarks y rendimiento

El model-index del autor no incluye resultados en la seccion estandar de benchmarks (`results: []`). Los unicos datos disponibles son las metricas de evaluacion declaradas en la model card:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,7470 |
| Accuracy | 0,6598 |
| F1 weighted | 0,6493 |
| F1 macro | 0,6493 |

Evolucion durante el entrenamiento:

| Epoca | Validation loss | Accuracy | F1 weighted | F1 macro |
|---|---|---|---|---|
| 1 | 0,8737 | 0,6080 | 0,5529 | 0,5529 |
| 2 | 0,7226 | 0,6975 | 0,6881 | 0,6881 |
| 3 | 0,7117 | 0,6821 | 0,6736 | 0,6736 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (67 millones de parametros, unos 268 MB de pesos) y alrededor de 70 MB en cuantizacion int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior permite throughput alto por lotes. Tambien funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer, incluidas GTX 1650 o incluso iGPU, y en entornos serverless de gama baja.
- Opciones de despliegue: pipeline de Transformers, Text Generation Inference (TGI) para clasificacion, ONNX Runtime, TorchScript, o servicios gestionados de Hugging Face Inference Endpoints (el tag endpoints_compatible esta presente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput de miles de muestras por segundo en GPU y cientos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PoojaDAnchan/sentiment-model | 66,9 M | no disponible | apache-2.0 | Hugging Face | Fine-tuning de DistilBERT, accuracy 0,6598 |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | MIT | Hugging Face | Modelo de referencia en sentimiento de tweets; mayor tamano y probablemente mayor calidad, aunque no hay comparacion directa publicada |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | apache-2.0 | Hugging Face | Fine-tuning estandar de DistilBERT sobre SST-2, binario y en ingles; comparable en arquitectura y coste |
| bert-base-multilingual-cased | ~178 M | 512 tokens | apache-2.0 | Hugging Face | Base multilingue sin fine-tuning de sentimiento; punto de partida habitual para tareas multilingues |

La comparacion cuantitativa de rendimiento no esta disponible porque el autor no publica resultados frente a estos modelos.

## Limitaciones y advertencias

- Model card practicamente vacia: el autor no documenta usos previstos, limitaciones, composicion del dataset ni idiomas cubiertos, lo que dificulta evaluar su idoneidad en produccion.
- Accuracy de evaluacion de 0,6598, moderada para una tarea de clasificacion de sentimiento; puede ser insuficiente en aplicaciones sensibles a errores.
- Ligero sobreajuste: la accuracy cae de 0,6975 en la epoca 2 a 0,6821 en la epoca 3, y la loss de validacion se estabiliza.
- Riesgo de alucinacion bajo en sentido estricto (es un clasificador, no genera texto), pero puede asignar etiquetas incorrectas con alta confianza en textos ambiguos, ironicos o fuera de dominio.
- Sesgos potenciales derivados del corpus de tweets multilingue: posible sesgo de dominio (redes sociales), de registro informal y de desequilibrio entre idiomas o clases.
- Limitacion de contexto: DistilBERT tiene un maximo posicional de 512 tokens; textos mas largos requieren truncamiento, con perdida de informacion.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo con datos propios antes de desplegarlo.
- El repositorio pesa 0,3 GB y solo tiene 207 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- No se especifica el numero ni el nombre de las etiquetas de salida en la informacion disponible; hay que inspeccionar `config.json` para conocer la cabeza de clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PoojaDAnchan/sentiment-model
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/cardiffnlp/tweet_sentiment_multilingual
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentacion de Transformers: https://huggingface.co/docs/transformers
