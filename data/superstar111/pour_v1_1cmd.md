# Superstar111/pour_v1_1cmd

## Resumen

`Superstar111/pour_v1_1cmd` es una política de visión-lenguaje-acción (VLA) basada en π0.5 y ajustada con el framework openpi de Physical Intelligence para una tarea robótica concreta: coger una cuchara, recoger garbanzos y verterlos en una olla. El modelo controla un brazo YAM Ultra 2 con una mano Sharpa Wave de 28 articulaciones y ejecuta las tres etapas en un único episodio de 47,9 s a partir de una sola instrucción en lenguaje natural: "pick up the spoon, scoop the beans and pour them into the pot".

El autor lo describe como un "estudiante" de un controlador generado por un agente de código (Codex, apodado "Astra"), no de vídeo humano ni de un planificador scriptado. El entrenamiento se realizó íntegramente en simulación con Isaac Lab (simulador dextool), sobre 300 episodios aceptados y 143.700 filas de observaciones a 10 Hz con tres vistas de cámara. No se ha probado en el robot real.

Su relevancia radica en que demuestra un pipeline completo de destilación de un controlador programático a una política VLA generalista con openpi, con métricas de éxito detalladas por etapa y un análisis de cobertura de layouts. El repositorio ocupa 12,4 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5, ajustada con openpi (config `pi05_maggie_2skill_hcw_nojit`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (episodios de 479 observaciones a 10 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de ejemplo en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,4 GB; pesos EMA del paso 9249) |

## Arquitectura y entrenamiento

El modelo es una política π0.5 (visión-lenguaje-acción) ajustada con openpi (commit `eca022d`) partiendo del checkpoint base π0.5, con semilla 43 y entrenada en una NVIDIA H200. La entrada son tres vistas de cámara (head, wrist y cam1) renderizadas a 284 x 160 en simulación, junto con la instrucción en lenguaje natural; la salida son acciones del brazo y de la mano de 28 articulaciones.

Los datos provienen de un controlador escrito por un agente Codex ("Astra"), en su versión tras 100 rollouts de ajuste, que superó 25 de 25 arranques reservados antes de la recolección. Se recolectaron 390 de 390 episodios aceptados (340 de 340 en arranques de entrenamiento); se usaron 300 episodios de entrenamiento (se excluyó el primero por semilla con un eslabón del robot sobre la bandeja) y 25 arranques de validación aparte. El pack `astra_sb_n300` contiene 300 segmentos y 143.700 filas. El entrenamiento siguió la regla de pases: 9250 pasos equivalen a 2,060 pases con batch 32, partiendo de la referencia de 6000 pasos sobre 93.600 filas (2,051 pases). Los pesos publicados son los EMA del paso 9249.

La escena se varió en el simulador dextool (commit `e90e6f5`): altura del lecho de garbanzos entre 4,5 y 6,0 capas, 12 a 36 garbanzos sueltos, colisiones entre eslabones del propio robot activadas, y desplazamientos independientes de hasta 20 mm y 5 grados para el reposacucharas, la bandeja y el quemador con la olla. La cuchara se giró hasta 20 grados y se deslizó hasta 10 mm sobre su reposo. Las poses de cámara, la iluminación, el arranque del brazo y la mesa no se variaron.

## Capacidades

- Control robótico de manipulación de tres etapas (pickup, scoop, pour) en un único episodio a partir de una sola instrucción en lenguaje natural.
- Política visión-lenguaje-acción: consume imágenes de tres cámaras (head, wrist, cam1) y texto, y emite acciones de brazo y mano.
- Ejecución con control de frecuencia de consulta: el servidor responde 10 filas por consulta y se pueden ejecutar 2, 5 o 7 filas por consulta.
- Manipulación con mano articulada de 28 articulaciones (Sharpa Wave) con agarre de potencia cerrado sobre el mango de la cuchara.
- Generalización a variaciones de layout: posición y orientación de cuchara, bandeja y olla, y altura del lecho de garbanzos.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling ni agentes multi-paso fuera del dominio robótico.

## Casos de uso

- Investigación en destilación de controladores a políticas VLA: el modelo sirve como referencia reproducible de cómo convertir un controlador programático (generado por un agente de código) en una política π0.5 entrenada con openpi, con métricas de éxito por etapa y análisis de cobertura de layouts.
- Evaluación de pipelines openpi en simulación: permite validar configuraciones como `pi05_maggie_2skill_hcw_nojit` y estudiar el efecto del número de filas ejecutadas por consulta (2, 5 o 7) sobre la tasa de éxito, que varía de 17/50 a 38/50 en los 25 arranques de validación.
- Benchmark de manipulación de precisión con mano articulada: la regla de éxito exige agarre cerrado en al menos el 80 % de los fotogramas sostenidos, 5 a 20 mm libres en el extremo del mango, 30 mm sobre la mesa y sin solapamientos entre eslabones no vecinos superiores a 1,0 mm, lo que lo hace útil para medir control fino de manos de 28 articulaciones.
- Estudio de robustez a variaciones de escena: el análisis de cobertura por bins (distancia del mango a la pared de la bandeja, giro de la cuchara, altura del lecho) permite evaluar la generalización a layouts concretos antes de desplegar.
- Punto de partida para ajuste fino en un robot real: el autor indica que no se ha ejecutado en el robot físico, por lo que el modelo puede servir como inicialización para validación en banco con supervisión humana y parada de emergencia.
- Docencia y divulgación sobre VLA: ilustra de forma concreta el ciclo completo de recolección en simulación, entrenamiento con openpi, evaluación por reglas físicas y publicación de pesos EMA.

## Benchmarks y rendimiento

Resultados en simulación sobre los 25 arranques de validación, 2 muestras cada uno, 479 pasos por episodio, con el servidor respondiendo 10 filas por consulta:

| Filas por consulta | Éxito completo | Cuchara cogida | Pickup y scoop | Solo scoop | Solo pour | Eslabones dentro del límite | Cuchara en mano al final | Garbanzos transportados (mediana) | En la olla (mediana) |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 17/50 | 27/50 | 18/50 | 27/50 | 25/50 | 50/50 | 27/50 | 6,5 | 1,5 |
| 5 | 31/50 | 38/50 | 31/50 | 38/50 | 38/50 | 50/50 | 38/50 | 17,5 | 17,5 |
| 7 | 38/50 | 45/50 | 38/50 | 44/50 | 44/50 | 50/50 | 45/50 | 23,0 | 23,0 |

La regla de éxito completa exige, a lo largo de todo el episodio, agarre de potencia cerrado sobre el mango en al menos el 80 % de los fotogramas sostenidos, 5 a 20 mm libres en el extremo del mango, mano a 30 mm o más sobre la mesa y a 10 mm o más del reposo al coger la cuchara, y ningún solapamiento superior a 1,0 mm entre eslabones no vecinos; al final del scoop (observación 329) al menos un garbanzo transportado y la cuchara en mano; al final del pour (observación 479) al menos un garbanzo en la olla y no en el cuenco de la cuchara durante el último segundo, con la cuchara en mano; y los límites físicos durante todo el episodio.

Cobertura de layouts en la recolección (episodios aceptados y libres de bandeja):

| Layout al inicio | Aceptados y libres de bandeja |
|---|---|
| Mango a menos de 40 mm de una pared de la bandeja | 11 de 12 (92 %) |
| Mango a 40–65 mm | 42 de 42 (100 %) |
| Mango a más de 65 mm | 286 de 286 (100 %) |
| Cuchara girada más de 10° en sentido horario | 91 de 92 (99 %) |
| Cuchara girada 0–10° en sentido horario | 69 de 69 (100 %) |
| Cuchara girada 0–10° en sentido antihorario | 93 de 93 (100 %) |
| Cuchara girada más de 10° en sentido antihorario | 86 de 86 (100 %) |
| Lecho de 4,5 a 5,0 capas | 97 de 98 (99 %) |
| Lecho de 5,0 a 5,5 capas | 134 de 134 (100 %) |
| Lecho de 5,5 a 6,0 capas | 108 de 108 (100 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Repositorio de pesos de 12,4 GB; el autor no especifica VRAM de inferencia ni cuantizaciones disponibles.
- Entrenamiento realizado en una NVIDIA H200; no se detalla el hardware mínimo de inferencia.
- No se indica si cabe en GPU de consumo (RTX 4090 u otras); dato no disponible.
- Opciones de despliegue: el modelo se sirve con openpi (servidor que responde 10 filas de acción por consulta, con ejecución configurable de 2, 5 o 7 filas por consulta). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conoce la frecuencia de control de 10 Hz y la duración del episodio (47,9 s, 479 observaciones).

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Superstar111/pour_v1_1cmd` | Política VLA π0.5 (openpi) | Simulación (Isaac Lab), 300 episodios | Pickup + scoop + pour con una sola instrucción | no disponible | Hugging Face (0 descargas) |
| `Superstar111/pour_v1` | Política VLA π0.5 (openpi) | Mismas demostraciones | Pickup + scoop + pour con una instrucción por etapa | no disponible | Hugging Face |
| π0.5 base (Physical Intelligence) | VLA generalista | Datos propios del autor original | Manipulación general | no disponible en la información | Referencia base del ajuste |

No se dispone de datos de parámetros, contexto ni licencia de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en simulación (Isaac Lab); no se ha ejecutado en el robot real.
- Montaje de la mano y articulación 6: entrenado con el montaje girado; no aplicar la conversión de la articulación 6 de los cinco checkpoints anteriores. En simulación la articulación 6 marca +7,9° en la postura de reposo con la palma hacia abajo y sin offset; si el robot real marca otro valor, esa diferencia es el offset. No verificado en el robot.
- Cámara de muñeca: su pose en entrenamiento es geométrica (según el asiento del montaje), no calibrada y no verificada en el robot.
- El autor recomienda ejecutarlo con una persona en la parada de emergencia.
- Dominio muy restringido: una sola tarea (coger cuchara, recoger garbanzos y verter en olla) con una sola instrucción; no se documenta generalización a otras tareas ni a otras instrucciones.
- Variabilidad limitada de escena: poses de cámara, iluminación, arranque del brazo y mesa no se variaron; solo se variaron posiciones y orientaciones de objetos y la altura del lecho.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sin descargas ni likes registrados en el momento de la consulta; sin validación externa conocida.
- Riesgo de alucinación y sesgos: no aplica en el sentido de generación de texto, pero la política puede producir acciones fuera de los límites físicos si el estado inicial difiere del dominio de entrenamiento; la regla de éxito incluye los límites físicos durante todo el episodio.
- Idiomas: no disponibles; la instrucción de ejemplo está en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pour_v1_1cmd
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Modelo gemelo `Superstar111/pour_v1`: no disponible como URL directa en la información; referenciado en la model card como `Superstar111/pour_v1`.
