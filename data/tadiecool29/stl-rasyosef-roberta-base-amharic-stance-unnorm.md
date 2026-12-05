# tadiecool29/STL-rasyosef-roberta-base-amharic-stance-UnNorm

## Resumen

STL-rasyosef-roberta-base-amharic-stance-UnNorm es un modelo de clasificación de postura (stance detection) obtenido mediante fine-tuning supervisado del encoder RoBERTa base para amhárico publicado por rasyosef. Lo desarrolla el usuario tadiecool29 y se distribuye a través de Hugging Face con la librería transformers. El modelo resuelve la tarea de determinar la postura o posición expresada en un texto respecto a un tema o afirmación dada, un problema habitual en análisis de opinión, verificación de discursos y monitorización de redes sociales en lenguas de bajos recursos.

Arquitectónicamente es un transformer encoder de tipo RoBERTa con 110.619.652 parámetros totales (aproximadamente 110 millones), derivado del checkpoint rasyosef/roberta-base-amharic, que a su vez adapta la arquitectura RoBERTa al amhárico. El sufijo "UnNorm" en el nombre sugiere que el modelo se ha entrenado sin normalización de algún tipo sobre los datos de entrada o las etiquetas, aunque la model card no lo documenta explícitamente.

Su relevancia es acotada pero concreta: aporta un punto de partida para tareas de stance detection en amhárico, un idioma con escasa cobertura en modelos NLP. Los resultados declarados por el autor en el conjunto de evaluación son un F1 de 0,7801, una precisión de 0,7776, un recall de 0,7851 y una accuracy de postura de 0,7743, con una pérdida de validación de 1,4609. Es un modelo pequeño, desplegable en CPU, pensado para clasificación y no para generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (base) |
| Parametros totales | 110.619.652 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base esta orientado al amharico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de rasyosef/roberta-base-amharic, un encoder RoBERTa adaptado al amhárico. La arquitectura subyacente es un transformer bidireccional con atención completa, sin mecanismos MoE ni capas recurrentes. El checkpoint resultante tiene 110.619.652 parámetros, coherente con un RoBERTa base estándar (12 capas, dimensión oculta 768, 12 cabezas de atención), aunque la model card no detalla la configuración exacta de capas.

El entrenamiento se realizó con el Trainer de Hugging Face sobre un dataset no especificado ("unknown dataset" según la model card). Los hiperparámetros documentados son: learning rate de 1e-5, batch de entrenamiento de 16, batch de evaluación de 32, semilla 42, optimizador AdamW (variante fused, betas 0,9/0,999, epsilon 1e-8), scheduler cosine con 300 pasos de warmup, 10 épocas y precisión mixta nativa (AMP). No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplica en un encoder de clasificación). La curva de entrenamiento muestra sobreajuste claro: la pérdida de entrenamiento cae de 0,7239 a 0,0090 mientras la de validación sube de 0,7284 a 1,6071, con el mejor F1 en la época 8 (0,7852).

## Capacidades

- Clasificación de postura (stance detection): asigna una etiqueta de postura a un texto respecto a un tema, con métricas declaradas de F1 0,7801 en el conjunto de evaluación del autor.
- Clasificación de texto en amhárico: hereda del modelo base la capacidad de representar texto en amhárico para tareas de clasificación por secuencia.
- Extracción de características: al ser un encoder, puede usarse como extractor de embeddings contextuales para otras tareas.
- No soporta generación de texto, tool calling ni function calling: es un modelo de clasificación, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el foco es el amhárico.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de opinión en redes sociales en amhárico: clasificar la postura de publicaciones respecto a temas políticos o sociales, usando el encoder para etiquetar cada mensaje con la postura detectada.
- Monitorización de discurso público: procesar lotes de comentarios y artículos en amhárico para agregar posturas por tema y detectar cambios de tendencia.
- Verificación de afirmaciones (claim stance): determinar si un texto apoya, refuta o es neutral respecto a una afirmación, integrándolo en pipelines de fact-checking.
- Moderación de contenido asistida: priorizar revisiones humanas clasificando la postura de comentarios hacia políticas de comunidad o temas sensibles.
- Investigación en NLP de bajos recursos: servir como línea base reproducible para experimentos de stance detection en amhárico, dado que el autor publica hiperparámetros y curva de entrenamiento.
- Extracción de embeddings para clustering: usar las representaciones del encoder para agrupar documentos en amhárico por similitud semántica antes de una clasificación posterior.
- Análisis de encuestas abiertas: clasificar respuestas de texto libre en amhárico según su postura hacia una propuesta, a bajo coste computacional en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index sin entradas; datos tomados de la model card):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 1,4609 |
| Stance precision | 0,7776 |
| Stance recall | 0,7851 |
| F1 | 0,7801 |
| Stance accuracy | 0,7743 |

Mejor checkpoint durante el entrenamiento (época 8): F1 0,7852, precision 0,7836, recall 0,7869, accuracy 0,7768, loss de validación 1,5831. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (110 M de parámetros, unos 440 MB de pesos); en fp16 alrededor de 220 MB más overhead de activaciones.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. Funciona bien en CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 de 4 GB, y en CPU con latencia de milisegundos por muestra en lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), endpoints compatibles según los tags, exportación a ONNX, y cuantización dinámica de PyTorch. No se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles de forma oficial; por tamaño, se espera throughput alto en lotes (cientos de muestras por segundo en GPU, decenas en CPU), pero el autor no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STL-rasyosef-roberta-base-amharic-stance-UnNorm | 110,6 M | no disponible | Stance detection en amharico | no disponible | Hugging Face |
| rasyosef/roberta-base-amharic (modelo base) | ~110 M | no disponible | Encoder general para amharico | no disponible | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 tokens | Encoder multilingue (incluye amharico) | MIT | Hugging Face |

La comparación con XLM-RoBERTa es orientativa: es un encoder multilingüe más grande que cubre amhárico y suele usarse como alternativa para tareas de clasificación cuando no existe un modelo específico. No hay datos de rendimiento comparables publicados para este checkpoint frente a esas alternativas.

## Limitaciones y advertencias

- Sobreajuste evidente: la pérdida de validación aumenta de forma sostenida desde la época 3 hasta la 10, mientras la de entrenamiento cae a 0,0090; el modelo final no es el mejor checkpoint (época 8).
- Dataset de entrenamiento no documentado ("unknown dataset"): se desconoce su composición, tamaño, dominio y equilibrio de clases, lo que impide evaluar sesgos y generalización.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Idiomas no declarados: aunque el modelo base es de amhárico, la model card no confirma el idioma ni el dominio de los datos de fine-tuning.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Sin información sobre sesgos: no hay análisis de sesgo demográfico, político o de dominio.
- Modelo de un solo autor con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento documentado.
- Longitud de contexto no documentada; como RoBERTa base, se espera un límite típico de 512 tokens, pero no está confirmado.
- No apto para generación, agentes ni tool calling: cualquier uso de ese tipo requeriría otro modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/STL-rasyosef-roberta-base-amharic-stance-UnNorm
- Modelo base: https://huggingface.co/rasyosef/roberta-base-amharic
