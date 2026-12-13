# Superstar111/pi05-yam-sharpa-spoon-scoop-runA

## Resumen

π0.5 two-skill student, run A es un checkpoint de política vision-language-action (VLA) derivado de `pi05_base` de Physical Intelligence, ajustado con el framework openpi sobre un brazo YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones (6 del brazo más 22 de la mano). El modelo ejecuta dos habilidades encadenadas: "pick up the spoon" (coger la cuchara) y "scoop the beans" (sacar las judías del recipiente con la cuchara). Lo publica el usuario Superstar111 en Hugging Face y está entrenado exclusivamente en simulación con Isaac Lab; no se ha probado en el robot real.

El interés del checkpoint es doble. Por un lado, documenta un flujo de destilación de habilidades desde un planificador (planner) hacia un estudiante, con relabelado de trayectorias a partir del propio agarre del estudiante. Por otro, la model card expone con inusual franqueza un fallo físico conocido: el simulador de entrenamiento permite que los eslabones de la mano se atraviesen entre sí, y el agarre aprendido depende de esa penetración, lo que impide trasladar la política directamente al hardware real sin ajustes.

El repositorio ocupa 12,4 GB e incluye el checkpoint de openpi, el código fuente de openpi en el commit de entrenamiento, el tokenizador, un script de servicio por websocket y un par de consultas y respuestas grabadas (`golden.py` y `golden.npz`) para verificar que un servidor recién levantado responde como se espera. La licencia no está declarada en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, derivada de `pi05_base` de Physical Intelligence |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (prompts en inglés: "pick up the spoon", "scoop the beans") |
| Licencia | no disponible (la model card remite a los términos de openpi) |
| Formato de pesos | checkpoint de openpi (`params/` y estadísticas de normalización en `assets/local/main_hcw_nom_n300_rl1/`) |
| Configuración de entrenamiento | `pi05_maggie_2skill_hcw_nojit` |
| Entradas | 3 cámaras uint8 (160, 284, 3) tras JPEG calidad 90: `observation/image` (cabeza), `observation/wrist_image` (muñeca derecha), `observation/image2` (extremo de la mesa); `observation/state` (28 ángulos articulares en radianes); `observation/previous_command_rad` (28 objetivos articulares aceptados previamente); `prompt` |
| Salidas | `actions` de forma (10, 28) a 10 Hz; las 6 columnas del brazo son desplazamientos respecto al último objetivo aceptado, las 22 de la mano son absolutas |
| Tamaño del repositorio | 12,4 GB |

## Arquitectura y entrenamiento

El modelo es una política π0.5, la familia VLA de Physical Intelligence, ajustada mediante openpi. La arquitectura interna concreta (número de parámetros, mecanismo de atención, composición del backbone visión-lenguaje) no se detalla en la información disponible; la model card solo identifica la base (`pi05_base`) y la configuración de entrenamiento (`pi05_maggie_2skill_hcw_nojit`).

El entrenamiento se realizó íntegramente en simulación con Isaac Lab sobre un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones. El run A continúa el checkpoint del run 1 (paso 5999) durante 3000 pasos adicionales sobre las demostraciones del planificador de la ronda más 328 scoops relabelados: el propio agarre del estudiante seguido del transporte y el scoop del planificador desde donde el estudiante dejó la cuchara, y solo ese transporte y ese scoop entran en el entrenamiento. El control experimental (continuar el run 1 los mismos 3000 pasos solo con las demostraciones del planificador) obtiene resultados prácticamente idénticos a 2 filas por consulta, lo que indica que la mejora sobre el run 1 proviene del entrenamiento adicional y no de los scoops relabelados.

## Capacidades

- Ejecución de dos habilidades encadenadas sobre un brazo YAM Ultra 2 con mano Sharpa Wave: coger la cuchara y sacar judías del recipiente.
- Control conjunto de brazo y mano de 28 articulaciones: 6 columnas de brazo como desplazamientos relativos y 22 de mano en valores absolutos.
- Política multi-cámara: consume tres vistas simultáneas (cabeza, muñeca derecha y extremo de la mesa).
- Predicción de secuencias de acción: devuelve 10 filas de 28 valores a 10 Hz por consulta, con ejecución configurable de 2 o 5 filas por consulta.
- Condicionamiento por prompt de lenguaje para seleccionar la habilidad ("pick up the spoon" o "scoop the beans").
- Servicio por websocket mediante `scripts/serve_policy.py` de openpi, con verificación de respuestas conocidas contra `golden.npz`.
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, matemáticas, visión general ni audio; el modelo es específico de control robótico.

## Casos de uso

- Investigación en destilación de habilidades robóticas: el checkpoint sirve como referencia reproducible de un flujo en el que un planificador genera demostraciones y un estudiante las aprende, con relabelado de trayectorias a partir del agarre del propio estudiante; la comparación con el control experimental permite aislar el efecto del entrenamiento adicional frente al del relabelado.
- Manipulación con mano antropomórfica en simulación: útil para estudiar agarres de precisión con 22 articulaciones en escenarios de recogida de objetos alargados (cuchara) antes de transferir a hardware real.
- Pruebas de pipelines de despliegue VLA: el bundle incluye `serve_vla.sh` y `golden.py`/`golden.npz`, lo que permite validar una instalación de openpi de extremo a extremo (descarga, verificación sha256, servicio websocket y comprobación de respuestas) antes de integrar el modelo en un bucle de control.
- Evaluación de robustez en escenas aleatorizadas: la model card reporta resultados sobre 25 escenas de validación aleatorizadas y 10 disposiciones nominales, un protocolo reutilizable para medir políticas de manipulación con cuchara.
- Estudio de la brecha simulación-realidad en agarres: el fallo documentado de penetración de eslabones (9,2 a 9,6 mm de solapamiento en el 67-73 % de los fotogramas de las demostraciones medidas) constituye un caso concreto para investigar por qué una política entrenada en un simulador sin colisiones de auto-intersección no se transfiere directamente al robot.
- Docencia y divulgación sobre VLA: el repositorio es autocontenido (código, tokenizador, script de servicio y datos de verificación), lo que facilita reproducir el arranque de una política π0.5 sin depender de infraestructura adicional.

## Benchmarks y rendimiento

Los únicos resultados publicados son evaluaciones en simulación del propio autor, no benchmarks estándar. Se presentan a continuación tal y como aparecen en la model card.

| Evaluación | Run A | Control (run 1 + 3000 pasos solo con planificador) | Run 1 (punto de partida) |
|---|---|---|---|
| 25 escenas de validación aleatorizadas, 2 filas por consulta, muestra 1 | 14/25 | 14/25 | 7/25 |
| 25 escenas de validación aleatorizadas, 2 filas por consulta, muestra 2 | 14/25 | 12/25 | 8/25 |
| 25 escenas de validación aleatorizadas, 5 filas por consulta, muestra 1 | 19/25 | no disponible | no disponible |
| 25 escenas de validación aleatorizadas, 5 filas por consulta, muestra 2 | 16/25 | no disponible | no disponible |
| 25 escenas de validación aleatorizadas, 5 filas por consulta, agregado de dos muestras | 35/50 | 36/50 | 32/50 |
| 10 disposiciones nominales, 2 filas por consulta | 4/10 | 7/10 | no disponible |
| 10 disposiciones nominales, 5 filas por consulta | 7/10 | no disponible | no disponible |

La métrica es haber sacado judías del recipiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB libres en una GPU NVIDIA, según la propia model card.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 10 GB libres; no se especifican modelos concretos (A100, H100, RTX 4090 u otros) en la información disponible.
- Cabe en GPU de consumo: sí, siempre que disponga de unos 10 GB libres; no se detalla qué modelos concretos se han probado.
- Opciones de despliegue: servicio por websocket con `scripts/serve_vla.sh`, que invoca `scripts/serve_policy.py` de openpi; requiere `uv` y construye el entorno de openpi en el primer arranque. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles; la política emite acciones a 10 Hz y el bucle de control puede ejecutar 2 o 5 de las 10 filas predichas por consulta.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Manipulador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-skill student, run A (este checkpoint) | VLA π0.5 ajustada | `pi05_base` (Physical Intelligence) | YAM Ultra 2 + Sharpa Wave (28 articulaciones) | no disponible | Hugging Face (Superstar111/pi05-yam-sharpa-spoon-scoop-runA) |
| `pi05_base` (openpi) | VLA π0.5 base | — | genérico | términos de openpi | openpi (Physical Intelligence) |
| Run 1 del mismo autor | VLA π0.5 ajustada | `pi05_base` | YAM Ultra 2 + Sharpa Wave | no disponible | no disponible como repositorio independiente en la información proporcionada |

No se dispone de datos de benchmarks comunes ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tipo, base, manipulador, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo se ha entrenado y evaluado en simulación (Isaac Lab); no se ha ejecutado en el robot real.
- Fallo físico conocido: el simulador no impide que los eslabones de la propia mano se atraviesen, y el agarre aprendido depende de ello. Medido sobre 30 de las 300 demostraciones del planificador (cada décima), los eslabones no vecinos se solapan entre 9,2 y 9,6 mm en el punto más profundo, en el 67-73 % de los fotogramas: el pulgar atraviesa los dedos índice, corazón y anular, dos segmentos del meñique, y el meñique y el anular. En la mano real esto no puede ocurrir: el pulgar presiona contra los dedos y las articulaciones se quedan cortas respecto a lo que la política ordena. Debe vigilarse la corriente y la temperatura de los motores de la mano.
- Los rollouts de evaluación de este checkpoint ya no se conservan, por lo que solo se midieron sus demostraciones; los scoops relabelados no pudieron medirse porque sus registros ya no están almacenados.
- El rendimiento en simulación es limitado: 14/25 escenas de validación a 2 filas por consulta y 7/10 disposiciones nominales a 5 filas; el control sin relabelado obtiene resultados equivalentes o mejores en varias métricas, de modo que la ventaja del run A no está demostrada de forma concluyente.
- El montaje de la mano importa: en el soporte girado del banco de pruebas (una posición de tornillo), la articulación 6 lee 90 grados más para la misma pose; hay que restar 90 grados a la articulación 6 en `observation/state` y `observation/previous_command_rad` (las salidas del brazo son desplazamientos y no requieren cambio).
- Licencia no declarada en el repositorio; la model card remite a los términos de openpi, por lo que el uso comercial debe verificarse contra dichos términos antes de cualquier despliegue.
- Idiomas no declarados; los prompts documentados están en inglés y el modelo es específico de dos habilidades, sin capacidades generales de lenguaje, razonamiento o tool calling.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos; al ser una política de control, el riesgo relevante es la ejecución de acciones fuera de distribución, no la generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-runA
- Repositorio openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
