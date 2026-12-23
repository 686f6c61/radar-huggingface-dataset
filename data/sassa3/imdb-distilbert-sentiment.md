# Sassa3/imdb-distilbert-sentiment

## Resumen

`Sassa3/imdb-distilbert-sentiment` es un modelo de clasificacion de texto basado en DistilBERT, un transformer encoder destilado de BERT, afinado para determinar si una resena de pelicula en ingles es positiva o negativa. Lo publica el usuario Sassa3 como proyecto de un curso de procesado de lenguaje natural, entrenando `distilbert-base-uncased` sobre el conjunto de datos IMDB con un bucle de entrenamiento estandar de PyTorch.

El modelo resuelve una tarea binaria de analisis de sentimiento sobre dominios de resenas cinematograficas, alcanzando un 91,08 % de exactitud sobre las 25.000 resenas del split de test de IMDB. Con 66,96 millones de parametros y un maximo de 256 tokens por entrada, es un modelo pequeno y ligero pensado para inferencia rapida y despliegue sencillo, no para razonamiento generativo ni tareas abiertas.

Su relevancia practica radica en que sirve como linea base reproducible y como ejemplo de fine-tuning de un encoder compacto con licencia de uso no especificada, util para clasificacion de opiniones a bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos safetensors y ONNX |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |
| Pipeline | text-classification |
| Conjunto de datos | stanfordnlp/imdb |
| Tamano del repositorio | 0,9 GB |
| Etiquetas | transformers, onnx, safetensors, distilbert, text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,96 millones de parametros obtenido mediante destilacion de conocimiento a partir de BERT-base. Sobre esa base se anade una cabeza de clasificacion binaria y se afina para predecir dos clases, `positive` y `negative`.

El entrenamiento se realizo con un bucle de PyTorch sobre 23.000 resenas del split de entrenamiento de IMDB, reservando 2.000 para validacion, con batch de 32, tasa de aprendizaje 2e-5, 10 % de warm-up con decaimiento lineal, weight decay 0,01, gradient clipping de 1,0, AdamW y hasta 5 epocas con early stopping (se detuvo en la epoca 5). La longitud maxima de secuencia fue de 256 tokens. El modelo se entreno en una unica GPU T4. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con un modelo discriminativo de clasificacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre resenas de pelicula en ingles.
- Inferencia rapida y ligera gracias al tamano reducido del encoder.
- Compatible con la libreria `transformers` mediante `pipeline("text-classification")`.
- Exportacion a ONNX y compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni comportamiento de agente.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingue limitada exclusivamente al ingles.

## Casos de uso

- Clasificacion de resenas de cine o series: el modelo puede etiquetar automaticamente criticas de usuarios como positivas o negativas en plataformas de contenido, aprovechando su entrenamiento especifico sobre el dominio IMDB.
- Moderacion y analisis de opinion en foros de cine: permite agregar el sentimiento de miles de comentarios de forma rapida y a bajo coste computacional para generar informes de recepcion.
- Filtrado previo en pipelines de analitica de producto: como modelo ligero, puede clasificar rapidamente grandes volumenes de texto antes de pasar los casos ambiguos a un modelo mayor.
- Prototipado academico y docencia: sirve como linea base reproducible para comparar tecnicas de fine-tuning de encoders en tareas de clasificacion.
- Despliegue en entornos con recursos limitados: al tener 66,96 millones de parametros, puede ejecutarse en CPU o en GPU de gama baja para servicios de clasificacion en tiempo real.
- Deteccion de sentimiento en resenas de peliculas para sistemas de recomendacion: la salida de probabilidad puede usarse como caracteristica adicional en un motor de recomendacion basado en contenido.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de IMDB (25.000 resenas no vistas en entrenamiento):

| Split | Resenas | Exactitud |
|---|---|---|
| IMDB test | 25.000 | 91,08 % (22.771 correctas) |
| Resenas positivas | 12.500 | 89,91 % |
| Resenas negativas | 12.500 | 92,26 % |

Curva de validacion por epoca (2.000 resenas reservadas):

| Epoca | Train loss | Val loss | Val accuracy |
|---|---|---|---|
| 1 | 0,3496 | 0,2202 | 91,90 % |
| 2 | 0,1962 | 0,2850 | 90,25 % |
| 3 | 0,1237 | 0,2759 | 92,05 % |
| 4 | 0,0685 | 0,5151 | 88,30 % |
| 5 | 0,0448 | 0,5142 | 88,80 % |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,3 GB de pesos; en FP16 alrededor de 0,14 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas T4, RTX 3060, RTX 4090, A100 o H100; el modelo es muy ligero y no requiere GPUs de gran capacidad.
- Cabe holgadamente en GPU de consumo, incluso en modelos basicos como GTX 1650 o inferiores, y puede ejecutarse en CPU con latencia aceptable.
- Opciones de despliegue: `transformers` con `pipeline`, ONNX Runtime, Text Embeddings Inference (TEI) y endpoints compatibles con Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sassa3/imdb-distilbert-sentiment | 66,96 M | 256 tokens | Clasificacion de sentimiento (IMDB) | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,96 M | 512 tokens | Clasificacion de sentimiento (SST-2) | Apache 2.0 | Hugging Face |
| nlptown/bert-base-multilingual-uncased-sentiment | 177 M | 512 tokens | Clasificacion de sentimiento multilingue (1-5 estrellas) | no disponible | Hugging Face |

El modelo de Sassa3 esta especializado en el dominio IMDB y reporta exactitud concreta sobre ese test, mientras que las alternativas cubren dominios mas generales o multilingues. Los datos de comparativa directa de rendimiento entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con resenas de pelicula en ingles anteriores a 2011; el vocabulario y las expresiones recientes pueden no estar bien cubiertas.
- No comprende el significado factual del texto: el sarcasmo, la ironia y las resenas mixtas pueden clasificarse de forma incorrecta.
- Solo admite entradas de hasta 256 tokens; resenas mas largas se truncan.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido, por lo que conviene verificar antes de desplegarlo en produccion.
- Modelo de proyecto academico con 104 descargas y sin likes; no hay evidencia de validacion en dominios distintos de IMDB.
- No apto para tareas generativas, de razonamiento, codigo ni multilingues.
- Riesgo de sesgo derivado del corpus IMDB, que puede no representar la distribucion de opiniones de otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/Sassa3/imdb-distilbert-sentiment
- Demo en Spaces: https://huggingface.co/spaces/Sassa3/imdb-sentiment-demo
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Modelo base: https://huggingface.co/distilbert-base-uncased
