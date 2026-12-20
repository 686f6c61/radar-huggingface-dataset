# Ronak989/flipkart-sentiment-transformer

## Resumen

`Ronak989/flipkart-sentiment-transformer` es un clasificador de sentimiento y puntuacion por estrellas (1 a 5) entrenado desde cero por el usuario Ronak989 para resenas de productos de Flipkart en ingles. Se trata de un encoder Transformer pequeno, de 6.279.557 parametros, con 4 capas, 4 cabezas de atencion y dimension oculta de 128, que reutiliza el tokenizador de `bert-base-uncased` (vocabulario de 30.522 tokens) pero sin cargar pesos preentrenados.

El modelo resuelve una tarea concreta de analisis de sentimiento granular: dado el texto de una resena, predecir la valoracion en estrellas como una clasificacion de 5 clases. Su interes practico reside en que es un baseline muy ligero, entrenable y desplegable en hardware modesto, util para demostraciones, prototipos y pipelines de analisis de opiniones donde no se justifica el coste de un modelo grande.

La ficha se basa en la informacion publicada en el Hub y en la model card del autor. Varios campos de la model card aparecen como plantillas sin rellenar (longitud maxima de secuencia, optimizador, tasa de aprendizaje, batch size, F1 macro), por lo que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer Pre-LN (`nn.TransformerEncoder`) con self-attention multi-cabeza estandar |
| Parametros totales | 6.279.557 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en la model card aparece como plantilla `<max_len>` sin rellenar) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`, arquitectura en `modeling_flipkart.py`) |

Otros datos tecnicos de la model card: 4 capas y 4 cabezas, hidden size 128, FFN de 2048, activacion GELU, dropout 0.1, pooling sobre el estado final del token `[CLS]`, sin codificacion posicional, tokenizador `bert-base-uncased` con vocabulario de 30.522, salida de 5 clases (1 a 5 estrellas).

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tamano reducido definido en codigo propio (`modeling_flipkart.py`), con atencion multi-cabeza estandar, normalizacion Pre-LN, FFN de 2048 y activacion GELU. Un detalle relevante es que no incorpora codificacion posicional, por lo que la arquitectura no modela el orden de las palabras; el pooling se realiza sobre el token `[CLS]` final. La model card indica tambien que los tokens de padding no se enmascaran, de modo que el comportamiento en inferencia debe replicar el padding usado en entrenamiento.

El entrenamiento se hizo desde cero (sin pesos preentrenados) durante 20 epocas con perdida de entropia cruzada, sobre el Flipkart Product Review Dataset de Kaggle (189.874 filas, con particiones de train/val/test y distribucion desbalanceada). La model card no especifica optimizador, tasa de aprendizaje, batch size ni hardware, y no menciona RLHF ni DPO, algo coherente con una tarea de clasificacion supervisada.

## Capacidades

- Clasificacion de texto en 5 clases: prediccion de valoracion de 1 a 5 estrellas a partir de resenas en ingles.
- Analisis de sentimiento a nivel de documento (no a nivel de aspecto ni de entidad).
- Uso directo mediante `transformers` con `pipeline("text-classification")` o con `AutoModelForSequenceClassification`.
- Integracion en pipelines de PyTorch; el modelo expone logits por clase, lo que permite umbrales y post-procesado propios.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento, vision, audio ni capacidades de agente.
- Capacidad multilingue limitada al ingles; el autor advierte de que el texto mezclado hindi-ingles (Hinglish) y el sarcasmo probablemente se clasifiquen mal.

## Casos de uso

- Monitorizacion de opiniones en marketplaces: clasificar resenas de productos en estrellas para agregar puntuaciones medias por producto o categoria en paneles de analitica, aprovechando que el modelo es lo bastante ligero para procesar lotes grandes en CPU.
- Enrutamiento de tickets de atencion al cliente: usar la estrella predicha como senal para priorizar resenas negativas (1 y 2 estrellas) hacia revision humana, aunque con cautela por el sesgo hacia valoraciones altas documentado por el autor.
- Baseline en experimentos de NLP: servir como referencia rapida y reproducible (6,28 M de parametros, entrenamiento desde cero) antes de invertir en modelos preentrenados como BERT o RoBERTa ajustados.
- Filtrado de resenas en prototipos y demos: integrar el clasificador en una aplicacion web o notebook para mostrar predicciones en tiempo real sin GPU.
- Deteccion de resenas potencialmente problematicas: combinando la clase predicha con reglas simples, marcar resenas con texto negativo y estrella alta como posibles inconsistencias para revision.
- Analisis de campanas y lanzamientos: comparar la distribucion de estrellas predichas antes y despues de un cambio de producto o precio en un catalogo de comercio electronico.
- Docencia y formacion: ejemplo didactico de entrenamiento de un Transformer encoder desde cero con tokenizador BERT, util para explicar pooling con `[CLS]`, clasificacion multi-clase y desbalance de clases.

## Benchmarks y rendimiento

La unica metrica publicada en la model card es la accuracy de evaluacion, con valor 93,29. El resto de metricas (F1 macro, within-1-star accuracy) aparecen como plantillas sin rellenar.

| Metrica | Valor |
|---|---|
| Accuracy | 93,29 |
| Macro F1 | No disponible |
| Within-1-star accuracy | No disponible |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no procede inventarlos. Conviene interpretar el 93,29 de accuracy con cautela: el propio autor senala que el conjunto de datos esta dominado por resenas de 5 estrellas, por lo que una accuracy alta puede reflejar en parte el sesgo de clase mayoritaria.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 6,28 M de parametros; en fp32 ocupa aproximadamente 25 MB de pesos, y en fp16 unos 12,5 MB. Con activaciones y buffers para lotes pequenos, el consumo cabe holgadamente por debajo de 1 GB de VRAM.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU y en entornos como Google Colab T4 sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline o `AutoModelForSequenceClassification` con `trust_remote_code=True`), exportacion a TorchScript o ONNX para servir con FastAPI o Triton, y despliegue en Hugging Face Inference Endpoints. No se documentan conversiones a GGUF ni soporte en llama.cpp u Ollama, al tratarse de un encoder de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia en milisegundos por muestra en CPU moderna y throughput alto en lotes, pero son estimaciones no verificadas.

## Comparativa con modelos similares

No hay datos de benchmarks comparativos publicados para este modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ronak989/flipkart-sentiment-transformer | 6,28 M | No disponible | Clasificacion 1-5 estrellas (ingles) | MIT | Hugging Face Hub |
| bert-base-uncased ajustado para sentimiento | 110 M | 512 tokens | Clasificacion de sentimiento | Apache 2.0 | Hugging Face Hub |
| distilbert-base-uncased ajustado para sentimiento | 66 M | 512 tokens | Clasificacion de sentimiento | Apache 2.0 | Hugging Face Hub |
| Modelos de sentimiento multilingues basados en XLM-R | 278 M o superior | 512 tokens | Clasificacion multilingue | MIT o Apache 2.0 segun variante | Hugging Face Hub |

La diferencia clave es que este modelo se entrena desde cero y sin codificacion posicional, mientras que los alternativos parten de pesos preentrenados y modelan el orden de las palabras. El autor reconoce que se espera menor precision que los modelos tipo BERT ajustados, especialmente en clases adyacentes (3 frente a 4 estrellas).

## Limitaciones y advertencias

- Sesgo hacia valoraciones altas: el conjunto de entrenamiento esta dominado por resenas de 5 estrellas, por lo que el modelo sobrepredice estrellas altas y rinde peor en clases minoritarias, sobre todo 2 y 3 estrellas.
- Sin codificacion posicional: el modelo no modela el orden de las palabras, lo que limita su capacidad en textos donde el orden cambia el significado.
- Padding sin mascara: los tokens de padding no se enmascaran; en inferencia debe usarse la misma longitud de padding que en entrenamiento para evitar degradacion.
- Generalizacion limitada: entrenado solo con resenas de Flipkart, puede no transferir bien a otros dominios o plataformas.
- Idioma: solo ingles; el texto Hinglish o con mezcla de idiomas y el sarcasmo probablemente se clasifiquen mal.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de predicciones erroneas confiadas en clases minoritarias; conviene acompanar la salida con la distribucion de probabilidades.
- Restricciones de licencia: MIT, permisiva para uso comercial con atribucion; no obstante, el codigo remoto (`trust_remote_code=True`) debe revisarse antes de ejecutarlo en produccion.
- Caveat de produccion: la model card contiene plantillas sin rellenar (longitud maxima de secuencia, F1 macro, hiperparametros), lo que dificulta reproducir el entrenamiento y fijar la configuracion exacta de inferencia.
- En el Hub figuran 0 descargas y 0 likes, y el repositorio aparece con un tamano de 0.0 GB en los metadatos, senales de un modelo muy reciente y sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ronak989/flipkart-sentiment-transformer
- Dataset de entrenamiento (Kaggle): https://www.kaggle.com/datasets/mansithummar67/flipkart-product-review-dataset
