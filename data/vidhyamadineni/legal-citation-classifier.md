# Vidhyamadineni/legal-citation-classifier

## Resumen

Legal Citation Classifier es un modelo de clasificación de texto en inglés desarrollado por Vidhyamadineni, un proyecto personal de aprendizaje, que predice cómo un tribunal australiano trata una cita jurisprudencial dentro de una sentencia. El modelo recibe el pasaje alrededor de la cita (y opcionalmente el nombre del caso citado) y asigna una de diez etiquetas: cited, referred to, applied, followed, considered, discussed, distinguished, related, approved o affirmed.

Se trata de un fine-tuning de answerdotai/ModernBERT-base, un transformer encoder con 149,6 millones de parámetros y ventana de hasta 1.536 tokens. El modelo se entrenó sobre 24.809 pasajes del dataset Legal Case Reports (Federal Court of Australia, 2006-2009, UCI 239). Su relevancia es limitada pero ilustrativa: demuestra que un fine-tuning ligero de ModernBERT compite con una línea base de TF-IDF + SVM en una tarea jurídica de granularidad fina, y publica todos los experimentos y particiones para su reproducción.

La ficha describe un modelo de nicho, con métricas modestas (macro-F1 de 0,374 en solitario y 0,395 combinado con regresión logística TF-IDF) y advertencias explícitas del autor sobre su fiabilidad. No debe usarse como asesoramiento legal ni en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 149.612.554 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens (truncando solo el segundo segmento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/fp32; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (modelo transformers) y joblib (modelo TF-IDF + regresión logística auxiliar) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de ModernBERT-base para clasificación de secuencias con 10 clases. La entrada se construye como un par de frases (nombre del caso citado + pasaje) con truncación únicamente del segundo segmento y longitud máxima de 1.536 tokens. La pérdida es entropía cruzada con pesos de clase proporcionales a 1/sqrt(recuento de clase), optimizada con AdamW (lr 5e-5, weight decay 0,01, warmup del 6 %, decaimiento lineal, batch efectivo 16, precisión bf16) durante 5 épocas, conservando la época 4 por mejor macro-F1 de validación (0,431).

Los datos provienen del dataset Legal Case Reports (UCI 239, CC BY 4.0) vía el CSV de Kaggle "Legal Citation Text Classification", con 24.809 pasajes tras eliminar vacíos. La partición agrupa filas que comparten pasaje o caso citado mediante union-find para evitar fuga entre conjuntos: 18.821 de entrenamiento, 2.856 de validación y 3.132 de test. El entrenamiento se realizó en una única RTX 5060 de 8 GB en unos 100 minutos. El repositorio incluye además un modelo auxiliar TF-IDF (n-gramas de palabra 1-2) + regresión logística en scikit-learn 1.9.1 que se combina con el transformer en una media ponderada 0,3/0,7.

## Capacidades

- Clasificación de texto en inglés en 10 clases relacionadas con el tratamiento de citas jurisprudenciales: cited, referred to, applied, followed, considered, discussed, distinguished, related, approved y affirmed.
- Procesamiento de pares de secuencias (nombre de caso citado + pasaje) con contexto de hasta 1.536 tokens.
- Inferencia mediante transformers (AutoModelForSequenceClassification) y compatibilidad con text-embeddings-inference y endpoints.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés; no se documenta cobertura de otros idiomas.

## Casos de uso

- Análisis de jurisprudencia australiana: clasificar automáticamente cómo una sentencia trata cada precedente citado, útil para construir grafos de citas anotados con el tipo de relación (aplicado, distinguido, seguido, etc.).
- Investigación académica en procesamiento de lenguaje jurídico: el modelo sirve como línea base reproducible para comparar enfoques de clasificación de citas, dado que el autor publica particiones y experimentos.
- Extracción de señal para sistemas de búsqueda jurídica: las etiquetas predichas pueden priorizar precedentes "applied" o "followed" frente a "discussed" o "referred to" en un ranking de resultados.
- Detección de precedentes distinguidos: identificar pasajes donde un tribunal se aparta de un precedente ("distinguished"), útil para alertas en herramientas de análisis de riesgo litigioso.
- Anotación asistida de corpus: pre-etiquetar pasajes para revisión humana en proyectos de construcción de datasets jurídicos, con la advertencia de que aproximadamente la mitad de las predicciones son erróneas.
- Prototipado educativo: ejemplo de fine-tuning de ModernBERT con partición agrupada y evaluación con macro-F1, replicable en hardware de consumo (una RTX 5060 de 8 GB).

## Benchmarks y rendimiento

Resultados en el conjunto de test (3.132 pasajes), con macro-F1, weighted-F1 y accuracy:

| Modelo | macro-F1 | weighted-F1 | accuracy |
|---|---|---|---|
| Siempre "cited" | 0,065 | 0,318 | 0,486 |
| TF-IDF + SVM lineal | 0,382 | 0,503 | 0,509 |
| Este modelo (solo) | 0,374 | 0,496 | 0,500 |
| 0,3 x modelo + 0,7 x TF-IDF regresión logística | 0,395 | 0,528 | 0,536 |

Un bootstrap por grupos con 1.000 remuestras frente al SVM lineal da: este modelo -0,010 [-0,056, +0,039]; la media +0,012 [-0,023, +0,050]. El transformer en solitario está a la par con TF-IDF y la media es probablemente algo mejor, aunque no de forma concluyente. La clase rara "approved" obtiene un F1 de aproximadamente 0,1.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,6 GB en fp32/bf16 para el modelo transformer; con el clasificador TF-IDF adicional, el repositorio ocupa 0,6 GB en disco.
- GPU recomendadas: cualquier GPU con 8 GB o más; el autor entrenó en una RTX 5060 de 8 GB. Para inferencia basta una GPU de consumo como RTX 3060/4060 o incluso CPU.
- Cabe en GPU de consumo sin problemas dada la escala del modelo (149,6 M de parámetros).
- Opciones de despliegue: transformers, text-embeddings-inference (compatible con endpoints), y despliegue en CPU con ONNX/optimum si se convierte. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplican a un encoder de clasificación).
- Latencia y throughput: no disponible; no se publican mediciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Rendimiento (macro-F1 test) | Licencia |
|---|---|---|---|---|---|
| Legal Citation Classifier | 149,6 M | 1.536 tokens | Clasificación de tratamiento de citas (10 clases) | 0,374 solo / 0,395 combinado | MIT |
| TF-IDF + SVM lineal (línea base del autor) | no aplica (bag-of-words) | no aplica | Misma tarea | 0,382 | no disponible |
| TF-IDF + regresión logística | no aplica | no aplica | Misma tarea | incluido en la media (0,395) | no disponible |

No se dispone de comparativas con otros modelos públicos de clasificación de citas jurídicas en la información proporcionada.

## Limitaciones y advertencias

- Aproximadamente la mitad de los pasajes de test se clasifican incorrectamente; la mayoría de errores son confusiones entre cited, referred to y applied, etiquetas que a menudo se leen de forma similar y que dependen de la clasificación del propio juez, no siempre visible en el pasaje.
- Sobreconfianza: el 39 % de las respuestas incorrectas tienen probabilidad 0,8 o superior.
- Clases raras débiles: "approved" obtiene un F1 de aproximadamente 0,1.
- Una única partición y una única semilla de entrenamiento; el modelo solo cubre sentencias del Federal Court de Australia de 2006 a 2009, lo que limita su generalización a otras jurisdicciones o épocas.
- El archivo `tfidf/l1_logreg.joblib` es un pickle: cargarlo solo si se confía en el repositorio.
- Licencia MIT, sin restricciones comerciales documentadas, pero el autor lo describe como proyecto de aprendizaje y no como asesoramiento legal.
- No apto para producción sin validación adicional y sin revisión humana, dado el bajo rendimiento absoluto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vidhyamadineni/legal-citation-classifier
- Repositorio de código, datos y experimentos: https://github.com/VidhyaMadineni/legal-text-classifier
- Demo (Hugging Face Space): https://huggingface.co/spaces/Vidhyamadineni/legal-citation-classifier
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset Legal Case Reports (UCI 239): https://archive.ics.uci.edu/dataset/239/legal+case+reports
