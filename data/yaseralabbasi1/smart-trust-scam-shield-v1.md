# yaseralabbasi1/smart-trust-scam-shield-v1

## Resumen

Smart Trust & Scam Shield v1 es un modelo de clasificación de texto desarrollado por el usuario yaseralabbasi1 y publicado en Hugging Face bajo el identificador `yaseralabbasi1/smart-trust-scam-shield-v1`. Su propósito declarado en la model card es detectar fraudes, mensajes engañosos, reseñas sospechosas y lenguaje abusivo o estafador en ofertas y comunicaciones, devolviendo señales de riesgo y una puntuación de predicción. Está orientado a un caso de uso muy concreto: la moderación y el filtrado de contenido fraudulento en plataformas de compraventa o mensajería.

El modelo emplea una arquitectura BiLSTM (red neuronal recurrente bidireccional) implementada en Keras, acompañada de una línea base clásica de TF-IDF combinada con regresión logística. Soporta dos idiomas, árabe e inglés, y el repositorio ocupa aproximadamente 0,1 GB. No se trata de un modelo generativo ni de un LLM: es un clasificador supervisado de tamaño reducido, pensado para integrarse como componente de un pipeline de detección de fraude más que como asistente conversacional.

Su relevancia es limitada pero específica: cubre una tarea de seguridad aplicada (scam detection) en un nicho bilingüe árabe-inglés poco cubierto por modelos generalistas, y lo hace con una huella de recursos muy baja. No obstante, la ausencia de licencia explícita, de métricas publicadas y de documentación técnica detallada condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM (red recurrente bidireccional) en Keras, con línea base TF-IDF + LogisticRegression |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | artefactos de Keras y joblib (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura principal es una BiLSTM, es decir, una red neuronal recurrente bidireccional que procesa secuencias de texto en ambos sentidos para capturar dependencias contextuales. Se implementa con la librería Keras. La model card menciona además una línea base basada en TF-IDF y regresión logística, lo que sugiere un enfoque comparativo entre un modelo clásico de machine learning y una red neuronal profunda para la misma tarea de clasificación.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de tokens, el proceso de tokenización, las técnicas de regularización ni si hubo ajuste fino o entrenamiento desde cero. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal u otros mecanismos avanzados; en coherencia con su naturaleza de clasificador BiLSTM, no aplican conceptos propios de modelos generativos.

## Capacidades

- Clasificación de texto para detección de estafas y fraudes en ofertas, mensajes y reseñas.
- Detección de lenguaje abusivo o fraudulento, con salida de señales de riesgo y puntuación de predicción.
- Análisis de sentimiento, según las etiquetas declaradas en la model card.
- Soporte bilingüe árabe-inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo generativo: no produce texto libre, solo etiquetas o puntuaciones de clasificación.

## Casos de uso

- Moderación de anuncios en marketplaces: el clasificador puede analizar títulos y descripciones de productos para marcar ofertas con patrones de estafa antes de su publicación, devolviendo una puntuación de riesgo que el sistema puede usar como umbral.
- Filtrado de mensajes en chats de compraventa: integrado en un backend de mensajería, permite evaluar en tiempo real los mensajes entre comprador y vendedor y alertar al usuario ante posibles intentos de fraude.
- Análisis de reseñas sospechosas: útil para detectar reseñas falsas o manipuladas en plataformas de comercio electrónico, aprovechando la capacidad de análisis de sentimiento declarada.
- Detección de lenguaje abusivo en foros y comentarios: el modelo puede actuar como primera capa de moderación para contenido ofensivo o fraudulento en árabe e inglés.
- Enriquecimiento de sistemas antifraude existentes: como componente de un pipeline que combine reglas heurísticas con el score del modelo para reducir falsos positivos.
- Investigación académica sobre detección de estafas en árabe: el modelo sirve como referencia o línea base reproductible para experimentos de clasificación de fraude en un idioma menos representado en datasets públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) y la naturaleza BiLSTM, es esperable que el modelo quepa en CPU y en GPUs de gama baja, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido tamaño, aunque no se documenta.
- Opciones de despliegue: al estar en formato Keras y joblib, el despliegue natural es mediante TensorFlow/Keras en Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de detección de estafas bilingües árabe-inglés basados en BiLSTM para establecer una comparativa rigurosa. Alternativas genéricas de clasificación de texto (como modelos de la familia BERT multilingüe) cubren la misma tarea con mayor tamaño y documentación, pero no hay datos de rendimiento del modelo analizado que permitan comparar objetivamente.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smart-trust-scam-shield-v1 | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de licencia explícita: no se especifica el régimen legal de uso, lo que impide confirmar si el uso comercial está permitido.
- Sin métricas publicadas: no hay datos de precisión, recall, F1 ni curvas ROC que permitan evaluar su fiabilidad real.
- Sin documentación del dataset de entrenamiento: se desconoce la composición, el tamaño y los posibles sesgos de los datos.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos en la detección de fraude.
- Cobertura limitada a dos idiomas (árabe e inglés); no se garantiza funcionamiento en otros idiomas.
- Longitud de contexto no documentada: se desconoce la longitud máxima de texto que el modelo puede procesar.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere un modelo muy reciente o poco validado por la comunidad.
- Para producción se recomienda validar el modelo con datos propios antes de integrarlo en flujos críticos de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/yaseralabbasi1/smart-trust-scam-shield-v1
