# PerceptronAI/Isaac-0.5-LIBERO

## Resumen

Isaac 0.5 LIBERO es un checkpoint de ajuste fino del modelo base Isaac 0.5 de PerceptronAI, especializado en control robótico de manipulación sobre el benchmark LIBERO. La política consume dos vistas RGB, una instrucción en lenguaje natural y el estado del robot, y produce acciones del efector final y de la pinza mediante un experto de flujo (flow matching). Se distribuye en formato LeRobot con pesos safetensors y está pensado para ejecutarse dentro del ecosistema LeRobot con el submodulo propietario de Perceptron.

El modelo resuelve el problema de traducir percepciones visuales y comandos lingüísticos en trayectorias de control de bajo nivel para tareas de manipulación de horizonte largo. Su relevancia radica en los resultados reportados sobre las cuatro suites de LIBERO (Spatial, Object, Goal y Long), con una tasa de éxito global del 98,5 % en la evaluación de referencia del autor, lo que lo sitúa como referencia de política generalista para manipulación en entornos simulados.

El checkpoint se guardó en el paso 20.000 de ajuste fino, entrenado sobre 16 GPUs con un batch global de 128 secuencias y una longitud de secuencia de 768 tokens. El repositorio ocupa 142,9 GB, lo que refleja el peso del modelo base y de los pesos en precisión completa. La información pública no detalla el número de parámetros ni la arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Isaac 0.5 con experto de flujo (flow matching) para predicción de acciones; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 768 tokens de secuencia de entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (empaquetado LeRobot) |

## Arquitectura y entrenamiento

Isaac 0.5 LIBERO es un ajuste fino del modelo base Isaac 0.5 sobre las suites Spatial, Object, Goal y Long del benchmark LIBERO. La política recibe dos vistas RGB, una instrucción en lenguaje natural y el estado del robot como entrada, y un experto de flujo predice las acciones del efector final y de la pinza. El entrenamiento se realizó durante 20.000 pasos sobre 16 GPUs, con un batch global de 128 secuencias y una longitud de secuencia de 768 tokens. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica destacable es el uso de un experto de flujo para la generación de acciones, un enfoque de modelado generativo continuo adecuado para trayectorias de control. Cada suite de LIBERO emplea su propio perfil de normalización, y la evaluación de referencia utiliza 50 pasos de reset (`num_steps_wait=50`) para reproducir los resultados. No se detalla si el modelo base emplea atención lineal, decodificación especulativa u otras optimizaciones.

## Capacidades

- Control robótico de manipulación: genera acciones del efector final y de la pinza a partir de observaciones visuales y estado del robot.
- Percepción visual multi-vista: procesa dos vistas RGB simultáneas.
- Seguimiento de instrucciones en lenguaje natural: condiciona la política a una instrucción textual en inglés.
- Ejecución de tareas de horizonte largo: evaluado en la suite Long de LIBERO con 99,4 % de éxito.
- Generalización a cuatro suites de tareas: Spatial, Object, Goal y Long.
- Integración con LeRobot: compatible con el pipeline de entrenamiento y evaluación de LeRobot mediante el submodulo de Perceptron.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de referencia en LIBERO: reproducir el benchmark con el script proporcionado para comparar políticas de manipulación bajo condiciones controladas (seed 0, 50 episodios por tarea).
- Investigación en flow matching para robótica: usar el checkpoint como base para estudiar la generación de acciones mediante expertos de flujo en tareas de manipulación.
- Ajuste fino sobre nuevos conjuntos de demostraciones: partir de este checkpoint y adaptarlo a dominios propios con el pipeline de entrenamiento de LeRobot.
- Manipulación de objetos con instrucciones en lenguaje natural: desplegar la política en entornos simulados donde el operador especifique la tarea mediante texto en inglés.
- Tareas de horizonte largo en simulación: emplear la política en escenarios que requieren secuencias de acciones encadenadas, aprovechando su rendimiento en la suite Long.
- Benchmarking de infraestructura de evaluación: utilizar el script de reproducción para validar configuraciones de hardware y versiones de LeRobot antes de entrenamientos costosos.
- Estudio de generalización entre suites: comparar el comportamiento del mismo checkpoint en Spatial, Object, Goal y Long para analizar transferencia entre tipos de tarea.

## Benchmarks y rendimiento

Resultados reportados por el autor en la evaluación de referencia sobre LIBERO (50 episodios por tarea, 10 tareas por suite, seed 0):

| Suite | Episodios exitosos | Tasa de exito |
|---|---:|---:|
| Spatial | 482 / 500 | 96,4 % |
| Object | 500 / 500 | 100,0 % |
| Goal | 491 / 500 | 98,2 % |
| Long | 497 / 500 | 99,4 % |
| **Global** | **1.970 / 2.000** | **98,5 %** |

No se han publicado en la información disponible resultados comparativos con otros modelos en las mismas condiciones, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de 142,9 GB sugiere pesos en precisión completa; se desconoce el tamaño efectivo del modelo base.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizó sobre 16 GPUs, sin detallar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: LeRobot con el submodulo `perceptron_isaac` y entorno CUDA 12.8 (`perceptron_isaac-cu128.txt`); evaluación mediante `lerobot_eval` con `--policy.device=cuda` y renderizado con `MUJOCO_GL=egl`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas de manipulación sobre LIBERO ni datos de modelos alternativos en las mismas condiciones de evaluación.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en el simulador LIBERO; no se documenta su transferencia al mundo real.
- Solo admite instrucciones en inglés.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- Los resultados del 98,5 % corresponden a la evaluación de referencia del autor con un perfil de normalización y 50 pasos de reset específicos; variaciones en la configuración pueden alterar las métricas.
- El repositorio ocupa 142,9 GB, lo que implica requisitos de almacenamiento y posiblemente de memoria considerables.
- No se detallan sesgos, riesgos de alucinación en el sentido lingüístico ni limitaciones de contexto más allá de la longitud de secuencia de 768 tokens usada en entrenamiento.
- El número de descargas (49) y de likes (2) es bajo, lo que sugiere poca validación independiente de los resultados.
- Depende de un submodulo propietario de Perceptron sobre LeRobot, lo que puede limitar la portabilidad a otras versiones del ecosistema.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/PerceptronAI/Isaac-0.5-LIBERO)
- [Paper (arXiv:2612.07098)](https://arxiv.org/abs/2612.07098)
- [Modelo base Isaac 0.5](https://huggingface.co/PerceptronAI/Isaac-0.5)
- [Benchmark y datos LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO)
- [Codigo de Isaac](https://github.com/perceptron-ai-inc/isaac)
- [Blog de presentacion de Isaac 0.5](https://www.perceptron.inc/blog/introducing-isaac-0-5)
