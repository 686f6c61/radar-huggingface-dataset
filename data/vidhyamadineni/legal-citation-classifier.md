# Vidhyamadineni/legal-citation-classifier

## Resumen

`Vidhyamadineni/legal-citation-classifier` es un modelo de clasificación de texto basado en `answerdotai/ModernBERT-base` (149,6 millones de parámetros) afinado para predecir cómo una sentencia judicial australiana trata una cita previa. El modelo recibe el nombre de la sentencia citada y el pasaje que la rodea, y devuelve una de diez etiquetas de tratamiento: cited, referred to, applied, followed, considered, discussed, distinguished, related, approved y affirmed.

El problema que resuelve es relevante en análisis legal automatizado: distinguir si un precedente fue aplicado, distinguido o simplemente mencionado es crítico para construir grafos de citas jurídicas, sistemas de recuperación de jurisprudencia y herramientas de razonamiento sobre precedentes. El modelo se entrenó sobre 24.809 pasajes del dataset Legal Case Reports (Tribunal Federal de Australia, 2006-2009) y se distribuye con licencia MIT, con pesos en safetensors y una exportación ONNX para inferencia en CPU.

Es un proyecto de aprendizaje con rendimiento modesto: en el conjunto de test (3.132 pasajes) alcanza un macro-F1 de 0,374 por sí solo, y 0,395 combinado con un modelo TF-IDF + regresión logística. Es útil como componente de un pipeline más amplio, no como clasificador autónomo en producción legal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (transformer encoder con atención lineal y RoPE), fine-tuned para clasificación de secuencias |
| Parámetros totales | 149.612.554 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.536 tokens en el entrenamiento (solo se trunca el pasaje, no el nombre de la sentencia citada) |
| Tipos de cuantización | ONNX fp32; se probó int8 y se descartó por degradación (cambiaba la clase predicha en ~1/3 de los pasajes de test) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX (`onnx/model.onnx`), joblib (modelo TF-IDF auxiliar) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer moderno con atención lineal y codificaciones posicionales rotatorias (RoPE), y se ajusta con una cabeza de clasificación de 10 clases. La entrada es un par de secuencias (nombre de la sentencia citada + pasaje) con truncación únicamente en la segunda secuencia, hasta 1.536 tokens.

El entrenamiento usa entropía cruzada con pesos de clase `1/sqrt(class count)`, optimizador AdamW con learning rate 5e-5, weight decay 0.01, warmup del 6 %, decaimiento lineal, batch efectivo de 16, precisión bf16 y 5 épocas. Se conservó la época 4 (mejor macro-F1 de validación: 0,431). El split agrupa pasajes y sentencias citadas con union-find para evitar fuga entre conjuntos: 18.821 de entrenamiento, 2.856 de validación y 3.132 de test. El entrenamiento completo se ejecutó en una RTX 5060 de 8 GB en 100 minutos.

## Capacidades

- Clasificación de texto en 10 clases de tratamiento de citas legales (cited, referred to, applied, followed, considered, discussed, distinguished, related, approved, affirmed).
- Procesamiento de pares de secuencias (nombre de sentencia citada + pasaje contextual).
- Inferencia en CPU mediante la exportación ONNX fp32, con logits a menos de 3e-5 de la versión PyTorch.
- Integración con `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`) y con Text Embeddings Inference (tag `text-embeddings-inference`, `endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Construcción de grafos de citas jurídicas: el modelo clasifica cada arista entre sentencias según su tratamiento, permitiendo ponderar la importancia de un precedente en función de si fue aplicado o solo mencionado.
- Sistemas de recuperación de jurisprudencia: al consultar una sentencia, se puede filtrar y ordenar los precedentes por tipo de tratamiento para priorizar los aplicados o seguidos frente a los simplemente discutidos.
- Análisis de evolución doctrinal: procesar corpus históricos (como los del Tribunal Federal de Australia) para detectar cambios en cómo se cita un mismo precedente a lo largo del tiempo.
- Componente de ensemble en pipelines legales: combinado con TF-IDF + regresión logística (pesos 0,3/0,7) mejora el macro-F1 a 0,395 y la accuracy a 0,536, útil cuando se necesita un clasificador rápido y barato en CPU.
- Etiquetado asistido para anotación humana: el modelo preclasifica pasajes y un revisor legal corrige, reduciendo el coste de anotación de corpus jurídicos.
- Demo interactiva con Streamlit: el repositorio incluye una app de demostración que usa la versión ONNX en CPU para clasificar pasajes introducidos manualmente.
- Investigación académica sobre ModernBERT en dominios especializados: sirve como referencia reproducible de fine-tuning con splits agrupados y pesos de clase.

## Benchmarks y rendimiento

Resultados en el split de test (3.132 pasajes), con hiperparámetros seleccionados en validación:

| Modelo | macro-F1 | weighted-F1 | accuracy |
|---|---|---|---|
| Siempre "cited" (baseline) | 0,065 | 0,318 | 0,486 |
| TF-IDF + SVM lineal | 0,382 | 0,503 | 0,509 |
| Este modelo solo | 0,374 | 0,496 | 0,500 |
| 0,3 × este modelo + 0,7 × TF-IDF logreg | 0,395 | 0,528 | 0,536 |

Bootstrap agrupado con 1.000 remuestras frente al SVM lineal: este modelo solo obtiene -0,010 [-0,056, +0,039]; el ensemble +0,012 [-0,023, +0,050]. El transformer solo está a la par de TF-IDF y el ensemble probablemente mejora ligeramente, sin certeza estadística.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~600 MB para los pesos (149,6 M de parámetros); en bf16, ~300 MB.
- GPU recomendadas: cualquier GPU con 4 GB o más (RTX 3060, RTX 4060, RTX 4090, A100, H100). El entrenamiento se hizo en una RTX 5060 de 8 GB.
- Cabe en GPU de consumo sin problemas; también en CPU mediante la exportación ONNX fp32.
- Opciones de despliegue: `transformers`, ONNX Runtime, Text Embeddings Inference (compatible con endpoints), y la demo Streamlit incluida en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada, aunque el entrenamiento completo (5 épocas sobre 18.821 ejemplos) requirió 100 minutos en una RTX 5060.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ModernBERT-base fine-tuned) | 149,6 M | 1.536 tokens (entrenamiento) | Clasificación de tratamiento de citas (10 clases) | MIT | Hugging Face |
| TF-IDF + SVM lineal (baseline del mismo repo) | No aplica | No aplica | Misma tarea | No especificada en el repo | Repo GitHub |
| TF-IDF + regresión logística (baseline del mismo repo) | No aplica | No aplica | Misma tarea | No especificada en el repo | Repo GitHub |
| `answerdotai/ModernBERT-base` (modelo base) | 149,6 M | 8.192 tokens | Masked LM / encoder general | MIT (según el modelo base) | Hugging Face |

No se han identificado en la información proporcionada otros clasificadores públicos de tratamiento de citas legales australianas para comparar directamente.

## Limitaciones y advertencias

- Alrededor de la mitad de los pasajes de test se clasifican incorrectamente. La mayoría de errores son confusiones entre cited, referred to y applied, etiquetas que a menudo se leen de forma similar en el texto.
- El modelo es sobreconfiado: el 39 % de las respuestas incorrectas tienen probabilidad 0,8 o superior.
- Las clases raras son débiles; "approved" tiene un F1 de aproximadamente 0,1.
- Entrenado con un único split y una única semilla, y solo sobre sentencias del Tribunal Federal de Australia de 2006-2009; la generalización a otras jurisdicciones o épocas no está evaluada.
- La etiqueta de referencia es la clasificación propia de la sentencia, que el pasaje no siempre refleja explícitamente.
- El archivo `tfidf/l1_logreg.joblib` es un pickle: solo debe cargarse si se confía en el repositorio.
- Es un proyecto de aprendizaje; no constituye asesoramiento legal.

## Enlaces

- Hugging Face: https://huggingface.co/Vidhyamadineni/legal-citation-classifier
- Repositorio GitHub (código, splits y experimentos): https://github.com/VidhyaMadineni/legal-text-classifier
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset Legal Case Reports (UCI 239): https://archive.ics.uci.edu/dataset/239/legal+case+reports
- Demo Streamlit: enlace incluido en el README del repositorio de GitHub
