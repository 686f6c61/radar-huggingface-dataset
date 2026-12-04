# wongyck/CPS-BERT

## Resumen

CPS-BERT es un modelo de clasificación de texto obtenido por ajuste fino de `google-bert/bert-base-uncased` (encoder BERT base, 12 capas, 768 dimensiones ocultas) para la diagnosis automática de procesos de resolución colaborativa de problemas (CPS, collaborative problem solving) a partir de intervenciones verbales de estudiantes. Lo desarrolla el usuario wongyck y está orientado a analítica del aprendizaje: clasifica cada enunciado en una de nueve categorías (NA más ocho procesos CPS: sense-making, comprensión compartida, formulación de soluciones, establecimiento de roles, contribución, mantenimiento del progreso, evaluación de soluciones y reflexión).

El modelo se entrenó con enunciados anotados de estudiantes de secundaria en Singapur que participaban en tareas de CPS. Su interés práctico reside en que automatiza una tarea que normalmente requiere codificación manual por parte de investigadores educativos, con un rendimiento global razonable (accuracy 0,7827, weighted F1 0,7709 sobre 1.514 instancias de test), aunque con un macro F1 bajo (0,3998) que revela un fuerte desequilibrio entre clases.

Es un modelo pequeño (109,5 millones de parámetros, repo de 0,4 GB) que se ejecuta en CPU sin dificultad y se integra mediante la pipeline de `transformers`. No obstante, su alcance es acotado: clasificación de enunciados aislados, sin contexto conversacional, en inglés y con fines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención) con cabeza de clasificación de 9 etiquetas |
| Parametros totales | 109.489.161 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de BERT base); en el ejemplo de uso se trunca a 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de `transformers`/ONNX no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google-bert/bert-base-uncased |
| Pipeline | text-classification |
| Tarea | Clasificación multietiqueta exclusiva de 9 clases (NA, SS1–SS8) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un BERT base estándar (encoder bidireccional de 12 capas transformer, 768 dimensiones ocultas, 12 cabezas de atención, aproximadamente 110 millones de parámetros) sobre el que se añade una cabeza lineal de clasificación para 9 etiquetas. El modelo parte de los pesos de `google-bert/bert-base-uncased` y se ajusta de forma supervisada con enunciados anotados procedentes de interacciones verbales de estudiantes de secundaria en Singapur durante tareas de resolución colaborativa de problemas.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del corpus, el esquema de anotación ni si se aplicaron técnicas de reequilibrado de clases, aumento de datos o regularización específica. El checkpoint seleccionado corresponde a la época 28, evaluado sobre un conjunto de test retenido de 1.514 instancias etiquetadas. No se documenta el uso de RLHF, DPO ni ninguna innovación arquitectónica adicional: se trata de un ajuste fino convencional de clasificación de secuencias con truncamiento a nivel de enunciado.

## Capacidades

- Clasificación de enunciados individuales en una de nueve categorías CPS: NA (sin proceso objetivo), SS1 sense-making, SS2 comprensión compartida, SS3 formulación de soluciones, SS4 establecimiento de roles, SS5 realización de contribuciones, SS6 mantenimiento del progreso, SS7 evaluación de soluciones y SS8 reflexión.
- Detección binaria de CPS: colapsando las nueve categorías en NA frente a CPS, con F1 de 0,7431, útil como filtro previo de enunciados relevantes.
- Procesamiento de texto en inglés, orientado a transcripciones de diálogo educativo.
- Inferencia ligera: puede ejecutarse en CPU y en GPUs de consumo con latencia baja gracias a su tamaño.
- Integración directa con la pipeline `text-classification` de `transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito.
- No incorpora contexto conversacional: cada enunciado se clasifica de forma aislada.

## Casos de uso

- Investigación en analítica del aprendizaje: codificar automáticamente transcripciones de sesiones de CPS para estimar la distribución de procesos colaborativos (SS1–SS8) en un aula o cohorte, reduciendo el coste de la codificación manual y permitiendo análisis a mayor escala.
- Evaluación formativa de equipos: procesar los turnos de un grupo de estudiantes y generar un perfil de qué procesos CPS aparecen (por ejemplo, predominio de SS1 y SS5 frente a escasez de SS7 y SS8) para que el docente intervenga con feedback específico.
- Filtrado previo de enunciados relevantes: usar la detección binaria NA frente a CPS (F1 0,7431) para descartar intervenciones sin carga colaborativa antes de un análisis cualitativo más costoso.
- Monitorización de herramientas de colaboración en línea: integrar el modelo en un backend que reciba los mensajes de un chat de trabajo en grupo y etiquete en tiempo real los turnos, generando indicadores de progreso para el instructor.
- Investigación comparativa entre contextos educativos: aplicar el modelo a corpus de distintos centros o países (con la cautela de validación externa) para estudiar diferencias en patrones de colaboración, dado que el modelo se entrenó con datos de Singapur.
- Construcción de datasets etiquetados a gran escala: usar las predicciones como preetiquetado para revisión humana, acelerando la anotación de nuevos corpus de CPS con un modelo de 110 millones de parámetros ejecutable en CPU.
- Docencia e investigación metodológica: emplear el modelo como línea base en experimentos sobre clasificación de diálogo educativo y análisis de desequilibrio de clases.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test retenido de 1.514 instancias etiquetadas (checkpoint de la época 28):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,7827 |
| Weighted F1 | 0,7709 |
| Macro F1 | 0,3998 |
| CPS weighted F1 (SS1–SS8) | 0,4331 |
| CPS macro F1 (SS1–SS8) | 0,3364 |
| Binary CPS detection F1 | 0,7431 |

No se han publicado resultados comparativos con otros modelos en la información disponible. La diferencia entre weighted F1 (0,7709) y macro F1 (0,3998) indica un rendimiento muy desigual entre categorías, coherente con el desequilibrio de clases señalado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB de pesos (109,5 millones de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica cabe en cualquier GPU con 2 GB o más.
- En FP16: alrededor de 0,22 GB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente. En servidor, A100 o H100 no aportan ventaja significativa frente a GPUs menores por el tamaño del modelo.
- Cabe holgadamente en GPU de consumo y en entornos sin GPU.
- Opciones de despliegue: pipeline de `transformers`, Text Embeddings Inference (tag `text-embeddings-inference`), exportación a ONNX, y servidores de inferencia estándar de Hugging Face (endpoints compatibles).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables específicos para clasificación de procesos CPS en la documentación proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CPS-BERT | 109,5 M | 512 tokens | Clasificación CPS (9 clases) | no disponible | Hugging Face (`wongyck/CPS-BERT`) |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| Otros clasificadores de diálogo educativo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible alternativas publicadas con las que comparar rendimiento en la misma tarea.

## Limitaciones y advertencias

- Rendimiento muy desigual entre categorías: macro F1 de 0,3998 y CPS macro F1 de 0,3364 frente a weighted F1 de 0,7709, atribuido por el autor al desequilibrio de clases. Algunas categorías CPS probablemente tengan un rendimiento cercano a cero.
- Clasificación de enunciados aislados sin contexto conversacional: el modelo no ve los turnos anteriores ni posteriores, lo que limita la interpretación de intervenciones ambiguas que dependen del hilo del diálogo.
- Entrenado exclusivamente con datos de estudiantes de secundaria de Singapur y en inglés; la generalización a otros países, niveles educativos, idiomas o tipos de tarea requiere validación adicional, tal como advierte el autor.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación de etiquetas: como clasificador, puede asignar una categoría CPS a enunciados que no la contienen, especialmente en las clases minoritarias; conviene combinarlo con umbrales de confianza y revisión humana.
- Sesgos potenciales derivados de la muestra de entrenamiento (una única población educativa) y del desequilibrio de clases, no documentados en detalle.
- Uso previsto de investigación: el autor indica explícitamente que no debe sustituir el juicio profesional del profesorado.
- Sin información de citación publicada: la model card indica que se proporcionará al publicarse la investigación asociada, lo que dificulta la trazabilidad académica.
- Sin datos sobre sesgos demográficos, robustez ante ruido en transcripciones o comportamiento con texto fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wongyck/CPS-BERT
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Documentación de la pipeline de clasificación de texto: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
