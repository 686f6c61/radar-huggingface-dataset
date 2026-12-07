# YegStu/swedish-grammaticality

## Resumen

Swedish grammaticality scorer es un modelo de clasificación de texto en sueco desarrollado por YegStu (usuario independiente de Hugging Face, asociado a un trabajo de tesis en GitHub) que asigna a una oración sueca una puntuación continua entre 0 (agramatical) y 1 (gramatical). Se trata de un ajuste fino (fine-tuning) del modelo base AI-Sweden-Models/ModernBERT-base, un transformer encoder de 149,6 millones de parámetros, reconfigurado como regresor de una única salida en lugar de clasificador de clases discretas.

El modelo aborda un problema concreto de la lingüística computacional aplicada: la evaluación automática de la corrección gramatical en sueco, útil para correctores ortográficos y gramaticales, sistemas de aprendizaje de lenguas y filtrado de corpus. Es relevante porque emplea una arquitectura ModernBERT (encoder moderno con atención de ventana deslizante y RoPE) sobre un idioma con menos recursos que el inglés, y porque publica métricas de evaluación explícitas (Spearman 0,728 y ROC-AUC 0,921 sobre 120 oraciones de test).

El modelo es pequeño (0,6 GB en el repositorio), de licencia permisiva Apache 2.0 y está pensado para inferencia ligera. Su ámbito es estrictamente monolingüe (sueco) y su tarea, acotada a la puntuación de gramaticalidad, no a la generación de texto ni a la corrección con explicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), ajustado como regresor de una salida |
| Parametros totales | 149.605.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de ModernBERT-base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de AI-Sweden-Models/ModernBERT-base, un encoder de la familia ModernBERT con 149,6 millones de parámetros. Sobre esa base se ha realizado un ajuste fino supervisado para una tarea de regresión: la cabeza de clasificación se sustituye por una salida escalar que se interpreta como probabilidad de gramaticalidad. La model card no detalla hiperparámetros de entrenamiento (tasa de aprendizaje, épocas, batch size) ni si hubo fases de RLHF o DPO; en un modelo de clasificación de este tipo no se espera RLHF.

Los datos de entrenamiento provienen del dataset YegStu/swedish-grammaticality-data, compuesto por oraciones de aprendices de DaLAJ, oraciones de treebank de ScaLA-sv y datos de juguete de la tarea. Las oraciones correctas reciben el objetivo 0,95 y las incorrectas 0,4, una elección de etiquetado suave que evita saturar los extremos 0 y 1 y que explica que la salida del modelo deba recortarse (clip) al rango 0-1 en inferencia. No se documenta el volumen total de ejemplos ni la composición exacta por fuente.

## Capacidades

- Puntuación de gramaticalidad de oraciones en sueco: devuelve un valor continuo entre 0 y 1.
- Clasificación binaria implícita mediante umbral sobre la puntuación (por ejemplo, 0,5 o el punto medio entre 0,4 y 0,95).
- Detección de errores gramaticales en textos de aprendices de sueco (dominio DaLAJ).
- Evaluación de fluidez gramatical en oraciones de treebank (dominio ScaLA-sv).
- Integración sencilla con la librería transformers mediante AutoModelForSequenceClassification.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no; está entrenado y evaluado únicamente en sueco.

## Casos de uso

- Corrección gramatical en herramientas de escritura: el modelo puede puntuar cada oración de un texto sueco y marcar como sospechosas aquellas con puntuación baja, sirviendo como filtro previo a un corrector basado en reglas o en un modelo generativo.
- Evaluación de aprendices de sueco: en plataformas de aprendizaje de idiomas, la puntuación permite dar retroalimentación automática sobre la corrección gramatical de las frases producidas por el estudiante, aprovechando que el entrenamiento incluye datos de aprendices (DaLAJ).
- Filtrado de corpus web: durante la construcción de datasets en sueco, el modelo puede descartar oraciones agramaticales o ruidosas antes de entrenar otros modelos, reduciendo el ruido del corpus.
- Control de calidad en traducción automática: puntuar las hipótesis generadas por un sistema de traducción al sueco para detectar salidas gramaticalmente defectuosas y activar una segunda pasada o una abstención.
- Puntuación de gramaticalidad en pipelines de generación aumentada (RAG): verificar que los fragmentos recuperados o las respuestas generadas en sueco son gramaticalmente válidos antes de mostrarlos al usuario.
- Investigación lingüística: medir la degradación gramatical de textos generados o perturbados en experimentos controlados, usando la puntuación continua como variable dependiente.
- Moderación de contenido generado por usuarios: detectar texto incoherente o generado automáticamente de baja calidad en foros y comentarios en sueco.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Test de la tarea (120 oraciones) | Spearman | 0,728 |
| Test de la tarea (120 oraciones) | ROC-AUC | 0,921 |

No se han publicado en la información disponible resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, SuperGLUE, etc.) ni comparaciones con otros modelos de gramaticalidad en sueco.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos más activaciones; en la práctica cabe en cualquier GPU consumer con 2 GB o más.
- En fp16/bf16: alrededor de 0,3 GB de pesos, ejecutable en GPU integradas o incluso en CPU con latencia aceptable para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna; para alto throughput, A100, H100 o L4; para desarrollo, RTX 3060, RTX 4090 o similares.
- Cabe holgadamente en GPU consumer (GTX 1650, RTX 3050 y superiores) y en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PyTorch, Text Generation Inference (TGI) para clasificación, vLLM no aplica de forma nativa a encoders de clasificación, ONNX Runtime para exportación, y servicios de inferencia gestionados que acepten modelos de transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YegStu/swedish-grammaticality | 149,6 M | no disponible | Puntuación de gramaticalidad en sueco | Apache 2.0 | Hugging Face |
| AI-Sweden-Models/ModernBERT-base | 149,6 M | no disponible | Encoder base en sueco (fine-tuning) | no disponible en esta ficha | Hugging Face |
| Correctores gramaticales basados en reglas para sueco (por ejemplo, herramientas de corrección de texto) | no aplica | no aplica | Corrección gramatical | variable | variable |

No se dispone de información sobre otros modelos de gramaticalidad en sueco comparables directamente en parámetros y métricas. La comparación con ModernBERT-base es la más pertinente, ya que este modelo es un ajuste fino del mismo.

## Limitaciones y advertencias

- Ámbito monolingüe: solo sueco; no se ha entrenado ni evaluado en otros idiomas.
- Tarea acotada: puntúa gramaticalidad, no corrige ni explica errores; no debe presentarse como corrector completo.
- Riesgo de alucinación: bajo en el sentido generativo (no genera texto), pero la puntuación puede ser errónea en dominios alejados de los datos de entrenamiento (DaLAJ, ScaLA-sv y datos de juguete).
- Sesgo de dominio: el entrenamiento combina datos de aprendices y de treebank; el rendimiento puede degradarse en registros muy distintos (lenguaje técnico, jerga, redes sociales).
- Etiquetado suave: los objetivos 0,95 y 0,4 implican que la salida no es una probabilidad calibrada; es necesario recortar al rango 0-1 y elegir un umbral adecuado.
- Evaluación limitada: las métricas publicadas se basan en solo 120 oraciones de test, por lo que la varianza de la estimación es alta.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base (AI-Sweden-Models/ModernBERT-base) y de los datasets de origen (DaLAJ, ScaLA-sv) antes de un despliegue en producción.
- No se documentan requisitos de atribución ni restricciones adicionales en la model card.
- Para producción, conviene validar el modelo con un conjunto de test propio del dominio de aplicación y monitorizar la deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YegStu/swedish-grammaticality
- Dataset de entrenamiento: https://huggingface.co/datasets/YegStu/swedish-grammaticality-data
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
- Repositorio GitHub (tesis): https://github.com/yegiVH/Swedish-Grammaticality-thesis.git
