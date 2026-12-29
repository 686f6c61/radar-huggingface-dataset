# Onfa/microduck-duck-bolt

## Resumen

`microduck-duck-bolt` es una política de control por refuerzo desarrollada por el usuario Onfa para el Microduck, un robot bípedo de Pollen Robotics, y entrenada específicamente para la prueba de 2 metros de la Microduck Arena. Se trata de un ajuste fino (fine-tune) de la red de retroalimentación de Comet (`cagataydev/microduck-arena-comet`) publicado el 25 de diciembre de 2026 bajo licencia Apache-2.0.

El modelo resuelve una tarea concreta: hacer que el robot llegue a la línea de meta en el menor tiempo posible partiendo desde posiciones aleatorias, reaccionando únicamente a lo que el robot percibe, sin guiones grabados ni tablas de salidas oficiales. Para ello incorpora un contador de pasos codificado en los últimos decimales de la acción de giro de cabeza (head-yaw), que la Arena devuelve como "last action", lo que le permite cronometrar el arranque y el salto final.

Su relevancia es acotada pero clara para la comunidad de robótica simulada: demuestra que una red ligera (61 observaciones, 14 acciones a 50 Hz) entrenada con PPO en el simulador propio de la Arena durante unas pocas horas en un portátil puede alcanzar 0,838 s de media en las cinco salidas oficiales, con 199 de 200 salidas aleatorias completadas. No obstante, el propio autor advierte que es un modelo solo para simulación y que nunca debe cargarse en un Microduck real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (entrada de 61 observaciones, salida de 14 acciones); arquitectura interna no detallada |
| Parametros totales | no disponible (el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; se ejecuta a 50 Hz con reactividad por paso |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política recibe 61 observaciones (percepción propia del robot, offset y tamaño del movimiento de cada articulación, comando de avance entre 0,2 y 1,2 m/s reescalado internamente) y emite 14 acciones a 50 Hz con una escala de acción de 1,0, incluyendo un normalizador en el propio modelo. El entrenamiento parte de la red de feedback de Comet (1,04 s en salidas aleatorias) y combina búsquedas de postura (17 variantes de percepción y desplazamiento articular plegadas en los pesos) con PPO en el simulador de la Arena sobre salidas aleatorias.

La iteración más reciente añadió una tercera búsqueda de postura (0,864 s), una búsqueda sobre el tiempo real de carrera de unos 12 minutos (0,855 s), 45 minutos de PPO sin descuento que no aportaron mejora (0,856 s) y unos 70 minutos adicionales de búsqueda que llevaron el resultado a 0,843 s. El contador de pasos se codifica en los decimales de la acción head-yaw. El autor señala que el entrenamiento y la validación se hicieron con ayuda de un agente de IA.

## Capacidades

- Control locomotor bípedo a 50 Hz con 61 observaciones y 14 acciones.
- Reacción en tiempo real a la percepción del robot, sin secuencias pregrabadas.
- Recuperación de posiciones de salida arbitrarias (200 salidas aleatorias, 199 completadas).
- Cronometraje interno mediante contador de pasos codificado en los decimales de la acción head-yaw.
- Comando de avance variable entre 0,2 y 1,2 m/s reescalado dentro de la red.
- Salto final sobre la línea de meta (el modelo aprende a lanzarse hacia delante).
- No soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en robótica simulada: como línea base reproducible para comparar políticas de locomoción rápida en la Microduck Arena con el runner v5.
- Evaluación de búsqueda de postura y ajuste de offset/tamaño de movimiento articular: el modelo documenta qué configuraciones de percepción y articulación mejoran el tiempo de carrera.
- Estudio de codificación de estado en la salida de acción: el truco del contador en los decimales de head-yaw sirve como ejemplo de cómo transmitir información discreta por el canal de acción.
- Benchmark de entrenamiento con PPO en hardware modesto: el autor reporta ~95 minutos en un portátil para la primera ronda de PPO, útil para calibrar presupuestos de entrenamiento.
- Pruebas de transferencia entre plataformas: el autor confirma tiempos idénticos en Apple silicon y x86-64 Linux, sirviendo como caso de portabilidad del simulador.
- Docencia y demos en simulación: ejemplo de un agente entrenado con RL para una tarea de sprint de 2 m con métrica objetiva (tiempo medio y tasa de llegada).

## Benchmarks y rendimiento

Resultados reportados por el autor en simulación con Arena runner v5:

| Test | Llega | Tiempo medio |
|---|---|---|
| 200 salidas aleatorias (no usadas en entrenamiento ni selección) | 199 de 200 | 0,844 s |
| Las cinco salidas oficiales (nunca usadas en entrenamiento) | 5 de 5 | 0,838 s |

Notas del autor: los cinco tiempos oficiales son idénticos en Apple silicon y en x86-64 Linux; en pistas más largas el robot cae alrededor de los 2,4 m. No se han publicado resultados de benchmarks frente a modelos comparables.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye en ONNX con 61 observaciones y 14 acciones, por lo que la huella es mínima.
- GPU recomendadas: no disponible; no requiere GPU de altas prestaciones.
- Cabe en GPU de consumo y en CPU: el autor reporta ejecución en Apple silicon y en x86-64 Linux.
- Opciones de despliegue: el propio simulador de la Microduck Arena (runner v5) usando ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: ejecución a 50 Hz; no se reportan latencias ni throughput adicionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (2 m, salidas aleatorias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onfa/microduck-duck-bolt | no disponible | no aplica | 0,844 s; 199 de 200 llegadas | Apache-2.0 | Hugging Face (46 descargas) |
| cagataydev/microduck-arena-comet (modelo base) | no disponible | no aplica | 1,04 s en salidas aleatorias (según el autor) | no disponible | Hugging Face |
| Otros modelos de la Microduck Arena | no disponible | no aplica | no disponible | no disponible | Hugging Face Spaces / Arena |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente que nunca se ha probado en un robot real y que no debe cargarse en un Microduck físico.
- No se detiene: siempre corre al máximo; un comando cero no lo frena.
- Salto y caída: se lanza sobre la línea de meta y cae, y en pistas más largas falla alrededor de los 2,4 m.
- Especializado en la pista de 2 m: el contador de pasos está calibrado para esa distancia y no sirve para pistas más largas.
- Selección y validación limitadas: solo 5 salidas oficiales y 200 aleatorias; el autor no reporta evaluaciones en condiciones de motor distintas a las de las salidas trato.
- Riesgo de sobreajuste a retardos motores: una política perfeccionada en una única salida alcanzó 0,82 s pero fallaba en un tercio de las salidas con otros retardos de motor.
- Modelo de nicho con escasa adopción: 0 likes y 46 descargas en el momento de la consulta; sin idiomas ni documentación adicionales.
- Licencia Apache-2.0: permite uso comercial, pero el autor remite a `LICENSE` y `NOTICE` del repo para los créditos de Comet y Pollen Robotics.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, tool calling ni multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Onfa/microduck-duck-bolt
- Modelo base (Comet): https://huggingface.co/cagataydev/microduck-arena-comet
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
