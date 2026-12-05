# xkiwilabs/decisivelm-e4b-general

## Resumen

DecisiveLM E4B general head 0.1 (preview) es una cabeza de decisión de propósito general desarrollada por xkiwilabs sobre el modelo base google/gemma-4-E4B-it. No es un modelo de generación de texto: es un adaptador que convierte el backbone de Gemma 4 E4B en un clasificador que, dado un estado (texto, JSON o una foto con texto) y un conjunto de preguntas tipadas, devuelve una distribución de probabilidad sobre las opciones que el usuario proporciona en una sola pasada hacia delante, sin generar texto. Resuelve el problema de tomar decisiones repetitivas item a item con confianza calibrada, señalando qué respuestas conviene revisar humanamente.

El componente entrenado es pequeño: unos 17,4 millones de parámetros en el backbone (adaptadores LoRA en las capas de proyección y las filas de embedding de tres tokens reservados) más un scorer de 2,6 millones de parámetros. El resto de los pesos del backbone permanece congelado. Soporta tres tipos de pregunta: Choice (entre 2 y 255 opciones no ordenadas), Score (entre 2 y 10 niveles ordenados) y Noul (probabilidad de que una afirmación sea cierta).

Es relevante ahora porque propone un patrón distinto al prompting: en lugar de pedir al modelo que redacte una respuesta, se le pide que puntúe opciones de forma independiente y calibrada. La independencia está garantizada por diseño (añadir, quitar o reordenar preguntas u opciones no altera otras respuestas más de 0,03 en bf16), y la calibración se ajusta con temperaturas por tipo de pregunta. Es una versión preview que incumple tres criterios de su propia lista de release, declarados explícitamente por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decisión (LoRA + scorer) sobre backbone transformer Gemma 4 E4B |
| Parametros totales | 17,4M entrenados en el backbone + 2,6M en el scorer (backbone congelado) |
| Parametros activos | no disponible (el modelo base se describe como de unos 4B de parámetros efectivos) |
| Longitud de contexto | 8.192 tokens de entrada (estados más largos se recortan por cabeza y cola) |
| Tipos de cuantizacion | no disponible (se menciona bf16, 16 bits en coma flotante) |
| Idiomas soportados | en (inglés); evaluado en intenciones de diez idiomas no entrenados |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; librería decisivelm) |

## Arquitectura y entrenamiento

La cabeza se monta sobre google/gemma-4-E4B-it en la revisión `ee0ef6023621cff504d758262d4e04895a5af4a2`, que es requisito obligatorio. El entrenamiento añade adaptadores LoRA a las capas de proyección del backbone y entrena las filas de embedding de tres tokens reservados, además de un scorer de 2,6M de parámetros que produce las puntuaciones por opción o nivel. El resto de pesos del backbone no se reentrena.

Cada pregunta y cada opción se puntúan de forma independiente, lo que da la propiedad de invariancia frente a reordenaciones o cambios en el conjunto de preguntas. La calibración se implementa mediante temperaturas por tipo de pregunta y número de opciones (una temperatura divide las puntuaciones antes del softmax) más un sesgo para Noul, ajustados sobre preguntas etiquetadas por humanos del mix de entrenamiento. En tareas nuevas, el autor indica que la cabeza suele ser infraconfiada hasta calibrarla con unos 100 ítems etiquetados de la tarea, lo que lleva el error de calibración esperado a 0,05 o menos en todas las tareas de la suite de evaluación. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de mencionar HelpSteer2 y Measuring Hate Speech como conjuntos de su mix.

## Capacidades

- Clasificación zero-shot: responde preguntas sobre las que no fue entrenada, sin ejemplos, con distribución de probabilidad sobre opciones.
- Tres tipos de pregunta: Choice (2-255 opciones no ordenadas), Score (2-10 niveles ordenados) y Noul (probabilidad de veracidad de una afirmación).
- Entrada multimodal limitada: acepta texto, JSON o una foto con texto como estado de entrada.
- Independencia de preguntas y opciones: añadir, quitar o reordenar no altera otras respuestas más de 0,03 en bf16.
- Confianza calibrada orientada a revisión humana: indica qué respuestas conviene verificar.
- Procesamiento en una sola pasada hacia delante, sin generación de texto.
- Evaluada en intenciones en diez idiomas no entrenados (aunque la model card declara solo inglés como idioma soportado).
- No soporta tool calling, function calling ni razonamiento agéntico multi-paso: no es un modelo generativo.

## Casos de uso

- Triaje de contratos: dado un fragmento de cláusula y un conjunto de tipos de cláusula, la cabeza devuelve la probabilidad de cada tipo en una pasada, y la confianza señala las cláusulas que un revisor debe leer. El autor la evaluó en tipos de cláusula no vistos.
- Moderación de contenido con escalas ordenadas: usando preguntas Score (por ejemplo, de "nada respetuoso" a "muy respetuoso") se obtiene un nivel esperado por ítem; requiere calibración de tarea en escalas sociales de dos lados, donde la versión preview es más débil.
- Comparación de respuestas de chatbot: con una pregunta Choice entre dos o más respuestas candidatas, se obtiene la preferencia con probabilidad calibrada, útil para pipelines de evaluación automática de calidad.
- Clasificación de intenciones multilingüe: con preguntas Choice sobre intenciones, la cabeza respondió en diez idiomas no entrenados sin ser significativamente menos precisa que el modelo base con prompting.
- Enrutamiento de tickets o solicitudes: clasificar cada ítem en categorías predefinidas y usar la confianza para derivar solo los casos dudosos a un humano, reduciendo el volumen de revisión manual.
- Extracción de decisiones sobre estados JSON: dado un estado estructurado y preguntas tipadas sobre él, responder todas en una sola pasada, adecuado para sistemas de reglas donde se necesita una decisión por campo.
- Etiquetado asistido con umbral de revisión: tras calibrar con unos 100 ítems propios, fijar un umbral de confianza por debajo del cual los ítems pasan a revisión humana.

## Benchmarks y rendimiento

La model card describe una suite de evaluación retenida con cinco tareas: tipos de cláusula contractual no vistos, comparaciones de respuestas de chatbot, valoraciones de discurso de odio (Measuring Hate Speech preguntada dos veces, como nueve Scores y como un Noul) e intenciones en diez idiomas no entrenados. El autor afirma que la cabeza nunca es significativamente menos precisa que el modelo base con prompting en las mismas preguntas y es más precisa en dos de las cinco tareas. Los únicos números concretos publicados son de calibración:

| Metrica | DecisiveLM E4B general 0.1 | Modelo base con prompting |
|---|---|---|
| Brier score en el survey de Measuring Hate Speech (menor es mejor) | 0,154 calibrado / 0,147 sin calibrar | 0,209 |
| Error de calibración en HelpSteer2 | 0,123 | 0,105 (fine-tune específico de tarea) |
| Error de calibración esperado tras calibración de tarea (~100 ítems) | <= 0,05 en todas las tareas de la suite | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo y no aplican.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo pesa 0,1 GB, pero requiere cargar el backbone Gemma 4 E4B completo (unos 4B de parámetros efectivos), lo que domina el consumo.
- GPU recomendadas: no especificadas por el autor; por el tamaño del backbone, cabría esperar GPU con suficiente memoria para un modelo de ~4B en bf16 (por ejemplo, A100, H100 o RTX 4090), aunque no se confirma.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 16-24 GB para el backbone en bf16, pero no confirmado en la documentación disponible.
- Opciones de despliegue: la librería propia `decisivelm` (Apache-2.0) con el código en github.com/xkiwilabs/decisive-lm; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El diseño implica una sola pasada hacia delante por conjunto de preguntas, sin generación autoregresiva, lo que en principio reduce la latencia frente a prompting generativo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DecisiveLM E4B general 0.1 | 17,4M + 2,6M entrenados sobre backbone ~4B | 8.192 tokens | Cabeza de decisión calibrada, sin generación | apache-2.0 | Hugging Face, preview |
| google/gemma-4-E4B-it (base con prompting) | ~4B efectivos | no disponible | Generación de texto con prompting | según Gemma | Hugging Face |
| DecisiveLM 26B head (mencionada por el autor) | no disponible | no disponible | Cabeza de decisión calibrada | no disponible | no disponible |

La comparación más directa que aporta el autor es contra el modelo base con prompting en las mismas preguntas, donde la cabeza iguala o supera la precisión y mejora la calibración en la mayoría de tareas. No se dispone de comparación con otras cabezas de clasificación calibradas.

## Limitaciones y advertencias

- Escalas sociales de dos lados no entrenadas: en escalas como "muy respetuoso … ni … muy irrespetuoso", la confianza sigue lo extremo del texto en lugar del acuerdo entre anotadores; en Measuring Hate Speech es peor guía de revisión que el modelo base con prompting. Es la limitación principal declarada.
- Calibración sí/no en ese survey: la calibración general empeora ligeramente el Brier score (0,154 frente a 0,147 sin calibrar), aunque sigue siendo mejor que el modelo base (0,209).
- Calibración en HelpSteer2: error de 0,123, ligeramente por encima del fine-tune específico (0,105), aunque precisión y readiness de revisión igualan a este.
- Infraconfianza zero-shot en tareas nuevas: es necesario calibrar con unos 100 ítems etiquetados propios antes de fijar un umbral de revisión.
- Idioma: la model card declara solo inglés; el rendimiento en otros idiomas se limita a la evaluación de intenciones en diez idiomas no entrenados.
- Contexto limitado a 8.192 tokens, con recorte por cabeza y cola en estados más largos, lo que puede perder información central.
- Es una preview que incumple tres criterios de release de su propia lista; no debe tratarse como versión estable para producción sin validación.
- Licencia apache-2.0 para la cabeza, pero el uso queda sujeto a los términos del modelo base Gemma 4 E4B, que deben revisarse por separado.
- Riesgo de alucinación: al no generar texto, el riesgo se traslada a clasificaciones erróneas con confianza alta en dominios fuera de su distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/xkiwilabs/decisivelm-e4b-general
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Código: https://github.com/xkiwilabs/decisive-lm
- Guía de documentación: https://github.com/xkiwilabs/decisive-lm/tree/main/docs/guide
- Quickstart: https://github.com/xkiwilabs/decisive-lm/blob/main/docs/guide/03-quickstart.md
- Calibración: https://github.com/xkiwilabs/decisive-lm/blob/main/docs/guide/10-calibration.md
- Criterios de release: https://github.com/xkiwilabs/decisive-lm/blob/main/docs/RELEASE.md
