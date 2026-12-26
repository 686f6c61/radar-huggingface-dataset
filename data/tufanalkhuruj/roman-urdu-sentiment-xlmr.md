# tufanalkhuruj/roman-urdu-sentiment-xlmr

## Resumen

Roman Urdu Sentiment XLM-R es un modelo de clasificacion de sentimiento binario (positivo/negativo) desarrollado por el usuario tufanalkhuruj mediante fine-tuning de `FacebookAI/xlm-roberta-base` sobre texto en roman urdu, es decir, urdu escrito con alfabeto latino. El modelo aborda un caso frecuente en redes sociales de Pakistan y comunidades de la diaspora: comentarios code-mixed y con ortografia inconsistente que los clasificadores entrenados solo en ingles o en urdu nativo manejan mal. Se publica como modelo de transformers con pesos en safetensors y licencia MIT.

El ajuste se realizo sobre el dataset RUSAD (11.000 textos etiquetados de forma binaria), con division 70/15/15 y una longitud maxima de secuencia de 128 tokens. El modelo tiene 278.045.186 parametros (arquitectura transformer encoder de tipo RoBERTa), ocupa 1,1 GB en el repositorio y reporta un macro F1 de 0,825 en el conjunto de test reservado (1.650 textos), frente a 0,845 en validacion. Es relevante porque ofrece una linea base reproducible y con evaluacion honesta para una tarea de bajo recurso, y porque supera a alternativas ligeras como TF-IDF con SVM o regresion logistica (0,822-0,823) y a mBERT o MuRIL en la comparacion de validacion.

El modelo esta pensado para clasificacion de texto en produccion y analisis de opinion en redes sociales, no para generacion. Su tamano lo situa en el rango de los modelos base de 300 millones de parametros, por lo que puede ejecutarse en GPU de gama media y en CPU con latencias razonables para lotes pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.045.186 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento; XLM-R base soporta hasta 512) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser un modelo de 278 M de parametros es compatible con cuantizacion dinamica int8 en PyTorch y con exportacion a ONNX |
| Idiomas soportados | ur (roman urdu, urdu en alfabeto latino); el tag de idioma declarado en la model card es `ur` |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification (clasificacion binaria) |
| Modelo base | FacebookAI/xlm-roberta-base |
| Tamano del repositorio | 1,1 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `xlm-roberta-base`, un transformer encoder con atencion bidireccional y tokenizador SentencePiece entrenado originalmente sobre 100 idiomas. La cabeza de clasificacion es la estandar de `AutoModelForSequenceClassification` con dos clases (positivo y negativo). El contexto efectivo durante el fine-tuning se limita a 128 tokens, suficiente para comentarios y tuits cortos, pero insuficiente para resenas largas.

El entrenamiento se realizo sobre el dataset RUSAD (Roman Urdu Sentiment Analysis Dataset), 11.000 textos informales con etiquetas binarias, creado por Mehmood, Essam y Malik (2018) y disponible en el UCI Machine Learning Repository bajo licencia CC BY 4.0. El dataset mezcla tematicas (comentarios de dramas, politica y algunas resenas de moviles) e incluye menciones @, emojis, jerga y ortografia inconsistente. El split fue 70% entrenamiento, 15% validacion y 15% test, estratificado con semilla 42. Los hiperparametros fueron: hasta 4 epocas con early stopping, learning rate 2e-5, batch size 16 y longitud maxima 128. El preprocesado aplicado fue: minúsculas, eliminacion de enlaces y menciones, colapso de letras repetidas (por ejemplo, "bakwaaas" a "bakwas") y normalizacion de espacios, conservando emojis, puntuacion y digitos. No hay informacion sobre RLHF, DPO ni datos adicionales fuera de RUSAD.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en texto roman urdu.
- Manejo de texto informal con emojis, menciones, jerga y ortografia variable, siempre que se aplique el preprocesado recomendado por el autor.
- Aplicacion en el pipeline `text-classification` de transformers, con salida estandar de etiqueta y puntuacion.
- Capacidad multilingue indirecta heredada de XLM-R, pero no evaluada en otros idiomas.
- No soporta tool calling, generacion de texto, agentes, razonamiento multi-paso ni modalidades de vision o audio.
- No dispone de clase neutra ni de etiquetas de intensidad.

## Casos de uso

- Monitorizacion de marca en redes sociales: el modelo clasifica comentarios de usuarios en roman urdu como positivos o negativos, permitiendo agregar metricas diarias de opinion sobre una marca o producto en comunidades pakistanies. Su ventana de 128 tokens encaja con comentarios cortos de Facebook, X o YouTube.
- Analisis de audiencia de contenido televisivo y politico: dado que RUSAD incluye comentarios de dramas y de politica, el modelo puede usarse para segmentar la reaccion del publico a episodios, debates o figuras politicas y derivar un indice de sentimiento por tema.
- Priorizacion de tickets de soporte en centros de atencion en Pakistan: el modelo puede etiquetar en segundo plano los mensajes de clientes escritos en roman urdu como negativos para enrutarlos a agentes humanos con mayor prioridad, reduciendo el tiempo de primera respuesta.
- Filtrado de resenas de moviles: RUSAD contiene resenas de telefonos; el modelo sirve como capa de pre-clasificacion para detectar quejas potenciales antes de un analisis mas fino con un modelo mas grande o con anotacion humana.
- Investigacion academica en NLP de bajo recurso: sirve como linea base reproducible y documentada para comparar tecnicas de normalizacion ortografica, modelos multilingues (mBERT, MuRIL) o enfoques basados en tf-idf en roman urdu.
- Pipelines de analisis de sentimiento en tiempo casi real para medios digitales: con 278 M de parametros y secuencias de 128 tokens, puede ejecutarse en CPU o en una unica GPU de consumo para procesar flujos de comentarios en lotes con latencias bajas.
- Etiquetado asistido para crear nuevos corpus: usar el modelo para pre-anotar grandes volumenes de texto roman urdu y pasar despues a revision humana, acelerando la construccion de datasets propios en dominios especificos.

## Benchmarks y rendimiento

Resultados publicados por el autor (macro F1) sobre RUSAD. La puntuacion de test corresponde a este modelo y se obtuvo sobre 1.650 textos reservados; las demas son puntuaciones de validacion usadas para seleccionar el mejor modelo:

| Modelo | Macro F1 | Conjunto |
|---|---|---|
| TF-IDF + regresion logistica | 0,822 | validacion |
| TF-IDF + SVM lineal | 0,823 | validacion |
| MuRIL | 0,808 | validacion |
| mBERT | 0,827 | validacion |
| XLM-R | 0,845 | validacion |
| XLM-R (este modelo) | 0,825 | test |

El modelo cometio 288 errores sobre 1.650 textos de test. En una muestra de 20 errores, los fallos se concentraron en negaciones, sarcasmo, expresiones idiomaticas, sentimiento mixto, variantes ortograficas y algunas etiquetas dudosas del propio dataset. No hay datos de benchmarks externos (MMLU, HumanEval, GSM8K, etc.) porque el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos mas activaciones; en fp16 o bf16, aproximadamente 560 MB de pesos.
- Compatible con cuantizacion dinamica int8 en PyTorch (orden de 280 MB de pesos), aunque el autor no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas. En H100 o A100 el cuello de botella sera la longitud corta de secuencia (128) mas que la memoria.
- Cabe con holgura en GPU de consumo, incluidas iGPU con memoria compartida si se usa cuantizacion o fp16.
- Tambien puede ejecutarse en CPU para lotes pequenos; con 278 M de parametros y 128 tokens, el rendimiento esperado es de decenas de inferencias por segundo en CPU moderno multinucleo, aunque el autor no publica cifras.
- Opciones de despliegue: `transformers` con `pipeline`, exportacion a ONNX y `optimum`, servidores de inferencia genericos basados en transformers (TGI, Triton, TorchServe) y `infinity`. No se distribuye version GGUF, por lo que `llama.cpp` y Ollama no son aplicables directamente sin conversion manual desde safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 en RUSAD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roman Urdu Sentiment XLM-R (este) | 278 M | 128 tokens en entrenamiento (512 nativos) | 0,825 (test) | MIT | Hugging Face |
| XLM-RoBERTa base sin ajustar | 278 M | 512 | no aplica (sin ajuste) | MIT | Hugging Face |
| mBERT | ~178 M | 512 | 0,827 (validacion) | Apache 2.0 | Hugging Face |
| MuRIL | ~237 M | 512 | 0,808 (validacion) | Apache 2.0 | Hugging Face |
| TF-IDF + SVM lineal | no aplica | no aplica | 0,823 (validacion) | no aplica | implementacion propia |

La comparacion con mBERT y MuRIL no es completamente equivalente porque sus puntuaciones son de validacion y la de este modelo es de test. En condiciones comparables por validacion, XLM-R obtiene 0,845, por encima de mBERT (0,827) y MuRIL (0,808), lo que sugiere una ventaja moderada del modelo base sobre los competidores multilingues evaluados.

## Limitaciones y advertencias

- Solo dos clases (positivo y negativo); no hay etiqueta neutral, lo que fuerza a clasificar como positiva o negativa cualquier texto neutro o ambiguo.
- El sarcasmo y el uso jocoso de insultos provocan errores sistematicos.
- El dataset original mezcla dominios (dramas, politica, moviles), por lo que el rendimiento puede degradarse en dominios no representados, como comercio electronico o atencion sanitaria.
- El preprocesado elimina menciones y enlaces; omitirlo en produccion puede reducir la calidad de las predicciones.
- Los textos con palabras censuradas o disfrazadas (por ejemplo, con @ o numeros intercalados) no estan bien representados en entrenamiento y puede fallar con ellos.
- La evaluacion se limita a un split del mismo dataset; no hay pruebas en comentarios recogidos de forma independiente ni en otros registros o dialectos.
- El modelo hereda sesgos del corpus RUSAD y puede amplificarlos al aplicarse a nuevos datos.
- Licencia MIT para el modelo, pero el dataset RUSAD tiene licencia CC BY 4.0: si se redistribuyen datos derivados, deben mantenerse las atribuciones correspondientes.
- La longitud maxima entrenada de 128 tokens puede truncar textos largos; si se procesan textos mayores, los resultados no estan garantizados.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero si existe riesgo de sobreconfianza en las puntuaciones de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tufanalkhuruj/roman-urdu-sentiment-xlmr
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset RUSAD (UCI): https://archive.ics.uci.edu/dataset/854/roman+urdu+sentiment+analysis+dataset+(rusad)
- DOI del dataset: https://doi.org/10.24432/C59046
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/legalcode
