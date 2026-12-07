# Vigneash95/distilbert-rotten-tomatoes

## Resumen

distilbert-rotten-tomatoes es un modelo de clasificación de texto obtenido por ajuste fino (fine-tuning) de distilbert-base-uncased, la variante destilada de BERT desarrollada por Hugging Face. Lo ha entrenado el usuario Vigneash95 y su única tarea es la clasificación binaria de sentimiento (positivo o negativo) sobre criticas de cine en ingles. El modelo parte de un corpus supervisado clasico, el dataset rotten_tomatoes alojado en Hugging Face (cornell-movie-review-data/rotten_tomatoes), con 8.530 ejemplos de entrenamiento, 1.066 de validacion y 1.066 de test.

Arquitectonicamente es un transformer encoder de tipo BERT destilado, con 6 capas, 66.955.010 parametros totales y un vocabulario WordPiece en ingles sin distincion de mayusculas. No es un modelo generativo: no produce texto, solo una etiqueta y una puntuacion de confianza por secuencia de entrada. Su ventana de contexto efectiva es la de distilbert-base-uncased, es decir, 512 tokens, suficiente para resenas de cine tipicas pero no para documentos largos.

Su relevancia es la de un modelo de referencia ligero y barato de ejecutar para tareas de analisis de sentimiento acotadas. Con un repositorio de 0,3 GB, licencia Apache 2.0 y compatibilidad con text-embeddings-inference y endpoints de Hugging Face, se puede desplegar en CPU o en GPUs de gama baja con latencias muy bajas. Ahora bien, su alcance es deliberadamente estrecho: el propio autor advierte que no debe usarse para analisis de sentimiento financiero ni para dominios distintos de las criticas de cine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion dinamica posible via PyTorch, no documentada por el autor) |
| Idiomas soportados | ingles unicamente (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto binaria (sentimiento) |
| Etiquetas | negative, positive |
| Dataset de entrenamiento | cornell-movie-review-data/rotten_tomatoes |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers |
| Descargas / likes | 60 / 1 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de distilbert-base-uncased, un encoder de 6 capas y 66 millones de parametros que se obtuvo originalmente por destilacion de BERT-base (12 capas, 110 millones de parametros) conservando aproximadamente el 97 % del rendimiento del profesor en tareas de comprension del lenguaje segun sus autores. La cabeza de clasificacion es una capa lineal sobre el token [CLS] que proyecta a dos clases. El tokenizador es WordPiece en ingles y no distingue mayusculas de minusculas.

El entrenamiento se realizo sobre el split rotten_tomatoes con 8.530 ejemplos de entrenamiento, 1.066 de validacion y 1.066 de test. Los hiperparametros declarados son: learning rate 2e-05, batch de entrenamiento 16, batch de evaluacion 32, dos epocas, scheduler lineal y optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08. No se documenta ninguna fase de RLHF, DPO ni aumentacion de datos, ni innovaciones tecnicas adicionales mas alla del propio ajuste fino supervisado con entropia cruzada.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, con una puntuacion de confianza por prediccion.
- Procesamiento de secuencias de hasta 512 tokens, adecuado para resenas de cine de extension media.
- Inferencia muy rapida y economica en CPU y en GPU, al tratarse de un encoder de 66 millones de parametros.
- Integracion directa con el pipeline sentiment-analysis de transformers y con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo de razonamiento explicito (thinking) ni capacidades de vision o audio.
- No es un modelo generativo: no produce texto libre.
- Multilingue: no, solo ingles.

## Casos de uso

- Moderacion de resenas de cine y plataformas de critica: clasificar automaticamente cada resena como positiva o negativa para agregar puntuaciones y filtrar contenido, aprovechando el bajo coste por inferencia del encoder de 66 millones de parametros.
- Analisis de sentimiento en pipelines de monitorizacion de reputacion de peliculas: procesar lotes de criticas recopiladas de prensa y foros en ingles y generar series temporales de sentimiento por titulo.
- Etiquetado asistido de datasets: usar el modelo como preetiquetador para anotar grandes volumenes de resenas y reducir el trabajo manual de revision humana en proyectos de datos.
- Filtrado previo en sistemas de recomendacion: descartar resenas negativas extremas o detectar polaridad antes de alimentar un motor de recomendacion basado en opiniones.
- Clasificacion en tiempo real en entornos con recursos limitados: desplegar en CPU o en una GPU de gama baja para servir peticiones de baja latencia en una API de analisis de resenas.
- Investigacion academica sobre analisis de sentimiento: servir como linea base ligera y reproducible frente a modelos mas grandes en experimentos sobre el corpus rotten_tomatoes.
- Extraccion de senal de polaridad para dashboards editoriales: agregar el sentimiento de criticas de estreno y presentar el porcentaje de resenas positivas por pelicula en un panel interno.

## Benchmarks y rendimiento

El model-index de la model card no contiene resultados estructurados (lista vacia). Los unicos datos de rendimiento publicados son los que el autor declara en el texto de la model card:

| Metrica | Valor |
|---|---|
| Accuracy en test | 0,842 |
| Loss en test | 0,430 |
| Accuracy en validacion | 0,853 |
| Loss en validacion | 0,385 |
| Aciertos / errores en test | 898 / 168 de 1.066 |

Matriz de confusion declarada (filas: etiqueta real negativa y positiva; columnas: prediccion negativa y positiva):

| | Pred. negativa | Pred. positiva |
|---|---|---|
| Real negativa | 462 | 71 |
| Real positiva | 97 | 436 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de clasificacion de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,27 GB solo para pesos (66,9 M de parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica cabe holgadamente en cualquier GPU.
- En FP16 o bfloat16 los pesos ocupan alrededor de 0,13 GB.
- Cabe en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference, endpoints de Hugging Face, TorchServe o exportacion a ONNX Runtime para inferencia en CPU.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| distilbert-rotten-tomatoes (este modelo) | 66,9 M | 512 tokens | Sentimiento binario en resenas de cine | Apache 2.0 | Accuracy de test declarada 0,842 |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Sentimiento binario general (SST-2) | Apache 2.0 | Linea base ampliamente usada; no evaluado especificamente en rotten_tomatoes |
| roberta-base | 125 M | 512 tokens | Encoder general, requiere ajuste fino | MIT | Mayor capacidad, mayor coste de inferencia |
| bert-base-uncased | 110 M | 512 tokens | Encoder general, requiere ajuste fino | Apache 2.0 | Profesor del que se destilo distilbert |

No se dispone de datos comparativos de rendimiento entre estos modelos sobre el mismo split de rotten_tomatoes en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el autor indica explicitamente que el modelo solo debe usarse para resenas de cine y que no debe emplearse para analisis de sentimiento financiero ni para otros dominios.
- Solo ingles: no soporta otros idiomas.
- Dificultad con resenas mixtas y con sarcasmo, segun la propia model card.
- Sesgo de prediccion: la matriz de confusion muestra 97 falsos negativos frente a 71 falsos positivos, por lo que el modelo tiende a clasificar como negativa una resena positiva.
- Riesgo de etiquetas ruidosas en el dataset de origen (el autor menciona datos mal etiquetados como limitacion).
- Riesgo de alucinacion no aplica en sentido estricto al no ser generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza.
- Ventana de contexto limitada a 512 tokens: las resenas mas largas se truncan y pueden perder informacion relevante.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset rotten_tomatoes y de distilbert-base-uncased.
- Modelo con muy poca traccion (60 descargas, 1 like) y sin validacion independiente: no hay garantias de robustez fuera del split de test declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vigneash95/distilbert-rotten-tomatoes
- Modelo base distilbert-base-uncased: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset rotten_tomatoes: https://huggingface.co/datasets/cornell-movie-review-data/rotten_tomatoes
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentacion de BERT (paper): https://arxiv.org/abs/1810.04805
