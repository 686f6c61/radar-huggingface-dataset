# Sapolas0730/microduck-velocity-flat

## Resumen

MicroDuck velocity-flat es un conjunto de cuatro políticas de control para el robot bípedo MicroDuck de Pollen Robotics, entrenadas con aprendizaje por refuerzo (PPO) en Isaac Lab sobre la tarea `IsaacContrib-Velocity-Flat-MicroDuck`. El objetivo es el seguimiento de comandos de velocidad en plano: el robot recibe una orden de velocidad lineal (vx, vy) y velocidad de giro (yaw rate) y debe desplazarse manteniendo el equilibrio. Las políticas se exportan a ONNX para inferencia ligera en el propio robot o en un PC de control.

El interés del repositorio no está en un único modelo, sino en la comparación controlada de cuatro configuraciones de entrenamiento que difieren en el número de entornos paralelos (4096 frente a 16384) y en el uso de aumento por simetría izquierda-derecha. Todas ellas se entrenaron con aproximadamente 4.900 millones de muestras, lo que permite observar cómo afectan estas decisiones a la robustez final frente a perturbaciones, no solo a la recompensa de entrenamiento.

Se trata de un modelo de robótica de nicho, con cero descargas y sin resultados publicados de benchmarks estándar de lenguaje. Su relevancia es práctica para quien quiera reproducir o extender el entrenamiento de locomoción de un bípedo pequeño, o para quien necesite una política ONNX de referencia con observaciones y acciones bien documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP actor 61-512-256-128-14 con activación ELU, sin recurrencia; entrenado con PPO en Isaac Lab |
| Parametros totales | no disponible (MLP pequeño; el repositorio no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje); ventana de observación de 61 valores por paso |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX float32 y checkpoint `model.pt` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (pesos, políticas exportadas y documentación) |
| Formato de pesos | ONNX (`policy.onnx`, solo actor con normalización de observaciones incluida) y checkpoint rsl_rl (`model.pt`, actor, crítico y optimizador) |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa de tres capas ocultas (512, 256 y 128 neuronas) con activación ELU que mapea 61 observaciones a 14 acciones articulares. No hay recurrencia ni memoria explícita: cada paso de control es independiente y se ejecuta a 50 Hz (paso físico de 0,005 s con decimación 4). El entrenamiento se realizó con PPO en Isaac Lab (commit `8cec147`, código sin modificar), usando Newton 1.9.0.dev0, MuJoCo Warp 3.17.0, PyTorch 2.11.0 y rsl-rl-lib-extras 6.0.0.2 sobre una GeForce RTX 5090 en Windows 11 con WSL2 (Ubuntu 24.04).

Las cuatro variantes se diferencian en dos ejes: 4096 o 16384 entornos paralelos, y con o sin aumento por simetría izquierda-derecha. Las variantes de 16384 entornos usan `env.ngpus=4`, que no implica cuatro GPU, sino que divide el número de iteraciones y las etapas de currículo por 4 para que vean el mismo total de muestras y el mismo progreso de currículo que las de 4096. Cada configuración se entrenó una sola vez con semilla 42, de modo que las diferencias observadas mezclan el efecto de la configuración con la variación entre semillas. El vector de observación incluye velocidad angular IMU, dirección de gravedad IMU, posiciones y velocidades articulares relativas a la pose por defecto, acción previa, comando de velocidad, comando de cabeza y comando de pose corporal; el rango de comandos de entrenamiento es vx ±0,4 m/s, vy ±0,3 m/s y yaw rate ±1,0 rad/s.

## Capacidades

- Seguimiento de comandos de velocidad en plano para un bípedo de 14 articulaciones, con comandos de vx, vy y velocidad de giro.
- Control de cabeza independiente mediante cuatro comandos (neck_pitch, head_pitch, head_yaw, head_roll).
- Comando de pose corporal (6 valores) presente en la observación, aunque según el autor tuvo casi ningún efecto sobre la salida de `standard-4096`.
- Inferencia ligera vía ONNX Runtime con entrada `obs` de forma `[1, 61]` y salida de 14 valores; la normalización de observaciones está incluida en el grafo.
- Reanudación de entrenamiento posible gracias al checkpoint `model.pt` con actor, crítico y optimizador.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incorpora visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en locomoción de bípedos: servir como línea base reproducible para comparar variantes de PPO, número de entornos y aumento por simetría sobre la misma tarea y el mismo recuento de muestras.
- Despliegue en el robot MicroDuck real: exportar `policy.onnx` a un PC de control o a un dispositivo embebido con ONNX Runtime y ejecutar el bucle a 50 Hz sumando la acción a la pose por defecto, siempre que se respeten los rangos de comando de entrenamiento.
- Simulación de control en MuJoCo o Isaac Sim: cargar la política para validar comportamientos antes de transferir a hardware, dado que el autor advierte que ninguna política se ha probado en un robot real.
- Estudio de robustez frente a perturbaciones: usar los datos de caída ante empujones de 0,6 y 0,9 m/s para seleccionar la variante más adecuada según el entorno de despliegue previsto.
- Docencia y tutoriales de RL para robótica: el repositorio documenta el orden exacto de observaciones, el orden de articulaciones, la pose por defecto y los comandos de entrenamiento, lo que facilita usarlo como ejemplo completo de extremo a extremo.
- Análisis de generalización fuera de rango: la prueba a vx = 0,8 m/s (el doble del rango de entrenamiento) permite estudiar el comportamiento de políticas entrenadas con distintos regímenes de paralelismo.
- Integración en pipelines de evaluación automatizada: al ser ONNX con entrada y salida fijas, se puede insertar en scripts de test que calculen recompensa de marcha o tasas de caída de forma reproducible.

## Benchmarks y rendimiento

Los datos publicados son resultados de simulación, no de benchmarks estándar de lenguaje. Se presentan tal cual los reporta el autor, con una sola semilla por configuración.

| Métrica | standard-4096 | standard-16384 | symmetry-4096 | symmetry-16384 |
|---|---|---|---|---|
| Entornos paralelos | 4096 | 16384 | 4096 | 16384 |
| Aumento por simetría | no | no | sí | sí |
| Iteraciones PPO | 50.000 | 12.500 | 50.000 | 12.500 |
| Recompensa media de entrenamiento (final) | 168,1 | 172,3 | 168,3 | 180,5 |
| Recompensa de marcha en evaluación [puntos/s] | 10,65 | 10,99 | 10,81 | 10,99 |
| Caída tras empujón de 0,6 m/s (media de 5 movimientos) | 2,6 % | 9,2 % | 10,5 % | 8,6 % |
| Caída tras empujón de 0,9 m/s (media de 5 movimientos) | 21,9 % | 39,6 % | 35,1 % | 38,0 % |
| Sigue en pie a vx = 0,8 m/s (2x rango de entrenamiento) | 100 % | 84 % | 59 % | 96 % |
| Tiempo de entrenamiento en reloj de pared [h] | 15,7 | 5,2 | 20,2 | 8,7 |

El tiempo de entrenamiento no es una comparación justa: las dos variantes con simetría se entrenaron simultáneamente en una GPU y las dos estándar se entrenaron solas. La prueba de empujón usó 512 entornos con un empujón 1 s después del inicio de cada movimiento (de pie, adelante, atrás, giro e izquierda); la prueba fuera de rango usó 256 entornos con comando de avance de 0,8 m/s. El entrenamiento usó empujones de 0,3 m/s.

## Requisitos de hardware

- El modelo es un MLP de 61-512-256-128-14; la inferencia con ONNX Runtime es muy ligera y puede ejecutarse en CPU sin problema a 50 Hz.
- No se publica VRAM estimada; para el entrenamiento se usó una GeForce RTX 5090 y el autor no documenta requisitos mínimos.
- Para inferencia en GPU, cualquier tarjeta consumer reciente es sobrada; para entrenamiento con 4096 o 16384 entornos paralelos se necesita una GPU con memoria suficiente para Isaac Lab, cuyo mínimo no se especifica.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), o reutilizar el checkpoint `model.pt` con rsl_rl para continuar el entrenamiento.
- Latencia y throughput no publicados; el control debe ejecutarse a 50 Hz.
- El bucle de control requiere sumar la acción a la pose por defecto con escala de acción 1,0, según el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroDuck velocity-flat (este) | Política RL MLP para bípedo MicroDuck | no disponible | no aplica (obs. de 61 valores) | Apache 2.0 | Hugging Face, ONNX y checkpoint |
| Otras políticas de MicroDuck (microduck_rl de Pollen Robotics) | Políticas RL para el mismo robot | no disponible | no aplica | no disponible en la información proporcionada | Repositorio de GitHub de Pollen Robotics |
| Políticas de locomoción de Isaac Lab (tareas contrib) | Políticas RL de referencia en Isaac Lab | no disponible | no aplica | BSD-3-Clause (framework) | GitHub de Isaac Lab |

No se dispone de datos de benchmarks comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados son de simulación; ninguna de las cuatro políticas se ha probado en un robot real.
- Cada configuración se entrenó una sola vez con semilla 42, por lo que las diferencias entre configuraciones pueden deberse a variación entre semillas y no solo al cambio estudiado.
- Los comandos deben mantenerse dentro del rango de entrenamiento (vx ±0,4 m/s, vy ±0,3 m/s, yaw rate ±1,0 rad/s); fuera de él el comportamiento no está garantizado, como muestra la prueba a 0,8 m/s.
- El comando de pose corporal tuvo casi ningún efecto sobre la salida de `standard-4096`, por lo que no debe asumirse que se respete.
- No hay información sobre sesgos, alucinación ni idiomas porque no es un modelo de lenguaje.
- La licencia Apache 2.0 cubre pesos, políticas exportadas y documentación; el framework Isaac Lab es BSD-3-Clause y el robot MicroDuck tiene sus propios archivos de diseño y activos 3D, cuya licencia no se detalla en la información disponible.
- Los scripts de evaluación no están incluidos en el repositorio, lo que dificulta reproducir exactamente las métricas de robustez publicadas.
- El repositorio tiene cero descargas y cero likes, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapolas0730/microduck-velocity-flat
- Isaac Lab (commit de entrenamiento): https://github.com/isaac-sim/IsaacLab/commit/8cec147f482e044a3e79e99b9e62f74bd5ba2214
- Repositorio del robot MicroDuck: https://github.com/pollen-robotics/microduck_rl
- Artículo del autor: registro de verificación, operación, límites, observaciones y recompensas: https://zenn.dev/sapolas/articles/b7e4c1a9f23d58
- Artículo del autor: configuración del entorno: https://zenn.dev/sapolas/articles/c01c8f3e442d9a
