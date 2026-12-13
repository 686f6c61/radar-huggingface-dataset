# willalexm/instant-svm

## Resumen

instant-svm es un modelo de hiperred (hypernetwork) desarrollado por willalexm que compila una descripción de tarea en lenguaje natural en un clasificador SVM lineal calibrado, representado por un hiperplano (w, b) de 769 dimensiones sobre los embeddings congelados de `intfloat/e5-base-v2`. El problema que resuelve es el de la clasificación zero-shot: en lugar de requerir ejemplos etiquetados o un LLM en el bucle de inferencia, una única pasada forward convierte un prompt en un clasificador que luego puntúa textos con un simple producto escalar, sin necesidad de LLM en el momento de la clasificación.

El modelo se apoya en un backbone e5-base-v2 afinado con una cabeza MLP que predice únicamente la rotación Δw y el sesgo residual b′ del hiperplano, mientras que la dirección base se fija a partir del embedding del prompt y el sesgo se corrige en forma cerrada restando wᵀμ (donde μ es la media de las salidas del embedder congelado). Cuenta con 110.075.905 parámetros totales, un repositorio de 0,9 GB y está entrenado sobre 8.900 tareas generadas por LLM con 15 descripciones por tarea en estilos variados.

Su relevancia actual radica en que ofrece una alternativa extremadamente ligera y de baja latencia (7,6 ms para compilar un SVM en GPU, 4 ms para puntuar 10.000 textos) frente a enfoques basados en LLM para clasificación zero-shot, con un AUC OOD reportado de 0,965, aproximadamente el 99 % de un oráculo supervisado. La versión v2 (actual) mejora la robustez frente a la formulación de la tarea respecto a v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred (MLP con pooling sobre backbone transformer e5-base-v2 congelado) que genera un SVM lineal |
| Parametros totales | 110.075.905 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del embedder e5-base-v2 subyacente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una hiperred que opera en el espacio de funciones. El backbone es `intfloat/e5-base-v2` afinado; la cabeza MLP predice solo la rotación Δwₚ del hiperplano y el sesgo residual b′ₚ, mientras que la dirección base se obtiene del embedding del prompt hₚ escalado. El sesgo final se calcula en forma cerrada como bₚ = b′ₚ − wₚᵀμ, donde μ es la media de las salidas del embedder congelado (‖μ‖ = 0,84); esta corrección desplaza el punto de operación zero-shot en aproximadamente +8 F1 a umbral t = 0 sobre tareas no vistas en 3 semillas, con AUC invariante, a costa de cierta pérdida en el rechazo de negativos difíciles. La función de puntuación es fₚ(x) = wₚᵀφ(x) + bₚ.

El entrenamiento es end-to-end en espacio de funciones y combina BCE, hinge al cuadrado y una penalización ‖w‖², aplicados sobre 8.900 tareas generadas por LLM (`gpt-6-luna` en v2) con negativos difíciles adversariales. Cada tarea incluye 15 descripciones en estilos variados: etiquetas, tags, erratas, especificaciones `positive: … / negative: …`, reglas del tipo `X but not Y`, entre otras. La v2 se retrenó sobre estos datos para mejorar la robustez frente a la formulación; la v1 (descrita en el paper) se entrenó con 2.000 tareas de `gpt-4o-mini` y sigue disponible como `revision="v1"`.

## Capacidades

- Clasificación zero-shot: compila una descripción de tarea en lenguaje natural en un SVM lineal calibrado sobre embeddings e5.
- Generación de clasificadores standalone: el SVM resultante se puede guardar como 769 floats (`svm.save("happy.json")`) y usar sin el modelo ni LLM.
- Puntuación de alta velocidad: 4 ms para puntuar 10.000 textos una vez generado el SVM.
- Robustez de formulación: acepta descripciones en estilos variados (etiquetas cortas, frases, especificaciones positive/negative, reglas de exclusión).
- No requiere LLM en el bucle de inferencia tras la compilación del clasificador.
- Capacidades multilingües: limitadas al inglés (idioma declarado: en).
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking (no es un modelo generativo).

## Casos de uso

- Moderación de contenido en producción: compilar un SVM a partir de una descripción de política ("mensajes de acoso, pero no críticas legítimas") y puntuar grandes volúmenes de texto a 4 ms por 10.000 elementos, sin coste de LLM por inferencia.
- Enrutamiento de tickets de soporte: generar clasificadores para categorías como `meeting_logistics`, `bug_report` o `urgency` a partir de una frase y aplicar el producto escalar sobre los embeddings de los tickets entrantes.
- Filtrado de flujos de datos y datasets: crear clasificadores ad-hoc para detectar tipos concretos de texto (p. ej. peticiones de acción) en pipelines de curación de datos, guardando el SVM como JSON para reutilizarlo.
- Clasificación de sentimiento y emociones: compilar un SVM para "mensajes felices o emocionados, pero no sarcásticos" y puntuar reseñas o mensajes con umbral fijo en 0.
- Detección de urgencia en atención al cliente: generar un clasificador de urgencia y aplicarlo a conversaciones multi-turno antes de escalar a un agente humano.
- Prototipado rápido de clasificadores: sustituir el etiquetado supervisado inicial por una descripción en lenguaje natural, obteniendo un AUC cercano al oráculo supervisado (0,965 frente a 0,978 de media en las 5 tareas OOD reportadas).
- Investigación en clasificación zero-shot: usar la hiperred como baseline reproducible y ligero frente a métodos que emplean LLM en el bucle.

## Benchmarks y rendimiento

Resultados reportados en la model card (5 tareas no vistas, umbral 0):

| Tarea | NaiveCos AUC | instant-svm AUC | Oráculo supervisado AUC | F1 |
|---|---:|---:|---:|---:|
| happy | 0,828 | 0,998 | 0,984 | 0,964 |
| meeting_logistics | 0,898 | 0,978 | 0,974 | 0,916 |
| action_request | 0,903 | 0,943 | 0,971 | 0,838 |
| bug_report | 0,867 | 0,950 | 0,976 | 0,843 |
| urgency | 0,865 | 0,958 | 0,987 | 0,918 |
| **media** | 0,872 | **0,965** | 0,978 | **0,896** |

Comparativa v1 frente a v2:

| Métrica | v1 | v2 |
|---|---:|---:|
| AUC media (5 tareas OOD) | 0,942 | 0,965 |
| F1 media (5 tareas OOD) | 0,839 | 0,896 |
| F1 en 61 tareas de datasets públicos no vistos | 0,728 | 0,769 |
| AUC en 61 tareas de datasets públicos no vistos | 0,916 | 0,937 |

Robustez de formulación (AUC media, F1 entre paréntesis):

| Conjunto de evaluación | v1 | v2 |
|---|---:|---:|
| 5 tareas OOD × 10 formulaciones manuales | 0,916 (0,727) | 0,950 (0,840) |
| 200 tareas sintéticas held-out × 8 formulaciones LLM | 0,828 (0,789) | 0,959 (0,905) |
| Solo especificaciones `positive: … / negative: …` | 0,529 | 0,966 |
| Caída respecto a la formulación canónica (held-out) | −0,064 AUC | −0,006 AUC |

Ablación: un modelo entrenado con los mismos datos v2 pero solo con descripciones templadas alcanza AUC OOD 0,967, pero baja a 0,934 en el conjunto manual y 0,938 en tareas held-out (0,837 en especificaciones positive/negative). La negación de prompt es más débil en v2: `"… is NOT happy"` obtiene AUC 0,889 frente a 1,000 de la ablación templada. Las etiquetas desnudas de 1–3 palabras siguen siendo el estilo más débil (−0,08 AUC en las tareas OOD).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo son 110 M de parámetros (≈0,44 GB en fp32, ≈0,22 GB en fp16), más el embedder e5-base-v2 congelado; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para el conjunto hiperred + embedder; el modelo reporta 7,6 ms de compilación del SVM en GPU y 4 ms para puntuar 10.000 textos.
- Cabe en GPU consumer: sí (RTX 3060, RTX 4090, etc.), e incluso en CPU para la compilación del SVM (el ejemplo de uso emplea `device="cpu"`).
- Opciones de despliegue: el código oficial (`instant_svm` con `sentence_transformers` y `safetensors`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica al no ser un modelo generativo).
- Latencia y throughput: 7,6 ms para compilar un SVM en GPU; 4 ms para puntuar 10.000 textos una vez generado el clasificador. No se documentan cifras de throughput adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| instant-svm (v2) | Hiperred → SVM lineal | 110 M | No disponible | Clasificación zero-shot por descripción | No disponible | Hugging Face |
| NaiveCos (baseline de la model card) | Similitud coseno con embedding | No disponible | No disponible | Clasificación zero-shot por similitud | No disponible | Baseline interno |
| Write a Classifier (Elhoseiny et al., ICCV 2013) | Predicción de clasificador desde descripción | No disponible | No disponible | Clasificación zero-shot | No disponible | Paper |
| Ba et al. (ICCV 2015) | Predicción de clasificador desde descripción | No disponible | No disponible | Clasificación zero-shot | No disponible | Paper |

La model card reimplementa Write a Classifier y Ba et al. sobre datos y evaluación idénticos, pero la información disponible no incluye los valores numéricos de esas filas (la tabla queda truncada en "OOD F"). No se dispone de comparativas con modelos generativos de clasificación zero-shot en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés declarado; el rendimiento en otros idiomas no está evaluado.
- Negación de prompt: v2 es más débil que la ablación templada en negaciones explícitas ("… is NOT happy" obtiene AUC 0,889 frente a 1,000).
- Etiquetas cortas: las etiquetas desnudas de 1–3 palabras son el estilo de formulación más débil (−0,08 AUC en tareas OOD).
- Sesgo hacia estilos de descripción: los estilos de formulación held-out se solapan con la aumentación de entrenamiento, por lo que la fila manual es la prueba más justa; la robustez fuera de esos estilos puede ser menor.
- Dependencia del embedder: la calidad del clasificador está acotada por los embeddings de e5-base-v2; dominios muy alejados del entrenamiento pueden degradar el AUC.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto), pero el SVM compilado puede clasificar erróneamente si la descripción de la tarea es ambigua.
- Datos de entrenamiento generados por LLM: las 8.900 tareas proceden de `gpt-6-luna`, lo que puede introducir sesgos de ese generador en la distribución de tareas.
- Sin soporte documentado de cuantización ni de integraciones con frameworks de serving estándar.

## Enlaces

- Hugging Face: https://huggingface.co/willalexm/instant-svm
- Repositorio de código: https://github.com/WillMatthews/instant-svm
- Paper: https://huggingface.co/willalexm/instant-svm/blob/main/paper.pdf
- Dataset de entrenamiento: https://huggingface.co/datasets/willalexm/instant-svm-tasks
- Script de evaluación de formulación: https://github.com/WillMatthews/instant-svm/blob/main/instant_svm/eval_phrasing.py
- Modelo base: https://huggingface.co/intfloat/e5-base-v2
- Referencia Write a Classifier (Elhoseiny et al., ICCV 2013): no disponible en los resultados de búsqueda
- Referencia Ba et al. (ICCV 2015): no disponible en los resultados de búsqueda
