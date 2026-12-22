# Onfa/microduck-sock-skater

## Resumen

`Onfa/microduck-sock-skater` es una política de control para el robot bípedo Microduck, desarrollada por el usuario Onfa como fine-tuning de dos modelos previos de la comunidad (zhoumiaosen/microduck-running y pollen-robotics/microduck-policies). Resuelve una tarea concreta de locomoción: recorrer los 6 metros de la prueba "Sock Heist" de Microduck Arena con una estrategia de parar-y-seguir, avanzando cuando la luz está verde y deteniéndose cuando está roja.

El modelo se entrenó exclusivamente en simulación mediante refuerzo (PPO) durante unos 30 minutos en CPU de un Mac, y se distribuye en formato ONNX como un controlador de dos redes conmutadas por la señal de comando. Es relevante como ejemplo de política de RL ligera y reproducible para robótica de bajo coste, aunque el propio autor advierte que nunca se ha probado en un robot físico y que carece de la aleatorización necesaria para transferencia sim-a-real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes neuronales de política (una para marcha, otra para parada) conmutadas por el comando de avance; entrenadas con PPO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política combina dos redes neuronales: una red de marcha que actúa cuando el comando de avance es distinto de cero, y una red de parada que mantiene la postura cuando el comando es cero. Ambas se entrenaron conjuntamente con PPO durante aproximadamente 30 minutos en la CPU de un Mac, en una copia por lotes del simulador de Microduck Arena. La interfaz de observación tiene 61 entradas, la de acción 14 salidas, con frecuencia de control de 50 Hz, escala de acción 1.0 y normalizadores incluidos.

La función de recompensa premia la velocidad hacia delante y la quietud mientras el robot es observado, con penalizaciones pequeñas por movimientos bruscos y por salirse del carril. Las condiciones de terminación del episodio son ser detectado, caer o atravesar el suelo con la cabeza; los límites de tolerancia se endurecen progresivamente durante el entrenamiento (de 15 cm y 20 mm hasta 2.5 cm y 12 mm). El autor indica que se entrenó con arranques aleatorios y secuencias de luz aleatorias, nunca con las cinco oficiales.

## Capacidades

- Control de locomoción bípeda hacia delante a 50 Hz.
- Estrategia stop-and-go: avanza con luz verde y se detiene con luz roja.
- Política reactiva basada en 61 observaciones y 14 acciones.
- Ejecución en simulación dentro de Microduck Arena (scorer v0.7.0).
- No incluye visión, lenguaje natural, tool calling ni razonamiento multi-paso: es un controlador de bajo nivel.
- No dispone de capacidades multilingües ni de generación de texto.

## Casos de uso

- Investigación en RL para robótica de bajo coste: sirve como política base reproducible para experimentar con PPO en un entorno simulado ligero, dado su entrenamiento corto y su licencia permisiva.
- Benchmark de control en Microduck Arena: permite evaluar estrategias stop-and-go frente a las cinco secuencias de luz oficiales usando el scorer v0.7.0.
- Punto de partida para fine-tuning: al derivar de `zhoumiaosen/microduck-running` y `pollen-robotics/microduck-policies`, puede reentrenarse para tareas de marcha con paradas sincronizadas.
- Estudio de transferencia sim-a-real: útil como caso negativo o de partida para analizar qué aleatorización falta antes de desplegar en hardware físico.
- Docencia en aprendizaje por refuerzo: ejemplo compacto de entrenamiento PPO en CPU con recompensa multiobjetivo (velocidad, quietud, suavidad, carril).
- Pruebas de integración de pipelines ONNX en robótica: el formato ONNX y los normalizadores incluidos facilitan integrarlo en runtimes de inferencia embebidos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Arena scorer v0.7.0, ejecución local | 7.026 s, 5/5 finalizaciones |
| 200 arranques nuevos con secuencias de luz nuevas | 92 % de finalización, 6.65 s de media |
| Punto más bajo de cabeza y patas (modelo de colisión completo) | 16 mm por debajo del suelo en algunos frenados |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio es 0.0 GB y no se detallan parámetros; por la naturaleza del controlador, la inferencia es muy ligera).
- GPU recomendadas: no disponible; el entrenamiento se realizó en CPU de un Mac.
- Cabe en cualquier GPU consumer, y también en CPU, dado el reducido tamaño de las redes.
- Opciones de despliegue: runtime ONNX (ONNX Runtime, etc.) dentro del simulador de Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; el control opera a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Uso | Estado |
|---|---|---|---|---|
| `Onfa/microduck-sock-skater` | Política RL stop-and-go (ONNX) | Apache-2.0 | Simulación | Publicado |
| `zhoumiaosen/microduck-running` | Política RL de marcha | Apache-2.0 | Simulación | Modelo base |
| `pollen-robotics/microduck-policies` | Conjunto de políticas (incluye `velstand.onnx`) | Apache-2.0 | Simulación | Modelo base |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente que nunca se ha probado en un robot real.
- Sin aleatorización para sim-a-real: se entrenó en el simulador de la arena sin la aleatorización que un robot físico requeriría.
- Colisión problemática: en algunos frenados la cabeza y las patas bajan hasta 16 mm por debajo del suelo en un modelo de colisión completo; el modelo de la arena no detecta esas colisiones.
- Postura de parada agresiva: se detiene con una reverencia profunda que acerca la cabeza al suelo.
- Entrenamiento limitado: unas 0.5 horas de PPO en CPU, con recompensa heurística y límites de tolerancia ajustados manualmente.
- Sin datos de sesgo, alucinación o multilingüismo por no ser un modelo de lenguaje.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` por las dependencias de los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/Onfa/microduck-sock-skater
- Modelo base (marcha): https://huggingface.co/zhoumiaosen/microduck-running
- Modelo base (políticas): https://huggingface.co/pollen-robotics/microduck-policies
- Repositorio de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
