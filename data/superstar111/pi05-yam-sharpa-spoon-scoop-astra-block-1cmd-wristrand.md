# Superstar111/pi05-yam-sharpa-spoon-scoop-astra-block-1cmd-wristrand

## Resumen

Este repositorio contiene una política vision-language-action (VLA) basada en π0.5, un modelo de openpi para control robótico de manipulación. Lo publica el usuario Superstar111 como variante de su checkpoint anterior `b1_v0`, del que reutiliza la receta de entrenamiento, las 300 episodios del profesor, la configuración y la semilla. El único cambio es que en 239 de los 300 episodios se aleatorizó el fondo de la cámara de muñeca, sustituyendo el color oscuro uniforme por una habitación sintética con paredes, suelo, techo y objetos estáticos fuera del área de trabajo.

El modelo ejecuta una única instrucción para todo el episodio: "pick up the spoon and scoop the beans" (coger la cuchara y servir las alubias), sobre un montaje YAM Ultra 2 con mano Sharpa Wave. Está entrenado exclusivamente en simulación (Isaac Lab) y no se ha probado en el robot real. El objetivo declarado es evaluar si la aleatorización del fondo de la cámara de muñeca mejora la robustez, y el resultado reportado es que no aporta mejora medible frente a `b1_v0`.

El interés del checkpoint es metodológico más que de rendimiento: documenta con detalle un experimento controlado de aleatorización visual en políticas VLA y expone limitaciones serias del simulador (autocolisión de eslabones de la mano) que condicionan su transferencia al hardware real. El repositorio ocupa 12,5 GB y no declara licencia ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action π0.5 (openpi), config `pi05_maggie_2skill_hcw_nojit` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,5 GB; pesos EMA del paso 5999) |

## Arquitectura y entrenamiento

Se trata de una política π0.5 del ecosistema openpi (commit d197906), configurada con `pi05_maggie_2skill_hcw_nojit`. El modelo parte de las 300 episodios de entrenamiento de `b1_v0`, generados por un controlador escrito por un agente de código y filtrados para que cada episodio cumpla la regla de agarre. En esta variante se re-renderizó la vista de muñeca de 239 episodios con un fondo aleatorizado: una habitación con paredes, suelo y techo texturizados a distancias dibujadas, algunos paneles de luz y una media de 2,85 objetos estáticos por episodio fuera del área de trabajo. La habitación es fija en el mundo durante todo el episodio, de modo que la cámara de muñeca captura su paralaje al moverse. El resto de arrays de los ficheros de entrenamiento es byte-idéntico a `b1_v0`.

El entrenamiento usó el pack `astra_c3_n300` (93.600 filas), con estadísticas de normalización idénticas a las de `b1_v0`, 6000 pasos, semilla 43 y una GPU H200 (frente a la RTX PRO 6000 de `b1_v0`). Los pesos publicados son los pesos EMA del paso 5999. No se documenta número de tokens de entrenamiento, composición del dataset lingüístico ni uso de RLHF o DPO; el aprendizaje es por imitación a partir de demostraciones del profesor.

## Capacidades

- Control robótico de manipulación de una sola tarea: coger una cuchara y servir alubias, con una única instrucción en lenguaje natural para todo el episodio.
- Política vision-language-action: combina observaciones visuales (vistas de cabeza, lateral y muñeca) con la instrucción textual para producir acciones.
- Ejecución de trayectorias multi-paso en bucle cerrado, con re-planificación por consulta (el número de filas ejecutadas por consulta es un parámetro de despliegue: 2, 5 o 7).
- Generalización limitada a variaciones de posición y orientación de la escena: el repositorio y la bandeja se desplazan hasta 20 mm y giran hasta 5 grados por episodio, y la cuchara cambia de lugar y ángulo sobre el reposacucharas.
- Robustez evaluada frente a fondos de muñeca aleatorizados, incluidos fondos no vistos en entrenamiento (texturas, fotos y tipos de objeto de un pool reservado).
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, matemáticas, código, audio ni visión general más allá del uso como entrada de política.

## Casos de uso

- Investigación en aleatorización visual para VLA: sirve como punto de comparación controlado frente a `b1_v0` para medir si el dominio aleatorizado del fondo de muñeca mejora la robustez; el resultado publicado es negativo, lo que lo convierte en una referencia útil para diseñar experimentos de aumento de datos.
- Replicación de experimentos de openpi: al compartir configuración (`pi05_maggie_2skill_hcw_nojit`), pack de datos y semilla con `b1_v0`, permite reproducir el pipeline de entrenamiento en una H200 en 6000 pasos y aislar el efecto de una sola variable.
- Banco de pruebas de evaluación de agarre: el evaluador del profesor puntúa éxito, cuchara en la mano al final, agarre de potencia cerrado, holgura del extremo del mango y altura sobre la mesa; útil para validar métricas de manipulación antes de pasar al robot.
- Estudio de transferencia sim-a-real: documenta offsets de montaje de mano, postura de la articulación 6 y calibración de la cámara de muñeca, lo que permite planificar la puesta a punto en el montaje YAM Ultra 2 con mano Sharpa Wave.
- Análisis de fallos por autocolisión: el registro de solapamientos de eslabones (7,7 a 9,0 mm en el 76-79 % de los fotogramas) sirve para estudiar cómo los agarres que dependen de colisiones no modeladas fallan en hardware real.
- Docencia y divulgación sobre VLA: el nivel de detalle de la model card (escena, regla de agarre, métricas, limitaciones) lo hace útil como caso de estudio de buenas prácticas de documentación en robótica open source.

## Benchmarks y rendimiento

Resultados en simulación sobre 25 escenas de validación, 2 muestras cada una, 329 pasos (32,9 s), evaluados por el evaluador del profesor. Éxito = al menos 1 alubia transportada, cuchara en la mano al final, dentro de los límites físicos y con las condiciones de agarre (agarre de potencia cerrado en al menos el 80 % de los fotogramas sostenidos, 5-20 mm de holgura en el extremo del mango, mano al menos 30 mm sobre la mesa y al menos 10 mm del reposacucharas). "Solo servir" elimina las condiciones de agarre. Un recuento inferior a 50 indica episodios no terminados al escribirse la card.

| Modelo | Fondo de muñeca | Filas por consulta | Éxito | Solo servir | Cuchara en mano al final | Agarre de potencia cerrado |
|---|---|---|---|---|---|---|
| Este modelo | normal | 2 | 1/50 | 4/50 | 13/50 | 13/50 |
| Este modelo | normal | 5 | 16/50 | 27/50 | 44/50 | 41/50 |
| Este modelo | normal | 7 | 23/50 | 36/50 | 45/50 | 47/50 |
| Este modelo | aleatorio no visto | 2 | 1/50 | 5/50 | 14/50 | 16/50 |
| Este modelo | aleatorio no visto | 5 | 14/50 | 25/50 | 37/50 | 43/50 |
| Este modelo | aleatorio no visto | 7 | 11/50 | 28/50 | 41/50 | 45/50 |
| b1_v0 | normal | 2 | 1/50 | 7/50 | 16/50 | 7/5 (dato truncado en la card) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo es una política robótica y no un modelo de lenguaje general.

## Requisitos de hardware

- Entrenamiento documentado: una GPU H200 para 6000 pasos con el pack `astra_c3_n300` (93.600 filas). `b1_v0` se entrenó en una RTX PRO 6000.
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,5 GB, lo que da una cota inferior orientativa del peso de los checkpoints, pero no se especifica el tamaño del modelo ni la cuantización.
- GPU recomendadas: no disponible. No se documentan requisitos de inferencia ni latencias.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible; el ecosistema de referencia es openpi (commit d197906), pero la card no detalla runners, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La evaluación simulada cubre 329 pasos en 32,9 s, pero no se desglosa el coste por consulta ni el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (simulación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (π0.5, fondo de muñeca aleatorizado) | no disponible | no disponible | 23/50 éxito con fondo normal a 7 filas/consulta; 11/50 con fondo aleatorio no visto | no disponible | Hugging Face, 0 descargas, 0 likes |
| b1_v0 (Superstar111) | no disponible | no disponible | 1/50 éxito a 2 filas/consulta con fondo normal (resto de filas no incluido en la información) | no disponible | Hugging Face |
| Políticas π0.5 estándar de openpi | no disponible | no disponible | no disponible | no disponible | Repositorio openpi |

La comparación directa con `b1_v0` es la más relevante: misma receta, mismos datos base y misma semilla, con la aleatorización de fondo como única variable. La card concluye que la aleatorización no produjo diferencia medible en simulación y que el modelo no es más robusto que `b1_v0` frente a fondos de muñeca no vistos en entrenamiento.

## Limitaciones y advertencias

- Entrenado solo en simulación (Isaac Lab); no se ha ejecutado en el robot real, por lo que el rendimiento en hardware es desconocido.
- Montaje de mano y articulación 6: entrenado con el montaje de mano girado; no debe aplicarse la conversión de la articulación 6 que necesitan los cinco checkpoints anteriores. En simulación la articulación 6 lee +7,9° en la postura de reposo con la palma hacia abajo; si el montaje real lee otra cosa, esa diferencia es el offset a pasar al runner. No verificado en el robot.
- Cámara de muñeca: su pose en entrenamiento es geométrica (según el montaje) y no está calibrada ni verificada en el robot.
- Error de generación de escenas: el quemador con la olla se movía con el mismo desplazamiento y giro que el reposacucharas en cada episodio, de modo que el modelo nunca vio ambos moverse de forma independiente; hay que colocarlos cerca de sus posiciones nominales.
- La mano puede bajar hasta la mesa al recoger: 2 de 50 episodios a 2 filas por consulta, 0 de 50 a 5 y a 7. Se recomienda una persona en la parada de emergencia durante la recogida.
- Problema conocido grave: el simulador no impide que los eslabones de la mano se atraviesen entre sí y el agarre depende de ello. Se midió solapamiento de 7,7 a 9,0 mm en el 76-79 % de los fotogramas, en 30 de 30 episodios del profesor y 25 de 25 rollouts de esta política a 7 filas por consulta (pulgar a través de índice, corazón, anular y meñique; índice y palma; meñique y anular). En la mano real los eslabones no pueden atravesarse: el pulgar presiona los dedos y las articulaciones se quedan cortas respecto a lo que la política ordena. Vigilar corriente y temperatura de los motores de la mano. Se anuncia un reemplazo entrenado con un agarre verificado frente a autocolisión.
- La aleatorización del fondo de muñeca no aportó mejora medible y el modelo no es más robusto que `b1_v0` frente a fondos no vistos.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas no declarados; la instrucción de la tarea está en inglés y es única para todo el episodio.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser una política de imitación, el riesgo relevante es la generalización fuera de la distribución de la escena de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-astra-block-1cmd-wristrand
- Checkpoint base `b1_v0`: https://huggingface.co/Superstar111/b1_v0
- Repositorio openpi (commit d197906): no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
