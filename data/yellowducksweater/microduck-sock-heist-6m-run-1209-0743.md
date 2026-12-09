# YellowDuckSweater/microduck-sock-heist-6m-run-1209-0743

## Resumen

microduck-sock-heist-6m-run-1209-0743 es una política de control motriz entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de un controlador neuronal exportado a ONNX que mapea observaciones de 61 dimensiones a 14 acciones de actuación a 50 Hz, pensado para ejecutarse en tiempo real sobre el hardware del robot. El autor del artefacto es el usuario YellowDuckSweater, que publica el resultado de un entrenamiento concreto (checkpoint 3600, semilla 67) dentro del marco de desafíos microduck-challenges.

La política se describe como "perpetua": una marcha que se ejecuta de forma continua hasta que el operador la detiene, cargándose en una ranura de política del daemon `robotctl`. El entrenamiento se realizó con el stack mjlab (basado en MuJoCo) sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, con 4096 entornos paralelos y hasta 4500 iteraciones máximas.

Su relevancia es acotada y experimental: se trata de un artefacto de investigación en robótica con cero descargas y sin licencia declarada, útil como referencia reproducible de un pipeline de RL para un robot concreto, no como componente listo para producción. El repositorio tiene un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o son extremadamente pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal de RL exportada a ONNX (arquitectura interna no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con schema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, tipo de capa). Lo que sí se conoce es la interfaz: entrada de 61 dimensiones de observación y salida de 14 acciones, ejecutada a 50 Hz. El normalizador de observaciones está integrado dentro del propio `policy.onnx`, de modo que la política consume observaciones en bruto sin preprocesado externo por parte del usuario.

El entrenamiento se realizó con mjlab (base `mjlab-microduck 0.1.0 @ 1efd853be`), sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, con 4096 entornos simulados en paralelo, un máximo de 4500 iteraciones, semilla 67 y checkpoint final 3600, ejecutado el 2026-12-09. El autor advierte explícitamente que el proceso no es bit-reproducible entre máquinas: repetir el entrenamiento con el mismo código, `uv.lock`, comando y semilla produce una política "comparable", no idéntica. No se especifican número de tokens (no aplica), composición del dataset ni uso de RLHF/DPO, ya que es RL clásico sobre simulación física.

## Capacidades

- Locomoción continua ("perpetua") del robot microduck: ejecuta una marcha hasta recibir orden de parada.
- Control reactivo a partir de 61 señales de observación (estado propioceptivo del robot, presumiblemente) a 50 Hz.
- Integración directa con el daemon `robotctl` mediante carga en una ranura de política (`robotctl policy load <slot> ...`).
- Normalización de observaciones embebida en el ONNX, lo que simplifica el despliegue.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo, visión, audio ni modo de pensamiento: es un controlador motor, no un modelo generativo.

## Casos de uso

- Investigación en locomoción de cuadrúpedos: sirve como política de referencia para comparar marchas entrenadas con mjlab sobre la misma tarea `Mjlab-SockHeist6m-MicroDuck` y el mismo robot.
- Reproducción de experimentos de RL: el autor documenta commit, semilla, comando y `uv.lock`, lo que permite repetir el pipeline y obtener políticas comparables para estudiar varianza de entrenamiento.
- Pruebas de integración del daemon `robotctl`: cargar esta política en una ranura permite validar el flujo de carga, el formato de manifiesto schema 2 y la ejecución a 50 Hz en hardware real.
- Benchmarking de simulación a realidad: al ser una política entrenada íntegramente en simulación (4096 entornos), resulta útil para medir la brecha sim-to-real en el microduck.
- Educación y demos de robótica: una marcha perpetua y sencilla de cargar es adecuada para talleres o demostraciones del robot.
- Base para fine-tuning o currículos de RL: puede servir como punto de partida o comparación al entrenar tareas derivadas (por ejemplo, variantes de "sock heist") sobre el mismo stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB y la política es un ONNX de control, por lo que la huella debería ser muy reducida, pero no se confirma.
- GPU recomendadas: no disponibles para inferencia; el entrenamiento se realizó con 4096 entornos paralelos, lo que implica GPUs de datacenter, aunque no se especifica el modelo.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño aparente del artefacto, es plausible que la inferencia quepa en hardware modesto, pero no hay datos.
- Opciones de despliegue: ONNX Runtime sobre el robot o el daemon `robotctl`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: la política está diseñada para 50 Hz (20 ms por paso), pero no se publican mediciones reales de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. No se han proporcionado políticas comparables del mismo robot, tarea o stack en la información suministrada.

## Limitaciones y advertencias

- Licencia no declarada: no hay permiso explícito de uso comercial ni de redistribución; debe tratarse como artefacto sin licencia hasta confirmación del autor.
- Cero descargas y cero likes, creado y actualizado en el mismo instante: artefacto recién publicado y sin validación por la comunidad.
- Tamaño de repositorio de 0.0 GB: posible que los pesos no estén efectivamente disponibles o que el ONNX sea extremadamente pequeño; conviene verificar antes de depender de él.
- Entrenamiento no bit-reproducible: el propio autor advierte que repetir el proceso no produce los mismos pesos.
- Específico del hardware microduck: la observación de 61 dimensiones y las 14 acciones están atadas a ese robot; no es transferible sin adaptación.
- Entrenado en simulación: riesgo de brecha sim-to-real no cuantificada.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas: no aplican como modelo lingüístico, pero tampoco hay evaluación de robustez de la política.
- No apto para producción sin validación en hardware real y sin claridad legal sobre la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/YellowDuckSweater/microduck-sock-heist-6m-run-1209-0743
- Repositorio del robot microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de desafíos y entrenamiento: https://github.com/StephenForte/microduck-challenges
