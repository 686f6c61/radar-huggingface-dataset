# saa938/presonance-tigrinya-emotion-v1

## Resumen

Presonance Tigrinya emotion reader es un clasificador de emociones para texto en tigriña (código ISO `ti`) publicado por el usuario saa938 bajo el identificador `saa938/presonance-tigrinya-emotion-v1`. Se distribuye con la etiqueta de librería `sentence-transformers` y el tag `mteb`, pero la model card describe un enfoque supervisado basado en patrones de palabras y caracteres, no una red neuronal profunda. Devuelve seis puntuaciones de emoción en el orden de etiquetas del conjunto de datos MTEB `mteb/EmotionAnalysis`.

El modelo se entrenó con 614 textos oficiales de entrenamiento y se evaluó sobre 1838 textos oficiales de test en diez sondas de MTEB, alcanzando un 30,6692 % de exactitud exacta del conjunto de etiquetas (una predicción es correcta solo si coincide con el conjunto completo de emociones anotadas). Una auditoría de solapamiento encontró cero coincidencias de texto normalizado entre entrenamiento y test.

Su relevancia es acotada pero clara: cubre una lengua de bajos recursos como el tigriña en una tarea de clasificación emocional multietiqueta, con licencia CC BY 4.0 y atribución a los autores de BRIGHTER por las anotaciones. El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador supervisado basado en patrones de palabras y caracteres (no se especifica arquitectura de red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tigriña (`ti`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (tamano del repo: 0,0 GB) |

## Arquitectura y entrenamiento

La model card indica que el modelo utiliza patrones supervisados de palabras y caracteres para producir seis puntuaciones de emoción en el orden de etiquetas del conjunto de datos MTEB. No se detalla si se trata de un modelo lineal, un conjunto de reglas o una combinación, ni se especifica el número de parámetros, la dimensión de los embeddings o la función de pérdida. Aunque el repositorio declara `library_name: sentence-transformers`, la descripción del autor no menciona el uso de un transformer preentrenado.

El entrenamiento se realizó con 614 textos oficiales de entrenamiento del conjunto `mteb/EmotionAnalysis` (anotaciones de BRIGHTER, tarea SemEval 2025 Task 11) y se evaluó sobre 1838 textos oficiales de test mediante diez sondas de MTEB. La métrica reportada es la exactitud exacta del conjunto de etiquetas, que exige coincidencia con el conjunto completo de emociones anotadas, no coincidencia parcial. El autor reporta una auditoría de solapamiento con cero coincidencias de texto normalizado entre entrenamiento y test, lo que reduce el riesgo de fuga de datos. No se documenta el uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Clasificación de emociones multietiqueta en texto en tigriña, devolviendo seis puntuaciones en el orden de etiquetas del conjunto MTEB.
- Procesamiento de texto en tigriña con soporte opcional del parámetro `language='tir'`.
- Integración con el ecosistema `sentence-transformers` y con las sondas de evaluación de MTEB.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües más allá del tigriña.

## Casos de uso

- Moderación de contenido en tigriña: el clasificador puede etiquetar publicaciones o comentarios con emociones detectadas para priorizar revisiones humanas en plataformas con contenido en esta lengua.
- Análisis de sentimiento y emoción en redes sociales: permite agregar las seis puntuaciones por publicación para construir series temporales de tono emocional en comunidades tigriñoparlantes.
- Investigación en lenguas de bajos recursos: sirve como línea base reproducible para comparar enfoques léxicos frente a modelos neuronales en tareas de emoción en tigriña.
- Monitorización de atención al cliente: clasifica mensajes entrantes para enrutar consultas con carga emocional alta hacia agentes humanos.
- Evaluación de encuestas abiertas: etiqueta respuestas de texto libre en tigriña para segmentar opiniones por emoción antes de un análisis cualitativo.
- Filtrado de datos para entrenamiento: identifica textos con emociones concretas dentro de corpus en tigriña para construir subconjuntos temáticos.
- Detección de discurso de odio asistida: las puntuaciones emocionales pueden usarse como señal auxiliar, junto con revisión humana, en pipelines de moderación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Exactitud exacta del conjunto de etiquetas | 30,6692 % | 1838 textos oficiales de test, diez sondas MTEB |
| Textos de entrenamiento | 614 | Conjunto oficial de entrenamiento |
| Coincidencias de solapamiento normalizado | 0 | Auditoría entrenamiento-test |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La métrica reportada es exigente: exige coincidencia con el conjunto completo de emociones anotadas, por lo que no es directamente comparable con métricas de exactitud por etiqueta individual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy ligero, pero no se especifica.
- GPU recomendadas: no disponible; por el tamaño del repositorio, previsiblemente puede ejecutarse en CPU.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño de 0,0 GB indica que sí en la práctica.
- Opciones de despliegue: integración con `sentence-transformers`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Presonance Tigrinya emotion reader | no disponible | no disponible | 30,6692 % exactitud exacta del conjunto de etiquetas (1838 textos) | CC BY 4.0 | Hugging Face |
| Modelos de emoción multilingües de MTEB | no disponible | no disponible | no disponible | variable | Hugging Face |
| Clasificadores léxicos para lenguas de bajos recursos | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El rendimiento es bajo en términos absolutos: 30,6692 % de exactitud exacta del conjunto de etiquetas sobre 1838 textos de test.
- La métrica es multietiqueta estricta; no se reportan métricas por etiqueta (F1, precisión, recall), lo que dificulta evaluar el comportamiento en emociones concretas.
- El entrenamiento se realizó con solo 614 textos, lo que limita la cobertura léxica y la generalización a dominios distintos del conjunto MTEB.
- El enfoque basado en patrones de palabras y caracteres es sensible a variaciones ortográficas, dialectos y neologismos en tigriña.
- No se documentan sesgos conocidos, pero el corpus de origen (BRIGHTER, SemEval 2025 Task 11) puede introducir sesgos de dominio y de anotación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación.
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio preservar la atribución a los autores de BRIGHTER por las anotaciones.
- El repositorio no registra descargas ni likes, y no se documenta mantenimiento ni soporte.
- No se especifica la arquitectura interna ni los pesos, lo que dificulta la reproducibilidad y la auditoría técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saa938/presonance-tigrinya-emotion-v1
- Conjunto de datos MTEB EmotionAnalysis (versión fijada): https://huggingface.co/datasets/mteb/EmotionAnalysis/tree/685471a409449f8f8c6337dabac334ecb762d4f0
- BRIGHTER shared task (SemEval 2025 Task 11): https://github.com/emotion-analysis-project/SemEval2025-Task11
