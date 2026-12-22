# Onfa/microduck-speed-skater

## Resumen

Onfa/microduck-speed-skater es un modelo de política de control para el robot cuadrúpedo Microduck, desarrollado por el usuario Onfa y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino (finetune) del modelo base zhoumiaosen/microduck-running, entrenado mediante aprendizaje por refuerzo (reinforcement learning) y exportado en formato ONNX para su uso con la librería microduck. Su propósito es específico: actuar como velocista en la carrera de 2 metros de la Microduck Arena, una competición en simulación para robots de la familia Microduck.

El modelo implementa una marcha de "patinador de velocidad": las caderas empujan tanto lateralmente como hacia atrás, repartiendo el esfuerzo entre un mayor número de motores. La interfaz es de 61 observaciones y 14 acciones a 50 Hz, con una escala de acción de 1.0 y normalizador incluido. La orden de avance (0,2 a 1,2 m/s) se reescala internamente a la velocidad para la que fue entrenado (1,45 a 2,0 m/s).

Es relevante como ejemplo de política RL especializada en locomoción de alta velocidad para robótica de bajo coste, aunque con una advertencia crítica del autor: solo ha sido probado en simulación y no se ha validado en un robot real. El modelo no se detiene ante una orden cero, por lo que no debe cargarse en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (RL), exportada a ONNX; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por paso, 50 Hz) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada por aprendizaje por refuerzo y ajustada a partir de zhoumiaosen/microduck-running (Apache-2.0) usando la librería pollen-robotics/microduck_rl. Los cambios respecto al modelo base incluyen: la incorporación de un movimiento de patinaje diseñado a través de la capa de salida, aproximadamente 300 rondas adicionales de entrenamiento, la limitación de las órdenes de guiñada de cadera al recorrido de la articulación y el reescalado de la orden de avance.

La interfaz del modelo consta de 61 observaciones y 14 acciones ejecutadas a 50 Hz, con una escala de acción de 1.0 y un normalizador incluido. La orden de avance recibida (0,2 a 1,2 m/s) se reescala dentro de la red al rango de 1,45 a 2,0 m/s para el que fue entrenado. No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento ni el algoritmo RL concreto empleado.

## Capacidades

- Control de locomoción cuadrúpeda a alta velocidad en simulación (carrera de 2 metros).
- Marcha de patinaje que reparte el esfuerzo entre caderas y motores.
- Seguimiento de una orden de velocidad de avance reescalada internamente.
- Operación a 50 Hz con 61 observaciones y 14 acciones.
- Exportación a ONNX para despliegue con la librería microduck.
- No soporta tool calling, agentes, multilingüismo ni capacidades de visión o audio (no es un modelo de lenguaje).

## Casos de uso

- Investigación en locomoción RL: como referencia de política entrenada por refuerzo para estudiar marchas de alta velocidad en simulación.
- Competición en la Microduck Arena: el modelo está diseñado específicamente para la carrera de 2 metros de esta arena, donde obtuvo 1,132 s con 5/5 finalizaciones.
- Benchmark de políticas de control: comparar el rendimiento de distintas políticas sobre el mismo circuito de simulación.
- Estudio de técnicas de ajuste fino RL: analizar el efecto de añadir un movimiento diseñado en la capa de salida y rondas adicionales de entrenamiento.
- Evaluación de robustez ante condiciones iniciales: el autor reporta un 92 % de finalización sobre 24 nuevas salidas en cada una de las 21 velocidades.
- Base para experimentos de transferencia sim-a-real: punto de partida para investigar la transferencia a hardware, siempre que se corrija primero el problema de que el modelo no se detiene.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Arena scorer v0.7.0, ejecución local | 1,132 s, 5/5 finalizaciones |
| Mismo circuito, 24 nuevas salidas en cada una de las 21 velocidades | 92 % de finalización |

Estos son los únicos datos de rendimiento publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño, pero no se especifican parámetros ni requisitos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí dado el tamaño mínimo del repositorio, pero no confirmado en la información disponible.
- Opciones de despliegue: formato ONNX, librería microduck; no se detallan otros motores de inferencia.
- Latencia y throughput: no disponibles; la política opera a 50 Hz en simulación.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Relación |
|---|---|---|---|
| zhoumiaosen/microduck-running | Política RL para Microduck | Apache-2.0 | Modelo base del que deriva este finetune |
| Onfa/microduck-speed-skater | Política RL para Microduck | Apache-2.0 | Este modelo |

No se dispone de datos públicos de benchmarks comparativos entre ambos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente que nunca se ha probado en un robot real.
- No se detiene: una orden cero sigue haciendo que el robot corra a máxima velocidad; no debe cargarse en un Microduck físico.
- Sin datos de parámetros, dataset ni algoritmo RL concreto.
- Sin información sobre sesgos (no aplica a un modelo de control, pero no se documenta nada).
- Riesgo de alucinación: no aplica directamente, pero no hay garantía de comportamiento fuera de las condiciones de entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el uso en hardware real está desaconsejado por el propio autor.
- El reescalado interno de la orden de avance limita el rango efectivo de velocidad a 1,45-2,0 m/s.
- Uso en producción: no recomendado en robótica física sin validación previa y corrección del comportamiento de parada.

## Enlaces

- Hugging Face: https://huggingface.co/Onfa/microduck-speed-skater
- Modelo base: https://huggingface.co/zhoumiaosen/microduck-running
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Librería de entrenamiento: https://github.com/pollen-robotics/microduck_rl
