# witcheer/microduck-walk-flat

## Resumen

microduck-walk-flat es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una política neuronal que genera comandos de actuación a 50 Hz para que el robot camine de forma perpetua sobre terreno plano. La publica el usuario witcheer bajo licencia Apache-2.0 y se distribuye en formato ONNX, con la normalización de observaciones integrada en el propio grafo.

La versión v2 parte de la v1 (4.000 iteraciones en `Mjlab-Velocity-Flat-MicroDuck`) y la reajusta durante 3.000 iteraciones adicionales en un entorno simulado que introduce ±1 grado de holgura mecánica (backlash) en cada servo. El objetivo es mejorar la robustez frente a imperfecciones reales de los actuadores, un problema habitual al transferir políticas de simulación a hardware físico. En 4 de 5 pruebas de 20 segundos en el simulador con holgura, el robot no cayó, frente a 2 de 5 de la v1 en el mismo entorno.

La relevancia es doble: por un lado, es un ejemplo práctico de sim-to-real en robótica de bajo coste; por otro, su empaquetado (manifiesto de política, carga mediante `robotctl`) muestra un patrón de distribución reproducible para políticas de control. La interfaz es de 61 dimensiones de observación y 14 acciones, sin capacidades de lenguaje, visión ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (aprendizaje por refuerzo, salida de 14 acciones a 50 Hz) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | No disponible; se distribuye como ONNX en precisión original |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrena con el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `53b8971b6`), sobre el simulador `Mjlab-Velocity-Flat-MicroDuck`. La v1 realizó 4.000 iteraciones con 4.096 entornos en paralelo; la v2 añade 3.000 iteraciones en `Mjlab-Velocity-Flat-Backlash-MicroDuck`, que introduce ±1 grado de holgura en cada servo. El entrenamiento de la v2 completo tardó 57 minutos en una única RTX 5090. La exportación se hizo desde un checkout con cambios locales no confirmados, aunque la tarea de backlash no está modificada respecto al commit indicado.

La política es perpetua: una vez cargada, genera comandos de marcha de forma continua hasta que se detiene. El fichero ONNX incluye la normalización de observaciones, de modo que se alimenta con observaciones en bruto. No se especifican en la información disponible la topología exacta de la red (capas, anchuras), el algoritmo de RL ni la composición de la recompensa.

## Capacidades

- Locomoción bípeda/cuadrúpeda perpetua sobre terreno plano para el robot microduck: mantiene la marcha de forma continua hasta recibir orden de parada.
- Salida de 14 acciones de control a 50 Hz, con observación de 61 dimensiones por paso.
- Robustez parcial frente a holgura mecánica de ±1 grado en los servos (entrenamiento específico de backlash en v2).
- Integración con el daemon del robot mediante `robotctl policy load walk witcheer/microduck-walk-flat`.
- Normalización de observaciones embebida en el ONNX, lo que simplifica el despliegue.
- No soporta tool calling, agentes, multilingüismo, visión, audio ni modo de razonamiento.

## Casos de uso

- Demostración de locomoción en el microduck: cargar la política en el robot con `robotctl` para que camine de forma continua sobre una superficie plana en talleres, ferias o aulas.
- Investigación en sim-to-real: usar la v2 como referencia de cómo el entrenamiento con backlash afecta a la estabilidad, comparando con la v1 en el mismo simulador.
- Docencia de aprendizaje por refuerzo: el par v1/v2 y los resultados de caída en simulación sirven para ilustrar la variabilidad de muestras pequeñas y la brecha entre métricas de entrenamiento y pruebas.
- Base para fine-tuning: al estar bajo Apache-2.0 y entrenarse contra `microduck_rl`, sirve como punto de partida para políticas de marcha en terrenos o con perturbaciones distintas.
- Pruebas de integración del stack de políticas: validar el manifiesto de política (esquema 2) y el flujo de carga del daemon antes de desplegar políticas propias.
- Benchmark interno de hardware: medir latencia y estabilidad de una política perpetua a 50 Hz en la placa de control del microduck.

## Benchmarks y rendimiento

Resultados en simulación publicados por el autor (v2, 2026-09-26), con `headless_play` en `Mjlab-Velocity-Flat-Backlash-MicroDuck` (±1 grado de holgura por servo), 20 segundos por prueba, arranque de pie y muestreo de altura e inclinación del tronco cada 0,1 s:

| Prueba | Entorno | Pruebas sin caída | Observaciones |
|---|---|---|---|
| v2 | Simulación con backlash | 4 de 5 | Tronco entre 104 y 135 mm en las pruebas sin caída; una cayó de lado a los 5,8 s |
| v1 | Simulación con backlash | 2 de 5 | Mismo simulador |
| v1 | Simulación original sin backlash | 1 de 3 | Entorno original de la v1 |

Tasa de caída en entrenamiento (últimas 100 iteraciones): 0,496 para v2 frente a 0,453 para v1. El autor advierte que la diferencia entre pruebas es una indicación de muestra pequeña, no una mejora medida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo es un ONNX de política de control, por lo que la huella es mínima.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una RTX 5090. Para inferencia, la política está pensada para ejecutarse en el propio robot.
- GPU de consumo: no disponible como requisito; por el tipo de modelo, cabe en hardware muy modesto, aunque no se confirma en la información.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`) y el daemon del microduck mediante `robotctl`.
- Latencia y throughput: no disponibles; la frecuencia de control es de 50 Hz por diseño.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-walk-flat v2 | Política RL para microduck, terreno plano con backlash | No disponible | No aplica (61-D por paso) | Apache-2.0 | Hugging Face, 34 descargas |
| microduck-walk-flat v1 | Política RL para microduck, terreno plano sin backlash | No disponible | No aplica | Apache-2.0 | Hugging Face, instalable como `@v1` |
| Otras políticas de microduck | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre políticas comparables de terceros para el mismo robot en la información proporcionada.

## Limitaciones y advertencias

- No probado en un robot Microduck real: todos los resultados son de simulación.
- Entrenada solo para terreno plano; no se documenta comportamiento en pendientes, escaleras u obstáculos.
- La evidencia de mejora de la v2 frente a la v1 se basa en 5 pruebas y la tasa de caída en entrenamiento no mejoró (0,496 frente a 0,453); el autor lo califica de indicio, no de ganancia medida.
- Exportada desde un checkout con cambios locales no confirmados, aunque la tarea de backlash no está modificada.
- Política perpetua: no incorpora parada autónoma ante caída; requiere supervisión o lógica externa.
- Sin capacidades de lenguaje, visión o razonamiento; no debe evaluarse con benchmarks de LLM.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantías de seguridad física; su uso en un robot real conlleva riesgo de daños.
- No se documentan sesgos ni riesgos de alucinación porque no genera texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/witcheer/microduck-walk-flat
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento microduck_rl: https://github.com/pollen-robotics/microduck_rl
