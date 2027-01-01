# zcheng256/RunUp-4B

## Resumen

RunUp-4B es un modelo de política (policy) para manipulación robótica en bucle cerrado, desarrollado por zcheng256 sobre la base de Qwen3.5-4B. El modelo consume dos vistas de cámara, el estado del robot y el historial de interacción, y emite un único comando de efector final por paso. Con 5.174.964.736 parámetros totales y un formato de pesos safetensors, está pensado para inferencia multimodal imagen-texto compatible con transformers.

Su relevancia radica en la eficiencia del post-entrenamiento: con 10,69 horas de GPU A100 de fine-tuning supervisado (2.656 actualizaciones sobre 169.984 respuestas supervisadas) alcanza un 87,15% de éxito en LIBERO (1.743 de 2.000 episodios), lo que lo sitúa como una alternativa ligera frente a políticas robóticas de mayor tamaño. Se publica bajo licencia Apache 2.0, con el dataset de entrenamiento y los resultados de evaluación liberados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5-4B (transformer); el tipo exacto no se detalla más allá de la clase qwen3_5 |
| Parámetros totales | 5.174.964.736 (según metadatos del Hub) |
| Parámetros activos | No aplica; no se indica que sea MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repositorio: 10,4 GB |

## Arquitectura y entrenamiento

RunUp-4B parte de Qwen3.5-4B y se especializa mediante tres etapas de entrenamiento con entropía cruzada, en las que cada actualización cubre 64 respuestas supervisadas. La primera etapa es mid-training de lenguaje (32 actualizaciones, 0,545 horas A100) para convertir instrucciones y objetivos recordados en comandos relativos. La segunda es mid-training visual (64 actualizaciones, 0,486 horas A100), con el codificador de visión congelado y entrenamiento del fusionador visual, orientada a inferir movimiento, predecir resultados y responder a acciones fallidas. La tercera es SFT multiturno (2.560 actualizaciones, 9,663 horas A100) repartida en 2,5 pasadas, donde la proporción de respuestas de tareas Long crece del 25% al 40% y al 55% a lo largo de las pasadas, con el objetivo de completar tareas más largas y recuperarse de errores.

En total, el entrenamiento comprende 2.656 actualizaciones y 169.984 respuestas supervisadas, con un coste registrado de 10,694 horas A100; en ocho A100 de 80 GB las actualizaciones registradas tardaron 1 h 20 min 12 s. Esta cifra excluye el preentrenamiento base, la preparación de datos, la inferencia del modelo profesor, la extracción de características, la evaluación y las ejecuciones exploratorias. El dataset RunUp-4B-Data incluye los diálogos originales, las imágenes, las máscaras de supervisión y el orden de los lotes.

## Capacidades

- Generación de comandos de efector final en bucle cerrado a partir de dos vistas de cámara (cámara fija y cámara de muñeca), el estado del robot y el historial de interacción.
- Razonamiento visual: inferencia de movimiento y predicción de resultados a partir de observaciones imagen-texto.
- Recuperación de errores y respuesta a acciones fallidas en tareas multiturno.
- Ejecución de tareas de manipulación de horizonte largo (suite Long de LIBERO).
- Modo de razonamiento desactivable: la evaluación se realizó con decodificación codiciosa y "thinking disabled".
- Soporte de conversación multiturno con historial (pipeline image-text-to-text).
- Capacidades generales heredadas del modelo base Qwen3.5-4B: no detalladas en la información disponible.
- Idiomas: inglés.

## Casos de uso

- Manipulación robótica en bucle cerrado en entornos simulados tipo LIBERO: el modelo recibe dos vistas de cámara y el estado del robot en cada paso y emite un comando de efector final, con un 87,15% de éxito agregado sobre 2.000 episodios, lo que permite prototipar políticas de manipulación sin entrenar desde cero.
- Tareas de horizonte largo con recuperación de errores, como "pon el bol negro en el cajón inferior y ciérralo": el SFT multiturno sobre 2,5 pasadas con proporción creciente de tareas Long (hasta el 55%) prepara al modelo para secuencias de decenas de acciones y para reaccionar a acciones fallidas.
- Investigación en políticas robóticas eficientes en coste: con 10,69 horas A100 de post-entrenamiento y un modelo de ~5,2 mil millones de parámetros, sirve como línea base reproducible (dataset, máscaras y orden de lotes publicados) para comparar métodos de mid-training y SFT en robótica.
- Evaluación comparativa en leaderboard: el modelo está registrado en el RUA Leaderboard y sus trazas de episodios e historiales de estado están publicados, lo que permite reproducir y auditar resultados frente a otras 17 políticas.
- Despliegue de inferencia de baja latencia en una sola GPU: con vLLM en una A100 80 GB, una petición a la vez, el modelo promedia 0,692 s por decisión (mediana 0,672 s, percentil 95 0,792 s) sobre 320 decisiones de 80 arranques, encajando en bucles de control a decenas de hercios si se solapa con la ejecución del simulador.
- Análisis de componentes visuales del control: al mantener congelado el codificador de visión y entrenar solo el fusionador visual en las etapas multimodales, el modelo es útil para estudiar cuánto del rendimiento proviene de la representación visual preentrenada del base y cuánto del ajuste de la fusión.
- Generación de datos y destilación: las respuestas supervisadas y el esquema de entrenamiento por etapas (lenguaje, visual, multiturno) pueden reutilizarse para destilar políticas más pequeñas o para generar diálogos de robot-use-agent en inglés.

## Benchmarks y rendimiento

Resultados en LIBERO con decodificación codiciosa, razonamiento desactivado y 50 estados iniciales por tarea en 40 tareas (2.000 episodios):

| Suite | Episodios con éxito | Tasa de éxito |
|---|---:|---:|
| Spatial | 444 / 500 | 88,80% |
| Object | 494 / 500 | 98,80% |
| Goal | 434 / 500 | 86,80% |
| Long | 371 / 500 | 74,20% |
| **LIBERO** | **1.743 / 2.000** | **87,15%** |

Latencia con una GPU (A100 80 GB, vLLM, una petición a la vez, 320 decisiones de 80 arranques):

| Métrica | Valor |
|---|---:|
| Media | 0,692 s por decisión |
| Mediana | 0,672 s |
| Percentil 95 | 0,792 s |

El vídeo de ejemplo (tarea Long 3, arranque 7) combina 13,45 s de tiempo de decisión medido con 10,60 s de movimiento a 20 Hz, más 0,9 s de retención en el último fotograma; ambos tiempos excluyen la sobrecarga de simulador y renderizado. No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 5.174.964.736 parámetros (unos 5,17 mil millones), un despliegue en bf16 requiere del orden de 10-11 GB solo de pesos, más memoria para el codificador de visión, las dos imágenes de entrada y la caché. El repositorio ocupa 10,4 GB.
- GPU recomendada: A100 80 GB, configuración usada para todas las mediciones publicadas (entrenamiento en 8 x A100 80 GB y latencia en 1 x A100 80 GB).
- Encaje en GPU de consumo: no verificado en la información disponible; el tamaño de pesos permitiría en principio tarjetas de 16-24 GB en bf16 o cuantizadas, pero no hay datos publicados de latencia ni de tasa de éxito en esas configuraciones.
- Opciones de despliegue: vLLM (usado y medido por el autor, sin optimizaciones específicas de política); transformers (librería declarada); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,692 s por decisión de media en A100 80 GB con vLLM y una petición concurrente; mediana 0,672 s y p95 0,792 s. Los tiempos se midieron desde una observación preparada hasta el análisis del comando, y excluyen la ejecución del simulador y la decodificación de imágenes. No hay datos de throughput con concurrencia.

## Comparativa con modelos similares

La información disponible no incluye comparativas numéricas por modelo contra alternativas de manipulación robótica. El autor remite a una comparativa de coste de entrenamiento y puntuación de 17 modelos y a un leaderboard propio, pero no se detallan sus cifras.

| Modelo | Parámetros | Contexto | LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RunUp-4B | 5,17 mil millones | No disponible | 87,15% (1.743/2.000) | Apache 2.0 | Hugging Face, dataset y trazas de evaluación publicados |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible (17 modelos en la comparativa del autor, sin cifras detalladas) | No disponible | No disponible |

## Limitaciones y advertencias

- Especialización estrecha: es una política de manipulación entrenada para LIBERO y el formato de observación de dos cámaras más estado del robot; el uso fuera de ese esquema de entrada no está validado.
- Solo inglés: la model card declara únicamente el idioma "en"; no hay datos de rendimiento en castellano u otros idiomas.
- Long es la suite más débil: 74,20% de éxito frente a 98,80% en Object, por lo que las tareas de horizonte largo tienen un riesgo de fallo notable.
- Riesgo de alucinación y de comandos incorrectos: no se han publicado tasas de error por tipo de fallo ni mecanismos de seguridad de movimiento; en un robot real, un comando erróneo puede tener consecuencias físicas.
- Longitud de contexto no disponible: no se puede planificar el presupuesto de historial de interacción con datos oficiales.
- Las cifras de entrenamiento y latencia excluyen el preentrenamiento base, la preparación de datos, la inferencia del profesor, la extracción de características y la evaluación; las comparativas de coste con otros aceleradores se basan en equivalencias de hardware estimadas.
- La latencia reportada excluye la ejecución del simulador y la decodificación de imágenes, así que no refleja el coste de extremo a extremo en un bucle real.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y notificación, pero conviene revisar aparte las condiciones del modelo base Qwen3.5-4B y del dataset liberado.
- Repositorio con pocas descargas (171) y 1 like en el momento de la consulta: proyecto reciente (actualizado el 30 de diciembre de 2026), sin evidencia de uso en producción.
- No se han publicado cuantizaciones oficiales; desplegar en GPU de consumo exige cuantizar por cuenta propia y volver a validar la tasa de éxito, porque la evaluación se hizo en precisión completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zcheng256/RunUp-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/zcheng256/RunUp-4B-Data
- Resultados de evaluación LIBERO (trazas e historiales de estado): https://huggingface.co/datasets/zcheng256/runup-4b-libero-eval-results
- Repositorio GitHub (RUA-RunUp): https://github.com/JayCheng113/RUA-RunUp
- Coste de entrenamiento y comparativa de éxito en LIBERO: https://github.com/JayCheng113/RUA-RunUp#training-cost-and-libero-success
- Figuras de comparativa de coste: https://github.com/JayCheng113/RUA-RunUp/tree/main/docs/figures
- RUA Leaderboard: https://leaderboard.ieai.cc/model/rehearse-4b/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
