# Yuvaraj-ml/choicefit-roberta

## Resumen

ChoiceFit RoBERTa es un modelo de clasificación de opción múltiple construido a partir de RoBERTa-base y afinado por Yuvaraj-ml para una tarea concreta: dado un mensaje y un conjunto variable de entre 2 y 8 opciones candidatas, elegir la más adecuada. A diferencia de un clasificador tradicional con etiquetas fijas, el modelo puntúa cada par (mensaje, descripción de opción) mediante una única cabeza de salida y aplica softmax sobre las puntuaciones del mismo request, de modo que las opciones pueden cambiar en cada inferencia sin reentrenar. El proyecto se inspira en la clasificación JEV de TypeSafe.ai y sirve como referencia abierta para medir cuánto se acerca un modelo pequeño afinado a una API comercial.

El modelo tiene 124.646.401 parámetros (RoBERTa-base) y se entrenó sobre 485.945 ejemplos de opción múltiple procedentes del dataset tasksource-jev-typed-decisions, con validación de 6.651 ejemplos y test de 6.597. La ventana de contexto efectiva es de 256 tokens por par, suficiente para mensajes y descripciones de opción cortas, pero no para documentos largos.

Su relevancia es acotada y honesta: es un proyecto de aprendizaje, no un sustituto de JEV. En el benchmark mixto held-out obtiene 66,7% de accuracy dura frente al 78,3% de JEV, y la brecha se amplía en dominios especializados como banking77 (67,0% frente a 96,2%). La licencia es exclusivamente de investigación y uso educativo, lo que limita su aplicación en producción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con cabeza de clasificación de salida única compartida entre opciones |
| Parámetros totales | 124.646.401 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens por par (mensaje + opción), hasta 8 opciones por request |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | research-and-educational-use-only (research and education only, no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder RoBERTa-base estándar con una cabeza de clasificación de una sola salida. Cada par formado por el texto de la consulta (pregunta + mensaje) y la descripción de una opción se codifica de forma independiente y recibe una puntuación escalar; después se aplica softmax sobre las puntuaciones de todas las opciones del mismo request para obtener una distribución de probabilidad. Este diseño permite que el conjunto de opciones sea dinámico: el modelo no aprende un conjunto fijo de etiquetas, sino a comparar descripciones de opciones nuevas en tiempo de inferencia.

El entrenamiento se realizó sobre 485.945 ejemplos de entrenamiento, 6.651 de validación y 6.597 de test, todos ellos registros de tipo `choice` del dataset tasksource-jev-typed-decisions, preservando las distribuciones de probabilidad objetivo. La distribución de opciones por ejemplo es de 2 opciones en el 38% de los casos, 3 en el 26%, 4 en el 23% y entre 5 y 8 en el 12%. La composición temática aproximada es: razonamiento y lógica 34%, ciencia/matemáticas/medicina 11%, sentido común y comprensión lectora 8%, seguridad, discurso de odio y comprobaciones de prompt injection 8%, sentimiento y emoción 7% y otras tareas mixtas 32%.

La configuración de entrenamiento usó una instancia AWS SageMaker ml.g6.2xlarge con una GPU NVIDIA L4 de 24 GB, precisión bf16, learning rate 2e-5 con 10% de warmup y decaimiento lineal, longitud máxima de 256 tokens, batches de aproximadamente 64 mensajes por actualización del optimizador y parada temprana en torno a 2,5 de 3 épocas. La selección del checkpoint se hizo por menor pérdida de validación (0,764), con una accuracy de validación del 67,1%, evaluada cada 625 actualizaciones. El tiempo de entrenamiento fue de unas 7 horas facturadas en la L4 (más de 20 horas GPU en total entre todas las ejecuciones). No se documenta uso de RLHF ni DPO.

## Capacidades

- Selección de la mejor opción entre 2 y 8 candidatas para un mensaje dado, con salida de probabilidades por opción.
- Clasificación con etiquetas dinámicas: las opciones se definen en tiempo de inferencia, sin reentrenamiento.
- Razonamiento y lógica básicos (aproximadamente un tercio del corpus de entrenamiento).
- Preguntas de ciencia, matemáticas y medicina de nivel superficial.
- Sentido común y comprensión lectora.
- Detección relacionada con seguridad, discurso de odio y prompt injection, como tarea de clasificación entre opciones.
- Análisis de sentimiento y emoción.
- Clasificación de intenciones en dominios como banca (banking77) y dominios abiertos (clinc_oos), con rendimiento desigual.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de pensamiento explícito.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente y un conjunto de categorías o colas de atención, el modelo puntúa cada opción y asigna el ticket a la cola más probable; encaja porque las categorías pueden cambiar sin reentrenar.
- Clasificación de intenciones en asistentes conversacionales: con 3 o 4 intenciones candidatas por turno, el modelo devuelve la distribución de probabilidad y permite umbrales de confianza para derivar a un humano.
- Etiquetado asistido en anotación de datos: el modelo propone la opción más probable entre un conjunto de etiquetas definidas por el equipo, acelerando el trabajo de revisión humana.
- Moderación de contenido ligera: entre opciones como "seguro", "discurso de odio", "prompt injection" o "spam", el modelo ofrece una primera criba sobre textos cortos en inglés.
- Análisis de sentimiento y emoción con etiquetas configurables: útil en encuestas o reseñas cortas donde el conjunto de emociones puede variar por proyecto.
- Filtro de respuestas en pipelines de generación: dado un mensaje y varias respuestas candidatas generadas por otro modelo, ChoiceFit puede puntuar cuál encaja mejor como selección final en tareas de opción múltiple.
- Prototipado e investigación educativa: por su licencia y tamaño, sirve para experimentar con clasificación de etiquetas dinámicas en una GPU consumer sin infraestructura pesada.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a accuracy dura (la opción con mayor puntuación es la correcta), medida sobre datos held-out que el modelo no vio durante el entrenamiento. Las mismas filas se evaluaron con ChoiceFit y con JEV (TypeSafe.ai).

| Conjunto de test | ChoiceFit | JEV (TypeSafe.ai) |
|---|---:|---:|
| Benchmark mixto held-out (6.597 filas) | 66,7% | 78,3% |
| banking77, 4 opciones (500 filas) | 67,0% | 96,2% |
| clinc_oos, 4 opciones (500 filas) | 82,8% | 99,4% |

En validación, el modelo alcanzó una accuracy del 67,1% con una pérdida de 0,764. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,5 GB para los pesos (124,6 M de parámetros) más memoria para activaciones; cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: NVIDIA L4 (la usada en entrenamiento), T4, RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño para no necesitar GPUs de datacenter.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PyTorch (el snippet de la model card usa `AutoModelForSequenceClassification`), ONNX Runtime, o servidores de inferencia como TGI o vLLM para lotes. llama.cpp y Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo y la longitud máxima de 256 tokens, se espera una latencia baja en GPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| ChoiceFit RoBERTa | 124,6 M | 256 tokens por par, 2-8 opciones | Clasificación de opción múltiple con etiquetas dinámicas | Solo investigación y educación | 66,7% en benchmark mixto; 67,0% banking77; 82,8% clinc_oos |
| JEV (TypeSafe.ai) | no disponible | no disponible | Clasificación de opción múltiple con etiquetas dinámicas | Comercial (API) | 78,3% en benchmark mixto; 96,2% banking77; 99,4% clinc_oos |
| RoBERTa-base (FacebookAI) | 124,6 M | 512 tokens | Modelo base de lenguaje, sin cabeza de opción múltiple | MIT | No comparable directamente; es el punto de partida del fine-tuning |

La comparación con JEV es la más relevante porque comparten la misma formulación de tarea y el autor evaluó ambos sobre las mismas filas. JEV supera a ChoiceFit en los tres conjuntos, con una brecha especialmente amplia en dominios especializados. RoBERTa-base se incluye como referencia del modelo de partida; no es un competidor directo en esta tarea sin un fine-tuning específico.

## Limitaciones y advertencias

- Entrenado para 2 a 8 opciones; con más opciones el rendimiento no está probado y probablemente empeora.
- Débil en preguntas que requieren conocimiento factual y en conjuntos de etiquetas casi idénticas entre sí.
- Sobreconfianza: las probabilidades declaradas son más altas que la accuracy real, por lo que no deben interpretarse como calibradas.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto limitado a 256 tokens por par, insuficiente para documentos largos o conversaciones extensas.
- Licencia de solo investigación y uso educativo; prohibido el uso comercial. El dataset de origen mezcla licencias, algunas no comerciales.
- El autor advierte explícitamente de no usarlo para decisiones reales ni con datos sensibles.
- La demo en vivo se ejecuta en el portátil del autor y puede estar fuera de línea.
- No hay datos publicados sobre sesgos específicos más allá de la composición temática del corpus; el riesgo de sesgo en seguridad y discurso de odio no está cuantificado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuvaraj-ml/choicefit-roberta
- Demo en vivo: https://yuvaraj-dasarathan.github.io/ChoiceFit-RoBERTa/
- Repositorio con código, receta de entrenamiento y resultados: https://github.com/Yuvaraj-Dasarathan/ChoiceFit-RoBERTa
- Resultados y predicciones por fila: https://github.com/Yuvaraj-Dasarathan/ChoiceFit-RoBERTa/tree/main/results
- Dataset de entrenamiento: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- TypeSafe.ai (referencia JEV): https://typesafe.ai
