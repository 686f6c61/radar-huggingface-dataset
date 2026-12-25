# Onfa/microduck-sock-skater

## Resumen

`Onfa/microduck-sock-skater` es una política de control por refuerzo para el reto "Sock Heist" de 6 metros del Microduck Arena, un entorno de simulación para el robot bípedo Microduck de Pollen Robotics. El modelo implementa un controlador de marcha "stop-and-go": avanza cuando el semáforo del circuito está en verde y se detiene cuando está en rojo. No es una grabación de trayectorias, sino una política entrenada sobre arranques y secuencias de luces aleatorias, nunca sobre las cinco tablas oficiales del arena.

Lo desarrolla el usuario Onfa y se distribuye en formato ONNX bajo licencia Apache-2.0, con 59 descargas y sin likes en el momento de la consulta. Se trata de un fine-tune de dos políticas previas: la red de avance parte de `zhoumiaosen/microduck-running` y la de parada de `velstand.onnx` dentro de `pollen-robotics/microduck-policies`. Su relevancia es acotada pero clara: sirve como referencia reproducible de entrenamiento RL (PPO) en CPU para tareas de locomoción con condicionamiento temporal, y como ejemplo de controlador con memoria implícita mediante contador codificado en las acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes neuronales (políticas) conmutadas por la orden de avance; arquitectura interna no disponible |
| Parametros totales | No disponible (repo de 0.0 GB; pesos ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 entradas a 50 Hz (sin memoria recurrente declarada) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de robótica, sin entrada/salida de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El controlador combina dos redes que se activan según la orden de avance: una ejecuta la marcha cuando el comando forward es distinto de cero y la otra detiene y mantiene la postura cuando es cero. Ambas se entrenaron conjuntamente con PPO durante aproximadamente 30 minutos en la CPU de un Mac, sobre una copia vectorizada (batched) del simulador del arena. La función de recompensa premia la velocidad hacia delante y la quietud mientras el robot está siendo observado, y penaliza movimientos bruscos y la salida del carril. Ser atrapado, caer o atravesar el suelo con la cabeza termina el episodio; los límites de tolerancia se endurecen progresivamente de 15 cm y 20 mm a 2,5 cm y 12 mm.

Una particularidad técnica destacable es el temporizador de salida: en rojo y durante los primeros 0,7 s tras un verde se suma a las acciones una corrección fija obtenida por búsqueda. Como la red no tiene memoria, codifica un contador de pasos en los decimales pequeños (por debajo de 0,001) de sus dos acciones de cabeza y lo recupera desde la parte de "última acción" de sus observaciones. Ese contador solo almacena el tiempo desde el último cambio de comando y qué comando fue; no conoce la tabla de luces y no anticipa el semáforo.

## Capacidades

- Locomoción bípeda hacia delante a velocidad controlada en el simulador del Microduck Arena.
- Parada y mantenimiento de postura al recibir orden de detención, con una reverencia profunda que acerca la cabeza al suelo.
- Condicionamiento temporal mediante contador de pasos codificado en las acciones de cabeza (ventana de 0,7 s tras el verde).
- Generalización a arranques aleatorios y tablas de luces no vistas durante el entrenamiento.
- Interfaz de 61 observaciones y 14 acciones a 50 Hz, con escala de acción 1,0 y normalizadores incluidos.
- No dispone de generación de texto, razonamiento lingüístico, visión, tool calling ni capacidades de agente.

## Casos de uso

- Evaluación de políticas RL en el Microduck Arena: el modelo se carga como controlador ONNX y se ejecuta en el simulador para medir tiempos de finalización y tasa de éxito en las tablas oficiales (6,921 s y 5/5 en la ejecución oficial).
- Referencia docente de entrenamiento PPO en CPU: reproduce un pipeline completo (observaciones, recompensa, currículo de límites) en unos 30 minutos de cómputo, útil para cursos de RL aplicado a robótica.
- Investigación sobre memoria implícita en políticas sin estado: el truco del contador en los decimales de las acciones sirve como caso de estudio para discutir latencia de reacción frente a anticipación.
- Pruebas de robustez a perturbaciones temporales: los 400 arranques con nuevas tablas de luces (371 finalizados, 93 %, 6,47 s de media) permiten medir sensibilidad a cambios en la señal de parada.
- Validación de pipelines de conversión ONNX y de integración con la librería `microduck`: el modelo incluye normalizadores y una interfaz fija de 61/14, lo que facilita pruebas de extremo a extremo en simulación.
- Línea base para fine-tuning de habilidades de marcha: al derivar de `microduck-running` y `velstand.onnx`, sirve como punto de partida para entrenar variantes con requisitos de velocidad o postura distintos.
- Detección de discrepancias entre modelos de colisión: el aviso de 17 mm bajo el suelo en el modelo de colisión completo frente al del arena es un caso práctico para auditar simuladores antes de transferir políticas.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Ejecución oficial en el arena | 6,921 s, 5/5 finalizados (primera versión: 7,036 s) |
| Arena scorer v0.7.0, ejecución local | 6,192 s, 5/5 finalizados (primera versión: 7,026 s) |
| 400 arranques nuevos con tablas de luces nuevas | 371 finalizados (93 %), 6,47 s de media (primera versión: 363, 6,71 s) |
| Punto más bajo de cabeza y patas en modelo de colisión completo | 17 mm bajo el suelo durante un instante en algunas paradas (el modelo del arena no colisiona esas partes) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible; los únicos datos son las métricas de simulación anteriores.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento se completó en unos 30 minutos en la CPU de un Mac, lo que indica que la inferencia a 50 Hz con 61 entradas y 14 salidas es viable en CPU de consumo.
- GPU: no se documentan requisitos; por el tamaño del repositorio (0,0 GB) y el formato ONNX, no se espera necesidad de GPU dedicada.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en portátiles sin GPU, aunque no hay mediciones de VRAM publicadas.
- Opciones de despliegue: runtime ONNX con la librería `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robótica).
- Latencia y throughput: no disponibles; la interfaz fija la frecuencia de control en 50 Hz (20 ms por paso).
- Ejecución real: el autor advierte que solo se ha probado en simulación, nunca en un robot físico.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / interfaz | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onfa/microduck-sock-skater | Política RL ONNX (stop-and-go) | 61 obs / 14 acciones a 50 Hz | 6,921 s, 5/5 en el arena oficial; 93 % en 400 arranques nuevos | Apache-2.0 | Hugging Face, 59 descargas |
| zhoumiaosen/microduck-running | Política RL base (marcha continua) | No disponible | No disponible en la información proporcionada | Apache-2.0 (según la model card) | Hugging Face |
| pollen-robotics/microduck-policies | Colección de políticas (incluye `velstand.onnx`) | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que nunca se ha probado en un robot real y que el entrenamiento carece de la aleatorización necesaria para transferir a hardware.
- Colisiones: en el modelo de colisión completo, la cabeza y las patas llegan a 17 mm por debajo del suelo en algunas paradas; el simulador del arena no colisiona esas partes, por lo que el fallo queda oculto allí.
- Postura de parada: la detención se realiza con una reverencia profunda que acerca la cabeza al suelo, lo que puede ser problemático en entornos físicos.
- Memoria: el controlador no tiene memoria recurrente; la noción de tiempo depende de un contador codificado en los decimales de las acciones de cabeza, un mecanismo frágil ante ruido numérico o redondeos en la integración.
- Generalización temporal: el contador solo cubre 0,7 s tras el cambio de comando; no hay anticipación del semáforo y el rendimiento cae fuera de las condiciones de entrenamiento (tasa de finalización del 93 % en tablas nuevas).
- Sin datos de idiomas, cuantizaciones ni parámetros: no es posible estimar coste de despliegue más allá de la evidencia anecdótica de CPU.
- Licencia Apache-2.0: permite uso comercial, pero el aviso `NOTICE` y la atribución a los modelos base deben conservarse.
- Riesgo de alucinación no aplica (no genera texto); el riesgo equivalente es la extrapolación del contador y la dependencia de un simulador concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Onfa/microduck-sock-skater
- Modelo base (marcha): https://huggingface.co/zhoumiaosen/microduck-running
- Modelo base (parada): https://huggingface.co/pollen-robotics/microduck-policies
- Repositorio de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Arena de evaluación: https://huggingface.co/spaces/pollen-robotics/microduck-arena
