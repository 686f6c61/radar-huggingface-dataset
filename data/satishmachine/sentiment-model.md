# satishmachine/sentiment-model

## Resumen

El modelo `satishmachine/sentiment-model` es un clasificador de sentimiento en tres clases (negativo, neutro y positivo) obtenido mediante fine-tuning de `distilbert-base-uncased` sobre la partición inglesa del conjunto de datos `cardiffnlp/tweet_sentiment_multilingual`. Lo publica el usuario satishmachine en Hugging Face y está pensado para analizar texto corto de redes sociales, reseñas de producto y comentarios de clientes. Su relevancia práctica radica en que ofrece un clasificador compacto (66,9 millones de parámetros, aproximadamente 0,3 GB de pesos) que se puede ejecutar en CPU o en GPU de consumo con latencia muy baja.

La arquitectura es un transformer encoder destilado de BERT (DistilBERT), con 6 capas y una cabeza de clasificación de 3 etiquetas. El modelo se entrenó durante 3 épocas con una longitud máxima de secuencia de 128 tokens, learning rate de 2e-5 y batch size de 32, seleccionando el mejor checkpoint por F1 ponderado. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Se trata de un modelo de nicho y muy ligero, con solo 35 descargas y ningún "like" en el momento de la consulta, y con métricas declaradas por el autor que no han sido verificadas de forma independiente. Es adecuado como componente rápido de un pipeline de análisis de opiniones, no como sistema generalista de comprensión del lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.779 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos del encoder; entrenado con max_length=128 |
| Tipos de cuantizacion | No disponible (pesos safetensors en FP32; admite cuantizacion dinamica estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | Ingles (la model card declara `language: en`; la ficha de Hugging Face indica "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien compatible con PyTorch via transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parametros que reduce el tamano de BERT-base en un 40 % conservando aproximadamente el 97 % de su rendimiento en GLUE segun sus autores originales. Sobre esa base se anade una cabeza de clasificacion secuencial con 3 etiquetas de salida (`negative`, `neutral`, `positive`). El tokenizador es el WordPiece sin distincion de mayusculas de DistilBERT, con vocabulario de 30.522 tokens.

El fine-tuning se realizo con Hugging Face `Trainer` sobre la particion `english` de `cardiffnlp/tweet_sentiment_multilingual`. Los hiperparametros declarados son: learning rate 2e-5, optimizador AdamW (`adamw_torch_fused` o `adamw_torch`), batch size 32, longitud maxima de secuencia 128, weight decay 0,01, 3 epocas, evaluacion por epoca y seleccion del mejor modelo por `f1_weighted`, con precision mixta FP16/BF16 automatica en CUDA. No se documenta el numero exacto de tokens de entrenamiento ni si hubo aumentacion de datos, RLHF o DPO; al ser una tarea de clasificacion supervisada, no se aplican tecnicas de alineamiento por preferencias.

## Capacidades

- Clasificacion de sentimiento en tres clases: negativo (etiqueta 0), neutro (etiqueta 1) y positivo (etiqueta 2).
- Analisis de texto corto: tweets, comentarios, resenas y mensajes de atencion al cliente.
- Prediccion por lotes mediante el pipeline `text-classification` de transformers.
- Inferencia nativa en PyTorch con `AutoModelForSequenceClassification`, incluyendo acceso a logits y probabilidades por clase.
- Ejecucion en CPU y GPU; el modelo es lo bastante pequeno para correr en hardware modesto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- Capacidad multilingue limitada: el modelo base es uncased en ingles y el fine-tuning se hizo solo con la particion inglesa, aunque el dataset de origen sea multilingue.

## Casos de uso

- Monitorizacion de marca en redes sociales: clasificar en tiempo real miles de tweets o comentarios como positivos, neutros o negativos para alimentar paneles de reputacion; el modelo procesa secuencias de 128 tokens con un coste computacional minimo.
- Triaje de resenas de producto en e-commerce: etiquetar automaticamente resenas cortas para priorizar la atencion de las negativas y agregar puntuaciones de satisfaccion por producto.
- Enrutamiento de tickets de soporte: usar la etiqueta de sentimiento como senal adicional para derivar clientes insatisfechos a agentes senior o a colas prioritarias.
- Analisis de encuestas abiertas (NPS, CSAT): procesar respuestas de texto libre por lotes y agregar el sentimiento por segmento de cliente o periodo temporal.
- Moderacion de comunidades: detectar comentarios con tono negativo para revision humana, sin sustituir la moderacion manual.
- Enriquecimiento de datasets para entrenamiento: preetiquetar grandes volumenes de texto corto como paso previo a una anotacion humana mas costosa.
- Clasificacion por lotes en pipelines de datos: integrar el modelo en un job de Spark o en un servicio FastAPI para anotar flujos de comentarios con throughput alto en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente) sobre el split de test de `cardiffnlp/tweet_sentiment_multilingual`, configuracion `english`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,72 |
| F1 ponderado (weighted) | 0,72 |
| F1 macro | 0,70 |
| Precision | ~0,72 |
| Recall | ~0,72 |

La propia model card advierte que las cifras de precision y recall son aproximadas y que deberian sustituirse por los valores exactos del entrenamiento. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (66,9 M de parametros, unos 268 MB de pesos); en FP16, aproximadamente 135 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es mas que suficiente. Tambien funciona en A100/H100, aunque el modelo no aprovecha su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer de los ultimos diez anos, e incluso en CPU.
- Opciones de despliegue: `transformers` con pipeline, PyTorch nativo, TorchScript/ONNX Runtime, `text-embeddings-inference` no aplica (no es un modelo de embeddings), y servidores genericos como FastAPI o BentoML. vLLM y llama.cpp no estan orientados a modelos encoder de clasificacion y no se documentan como opciones para este modelo.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera un throughput de miles de secuencias por segundo en GPU moderna con batch grande y decenas a cientos por segundo en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satishmachine/sentiment-model | 66,9 M | 512 (entrenado a 128) | Sentimiento 3 clases (ingles) | Apache 2.0 | Hugging Face, 35 descargas |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 | Sentimiento 3 clases (multilingue) | No disponible en la informacion | Hugging Face, ampliamente usado |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | Sentimiento binario (SST-2) | Apache 2.0 | Hugging Face, referencia de la libreria |

La comparativa con `cardiffnlp/twitter-roberta-base-sentiment-latest` y con el modelo de SST-2 se ofrece como referencia de categoria; no se dispone de resultados de benchmarks de este modelo frente a ellos en la informacion proporcionada. El modelo de satishmachine comparte tamano con el de SST-2 pero anade la clase neutra y esta entrenado en dominio Twitter, mientras que el de Cardiff es un RoBERTa-base multilingue de mayor tamano.

## Limitaciones y advertencias

- El sarcasmo, la ironia y la jerga de internet pueden provocar clasificaciones erroneas, segun reconoce el propio autor.
- Fuera de alcance: documentos largos (mas de 512 tokens), textos legales o medicos.
- Entrenado solo con la particion inglesa; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Las metricas declaradas no han sido verificadas de forma independiente y la model card contiene valores aproximados con una nota que pide sustituirlos por los exactos.
- Riesgo de sesgo: al entrenarse con tweets, puede heredar sesgos de dominio, de registro linguistico y de la distribucion de anotaciones del dataset de origen.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador, no un generador), pero si existe riesgo de sobreconfianza en las probabilidades de salida.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene conservar el aviso de licencia y la atribucion.
- Modelo de nicho con muy poca adopcion (35 descargas, 0 likes) y sin mantenimiento documentado; para produccion conviene validar con un conjunto propio antes de desplegarlo.
- El identificador del modelo aparece de forma inconsistente entre la ficha (`satishmachine/sentiment-model`) y los ejemplos de la model card (`satishmachine/distillbert-sentiment-model`), lo que puede causar errores al cargarlo; verificar el ID real antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satishmachine/sentiment-model
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/cardiffnlp/tweet_sentiment_multilingual
- Paper de XLM-T (citado en la model card): Barbieri et al., "XLM-T: Multilingual Language Models in Twitter for Sentiment Analysis and Beyond", LREC 2022.
