# Ronak989/flipkart-sentiment-transformer

## Resumen

Flipkart-sentiment-transformer es un clasificador de texto basado en un encoder Transformer pequeno (6.279.557 parametros) entrenado desde cero para predecir la puntuacion en estrellas (de 1 a 5) de resenas de productos de Flipkart. Lo desarrolla el usuario Ronak989 (Ronak Sadh) y se publica en Hugging Face bajo licencia MIT. No utiliza pesos preentrenados: la arquitectura se define en codigo propio (`modeling_flipkart.py`) y emplea el tokenizador de `bert-base-uncased` (vocabulario de 30.522 tokens).

El modelo resuelve una tarea concreta de analisis de sentimiento granular: convertir texto libre de resenas en una etiqueta ordinal de 1 a 5 estrellas. Es relevante como ejemplo de entrenamiento desde cero de un Transformer encoder de bajo coste, con un rendimiento reportado de 0.919 de accuracy y 0.880 de macro F1 sobre un conjunto de test de 16.948 resenas, y como linea base ligera para pipelines de analisis de opiniones en comercio electronico.

Su interes practico radica en que cabe en cualquier GPU de consumo, requiere muy poca memoria y puede desplegarse con la libreria `transformers` estandar, aunque con limitaciones importantes derivadas de su entrenamiento (sin codificaciones posicionales, sin mascara de padding y sesgo hacia valoraciones altas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pre-LN Transformer encoder (`nn.TransformerEncoder`), atencion multi-cabeza estandar |
| Parametros totales | 6.279.557 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card indica usar la misma longitud de padding que en entrenamiento, sin especificar el valor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,1 GB) |

Detalles adicionales de arquitectura: 4 capas, 4 cabezas de atencion, tamano oculto 128, tamano FFN 2048, activacion GELU, dropout 0.1, pooling mediante el estado oculto final del token `[CLS]`, sin codificaciones posicionales, salida de 5 clases (1 a 5 estrellas).

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo Pre-LN con atencion multi-cabeza estandar, 4 capas y 4 cabezas, dimension oculta de 128 y red feed-forward de 2048, con activacion GELU y dropout de 0,1. La clasificacion se realiza tomando el estado oculto final del token `[CLS]` y proyectandolo a 5 clases correspondientes a las puntuaciones de 1 a 5 estrellas. Un detalle tecnico destacable es la ausencia de codificaciones posicionales, lo que implica que el modelo no modela el orden de las palabras. Tampoco se enmascaran los tokens de padding, de modo que el resultado depende de la longitud de padding utilizada durante el entrenamiento.

El entrenamiento se realizo desde cero (sin pesos preentrenados) durante 20 epocas con optimizador AdamW, planificador ReduceLROnPlateau, tamano de lote 64 y perdida de entropia cruzada, sobre hardware tipo Colab T4. Los datos provienen del Flipkart Product Review Dataset de Kaggle (autor mansithummar67), con menos de 189.874 filas y una distribucion desbalanceada. Antes de dividir se eliminaron resenas duplicadas exactas, quedando aproximadamente 77.000 ejemplos de entrenamiento, 20.000 de validacion y 17.000 de test. El mejor checkpoint se selecciono sobre el conjunto de validacion. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Clasificacion de texto en 5 clases ordinales (1 a 5 estrellas) a partir de resenas de productos en ingles.
- Analisis de sentimiento granular por estrellas, no solo positivo/negativo.
- Inferencia ligera con la API `pipeline` de `transformers` o mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Capacidad de servir como linea base rapida para tareas de clasificacion de sentimiento en dominios de comercio electronico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles; no se documenta soporte para otros idiomas ni para texto code-mixed (Hinglish).

## Casos de uso

- Analisis de opiniones en comercio electronico: el modelo convierte resenas de productos en una puntuacion de 1 a 5 estrellas, util para agregar sentimiento por producto o categoria en paneles de analitica.
- Monitorizacion de satisfaccion de clientes: procesar resenas nuevas y clasificarlas automaticamente para detectar caidas de valoracion por producto o vendedor.
- Filtrado y enrutamiento de resenas: identificar resenas con valoracion baja (1 o 2 estrellas) para priorizar su revision por parte de atencion al cliente.
- Linea base en experimentos de NLP: servir como referencia de bajo coste frente a modelos preentrenados como BERT, para medir la mejora obtenida al usar pesos preentrenados.
- Clasificacion por lotes en entornos con recursos limitados: al tener 6,28 millones de parametros y un repo de 0,1 GB, puede ejecutarse en CPU o en GPU de consumo para procesar grandes volumenes de resenas sin infraestructura dedicada.
- Demos educativas y prototipos: ejemplo de entrenamiento desde cero de un Transformer encoder, util para ensenar arquitectura, tokenizacion y evaluacion de modelos de clasificacion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test de 16.948 resenas (duplicados exactos eliminados antes del split):

| Metrica | Valor |
|---|---|
| Accuracy | 0.919 |
| Macro F1 | 0.880 |
| Weighted F1 | 0.918 |
| Within-1-star accuracy | 0.984 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 6,28 millones de parametros (unos 25 MB en fp32), cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en una Colab T4, por lo que una T4, RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y tambien en CPU.
- Opciones de despliegue: `transformers` (pipeline o `AutoModelForSequenceClassification` con `trust_remote_code=True`), integracion en servicios Python con PyTorch. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (el modelo usa `custom_code` y no tiene variantes GGUF publicadas).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ronak989/flipkart-sentiment-transformer | 6,28 M | no disponible | Accuracy 0.919, macro F1 0.880 (test propio) | MIT | Hugging Face |
| bert-base-uncased (fine-tuned para clasificacion) | ~110 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (fine-tuned para clasificacion) | ~66 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa directa no esta disponible porque el autor no publica resultados frente a modelos preentrenados. En terminos de arquitectura, este modelo es sustancialmente mas pequeno que BERT-base o DistilBERT, pero carece de pesos preentrenados y de codificaciones posicionales, por lo que se espera un rendimiento inferior en tareas generales de clasificacion fuera del dominio de Flipkart.

## Limitaciones y advertencias

- Entrenado solo con resenas de Flipkart: puede no generalizar a otros dominios o tipos de texto.
- Sin codificaciones posicionales: el modelo no modela el orden de las palabras, lo que limita su capacidad para captar dependencias sintacticas.
- Los tokens de padding no se enmascaran: es necesario usar la misma longitud de padding que en entrenamiento para obtener resultados consistentes.
- Modelo pequeno entrenado desde cero: se espera menor precision que modelos BERT fine-tuned, especialmente en valoraciones adyacentes (por ejemplo, 3 frente a 4 estrellas).
- Texto Hinglish o code-mixed y sarcasmo probablemente se clasifiquen de forma erronea.
- Hereda los sesgos presentes en los datos de resenas.
- Los datos estan dominados por resenas de 5 estrellas, por lo que el modelo tiene sesgo hacia valoraciones altas y es mas debil en clases minoritarias (especialmente 2 y 3 estrellas).
- La licencia MIT permite uso comercial, pero el modelo se presenta como destinado a aprendizaje, demos y lineas base ligeras; su uso en produccion deberia validarse con datos propios.
- Requiere `trust_remote_code=True` porque la arquitectura se define en `modeling_flipkart.py`, lo que implica ejecutar codigo del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Ronak989/flipkart-sentiment-transformer
- Dataset de entrenamiento (Kaggle): https://www.kaggle.com/datasets/mansithummar67/flipkart-product-review-dataset
- Repositorio de codigo de arquitectura: `modeling_flipkart.py` incluido en el repositorio de Hugging Face
