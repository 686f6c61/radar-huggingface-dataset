# xkiwilabs/decisivelm-e4b-general

## Resumen

DecisiveLM E4B general head 0.1 (preview) es una cabeza de decisión de propósito general desarrollada por xkiwilabs para el modelo base google/gemma-4-E4B-it. No es un modelo generativo al uso: es un adaptador LoRA de unos 20 millones de parámetros entrenados (17,4M en el backbone más un scorer de 2,6M) que, dado un estado de entrada (texto, JSON o una foto con texto) y un conjunto de preguntas tipadas, responde todas ellas en un único forward pass sin generar texto, devolviendo una distribución de probabilidad calibrada sobre las opciones suministradas.

El modelo resuelve un problema concreto: convertir un LLM en un clasificador de decisiones con confianza calibrada que indique qué respuestas conviene revisar humanamente. Soporta tres tipos de pregunta: Choice (entre 2 y 255 opciones no ordenadas), Score (entre 2 y 10 niveles ordenados) y Noul (probabilidad de que una afirmación sea cierta). El contexto de entrada llega hasta 8.192 tokens y cada pregunta y opción se puntúa de forma independiente, de modo que añadir, quitar o reordenar preguntas no altera las demás respuestas.

Es relevante porque propone una alternativa a la generación de texto para tareas de clasificación y evaluación, con calibración explícita y una arquitectura que permite revisar umbrales de confianza. Se publica como preview con limitaciones declaradas por el propio autor, y está pensado para tareas donde la mayoría de los ítems son fáciles y unos pocos requieren una segunda mirada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre google/gemma-4-E4B-it (backbone congelado) más red scorer |
| Parametros totales | 17,4M entrenados en el backbone (adaptadores LoRA y embeddings de tres tokens de consulta) + scorer de 2,6M; el resto de pesos del backbone están congelados |
| Parametros activos | No aplica (no es MoE); el modelo base tiene aproximadamente 4B de parámetros efectivos |
| Longitud de contexto | Hasta 8.192 tokens (estados más largos se recortan por cabeza y cola) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en); evaluado también en intenciones de diez idiomas no vistos durante el entrenamiento |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repo de 0,1 GB; librería decisivelm) |

## Arquitectura y entrenamiento

La cabeza se construye sobre google/gemma-4-E4B-it (revisión `ee0ef6023621cff504d758262d4e04895a5af4a2`), un modelo pequeño de unos 4B de parámetros efectivos. El entrenamiento solo afecta a 17,4M de parámetros dentro del backbone —adaptadores LoRA añadidos a sus capas de proyección y las filas de embedding de tres tokens de consulta reservados— más un scorer de 2,6M de parámetros. El resto de los pesos del backbone permanece congelado.

El mecanismo de decisión es de un solo forward pass: el modelo no genera texto, sino que puntúa cada pregunta y cada opción de forma independiente, produciendo una probabilidad por opción o nivel, la opción elegida o el nivel esperado, y una medida de confianza. La calibración se implementa mediante temperaturas por tipo de pregunta y número de opciones (una temperatura divide las puntuaciones antes del softmax) más un sesgo para las preguntas Noul, ajustados sobre preguntas etiquetadas por humanos del mix de entrenamiento. En tareas nuevas, el autor recomienda calibrar con unos 100 ítems etiquetados propios. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Respuesta a preguntas tipadas: Choice (2 a 255 opciones no ordenadas), Score (2 a 10 niveles ordenados) y Noul (probabilidad de que una afirmación sea cierta).
- Entrada multimodal limitada: texto, JSON o una foto con texto, hasta 8.192 tokens.
- Independencia entre preguntas y opciones: añadir, quitar o reordenar preguntas no cambia las respuestas de las demás (en la cabeza publicada, ningún cambio mueve una probabilidad más de 0,03 en bf16).
- Clasificación zero-shot de preguntas no vistas durante el entrenamiento, sin ejemplos.
- Calibración de confianza por tipo de pregunta y número de opciones, pensada para señalar qué respuestas debe revisar una persona.
- Evaluación en intenciones de diez idiomas no vistos en entrenamiento.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso en el sentido habitual de un LLM.

## Casos de uso

- Revisión de contratos: el modelo puede clasificar cláusulas por tipo con preguntas Choice sobre el texto del contrato, y la confianza calibrada permite derivar a revisión humana solo las cláusulas con baja certeza. El autor lo evaluó en tipos de cláusula no vistos durante el entrenamiento.
- Comparación de respuestas de chatbots: dado un par de respuestas y una pregunta Score, el modelo puntúa cuál es mejor en un solo forward pass, útil para pipelines de evaluación de calidad.
- Moderación de contenido: clasificación de discurso de odio con escalas Score (por ejemplo, los nueve Scores de Measuring Hate Speech) y Noul para afirmaciones binarias, con umbrales de revisión ajustados tras calibrar con unos 100 ítems propios.
- Enrutamiento de intenciones multilingüe: detección de intención en diez idiomas no vistos en entrenamiento mediante preguntas Choice, adecuado para sistemas de atención al cliente que necesitan clasificar consultas antes de asignarlas a un flujo.
- Evaluación de calidad de respuestas (HelpSteer2): puntuación de respuestas generadas por otros modelos con preguntas Score, para construir datasets de preferencias o filtrar salidas antes de publicarlas.
- Clasificación de ítems con estado JSON: el modelo acepta estados JSON de hasta 8.192 tokens, lo que permite clasificar registros estructurados (por ejemplo, tickets o formularios) con preguntas tipadas sin convertir todo a texto libre.
- Filtrado previo en pipelines de anotación: al responder todas las preguntas en un solo forward pass y señalar la confianza, reduce el trabajo de anotadores humanos a los ítems dudosos.

## Benchmarks y rendimiento

El autor declara que, en la suite de evaluación retenida (tipos de cláusula de contrato no vistos, comparaciones de respuestas de chatbot, valoraciones de discurso de odio e intenciones en diez idiomas no entrenados), la cabeza nunca es significativamente menos precisa que el modelo base con las mismas preguntas en el prompt, y es más precisa en dos de las cinco tareas. No se publican cifras concretas de accuracy por tarea en la información disponible.

Datos de calibración mencionados en la model card:

| Medida | Resultado |
|---|---|
| Brier score en ítems de encuesta de Measuring Hate Speech (calibración general) | 0,154 (frente a 0,147 sin calibrar y 0,209 del modelo base con prompt) |
| Error de calibración en HelpSteer2 | 0,123 (frente a 0,105 del fine-tune específico de tarea) |
| Error de calibración esperado tras calibrar con ~100 ítems etiquetados | 0,05 o menos en todas las tareas de la suite retenida |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene unos 4B de parámetros efectivos y la cabeza añade unos 20M de parámetros entrenados, por lo que el requisito dominante es el del backbone.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería decisivelm (código en github.com/xkiwilabs/decisive-lm, Apache-2.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El diseño responde todas las preguntas en un único forward pass sin generación de texto, lo que reduce el coste frente a la generación autoregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DecisiveLM E4B general head 0.1 | ~20M entrenados sobre Gemma 4 E4B (~4B efectivos) | 8.192 tokens | Clasificación y decisión con confianza calibrada, sin generación | Apache-2.0 | Hugging Face y GitHub |
| google/gemma-4-E4B-it (base con prompt) | ~4B efectivos | No disponible | Generación de texto con preguntas en el prompt | No disponible en la información | Hugging Face |
| DecisiveLM 26B head | No disponible | No disponible | Cabeza de decisión sobre un backbone mayor | No disponible | Mencionada en la model card |

El autor compara la cabeza con el modelo base prompting en la suite retenida: precisión nunca significativamente inferior y superior en dos de cinco tareas; en escalas sociales de doble lado no entrenadas, la confianza de la cabeza es peor guía que la del modelo base con prompt. No se dispone de comparativas con otros clasificadores calibrados.

## Limitaciones y advertencias

- Escalas sociales de doble lado no entrenadas: en escalas como "muy respetuoso … neutral … muy irrespetuoso", la confianza sigue la extremidad del texto en lugar del acuerdo entre anotadores; en los ítems de encuesta de Measuring Hate Speech es peor guía que el modelo base con prompt. Es la limitación principal declarada. Mitigación recomendada: calibración por tarea (escala y offset por nivel ajustados con unos 100 ítems propios) o fine-tuning.
- Calibración sí/no en esa encuesta: la calibración general empeora ligeramente el Brier score (0,154 frente a 0,147 sin calibrar), aunque sigue siendo mejor que el modelo base con prompt (0,209).
- Calibración en HelpSteer2: error de calibración de 0,123, ligeramente por encima del fine-tune específico (0,105).
- Infraconfianza zero-shot: en tareas nuevas la cabeza suele ser infraconfiada; hay que calibrar antes de fijar un umbral de revisión.
- Estado preview: falla tres criterios de release declarados por el autor (contados por tarea; cuatro si se cuentan por medida), publicados junto al modelo.
- Idiomas: solo inglés declarado; la evaluación multilingüe se limita a intenciones en diez idiomas no entrenados.
- Contexto: estados de más de 8.192 tokens se recortan por cabeza y cola, con la pérdida de información que ello implica.
- Licencia: Apache-2.0 para la cabeza; el uso comercial depende también de la licencia del modelo base google/gemma-4-E4B-it, que no se detalla en la información disponible.
- No es un modelo generativo: no sirve para generación de texto, tool calling ni agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/xkiwilabs/decisivelm-e4b-general
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Código: https://github.com/xkiwilabs/decisive-lm
- Guía de documentación: https://github.com/xkiwilabs/decisive-lm/tree/main/docs/guide
- Quickstart: https://github.com/xkiwilabs/decisive-lm/blob/main/docs/guide/03-quickstart.md
- Guía de calibración: https://github.com/xkiwilabs/decisive-lm/blob/main/docs/guide/10-calibration.md
- Criterios de release: https://github.com/xkiwilabs/decisive-lm/blob/main/docs/RELEASE.md
