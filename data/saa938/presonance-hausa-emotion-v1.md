# saa938/presonance-hausa-emotion-v1

## Resumen

Presonance Hausa emotion reader es un clasificador de emociones para hausa (código de idioma `ha`) desarrollado por el usuario saa938. No es una red neuronal profunda ni un transformer preentrenado: el autor describe un sistema de patrones de palabras y caracteres combinado con seis clasificadores de regresión logística, uno por cada etiqueta emocional. Devuelve seis probabilidades de emoción en el orden de etiquetas del dataset.

El modelo se entrenó con los 356 textos oficiales de entrenamiento del dataset MTEB EmotionAnalysis en hausa y se evaluó sobre los 1.080 textos de test oficiales, obteniendo un 35,0463 % de precisión exacta de conjunto de etiquetas (exact label-set accuracy) en diez sondas de evaluación nativas. El autor declara que no había coincidencias normalizadas de texto entre entrenamiento y test.

Es relevante como línea base ligera y reproducible para clasificación multietiqueta de emociones en una lengua africana de bajos recursos, con licencia CC BY 4.0 y trazabilidad completa al dataset y a la tarea compartida BRIGHTER (SemEval 2025 Task 11).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores de regresion logistica sobre patrones de palabras y caracteres (no es un transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de clasificacion, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hausa (`ha`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (repo de 0,0 GB; libreria declarada: sentence-transformers) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer ni un encoder preentrenado. Segun la model card, extrae patrones a nivel de palabra y de caracter y entrena seis clasificadores de regresion logistica independientes, uno por etiqueta de emocion, y devuelve las seis probabilidades en el orden de etiquetas del dataset. La inferencia acepta el parametro `language='hau'` o su omision, ya que solo existe un lector para hausa.

El entrenamiento utiliza los 356 textos oficiales de entrenamiento del dataset MTEB EmotionAnalysis para hausa. La evaluacion se realizo sobre los 1.080 textos oficiales de test mediante diez sondas de evaluacion nativas, con un resultado de 35,0463 % de exact label-set accuracy. El autor indica que no hubo coincidencias normalizadas de texto entre los conjuntos de entrenamiento y test, y que el modelo usa datos de entrenamiento especificos de la tarea, lo que la inscripcion en MTEB declara para ambas versiones de la tarea que comparten esas filas de entrenamiento. No se documenta uso de RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion multietiqueta de emociones en hausa: devuelve seis probabilidades en el orden de etiquetas del dataset.
- Salida probabilistica por etiqueta, apta para umbralizacion o ranking.
- Uso con el parametro `language='hau'` o sin parametro de idioma (lector unico).
- Integracion declarada en el ecosistema `sentence-transformers` y evaluacion en MTEB.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No hay soporte documentado de tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue limitada al hausa; no se declaran otros idiomas.

## Casos de uso

- Moderacion de contenido en comunidades hausaparlantes: clasificar publicaciones o comentarios en seis categorias emocionales para priorizar revision humana, aprovechando que el modelo es ligero y no requiere GPU.
- Analisis de sentimiento y emociones en redes sociales: procesar lotes de tuits o mensajes en hausa y agregar las probabilidades por etiqueta para obtener series temporales de emocion dominante.
- Investigacion en NLP de bajos recursos: servir como linea base reproducible frente a la cual comparar encoders multilingues ajustados, dado que el autor publica el protocolo de evaluacion y el dataset exacto.
- Etiquetado asistido (pre-anotacion) en corpus hausa: predecir probabilidades para que anotadores humanos confirmen o corrijan, reduciendo el coste de anotacion en un idioma con pocos recursos.
- Monitorizacion de satisfaccion en atencion al cliente: clasificar encuestas o mensajes de soporte en hausa para enrutar casos con alta probabilidad de emociones negativas.
- Deteccion temprana de crisis o malestar en foros: usar las probabilidades de emociones negativas como senal de alerta en un pipeline de triaje, siempre con revision humana posterior.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Exact label-set accuracy (media de 10 sondas nativas) | 35,0463 % | 1.080 textos oficiales de test de MTEB EmotionAnalysis (hausa) |
| Tamano del conjunto de entrenamiento | 356 textos oficiales | MTEB EmotionAnalysis (hausa) |
| Coincidencias normalizadas entrenamiento-test | 0 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por la naturaleza del modelo (regresion logistica sobre patrones de texto) no se espera requisito de GPU.
- GPU recomendadas: no disponible; el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU o incluso sin GPU, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: no se documentan instrucciones especificas; la libreria declarada es `sentence-transformers`, por lo que el despliegue habitual seria via Python en CPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa numerica no esta disponible. Como referencia cualitativa de la misma categoria (clasificacion de emociones en hausa dentro de MTEB EmotionAnalysis):

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saa938/presonance-hausa-emotion-v1 | no disponible (regresion logistica) | no disponible | 35,0463 % exact label-set accuracy | CC BY 4.0 | Hugging Face |
| Encoders multilingues ajustados en MTEB EmotionAnalysis | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos base de MTEB para hausa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento moderado: 35,0463 % de exact label-set accuracy implica que aproximadamente dos de cada tres conjuntos de etiquetas predichos no coinciden exactamente con el de referencia.
- Entrenamiento con solo 356 textos: riesgo alto de sobreajuste y de baja generalizacion a dominios, registros o variantes dialectales del hausa distintos de los del dataset.
- Sesgos conocidos: no documentados por el autor; al entrenarse con un corpus pequeno de un unico dataset, puede heredar los sesgos de anotacion y de dominio de MTEB EmotionAnalysis.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las probabilidades pueden ser mal calibradas y producir etiquetas erroneas con alta confianza.
- Limitacion de idioma: solo hausa; no se declara soporte para otros idiomas ni para mezcla de codigos.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; el autor pide acreditar a los organizadores de la tarea compartida BRIGHTER y respetar la licencia de las anotaciones.
- Caveat de evaluacion: el autor declara que el modelo usa datos de entrenamiento especificos de la tarea, lo que la inscripcion en MTEB reconoce para ambas versiones de la tarea; conviene tenerlo en cuenta al comparar con sistemas sin datos especificos de tarea.
- Repo de 0,0 GB y sin descargas ni likes: no hay evidencia de mantenimiento ni de pesos verificables publicamente en la informacion disponible; conviene validar la reproducibilidad antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/saa938/presonance-hausa-emotion-v1
- Dataset MTEB EmotionAnalysis (version fijada): https://huggingface.co/datasets/mteb/EmotionAnalysis/tree/685471a409449f8f8c6337dabac334ecb762d4f0
- Tarea compartida BRIGHTER (SemEval 2025 Task 11): https://github.com/emotion-analysis-project/SemEval2025-Task11
