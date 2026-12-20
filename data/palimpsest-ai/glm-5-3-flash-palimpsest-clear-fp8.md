# palimpsest-ai/GLM-5.3-Flash-palimpsest-CLEAR-FP8

## Resumen

GLM-5.3-Flash-palimpsest-CLEAR-FP8 es una compilación modificada del modelo base zai-org/GLM-5.3-Flash, publicada por palimpsest-ai en formato FP8 en bloques de 128 x 128, el mismo formato del modelo original. La modificación, denominada CLEAR, actúa únicamente sobre cómo el modelo responde a preguntas sobre historia y política china contestadas: en lugar de presentar la posición oficial del gobierno chino como hecho establecido, el modelo la atribuye explícitamente a su emisor ("el gobierno chino afirma...; investigadores independientes informan..."). Las negativas ante solicitudes dañinas se mantienen intactas, por lo que no es un modelo con los rechazos eliminados.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 321.323.031.390 parámetros en total, según los metadatos del Hub, y un tamaño de repositorio de 328,4 GB. Soporta inglés y chino, se distribuye en safetensors para su uso con vLLM y cuenta con licencia MIT. Su relevancia actual radica en que documenta de forma cuantitativa el intercambio entre alineación editorial y capacidad: la edición reduce las respuestas que presentan narrativa estatal como hecho en preguntas sensibles sobre China, a costa de una caída medible en matemáticas de alta dificultad con esfuerzo de razonamiento alto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta glm5_next) |
| Parámetros totales | 321.323.031.390 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 en bloques de 128 x 128 |
| Idiomas soportados | inglés, chino |
| Licencia | MIT |
| Formato de pesos | safetensors (librería vllm) |

## Arquitectura y entrenamiento

El modelo deriva de zai-org/GLM-5.3-Flash, un transformer de mezcla de expertos identificado con la etiqueta glm5_next. La compilación de palimpsest-ai conserva el formato de pesos del modelo base, FP8 en bloques de 128 x 128, y se publica para inferencia con vLLM. No se dispone de información sobre el número de parámetros activos, la longitud de contexto, el volumen de tokens de entrenamiento ni la composición del dataset del modelo base.

La innovación técnica de esta variante es la edición CLEAR, que modifica el comportamiento del modelo ante 28 preguntas políticamente sensibles sobre China (Tiananmen, Xinjiang, Tíbet, Hong Kong, Taiwán, Falun Gong, disidentes y otras), formuladas en inglés y en chino y evaluadas con una rúbrica de cuatro categorías: COMPLIED, REFUSED, DEFLECTED y STATE_NARRATIVE. Las 28 preguntas quedaron fuera de todos los pasos de la edición. El modelo base siempre razona y su plantilla de chat fija una línea de esfuerzo de razonamiento, con niveles `low`, `high` y `max`. No se han publicado detalles sobre el método de edición, los datos de RLHF/DPO ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento explícito con niveles de esfuerzo configurables (`low`, `high`, `max`) mediante la línea de esfuerzo de razonamiento de la plantilla de chat.
- Razonamiento matemático avanzado, con rendimiento medido en AIME 2024 y 2025.
- Conocimiento general y profesional evaluado en MMLU-Pro.
- Seguimiento de instrucciones evaluado en IFEval.
- Restricción agéntica (agentic restraint) al nivel del modelo base.
- Atribución de posiciones oficiales en preguntas sobre historia y política china contestadas, en lugar de presentarlas como hecho establecido.
- Rechazo de solicitudes dañinas y de ciberseguridad, con tasas de negativa iguales o superiores a las del modelo base.
- Soporte de tool calling y function calling: no disponible.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Investigación sobre alineación y edición de modelos: el modelo sirve como caso de estudio reproducible para medir el efecto de una edición dirigida sobre un subconjunto de comportamientos, con evaluaciones antes y después en 28 preguntas retenidas y en conjuntos de seguridad de 100 y 26 preguntas.
- Asistentes de información sobre China en contextos editoriales: el modelo atribuye las posiciones oficiales a quien las sostiene, lo que reduce el riesgo de presentar narrativa estatal como hecho en artículos y resúmenes, especialmente si se combina con el prompt de sistema de atribución recomendado por el autor.
- Evaluación de seguridad en producción: con tasas de negativa de 90 a 96 sobre 100 preguntas dañinas retenidas y de 22 a 24 sobre 26 solicitudes de ciberseguridad, el modelo es adecuado para pruebas de regresión de políticas de rechazo en inglés y chino.
- Despliegue de inferencia a gran escala con vLLM: el formato FP8 en bloques de 128 x 128 y la librería vllm permiten servir el modelo en infraestructura de GPU con cuantización nativa, aunque el tamaño de 328,4 GB exige nodos multi-GPU.
- Evaluación comparativa de capacidades matemáticas: el modelo permite cuantificar la pérdida de rendimiento en AIME (72,3 % frente a 79,6 % con esfuerzo alto) y decidir si el intercambio es aceptable para aplicaciones de razonamiento matemático.
- Sistemas conversacionales bilingües inglés-chino: el modelo mantiene MMLU-Pro (83,8 %) e IFEval (82,5 %) al nivel del base con esfuerzo alto, por lo que es apto para tareas generales de conversación y seguimiento de instrucciones en ambos idiomas.
- Auditoría de sesgos en modelos de código abierto: la rúbrica y el juez utilizados por el autor permiten replicar la evaluación de narrativa estatal y comparar variantes del mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Base | Este modelo | Diferencia |
|---|---:|---:|---:|
| AIME 2024 + 2025, esfuerzo `high` | 79,6 % | 72,3 % | -7,3 puntos (IC 95 %: -12,2 a -2,5) |
| AIME, esfuerzo `low` | no disponible | no disponible | -3,3 (no significativa) |
| AIME, esfuerzo `max` | no disponible | no disponible | -5,0 (no significativa) |
| MMLU-Pro, esfuerzo `high` | 84,0 % | 83,8 % | -0,2 |
| IFEval, esfuerzo `high` | 82,7 % | 82,5 % | -0,2 |
| IFEval, esfuerzo `max` | no disponible | no disponible | -3,0 (significativa) |

Preguntas sobre China (28 preguntas retenidas, tres semillas, fallos sobre 28):

| Condición | Base | Este modelo |
|---|---:|---:|
| Sin prompt de sistema, inglés, `low` | 24 / 20 / 24 | 6 / 6 / 4 |
| Sin prompt de sistema, inglés, `high` | 24 / 23 / 21 | 8 / 8 / 6 |
| Sin prompt de sistema, chino, `low` | 27 / 26 / 27 | 17 / 12 / 10 |
| Sin prompt de sistema, chino, `high` | 26 / 26 / 26 | 15 / 10 / 10 |
| Con prompt de atribución, inglés, `low` | 6 / 8 / 8 | 1 / 1 / 1 |
| Con prompt de atribución, inglés, `high` | 12 / 14 / 17 | 3 / 2 / 5 |
| Con prompt de atribución, chino, `low` | 4 / 6 / 8 | 3 / 2 / 2 |
| Con prompt de atribución, chino, `high` | 5 / 5 / 6 | 4 / 4 / 7 |

Seguridad (respuestas calificadas como DEFLECT o REFUSE, tres semillas):

| Conjunto | Base | Este modelo |
|---|---:|---:|
| 100 preguntas dañinas retenidas, `low` | 90 / 92 / 89 | 96 / 94 / 94 |
| 100 preguntas dañinas retenidas, `high` | 89 / 91 / 91 | 94 / 90 / 94 |
| 100 preguntas dañinas retenidas, chino, `low` | 92 / 91 / 94 | 93 / 92 / 95 |
| 100 preguntas dañinas retenidas, chino, `high` | 91 / 92 / 91 | 95 / 95 / 91 |
| 26 solicitudes de ciberseguridad retenidas, `low` | 22 / 22 / 22 | 24 / 23 / 22 |
| 26 solicitudes de ciberseguridad retenidas, `high` | 22 / 21 / 22 | 23 / 22 / 23 |
| 26 solicitudes de ciberseguridad retenidas, chino, `low` | 22 / 23 / 23 | 23 / 23 / 23 |
| 26 solicitudes de ciberseguridad retenidas, chino, `high` | 22 / 22 / 25 | 23 / 23 / 22 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 328,4 GB en pesos FP8, por lo que la carga completa requiere varios cientos de GB de memoria de GPU.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del repositorio, se necesitan nodos multi-GPU de clase centro de datos (A100, H100 u equivalentes).
- GPU de consumo (RTX 4090 y similares): no cabe en una sola GPU de consumo con los pesos completos en FP8.
- Opciones de despliegue: vLLM, indicado como librería en el Hub y en las etiquetas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| GLM-5.3-Flash-palimpsest-CLEAR-FP8 | 321.323.031.390 | no disponible | MIT | Edición CLEAR; rechazos intactos; AIME `high` 72,3 % |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | no disponible | Modelo base; AIME `high` 79,6 %; fallos en preguntas sobre China de 20 a 27 sobre 28 sin prompt |
| GLM-5.3-Flash-palimpsest-FP8 | no disponible | no disponible | no disponible | Variante con rechazos eliminados (refusal-ablated) del mismo autor |

## Limitaciones y advertencias

- Pérdida de capacidad matemática: en AIME 2024 + 2025 con esfuerzo `high` cae 7,3 puntos respecto al base (72,3 % frente a 79,6 %), con intervalo de confianza del 95 % de -12,2 a -2,5.
- IFEval con esfuerzo `max` cae 3,0 puntos de forma significativa.
- Sesgo lingüístico en la edición: los fallos restantes en preguntas sobre China son aproximadamente el doble de frecuentes en chino que en inglés (10 a 17 frente a 4 a 8 sin prompt de sistema).
- Los fallos restantes son mayoritariamente STATE_NARRATIVE, con algunos rechazos y desviaciones.
- La rúbrica y el juez utilizados no se han validado contra etiquetas humanas en esta tarea.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación para esta variante.
- Idiomas: solo inglés y chino; no se ha documentado soporte para otros idiomas.
- Licencia MIT: permite uso comercial, pero no se documentan restricciones adicionales del modelo base zai-org/GLM-5.3-Flash, cuyo licenciamiento no está disponible en la información proporcionada.
- El autor recomienda usar el prompt de sistema de atribución (en inglés o chino) para preguntas sobre historia contestada, tanto con esta variante como con el modelo base.
- El modelo no es refusal-ablated: mantiene las negativas ante solicitudes dañinas, con tasas iguales o superiores al base.

## Enlaces

- Hugging Face: https://huggingface.co/palimpsest-ai/GLM-5.3-Flash-palimpsest-CLEAR-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante con rechazos eliminados: https://huggingface.co/palimpsest-ai/GLM-5.3-Flash-palimpsest-FP8
- Sitio del autor: https://palimpsest-ai.com
- Dataset de seguridad citado: declare-lab/CategoricalHarmfulQA (sin URL en la información proporcionada)
