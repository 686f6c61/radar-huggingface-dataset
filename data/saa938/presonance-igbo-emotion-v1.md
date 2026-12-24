# saa938/presonance-igbo-emotion-v1

## Resumen

Presonance Igbo emotion reader es un modelo publicado por el usuario saa938 en Hugging Face, orientado a la clasificación de emociones en textos en igbo (código de idioma `ig`, también aceptado como `ibo`). El modelo devuelve seis puntuaciones de emoción distintas para una entrada de texto, apoyándose en patrones de palabras y de caracteres en lugar de una arquitectura neuronal profunda descrita en detalle.

La model card reporta que el sistema se entrenó con 478 ejemplos oficiales de entrenamiento y obtuvo un 41,5096 % de exactitud en el conjunto de etiquetas completo sobre los 1411 ejemplos oficiales de prueba. La métrica es estricta: una predicción solo cuenta como correcta si coincide con todas las etiquetas de emoción asignadas al texto. Además, el autor indica que no había coincidencias de texto normalizado entre los conjuntos de entrenamiento y prueba.

El modelo se enmarca en el ecosistema MTEB (Massive Text Embedding Benchmark) y se apoya en el conjunto de datos `mteb/EmotionAnalysis`, cuyas anotaciones provienen del proyecto BRIGHTER (SemEval-2025 Task 11). Su relevancia es limitada pero concreta: cubre una tarea de clasificación emocional multietiqueta en un idioma de bajos recursos como el igbo, con licencia CC BY 4.0 y atribución a los anotadores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en patrones de palabras y caracteres (no se describe una arquitectura neuronal concreta) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Igbo (`ig`, también aceptado como `ibo`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible; el repositorio ocupa 0,0 GB y la librería declarada es `sentence-transformers` |

## Arquitectura y entrenamiento

La model card describe el modelo como un «reader» que utiliza patrones de palabras y de caracteres para devolver seis puntuaciones de emoción. No se especifica si se trata de un transformer, de un modelo lineal, de reglas heurísticas o de una combinación de los anteriores; tampoco se detallan capas, dimensiones de embedding ni mecanismo de atención. La etiqueta de librería `sentence-transformers` y la pertenencia a MTEB sugieren una integración con el pipeline de evaluación de MTEB, pero la arquitectura interna no está documentada.

En cuanto al entrenamiento, el autor indica que se emplearon 478 ejemplos oficiales de entrenamiento y que la evaluación se realizó sobre 1411 ejemplos oficiales de prueba, sin coincidencias de texto normalizado entre ambos conjuntos. No se mencionan fases de RLHF, DPO, ajuste por instrucciones ni datos sintéticos adicionales. Las anotaciones proceden de BRIGHTER (SemEval-2025 Task 11) y se distribuyen con atribución CC BY 4.0; el autor conserva esa atribución en la model card.

## Capacidades

- Clasificación de emociones en igbo con salida multietiqueta: devuelve seis puntuaciones de emoción por texto.
- Acepta el parámetro `language='ibo'` para indicar el idioma de la entrada.
- Integración con el ecosistema MTEB y con la librería `sentence-transformers`.
- Evaluación sobre el conjunto `mteb/EmotionAnalysis`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, function calling ni agentes.
- No se documenta un modo de razonamiento explícito ni etiquetas think.
- Capacidad multilingüe: no disponible; el único idioma declarado es el igbo.

## Casos de uso

- **Análisis de opiniones en igbo**: procesar reseñas o comentarios escritos en igbo y obtener las seis puntuaciones de emoción para clasificar la polaridad afectiva de cada texto. Es adecuado porque la tarea coincide exactamente con la especialización del modelo y el conjunto de anotaciones procede de un corpus etiquetado por hablantes.
- **Monitorización de redes sociales en comunidades igbo-hablantes**: aplicar el modelo sobre publicaciones de texto corto para detectar señales de malestar emocional o de satisfacción. La salida multietiqueta permite registrar varias emociones coexistentes en un mismo mensaje.
- **Moderación de contenidos con matiz emocional**: incorporar las puntuaciones como señal auxiliar en un pipeline de moderación que priorice mensajes con ciertas combinaciones de emociones negativas antes de la revisión humana.
- **Investigación lingüística sobre el igbo**: usar las puntuaciones como variable dependiente en estudios sociolingüísticos o de análisis de discurso, dado que el modelo expone una salida numérica reproducible sobre textos del mismo dominio que el corpus de entrenamiento.
- **Evaluación comparativa de modelos multilingües**: integrar el modelo como línea base en experimentos de MTEB para medir el rendimiento de otros sistemas en la misma tarea de clasificación emocional en igbo.
- **Etiquetado asistido en anotación filológica**: generar etiquetas preliminares de emoción para que anotadores humanos las revisen, acelerando la creación de nuevos corpus en igbo.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Exact label-set accuracy | 41,5096 % | 1411 ejemplos oficiales de prueba | Requiere coincidencia con todas las etiquetas de emoción del texto |
| Ejemplos de entrenamiento | 478 | Conjunto oficial de entrenamiento | Sin coincidencias de texto normalizado con el conjunto de prueba |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y la arquitectura no está descrita, por lo que no se puede estimar de forma fiable.
- GPU recomendadas: no disponible. Al no documentarse el tipo de cómputo, no se especifican modelos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no determinable con la información disponible; el tamaño del repositorio sugiere un consumo mínimo, pero no se confirma.
- Opciones de despliegue: la librería declarada es `sentence-transformers`; no se documentan indicaciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se ha identificado en la información proporcionada ningún modelo comparable de clasificación de emociones en igbo. La referencia más cercana es el proyecto BRIGHTER (SemEval-2025 Task 11), que proporciona el corpus de anotaciones y los sistemas participantes, pero no se dispone de cifras de comparación directas.

| Modelo | Idiomas | Tarea | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| saa938/presonance-igbo-emotion-v1 | Igbo | Clasificación de emociones (6 puntuaciones) | CC BY 4.0 | No disponible | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Rendimiento bajo en la métrica estricta**: la exactitud de coincidencia completa de etiquetas es del 41,5096 %, lo que implica que más de la mitad de las predicciones no coinciden con el conjunto exacto de emociones anotadas. No debe interpretarse como una precisión por etiqueta.
- **Entrenamiento con muy pocos ejemplos**: 478 ejemplos de entrenamiento limitan la generalización a dominios, registros y variedades del igbo distintos de los del corpus BRIGHTER.
- **Dominio restringido**: el modelo se ha entrenado y evaluado sobre un único conjunto de datos; no hay evidencia de comportamiento fuera de ese dominio.
- **Arquitectura opaca**: no se documentan los patrones de palabras y caracteres empleados ni cómo se combinan para producir las seis puntuaciones, lo que dificulta la auditoría.
- **Sesgos**: no se han publicado análisis de sesgo; al derivar de anotaciones humanas de un corpus concreto, puede reflejar los sesgos de los anotadores y de la selección del corpus.
- **Riesgo de alucinación**: no aplica en sentido generativo, pero las puntuaciones pueden ser espurias si el texto de entrada se aleja del estilo del corpus.
- **Cobertura de idioma**: solo igbo; no se especifica el comportamiento ante mezcla de idiomas o variantes ortográficas.
- **Licencia**: CC BY 4.0 permite uso comercial, redistribución y adaptación con atribución obligatoria a los autores del modelo y a los anotadores de BRIGHTER.
- **Repositorio de tamaño 0,0 GB**: puede indicar que los pesos no están subidos o que son muy pequeños; conviene verificar la disponibilidad real de los artefactos antes de integrar el modelo en producción.
- **Popularidad nula**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/saa938/presonance-igbo-emotion-v1
- Repositorio BRIGHTER / SemEval-2025 Task 11: https://github.com/emotion-analysis-project/SemEval2025-Task11
- Conjunto de datos MTEB fijado: https://huggingface.co/datasets/mteb/EmotionAnalysis/tree/685471a409449f8f8c6337dabac334ecb762d4f0
