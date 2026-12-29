# Xodark/inkling-2-mini-trained-probe

## Resumen

El modelo `Xodark/inkling-2-mini-trained-probe` no es un modelo de lenguaje generativo al uso, sino un conjunto de pesos de una sonda de interpretabilidad (probe) de bajo rango entrenada sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Forma parte de una entrada al Looped Lens Challenge y su funcion es mejorar la lectura de estados internos de un transformer con capas repetidas (looped transformer), donde el modelo base ejecuta las capas 6 a 17 tres veces, lo que produce 48 visitas de capa.

La sonda aprende, para nueve visitas concretas (24, 34, 35, 36, 43, 44, 45, 46 y 47), una correccion de bajo rango sobre el estado en ejecucion `h` combinada con los estados `b_1..b_4` reservados por bloques anteriores, y decodifica el resultado con el `lm_head` del modelo base tras normalizarlo. El objetivo es extraer de forma mas fiable informacion latente que la que ofrece un logit lens clasico, especialmente en tareas de recuperacion de palabras ocultas.

Es relevante porque ilustra una linea de trabajo activa en interpretabilidad mecanicista: sondas entrenadas y ligeras (float16, bajo rango de 32 dimensiones) que no modifican el modelo base y que permiten auditar que representa internamente un transformer con peso compartido entre capas. Su repo ocupa 0.0 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de bajo rango sobre transformer con capas repetidas (looped transformer); el modelo base reutiliza las capas 6 a 17 tres veces (48 visitas) |
| Parametros totales | No disponible (la sonda contiene, por visita, `A` de 4, `U` de 11520 x 32 y `V` de 2304 x 32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; todos los tensores de la sonda estan en float16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Tensores float16 con claves `v{visita}.A`, `v{visita}.U`, `v{visita}.V` (formato de fichero no especificado; el repo pesa 0.0 GB) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer con reutilizacion de bloques: las capas 6 a 17 se ejecutan tres veces, lo que genera 48 visitas de capa. La sonda actua en la visita `v` tomando el estado en ejecucion `h` y los estados `b_1..b_4` apartados por bloques previos (rellenos con ceros cuando no existen), escala cada uno a raiz cuadrada media unitaria y decodifica mediante `lm_head(norm(h + sum_i A_i b_i + V (U^T [h, b_1, .., b_4])))`. Las visitas cubiertas son 24, 34, 35, 36, 43, 44, 45, 46 y 47, con `A` de dimension 4, `U` de 11520 x 32 y `V` de 2304 x 32 por visita.

El entrenamiento uso aproximadamente 4.800 preguntas y textos breves, cada uno con una palabra oculta que el lector debe deducir: escenas, finales de frase, preguntas directas y de dos pasos, palabras mal escritas y sumas pequenas. La mayoria fueron redactadas por un modelo de lenguaje para este proposito. La funcion de perdida es entropia cruzada sobre la palabra oculta en el ultimo token, con una penalizacion sobre el tamano de la edicion. Las palabras ocultas de los conjuntos de test se excluyeron del entrenamiento, salvo los digitos de las sumas, y no se uso ninguna pregunta de leaderboard.

## Capacidades

- Lectura de estados internos (logit lens mejorado) en un transformer con capas repetidas.
- Recuperacion de palabras ocultas en tareas de escenas, finales de frase, preguntas directas y de dos pasos, palabras mal escritas y sumas pequenas.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de tool calling, function calling ni capacidades de agente.
- No se declaran capacidades multilingues ni modalidades adicionales (vision, audio).
- La sonda se aplica en nueve visitas especificas de capa y requiere acceso a los estados internos del modelo base.

## Casos de uso

- Auditoria de representaciones en modelos con capas compartidas: aplicar la sonda en las visitas 24, 34, 35, 36, 43, 44, 45, 46 y 47 para inspeccionar que informacion latente esta disponible en cada reutilizacion de las capas 6 a 17.
- Investigacion en interpretabilidad mecanicista: comparar la sonda frente a un logit lens clasico sobre el mismo modelo base para medir la ganancia en recuperacion de informacion oculta.
- Evaluacion de tareas de palabras mal escritas: la sonda mejora de forma clara este subconjunto (84 aciertos frente a 65 del logit lens sobre 96 preguntas), por lo que es adecuada para estudiar como el modelo representa variantes ortograficas.
- Analisis de razonamiento de dos pasos: usar las visitas finales (43 a 47) para observar si el estado acumulado contiene la respuesta a preguntas encadenadas.
- Reproduccion de resultados de un challenge de interpretabilidad: cargar los tensores float16 y replicar la formula de decodificacion para validar los numeros publicados por el autor.
- Estudio de sesgos de lectura: medir hasta que punto la sonda "inserta" una palabra que el modelo no representa, como advertencia metodologica en pipelines de evaluacion interna.
- Base para sondas derivadas: reutilizar la formulacion de bajo rango (`U` de 32 dimensiones) como plantilla para entrenar sondas en otras visitas o en otros modelos con reutilizacion de capas.

## Benchmarks y rendimiento

Resultados en los conjuntos de test propios del autor (tasa de acierto, coincidencia exacta, un voto por visita, media de diez conjuntos pequenos con 719 preguntas en total):

| Lens | Media | Palabras mal escritas (96) | Media sin palabras mal escritas |
|---|---|---|---|
| Logit lens | 0.581 | 65 aciertos | 0.571 |
| Esta sonda | 0.613 | 84 aciertos | 0.584 |

La mayor parte de la ganancia se concentra en palabras mal escritas; en el resto de conjuntos la diferencia esta dentro del ruido. El autor advierte de que estos conjuntos se usaron para decidir los siguientes pasos, por lo que la media puede ser ligeramente optimista. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la sonda: no disponible de forma exacta; el repo ocupa 0.0 GB y los tensores son float16, con `U` de 11520 x 32 y `V` de 2304 x 32 por visita en nueve visitas, lo que supone un volumen de pesos muy reducido.
- La sonda no puede ejecutarse de forma aislada: requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` y exponer sus estados internos, por lo que el requisito real de VRAM lo marca el modelo base (no disponible).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; al requerir estados internos por visita, no encaja en servidores de inferencia estandar como vLLM, llama.cpp, Ollama o TGI sin instrumentacion adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xodark/inkling-2-mini-trained-probe | Sonda de bajo rango (interpretabilidad) | No disponible | No disponible | 0.613 de media en test propio (719 preguntas) | MIT | Hugging Face, 0 descargas |
| Logit lens clasico sobre Inkling-2-Mini | Metodo sin entrenamiento | No aplica | No disponible | 0.581 de media en el mismo test | No aplica | Implementacion propia |
| thinkingmachines/Inkling-2-Mini | Modelo base (looped transformer) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de informacion sobre otras sondas entrenadas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La sonda puede colocar una palabra entrenada donde el modelo no la esta representando; segun el autor, una lectura es evidencia, no prueba, de lo que el modelo computa.
- La media de 0.613 puede estar ligeramente sesgada al alza porque los conjuntos de test se usaron para decidir los siguientes pasos del desarrollo.
- La ganancia frente al logit lens se limita practicamente a palabras mal escritas; en el resto de tareas la diferencia esta dentro del ruido.
- Solo cubre nueve visitas de capa (24, 34, 35, 36, 43, 44, 45, 46 y 47) de las 48 del modelo base.
- No es un modelo de proposito general: no genera texto, no soporta tool calling ni agentes, y no se declaran idiomas soportados.
- El entrenamiento se hizo con unos 4.800 ejemplos mayoritariamente generados por un modelo de lenguaje, lo que puede introducir sesgos de distribucion en las tareas evaluadas.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-29, por lo que no hay validacion externa de los resultados.
- La licencia MIT permite uso comercial, pero el uso queda condicionado por la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xodark/inkling-2-mini-trained-probe
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
