# Sassa3/imdb-distilbert-sentiment

## Resumen

IMDB Sentiment (DistilBERT) es un modelo de clasificación de texto en inglés desarrollado por el usuario Sassa3 como proyecto de curso de procesamiento de lenguaje natural. Se trata de un fine-tuning de `distilbert-base-uncased` sobre el conjunto de datos `stanfordnlp/imdb`, con el objetivo de determinar si una reseña de película en inglés tiene una polaridad positiva o negativa. El modelo se publica en Hugging Face con soporte para `transformers`, pesos en `safetensors` y `onnx`, y está etiquetado para su uso con Text Embeddings Inference y endpoints compatibles.

El problema que resuelve es acotado pero habitual: clasificación binaria de sentimiento en reseñas cinematográficas. Su relevancia es limitada, ya que se trata de un artefacto educativo sin licencia declarada, sin métricas publicadas más allá de la precisión en el conjunto de test de IMDB (91,31 %) y sin comparaciones frente a otros modelos. Aun así, puede resultar útil como ejemplo reproducible de un pipeline de fine-tuning completo y como componente ligero para tareas de análisis de sentimiento en inglés.

Los metadatos del Hub indican 66.955.010 parámetros totales y un tamaño de repositorio de 0,6 GB, coherente con un DistilBERT base más la cabeza de clasificación y los artefactos de exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y onnx; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, onnx |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas obtenido mediante destilación de conocimiento de BERT base, y le añade una cabeza de clasificación binaria para sentimiento. El entrenamiento se realizó con un bucle estándar de PyTorch sobre las 25.000 reseñas del split de entrenamiento de `stanfordnlp/imdb`, durante 2 épocas, con tamaño de lote 32, tasa de aprendizaje 2e-5, longitud máxima de 256 tokens y optimizador AdamW, todo ello en una única GPU T4.

No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, lo cual es esperable en un modelo discriminativo de clasificación. Tampoco se detalla la composición exacta del dataset más allá de la referencia a IMDB, ni si se aplicó algún tipo de aumento de datos o validación cruzada. La innovación técnica es nula: se trata de un fine-tuning convencional de un encoder preentrenado.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en reseñas de películas en inglés.
- Salida con etiqueta y puntuación de confianza mediante el pipeline `text-classification` de `transformers`.
- Procesamiento de textos de hasta 256 tokens; los textos más largos se truncan.
- Compatible con Text Embeddings Inference y endpoints compatibles del Hub.
- Exportación a ONNX para inferencia optimizada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de modo de razonamiento ni capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de sentimiento en reseñas cinematográficas: el modelo clasifica directamente reseñas de IMDB o de plataformas similares en inglés, con una precisión del 91,31 % en el conjunto de test oficial, lo que lo hace adecuado para prototipos de moderación o agregación de opiniones.
- Monitorización de opinión pública sobre estrenos: se puede integrar en un pipeline que recoja reseñas de críticos y público y agregue la polaridad por película, aprovechando su bajo coste computacional y su compatibilidad con ONNX.
- Filtrado previo en pipelines de datos: como clasificador rápido, puede etiquetar grandes volúmenes de texto en inglés antes de pasarlos a modelos más costosos, reduciendo el coste total del procesamiento.
- Educación y reproducción de experimentos: sirve como ejemplo completo y reproducible de fine-tuning de un transformer para clasificación, útil en cursos de NLP o como plantilla para adaptar a otros dominios.
- Clasificación de comentarios en inglés en foros o redes: aunque entrenado en reseñas de cine, su precisión razonable permite usarlo como línea base en dominios cercanos (crítica cultural, opinión sobre productos) siempre que se valide previamente.
- Servicio ligero en producción con Text Embeddings Inference: al estar etiquetado como compatible con TEI y endpoints, puede desplegarse como microservicio de clasificación con latencia baja en CPU o GPU modesta.
- Componente de un sistema de análisis de campañas: combinado con agregadores y dashboards, permite medir la evolución temporal del sentimiento de reseñas sobre un estreno o una plataforma.

## Benchmarks y rendimiento

| Split | Reseñas | Precisión |
|---|---|---|
| IMDB test (no visto en entrenamiento) | 25.000 | 91,31 % (22.827 correctas) |
| Reseñas positivas | 12.500 | 91,91 % |
| Reseñas negativas | 12.500 | 90,70 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es coherente con la naturaleza del modelo: es un clasificador binario, no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 250-300 MB en fp32 para los 67 M de parámetros, más el overhead de activaciones; con cuantización a int8 o fp16 bajaría a unos 70-150 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se entrenó en una T4 y la inferencia funciona sin problemas en GTX 1660, RTX 3060, RTX 4090, A100 o H100, aunque estas últimas son sobredimensionadas para la tarea.
- Cabe holgadamente en GPU consumer de gama baja e incluso en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline), ONNX Runtime, Text Embeddings Inference, y potencialmente servidores compatibles con endpoints del Hub. No se documenta soporte explícito para vLLM, llama.cpp u Ollama, que no están orientados a clasificadores encoder.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sassa3/imdb-distilbert-sentiment | 66,9 M | 256 tokens | 91,31 % (test) | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | no disponible en la información | Apache 2.0 (según el modelo base, no verificado aquí) | Hugging Face |
| roberta-base fine-tuned en IMDB | ~125 M | 512 tokens | no disponible en la información | no disponible | Hugging Face |
| BERT base fine-tuned en IMDB | ~110 M | 512 tokens | no disponible en la información | no disponible | Hugging Face |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de métricas verificadas de los alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible más allá del dato de precisión del modelo analizado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse solo con reseñas de IMDB anteriores a 2011, puede reflejar sesgos de ese corpus y de la distribución de opiniones de la época.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas en casos ambiguos; el autor advierte que el sarcasmo y las reseñas mixtas pueden confundirlo.
- Limitaciones de contexto e idioma: solo inglés y solo dominio de reseñas de películas; el vocabulario coloquial o jerga posterior a 2011 puede no estar bien representado. Los textos de más de 256 tokens se truncan, lo que puede perder información relevante en reseñas largas.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si el uso comercial está permitido; en producción conviene contactar con el autor o asumir que no hay garantías.
- Caveats para producción: es un proyecto de curso sin mantenimiento declarado, con 0 descargas y 0 likes en el momento de la consulta; no hay tests, versionado ni soporte documentado. No debe usarse como componente crítico sin validación propia en el dominio objetivo.
- La precisión reportada (91,31 %) procede del propio autor y no ha sido verificada de forma independiente; además, el conjunto de test de IMDB es conocido y puede estar parcialmente contaminado en modelos preentrenados, aunque en este caso el fine-tuning es explícito sobre el split de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sassa3/imdb-distilbert-sentiment
- Demo en Spaces: https://huggingface.co/spaces/Sassa3/imdb-sentiment-demo
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Modelo base: https://huggingface.co/distilbert-base-uncased
