# YossifSamy99/arabic-nlp-models

## Resumen

`YossifSamy99/arabic-nlp-models` es un repositorio de Hugging Face que agrupa cuatro artefactos de modelos entrenados para análisis de sentimiento en árabe, presentados por su autor como un benchmark de cuatro paradigmas de aprendizaje automático. Los cuatro modelos se entrenaron y evaluaron sobre el mismo corpus de aproximadamente 58.000 tuits en árabe con partición 80/10/10, lo que da un conjunto de test de 11.520 tuits. El repositorio no contiene un único modelo, sino cuatro pipelines distintos: un CAMeLBERT-Mix afinado, una Bi-LSTM en PyTorch, un pipeline TF-IDF con regresión logística y un clasificador FastText con regresión logística.

El componente principal es el CAMeLBERT-Mix afinado, un transformer BERT de 109.082.882 parámetros en formato safetensors, que alcanza un 94,42 % de exactitud y un F1 macro de 0,9442 en el conjunto de test. Los otros tres modelos son alternativas ligeras de menor coste computacional pero también de menor rendimiento, con exactitudes entre el 69,90 % y el 78,26 %. El repositorio ocupa 0,5 GB e incluye tanto pesos como vocabularios y pipelines serializados.

La relevancia de este repositorio es principalmente práctica y comparativa: ofrece en un mismo paquete varias aproximaciones al mismo problema con métricas homogéneas, lo que facilita evaluar el compromiso entre precisión y latencia en producción. Está publicado con licencia MIT y pensado para alimentar una demo interactiva alojada en un Space de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAMeLBERT-Mix (transformer BERT); Bi-LSTM; TF-IDF + regresión logística; FastText + regresión logística |
| Parametros totales | 109.082.882 (CAMeLBERT-Mix, safetensors); no disponible para el resto |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en el ejemplo de inferencia para CAMeLBERT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors (CAMeLBERT); PyTorch `.pt` (Bi-LSTM); joblib (TF-IDF y FastText); binario FastText `cc.ar.300.bin` |

## Arquitectura y entrenamiento

El repositorio combina cuatro paradigmas. El modelo principal es un CAMeLBERT-Mix, un BERT preentrenado específicamente en árabe y afinado para clasificación de secuencias con `AutoModelForSequenceClassification`. Los otros tres son modelos clásicos o neuronales ligeros: una Bi-LSTM en PyTorch con vocabulario serializado en joblib, un pipeline TF-IDF con regresión logística de scikit-learn y un clasificador FastText sobre embeddings `cc.ar.300.bin` con regresión logística.

Todos se entrenaron sobre el dataset `mksaad/arabic-sentiment-twitter-corpus`, con aproximadamente 58.000 tuits árabes y partición 80/10/10 (11.520 tuits de test). La model card menciona dos pipelines de preprocesado distintos, `clean_classical` y `clean_transformer`, implementados en el repositorio de GitHub del proyecto. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de este tipo). Tampoco se especifican hiperparámetros, épocas ni estrategia de ajuste fino.

## Capacidades

- Clasificación de sentimiento en árabe (text-classification) sobre texto corto tipo tuit.
- Cuatro implementaciones alternativas con distinto compromiso precisión/latencia.
- Preprocesado específico para árabe con dos variantes (`clean_classical` y `clean_transformer`).
- Inferencia en CPU viable para los tres modelos ligeros (latencia de 0,24 a 3,65 ms).
- Manejo de texto con emojis y dialecto egipcio en los ejemplos de la model card.
- Integración con el ecosistema Transformers/PyTorch para CAMeLBERT y con scikit-learn/FastText para el resto.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Moderación y análisis de opinión en redes sociales: clasificación de tuits en árabe a gran escala con el modelo FastText o TF-IDF, que procesan cada muestra en menos de 1 ms en CPU y permiten filtrar volúmenes elevados en tiempo real.
- Monitorización de reputación de marca: el CAMeLBERT-Mix afinado, con 94,42 % de exactitud, es adecuado para analizar menciones de clientes en árabe y agregar sentimiento por producto o campaña.
- Enrutado de atención al cliente: usar el clasificador ligero como primera etapa para detectar quejas negativas y derivarlas a agentes humanos, reservando el transformer para los casos ambiguos.
- Etiquetado asistido de datasets: emplear CAMeLBERT-Mix para preetiquetar grandes corpus de tuits árabes antes de una revisión humana, reduciendo el coste de anotación.
- Investigación comparativa de paradigmas NLP: el repositorio sirve como base reproducible para estudiar el compromiso entre modelos clásicos y transformers en árabe, con métricas homogéneas sobre el mismo test.
- Demo interactiva y docencia: el Space `arabic-sentiment-arena` permite probar los cuatro modelos en vivo, útil para formación o para mostrar diferencias de rendimiento y latencia.
- Análisis de sentimiento en entornos con recursos limitados: los modelos FastText y TF-IDF caben en CPU y permiten despliegues en dispositivos sin GPU.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 11.520 tuits de test:

| Modelo | Framework | Exactitud test | F1 macro | Latencia CPU |
|---|---|---|---|---|
| CAMeLBERT-Mix (fine-tuned) | Transformers / PyTorch | 94,42 % | 0,9442 | 94,72 ms |
| Bi-LSTM | PyTorch | 78,26 % | 0,7823 | 3,65 ms |
| TF-IDF + regresión logística | Scikit-Learn | 78,04 % | 0,7802 | 0,79 ms |
| FastText + regresión logística | FastText / Scikit-Learn | 69,90 % | 0,6989 | 0,24 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- CAMeLBERT-Mix (109 M parámetros): inferencia en FP32 requiere aproximadamente 0,4-0,5 GB de VRAM, más overhead de activaciones; cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090) y también en CPU, con latencia reportada de 94,72 ms por muestra en CPU.
- Bi-LSTM: ejecutable en CPU con latencia de 3,65 ms; no requiere GPU.
- TF-IDF + regresión logística: latencia de 0,79 ms en CPU; sin requisitos de GPU.
- FastText: latencia de 0,24 ms en CPU; el binario `cc.ar.300.bin` ocupa varios cientos de MB en disco.
- Despliegue: Transformers/PyTorch para CAMeLBERT; scikit-learn y FastText para el resto. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de este tamaño.
- Throughput estimado: no disponible de forma agregada; a partir de las latencias individuales, los modelos ligeros permiten miles de predicciones por segundo en CPU, mientras que CAMeLBERT ronda las decenas por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud (test propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT-Mix fine-tuned (este repo) | 109 M | 128 tokens | 94,42 % | MIT | Hugging Face |
| Bi-LSTM (este repo) | no disponible | secuencia fija | 78,26 % | MIT | Hugging Face |
| TF-IDF + LR (este repo) | no disponible | no aplica | 78,04 % | MIT | Hugging Face |
| FastText + LR (este repo) | no disponible | no aplica | 69,90 % | MIT | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de análisis de sentimiento en árabe en la información proporcionada; la comparativa se limita a los cuatro artefactos del propio repositorio.

## Limitaciones y advertencias

- El repositorio agrupa cuatro modelos distintos bajo un mismo ID; es necesario especificar el subdirectorio (`camelbert`, `bilstm`, `tfidf`, `fasttext`) al cargar.
- El rendimiento está medido únicamente sobre el dataset `mksaad/arabic-sentiment-twitter-corpus`; la generalización a otros dominios (noticias, reseñas, dialectos distintos del egipcio) no está validada.
- El modelo se limita a texto corto; el ejemplo de inferencia trunca a 128 tokens, por lo que textos largos pueden perder información.
- Solo se declara soporte de árabe; no hay evaluación multilingüe.
- Los modelos ligeros (FastText, TF-IDF, Bi-LSTM) presentan exactitudes notablemente inferiores (69,90 %-78,26 %) y pueden fallar en sarcasmo, ironía o dialectos no representados.
- Riesgo de sesgo derivado del corpus de tuits: la distribución de opiniones y dialectos del dataset condiciona las predicciones.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en casos límite.
- Licencia MIT permite uso comercial, pero conviene verificar las licencias de los artefactos base (CAMeLBERT, `cc.ar.300.bin` de FastText) antes de un despliegue en producción.
- El repositorio tiene un uso muy bajo (14 descargas, 0 likes) y fue creado en noviembre de 2026 según los metadatos; no hay evidencia de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YossifSamy99/arabic-nlp-models
- Demo interactiva (Space): https://huggingface.co/spaces/YossifSamy99/arabic-sentiment-arena
- Código fuente y notebook de entrenamiento: https://github.com/yossifSamy99/arabic-sentiment-arena
- Wrappers de inferencia: https://github.com/yossifSamy99/arabic-sentiment-arena/blob/main/core/wrappers.py
- Dataset: https://huggingface.co/datasets/mksaad/arabic-sentiment-twitter-corpus
