# peresjav/flexnsense-sim-policies

## Resumen

Flex'N Sense es un conjunto de dos políticas de control robótico entrenadas mediante aprendizaje por refuerzo (PPO) en simulación, desarrolladas por el equipo Flex'N Sense durante el hackathon Leukerbad Robotics Hackathon de noviembre de 2026. No se trata de un modelo de lenguaje, sino de dos políticas de red neuronal que mapean observaciones del estado de un brazo robótico a comandos de motor, empaquetadas en formato ONNX y TorchScript para su despliegue en inferencia.

La primera política, `pull_v1`, controla un brazo para sujetar la parte superior de una báscula de muelle y ceder cuando un dedo tira con más de 1,96 N (200 gf), volviendo a la posición cuando cesa la tracción. La segunda, `move_v1`, ejecuta una tarea de manipulación más compleja: acercar la báscula a su anilla, levantarla sobre un dedo, colocarla en el siguiente y soltarla. Ambas se entrenaron sobre el modelo de brazo ElRobot de NormaCore en NVIDIA Isaac Sim 6.2 con Isaac Lab y la librería `rsl_rl` 5.5.1.

El proyecto tiene un alcance estrictamente demostrativo: fue creado para un hackathon, solo se ha validado en simulación y no se ha ejecutado en un robot real. Los propios autores advierten que no es un dispositivo médico y que no debe usarse para controlar un robot cerca de una persona. Su relevancia es la de un artefacto de investigación reproducible que ilustra un flujo completo de entrenamiento masivo en paralelo (4.096 brazos simulados) y exportación a ONNX para control en tiempo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de red neuronal entrenada con PPO (rsl_rl 5.5.1); topología interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (exportado a ONNX y TorchScript en precisión original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx` + `policy.onnx.data`), TorchScript (`policy.pt`), checkpoint de entrenamiento (`checkpoint.pt`) |

Especificaciones de las políticas:

| Política | Tarea | Entrada | Salida |
|---|---|---|---|
| `policies/pull_v1` | Sujetar báscula y ceder ante tracción > 1,96 N | 29 números: ángulos y velocidades de articulaciones, distancia a objetivos, fuerza actual y del paso anterior, posición del gripper respecto a su inicio, última acción | 5 números: cambios en los objetivos de los motores 1, 2, 3, 4 y 6 |
| `policies/move_v1` | Trasladar, levantar y colocar la anilla de la báscula | 44 números: articulaciones, comando del gripper, posición y orientación del gripper, punto de agarre, anilla y dedo objetivo, flags de sujeción/colocación, última acción | 6 números: los mismos cinco motores más apertura/cierre |

## Arquitectura y entrenamiento

Las políticas se entrenaron con aprendizaje por refuerzo mediante PPO implementado en `rsl_rl` 5.5.1, sobre el modelo URDF del brazo ElRobot de NormaCore (commit `6b494f7`, licencia Apache-2.0). El entorno de simulación fue NVIDIA Isaac Sim 6.2 con Isaac Lab (`main@727e4e43a`), configurado a 120 pasos de física por segundo y 60 decisiones por segundo. El entrenamiento se ejecutó con 4.096 brazos simulados en paralelo sobre una única GPU NVIDIA RTX PRO 6000, sin usar grabaciones de un brazo real.

La política `pull_v1` se entrenó durante 600 iteraciones (59 millones de pasos, 7,7 minutos). En cada episodio se varían la rigidez del muelle, la distancia, velocidad, tiempo de sujeción y dirección de la tracción del dedo. La política `move_v1` requirió seis ejecuciones, unas 470 millones de pasos y unos 80 minutos en total; las cinco primeras revelaron fallos en la recompensa o en las reglas de la tarea que se corrigieron antes de la ejecución final. En esta tarea el agarre sigue reglas lógicas y no física de contacto. No se documenta la topología interna de las redes (capas, unidades ocultas) ni el uso de RLHF/DPO, por tratarse de un problema de control y no de generación de lenguaje.

## Capacidades

- Control de brazo robótico de 5-6 grados de libertad mediante comandos de cambio de objetivo de motor.
- Modulación de fuerza: la política `pull_v1` regula la cesión ante tracciones variables de un dedo, con umbral nominal de 1,96 N.
- Manipulación de objetos: la política `move_v1` traslada, levanta, coloca y suelta la anilla de una báscula sobre dedos objetivo.
- Percepción de estado propioceptiva: consume ángulos, velocidades, fuerza y posición del gripper respecto a su origen.
- Entrada de fuerza con ruido: la política de tracción lee la fuerza simulada verdadera más ruido; en un robot real requeriría una lectura por cámara de la báscula.
- Entrada de posiciones conocidas: la política de movimiento recibe directamente las posiciones de la báscula y de los dedos.
- Exportación a ONNX y TorchScript para inferencia en tiempo real.
- Continuación de entrenamiento mediante `checkpoint.pt` y `params/`.
- No soporta tool calling, agentes multi-paso, capacidades multilingües ni modo de razonamiento (no es un modelo de lenguaje).

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como referencia reproducible de un pipeline completo con Isaac Lab y `rsl_rl`, incluyendo tareas, recompensas y scripts en `code/`, útil para estudiar cómo se corrigen fallos de recompensa entre ejecuciones.
- Prototipado de control de fuerza en rehabilitación: la tarea de ceder ante una tracción superior a 1,96 N modela un escenario de interacción física suave con un dedo, aplicable como banco de pruebas de control de impedancia antes de trasladarlo a hardware real.
- Evaluación de robustez ante variaciones de dominio: el entrenamiento con rigidez del muelle y parámetros de tracción aleatorizados por episodio permite estudiar la generalización de políticas ante incertidumbre en el entorno.
- Benchmark de entrenamiento masivo en paralelo: los 4.096 entornos simulados en una sola GPU y los tiempos registrados (7,7 minutos para 59 millones de pasos) permiten calibrar costes de cómputo para proyectos similares.
- Integración en pipelines de inferencia ONNX: el formato `policy.onnx` con datos externos permite desplegar la política en runtimes ONNX Runtime para pruebas de latencia y control en bucle cerrado dentro de simulación.
- Docencia y divulgación: los vídeos de `media/`, incluido el que pasa de 1 a 1.024 brazos, y el dataset complementario de episodios grabados sirven para explicar el entrenamiento por refuerzo en robótica.
- Base para experimentos de sim-to-real: aunque no se ha validado en hardware, las políticas y sus supuestos documentados (rigidez de servo, muelle, masa aparente de la caja de engranajes) constituyen un punto de partida explícito para estudiar la brecha sim-to-real.

## Benchmarks y rendimiento

Resultados medidos en simulación con 1.024 brazos para la política de tracción:

| Métrica (`pull_v1`) | Política entrenada | Brazo inmóvil |
|---|---|---|
| Fuerza pico media | 1,60 N | 3,61 N |
| Fuerza pico en la peor tracción | 2,52 N | 7,32 N |
| Tracciones con más de un 10 % sobre el límite de 1,96 N | 1,1 % | 85 % |

Resultados medidos en simulación para la política de movimiento:

| Métrica (`move_v1`) | Valor |
|---|---|
| Anilla colocada a menos de 8 mm del dedo objetivo | 100 % |
| Anilla caída / impacto contra un dedo | 0 % / 0 % |
| Tiempo medio de colocación | 0,40 s (a velocidad máxima de motor, demasiado rápido para uso junto a una mano) |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se documenta el número de parámetros de las redes.
- GPU de entrenamiento documentada: una NVIDIA RTX PRO 6000 para 4.096 entornos simulados en paralelo.
- GPU recomendadas para inferencia: no disponibles; al ser políticas pequeñas exportadas a ONNX, es probable que quepan en GPU de consumo, pero no se confirma en la información.
- Compatibilidad con GPU de consumo: no confirmada explícitamente.
- Opciones de despliegue: ONNX Runtime para `policy.onnx`; PyTorch/TorchScript para `policy.pt`; Isaac Lab y `rsl_rl` para reevaluación y continuación del entrenamiento.
- Latencia y throughput: no disponibles; la simulación opera a 60 decisiones por segundo, pero no se reportan tiempos de inferencia de la política aislada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de otros equipos ni métricas frente a alternativas de la misma categoría (control de fuerza o manipulación con Isaac Lab).

## Limitaciones y advertencias

- Alcance exclusivamente de hackathon: los autores indican que las políticas se crearon como demostración y no como producto.
- Solo validadas en simulación: no se han ejecutado en un robot real.
- No es un dispositivo médico y no debe usarse para controlar un robot cerca de una persona.
- La política `move_v1` coloca la anilla en 0,40 s a velocidad máxima de motor, lo que los propios autores califican de demasiado rápido para uso junto a una mano.
- Supuestos no medidos: rigidez y amortiguación del servo (40 N·m/rad, 2 N·m·s/rad), muelle (5,886 N sobre 0,10 m) y masa aparente de la caja de engranajes en las mordazas.
- La fuerza que lee `pull_v1` es la fuerza simulada verdadera más ruido; en un robot real tendría que obtenerse de una lectura por cámara de la báscula.
- `move_v1` recibe directamente las posiciones de la báscula y de los dedos, lo que simplifica la tarea respecto a un escenario real de percepción.
- El agarre en `move_v1` sigue reglas lógicas y no física de contacto.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual, pero existe riesgo de fallo de control fuera de la distribución de entrenamiento (variaciones de rigidez, fricción o hardware no modeladas).
- Idiomas y contexto: no aplica; no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/peresjav/flexnsense-sim-policies
- Dataset complementario con episodios grabados de ambas políticas: mencionado en la model card como repositorio compañero, sin URL explícita en la información disponible.
- Modelo del brazo ElRobot de NormaCore (URDF, commit `6b494f7`, Apache-2.0): referencia citada sin URL en la información disponible.
- NVIDIA Isaac Sim 6.2 e Isaac Lab (`main@727e4e43a`): referencias citadas sin URL en la información disponible.
- `rsl_rl` 5.5.1, Robotic Systems Lab, ETH Zurich: referencia citada sin URL en la información disponible.
