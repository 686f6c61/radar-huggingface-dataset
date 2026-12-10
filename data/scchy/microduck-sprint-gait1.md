# SccHy/microduck-sprint-gait1

## Resumen

microduck-sprint-gait1 es una política de control motriz entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta: generar una marcha de sprint (gait) que se ejecuta de forma perpetua sobre el robot físico, a 50 Hz, tomando observaciones de 61 dimensiones y emitiendo 14 acciones de control. Lo publica el usuario SccHy en Hugging Face bajo el identificador SccHy/microduck-sprint-gait1.

El artefacto no es un modelo de lenguaje ni un sistema multimodal: es una política neuronal exportada a ONNX que se carga en una ranura de política del daemon del robot mediante el comando `robotctl policy load`. El repositorio tiene un tamaño de 0,0 GB (por debajo de la resolución de visualización), lo que sugiere un grafo ONNX compacto típico de políticas de control para robots de pequeño tamaño.

Su relevancia es acotada pero práctica para la comunidad de robótica de bajo coste: demuestra un flujo completo de entrenamiento por currículo, exportación a ONNX y despliegue en hardware real con normalización de observaciones integrada en el propio grafo. El modelo se publicó en noviembre de 2026 y cuenta con 12 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política neuronal de control exportada a ONNX (no se detalla la topología interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX, presumiblemente FP32) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política opera como un controlador reactivo: recibe un vector de observación de 61 dimensiones y emite 14 acciones a 50 Hz, de forma continua hasta que se le indique lo contrario (comportamiento perpetuo). El modelo se distribuye como `policy.onnx` con el normalizador de observaciones embebido en el grafo, de modo que el consumidor debe alimentar observaciones en bruto. El `manifest.json` sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

El entrenamiento se realizó con un currículo por etapas (denominado wall-school curriculum, etapas 1 a 4), en el que se moldea progresivamente la marcha y se incrementa la dificultad del terreno, desde suelo plano hasta el comportamiento final a altura completa. El código de entrenamiento se referencia en el repositorio `pollen-robotics/microduck_rl`, rama `challenge-recipe-publishing`, commit `1efd853be`. No se especifican el número de pasos de entrenamiento, el algoritmo de RL concreto (PPO u otro), el número de entornos paralelos ni la composición exacta de las recompensas.

## Capacidades

- Generación de una marcha de sprint perpetua sobre el robot microduck, sin condición de terminación explícita.
- Control motor de ciclo cerrado a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica la integración en el daemon.
- Carga directa en una ranura de política del robot mediante `robotctl policy load`.
- Adaptación a terreno progresivamente más difícil gracias al entrenamiento por currículo (etapas 1 a 4).
- No soporta tool calling, agentes, multilingüismo, visión, audio ni modo de razonamiento: es exclusivamente una política de locomoción.

## Casos de uso

- Demostración de locomoción en microduck: cargar la política en una ranura y ejecutar el sprint en el robot físico para validar el pipeline de despliegue de extremo a extremo.
- Benchmark interno de políticas de marcha: usar el resultado de arena de 1,777 s (5/5) y el mejor checkpoint local de 1,654 s como referencia para comparar nuevas políticas entrenadas con el mismo currículo.
- Investigación en aprendizaje por refuerzo aplicado a robótica de bajo coste: servir como receta reproducible (repositorio, rama y commit documentados) para replicar el entrenamiento por etapas.
- Pruebas de integración del daemon: verificar el esquema 2 del manifiesto de políticas y el comando `robotctl policy load` en pipelines de CI del firmware.
- Base para fine-tuning o continuación del entrenamiento: partir de esta política como inicialización para nuevas marchas o terrenos en el repositorio `microduck_rl`.
- Evaluación comparativa de exportación ONNX: medir latencia de inferencia del grafo en el hardware del robot y contrastarla con otras políticas del mismo formato.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Resultado en arena | 1,777 s (5/5) |
| Mejor checkpoint local (ck1000) | 1,654 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,0 GB) se trata de un grafo ONNX muy pequeño, probablemente ejecutable en CPU.
- GPU recomendadas: no disponible; el despliegue previsto es en el propio robot microduck, no en servidores con GPU.
- Compatibilidad con GPU de consumo: no confirmada, aunque el tamaño del artefacto sugiere que no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime a través del daemon de microduck (`robotctl policy load <slot> SccHy/microduck-sprint-gait1`).
- Latencia y throughput: no disponibles; la política está diseñada para operar a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de microduck comparables ni datos de parámetros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no hay garantía de uso comercial; conviene contactar con el autor antes de integrarlo en productos.
- Modelo card muy escueta: no se detallan parámetros, topología, algoritmo de RL ni composición del dataset de entrenamiento.
- Sin información sobre sesgos: al ser una política de control, el riesgo relevante es de comportamiento (por ejemplo, inestabilidad en terrenos no vistos), no de sesgo lingüístico.
- Comportamiento perpetuo: la política no incluye condición de parada; la seguridad depende del daemon y de los mecanismos externos de parada del robot.
- Validación limitada: solo se reportan resultados de arena y de evaluación local; no hay evidencia de robustez fuera del entorno de entrenamiento.
- Dependencia de la versión del daemon: el manifiesto sigue el esquema 2, por lo que cambios de esquema pueden romper la carga.
- Reproducibilidad parcial: se documenta rama y commit de entrenamiento, pero no hiperparámetros ni semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SccHy/microduck-sprint-gait1
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `challenge-recipe-publishing`, commit `1efd853be`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
