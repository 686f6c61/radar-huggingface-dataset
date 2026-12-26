# shuaigewei/physicalai26_act_desk_v4

## Resumen

`physicalai26_act_desk_v4` es una política robótica basada en Action Chunking Transformer (ACT) publicada por el usuario `shuaigewei` en Hugging Face. Implementa una tarea original de "transferencia segura contra derrames" (*spill-safe transfer*) sobre un brazo Franka Panda: el robot debe colocar una taza de café sobre un posavasos sin pasar nunca por encima de dispositivos electrónicos presentes en la mesa (teclado, portátil, tableta, toalla).

El modelo se ha entrenado con LeRobot 0.4.4 durante 100.000 pasos sobre el dataset `shuaigewei/physicalai26_desk_v4` y se evalúa en Isaac Sim. La relevancia principal es documental y experimental: incluye protocolo de evaluación con semillas separadas para selección (semilla 7) y reporte (semilla 42), resultados con intervalos de confianza del 95 % y un cambio explícito de hiperparámetro (`n_action_steps` de 50 a 100) tras observar resultados de evaluación.

Con 51.673.736 parámetros y un repositorio de 0,2 GB, es un modelo pequeño orientado exclusivamente a inferencia en simulación robótica. No es un modelo de lenguaje: no procesa instrucciones en lenguaje natural ni tiene capacidades multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (modelo de robótica, no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | LeRobot 0.4.4 |
| Pipeline | robotics |
| Acciones por predicción (inferencia) | 100 (`n_action_steps`) |
| Tamaño del repositorio | 0,2 GB |
| Entorno de evaluación | Isaac Sim |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de imitación basada en transformer que predice bloques de acciones futuras (*chunks*) en lugar de acciones individuales, lo que reduce el error de composición acumulado en tareas de manipulación de precisión. En este caso el modelo se entrena de manera supervisada sobre demostraciones del dataset `shuaigewei/physicalai26_desk_v4`.

El entrenamiento se realizó con LeRobot 0.4.4 durante 100.000 pasos. La configuración completa está en `train_config.json` y las curvas de pérdida en `metrics.csv`, ambos dentro del repositorio. No se documenta en la información disponible el número de tokens, composición del dataset ni si se aplicó RLHF o DPO (no aplica en imitación robótica). Como innovación operativa destaca el uso de `n_action_steps = 100` en inferencia, ajustado tras la evaluación con la semilla 7.

## Capacidades

- Ejecución de una tarea robótica específica: transferir una taza de café a un posavasos sin pasar por encima de dispositivos electrónicos.
- Predicción de chunks de acciones (100 acciones por inferencia) para control continuo del brazo Franka Panda.
- Generalización a distintos obstáculos en la escena: evaluación separada con `aside`, `free`, `keyboard`, `laptop`, `tablet` y `towel`.
- Compatible con LeRobot 0.4.4 y con el script `scripts/experiments/evaluate_policy.py` del repositorio de código asociado.
- No soporta tool calling, ni function calling, ni razonamiento multi-paso en lenguaje natural.
- No procesa instrucciones verbales: el propio autor indica que "ACT does not read the instruction".
- No tiene capacidades multilingües ni de visión general; la percepción se limita a las observaciones de la política ACT.

## Casos de uso

- Investigación en imitación robótica: reproducción del experimento con la configuración del repositorio (`train_config.json`) para validar metodologías de ACT en tareas de manipulación con restricciones espaciales.
- Evaluación de protocolos de benchmark: el modelo sirve como referencia para estudios sobre protocolos de selección de semillas y reporte con intervalos de confianza del 95 %.
- Benchmark en Isaac Sim: ejecución de las seis variantes de evaluación (`aside`, `free`, `keyboard`, `laptop`, `tablet`, `towel`) para medir robustez ante distintos obstáculos en la mesa.
- Estudio de hiperparámetros de ACT: comparar `n_action_steps` (50 frente a 100) y su efecto en la tasa de éxito, tal como documenta el autor.
- Base para transferencia a robot físico: aunque solo se ha validado en simulación, la política puede servir como punto de partida para experimentos de sim-to-real en Franka Panda, siempre asumiendo el riesgo de brecha de dominio.
- Docencia y formación en robótica: ejemplo reproducible de pipeline completo con LeRobot (dataset, entrenamiento, evaluación y métricas) con licencia MIT y tamaño manejable de 0,2 GB.

## Benchmarks y rendimiento

Resultados de evaluación en Isaac Sim publicados en la model card (semilla 42, 100 acciones por predicción):

| Evaluación | Semilla | Acciones por predicción | Éxitos | Intervalo 95 % |
|---|---|---|---|---|
| aside | 42 | 100 | 23 / 25 | 75 a 98 % |
| free | 42 | 100 | 25 / 25 | 87 a 100 % |
| keyboard | 42 | 100 | 22 / 25 | 70 a 96 % |
| laptop | 42 | 100 | 46 / 50 | 81 a 97 % |
| tablet | 42 | 100 | 46 / 50 | 81 a 97 % |
| towel | 42 | 100 | 24 / 25 | 80 a 99 % |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 51,7 M de parámetros en fp32 serían unos 207 MB de pesos; en fp16, unos 103 MB. La VRAM total dependerá del entorno de simulación (Isaac Sim) más que del modelo.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con soporte para Isaac Sim y CUDA debería ser suficiente para el modelo en sí.
- Cabe en GPU de consumo: sí, el tamaño del modelo (0,2 GB de repositorio) es compatible con GPUs de consumo; el cuello de botella será el simulador.
- Opciones de despliegue: inferencia a través de LeRobot 0.4.4 y el script `scripts/experiments/evaluate_policy.py`. Integración con vLLM, llama.cpp, Ollama o TGI no aplica (no es un LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| physicalai26_act_desk_v4 | 51,7 M | no aplica | Isaac Sim | MIT | Hugging Face (0 descargas, 0 likes al publicarse) |
| act_desk_v3 (mencionado en la model card) | no disponible | no aplica | Isaac Sim | no disponible | Referenciado en la model card, no enlazado |
| Otros modelos ACT en LeRobot | no disponible | no aplica | no disponible | no disponible | No evaluados en la información disponible |

La información disponible no incluye comparativas cuantitativas frente a otros modelos de ACT o políticas de manipulación. No disponible.

## Limitaciones y advertencias

- Solo funciona en simulación: el autor indica explícitamente "Simulation only". No hay evidencia de transferencia a robot físico.
- ACT no lee la instrucción: el modelo ejecuta una tarea fija y no acepta comandos en lenguaje natural.
- Cambio de hiperparámetro no ciego: el autor reconoce que `n_action_steps` pasó de 50 a 100 tras observar un resultado en la semilla 42, lo que puede introducir sesgos en la evaluación reportada.
- Semillas de selección y reporte distintas (7 y 42): el resultado final no está completamente separado del proceso de diseño.
- Riesgo de alucinación: no aplica como en un LLM, pero sí existe riesgo de ejecución de trayectorias incorrectas o inseguras ante escenas fuera de distribución.
- Sesgos: no documentados. El modelo puede estar sesgado hacia las configuraciones de la escena del dataset `desk_v4`.
- Idiomas: no aplica; el modelo no procesa texto.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías ni soporte del autor.
- Al publicarse tenía 0 descargas y 0 likes, sin validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shuaigewei/physicalai26_act_desk_v4
- Dataset asociado: https://huggingface.co/datasets/shuaigewei/physicalai26_desk_v4
- Repositorio de código: https://github.com/kevinlin000/physicalai26-verified-demonstrations
- Script de evaluación: `scripts/experiments/evaluate_policy.py` (dentro del repositorio anterior)
- Archivos de configuración y métricas: `train_config.json` y `metrics.csv` (incluidos en el repositorio del modelo)
