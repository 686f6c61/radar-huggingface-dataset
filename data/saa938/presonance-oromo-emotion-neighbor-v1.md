# saa938/presonance-oromo-emotion-neighbor-v1

## Resumen

Presonance Oromo emotion reader v1 es un modelo de clasificación de emociones en texto en oromo (om) publicado por el usuario saa938 bajo licencia CC BY 4.0. Se distribuye con la librería `sentence-transformers` y se asocia a la tarea MTEB `emotion-classification` sobre el dataset `mteb/EmotionAnalysis`. No es un modelo generativo: es un lector de emociones que devuelve seis puntuaciones de emoción para un texto de entrada en oromo.

Técnicamente, el autor describe un enfoque híbrido que combina un clasificador a nivel de palabra y carácter con puntuaciones procedentes de textos etiquetados cercanos en oromo (vecinos). El paquete incluye los pesos ajustados y características dispersas con hashing del entrenamiento. El entrenamiento se realizó con 571 textos oficiales de entrenamiento y se evaluó sobre 1691 textos oficiales de test en diez sondas MTEB, obteniendo un 41,8569 % de exactitud en el conjunto completo de etiquetas.

Su relevancia es limitada pero específica: cubre una lengua de bajos recursos (oromo) para una tarea de clasificación emocional multietiqueta, con atribución explícita a las anotaciones del proyecto BRIGHTER (SemEval 2025 Task 11). El repositorio figura con 0 GB de tamaño y 0 descargas, lo que sugiere un artefacto experimental o de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador híbrido de palabra y carácter combinado con puntuaciones de vecinos etiquetados (no es un transformer generativo estándar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | oromo (om) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (el paquete incluye pesos ajustados y características dispersas con hashing; el repositorio figura con 0.0 GB) |

## Arquitectura y entrenamiento

El modelo se presenta como un "reader" de emociones que devuelve seis puntuaciones. Según la model card, combina un clasificador a nivel de palabra y de carácter con las puntuaciones de textos etiquetados cercanos en oromo; es decir, un componente de vecindad sobre el espacio de textos anotados que se fusiona con la salida del clasificador léxico/sub-léxico. El paquete incluye los pesos ajustados y las características dispersas con hashing empleadas durante el entrenamiento.

El entrenamiento utiliza datos específicos de la tarea: 571 textos oficiales de entrenamiento procedentes del dataset `mteb/EmotionAnalysis` (anotaciones del proyecto BRIGHTER, SemEval 2025 Task 11). La evaluación se realizó sobre 1691 textos oficiales de test a través de diez sondas MTEB. La métrica reportada es exactitud en el conjunto completo de etiquetas (cada predicción debe coincidir con el conjunto anotado de emociones), con un resultado de 41,8569 %. El autor indica que una auditoría del split encontró cero coincidencias normalizadas entre texto de entrenamiento y de test. No se detalla el uso de RLHF, DPO ni datos adicionales fuera del conjunto oficial.

## Capacidades

- Clasificación de emociones multietiqueta en oromo: devuelve seis puntuaciones de emoción por texto.
- Clasificación a nivel de palabra y de carácter, lo que permite manejar variantes morfológicas y errores ortográficos propios de una lengua de bajos recursos.
- Combinación con puntuaciones de textos etiquetados cercanos (componente de vecindad) para refinar la predicción.
- Soporte opcional del parámetro `language='gaz'` para variantes de oromo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe: únicamente oromo (om).

## Casos de uso

- Moderación y análisis de sentimiento en foros y redes en oromo: el modelo puntúa seis emociones sobre textos de usuario, lo que permite filtrar contenido hostil o detectar malestar en comunidades de habla oromo donde no existen clasificadores comerciales.
- Investigación en procesamiento de lenguas de bajos recursos: sirve como línea base reproducible para comparar enfoques léxicos, de vecindad y neuronales en la tarea de emoción en oromo, con métrica de exactitud de conjunto de etiquetas.
- Análisis de encuestas abiertas y comentarios ciudadanos: clasificación por lotes de respuestas textuales en oromo para agregar emociones predominantes en estudios sociales o de opinión pública.
- Monitorización de atención al cliente en oromo: etiquetado automático de quejas y mensajes para enrutar casos según la emoción detectada, siempre que se acepte la precisión limitada del modelo (41,86 % de exactitud exacta).
- Enriquecimiento de corpus para entrenamiento posterior: las seis puntuaciones pueden usarse como pseudoetiquetas o características adicionales en modelos más grandes de clasificación o generación en oromo.
- Evaluación comparativa en entornos MTEB: integración como tarea `emotion-classification` para medir el rendimiento de otros modelos en oromo dentro de pipelines de evaluación estandarizados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| MTEB EmotionAnalysis (oromo, 10 sondas, 1691 textos de test) | Exactitud de conjunto completo de etiquetas | 41,8569 % |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio figura con 0.0 GB y el modelo combina un clasificador léxico/sub-léxico con características dispersas con hashing, por lo que previsiblemente es muy ligero, pero no se publican cifras.
- GPU recomendadas: no disponible; por la naturaleza del modelo (clasificador disperso y vecindad) es probable que funcione en CPU, aunque no se confirma en la documentación.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño del repositorio (0.0 GB) sugiere que sí, pero no hay confirmación.
- Opciones de despliegue: la librería declarada es `sentence-transformers`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La model card no incluye comparativas con otras aproximaciones de clasificación de emociones en oromo ni con modelos multilingües de emoción.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saa938/presonance-oromo-emotion-neighbor-v1 | no disponible | no disponible | 41,8569 % exactitud de conjunto de etiquetas en MTEB EmotionAnalysis (oromo) | cc-by-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precisión limitada: 41,8569 % de exactitud en el conjunto completo de etiquetas implica que más de la mitad de las predicciones no coinciden exactamente con el conjunto anotado; no es adecuado para decisiones automatizadas de alto impacto.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento con solo 571 textos oficiales de entrenamiento limita la cobertura de dominios, registros y variantes dialectales del oromo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el componente de vecindad puede asignar emociones de textos cercanos que no correspondan al texto de entrada.
- Limitaciones de contexto e idioma: el modelo está restringido a oromo (om); no se documenta comportamiento en otras lenguas ni longitud máxima de texto de entrada.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio preservar la atribución a los autores de BRIGHTER y a saa938.
- Caveats para producción: el repositorio figura con 0 descargas y 0 likes, y el tamaño declarado es 0.0 GB, lo que sugiere un artefacto experimental; conviene verificar la integridad de los pesos antes de desplegarlo. El pipeline no está declarado en Hugging Face.
- La evaluación se basa en diez sondas MTEB sobre un único dataset; no hay validación externa ni pruebas en dominios distintos al de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saa938/presonance-oromo-emotion-neighbor-v1
- Dataset anotado (versión fijada): https://huggingface.co/datasets/mteb/EmotionAnalysis/tree/685471a409449f8f8c6337dabac334ecb762d4f0
- BRIGHTER shared task (SemEval 2025 Task 11): https://github.com/emotion-analysis-project/SemEval2025-Task11
