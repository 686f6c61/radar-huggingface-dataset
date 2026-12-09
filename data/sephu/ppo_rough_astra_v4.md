# sephu/ppo_rough_astra_v4

## Resumen

`sephu/ppo_rough_astra_v4` es una política de locomoción para un robot cuadrúpedo llamado `astra_stance3`, entrenada con PPO en MuJoCo Warp (mjlab) sobre la tarea `rough_velocity` y exportada a ONNX para inferencia a bordo. No es un modelo de lenguaje ni un modelo fundacional: es un controlador neuronal de 45 entradas y 12 salidas que mapea observaciones propioceptivas del robot a consignas de posición articular. El autor es `sephu` y el repositorio se publicó el 9 de diciembre de 2026 con 0 descargas y 0 likes.

El modelo resuelve el problema de seguimiento de velocidad (velocity tracking) en terreno irregular para un cuadrúpedo de 12 articulaciones. La observación incluye velocidad angular del tronco, gravedad proyectada, comando de velocidad, posiciones y velocidades articulares relativas y la acción anterior; la salida son 12 valores que se escalan a posiciones objetivo con un factor de 0,25 rad por unidad de acción. La normalización de observaciones está integrada en el grafo ONNX.

La relevancia es acotada: se trata de un artefacto de entrenamiento concreto, ligado a un robot y a una pila de simulación específicos, sin licencia definida (`TODO`) y sin benchmarks publicados en la información disponible. Es útil como referencia de contrato de despliegue (formato de observación, orden de articulaciones, ganancias PD, convenciones de motor) más que como modelo reutilizable de forma general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (actor) entrenada con PPO; topología de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de un solo paso de 45 valores float32 |
| Tipos de cuantizacion | no disponible; exportación en ONNX float32 (opset 17) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | TODO (sin definir en la model card) |
| Formato de pesos | ONNX (`policy.onnx`), checkpoint PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

La política se entrenó con PPO en MuJoCo Warp mediante el framework mjlab, sobre la tarea `rough_velocity`, con el preset `astra_O4_trot`, semilla 0 y sin overrides. El checkpoint publicado corresponde a la iteración 1500 (`model_1500.pt`, copiado como `model.pt`). La model card indica que el commit de entrenamiento no quedó registrado en la configuración de la ejecución; la exportación se hizo desde el commit `e001887d3be9db0073f368aed623105609362655-dirty`. La topología interna de la red (número de capas, anchos, activaciones) no se detalla en la información disponible.

El contrato de observación tiene 45 dimensiones en este orden: `base_ang_vel` (3, rad/s en marco del tronco), `projected_gravity` (3, R^T [0,0,-1]), `velocity_command` (3, vx, vy, wz en marco del tronco), `joint_pos_rel` (12, rad, q menos posición por defecto), `joint_vel` (12, rad/s) y `last_action` (12, salida cruda del paso anterior, ceros al inicio). La normalización con media y desviación estándar de entrenamiento está horneada en el grafo ONNX, por lo que deben alimentarse valores crudos sin ruido ni recorte. La acción se convierte en consigna articular mediante `q_target = default_joint_pos + 0.25 * action`, sin recorte, y el driver aplica una ley PD con las ganancias de la tabla (kp 50/50/80 y kd 2/2/3,2 según articulación). La política corre a 50 Hz (dt de control 0,02 s = dt de física 0,005 s con decimación 4) y el entrenamiento aleatorizó un retardo de comando de entre 0 y 1 pasos de control.

## Capacidades

- Seguimiento de velocidad planar y de guiñada para un cuadrúpedo de 12 articulaciones, con comandos en marco del tronco: vx en [-0,2; 0,3] m/s, vy en [-0,15; 0,15] m/s y wz en [-0,5; 0,5] rad/s.
- Locomoción en terreno irregular (tarea `rough_velocity`), con evaluación en cursos de pendiente, escaleras, bordillos, fricción variable, descenso resbaladizo, terreno rugoso, bloques y onda.
- Inferencia a bordo vía ONNX (opset 17) con entrada `obs` [batch, 45] float32 y salida `action` [batch, 12] float32.
- Control reactivo a un solo paso: no mantiene estado recurrente explícito más allá del término `last_action`.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Despliegue de locomoción en el cuadrúpedo `astra_stance3`: la política se ejecuta a 50 Hz en el controlador de a bordo, alimentando las 12 consignas articulares al driver PD con las ganancias indicadas. Es adecuada porque el contrato de observación y acción está completamente especificado en `policy_spec.json`.
- Validación de una implementación de inferencia propia: los 64 vectores de `test_vectors.json` permiten comprobar que un port del grafo (C++, Rust, TensorRT, etc.) reproduce cada acción con un error máximo absoluto de 0,0001.
- Seguimiento de consignas de velocidad en interiores: con vx hasta 0,3 m/s y vy hasta 0,15 m/s, sirve para navegación lenta teleoperada o con un planificador de alto nivel que emita comandos dentro de esos rangos.
- Evaluación comparativa de políticas: los resúmenes en `eval/` y el curso `O4_ladders` permiten contrastar esta política con otras variantes del mismo proyecto bajo condiciones deterministas y sin aleatorización de dominio.
- Integración en simulación para pruebas de percepción y planificación: al estar exportada a ONNX, puede ejecutarse dentro de un bucle de simulación sin depender de PyTorch.
- Estudio de robustez ante retardo de comando: el entrenamiento aleatorizó entre 0 y 1 pasos de retardo, lo que permite probar el comportamiento con latencias de comunicación realistas en el lazo de control.
- Referencia de contrato hardware-software: la tabla de convenciones de motor (`q_motor = offset + sign * q_policy`) y las ganancias PD documentan cómo mapear la política al firmware del robot, útil para equipos que integren actuadores similares.

## Benchmarks y rendimiento

La model card incluye una sección de evaluación con el curso `O4_ladders` (semilla 1000, 16 robots, sin aleatorización de dominio, sin ruido de observación, acciones deterministas y poses iniciales exactas; un intento termina en la primera caída). Sin embargo, el texto proporcionado se corta antes de mostrar los resultados numéricos del perfil de capacidades. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el grafo es una política de 45 entradas y 12 salidas en float32, con un tamaño de repositorio de 0,0 GB. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU dedicada; una RTX 4090, A100 o H100 están sobredimensionadas para este modelo. Es viable en CPU de a bordo o en aceleradores embebidos.
- Cabe en GPU consumer: sí, en cualquier modelo, e incluso en inferencia solo CPU.
- Opciones de despliegue: ONNX Runtime, TensorRT, OpenVINO o cualquier runtime compatible con opset 17; también es posible portar el grafo a C++ para el controlador del robot.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El requisito funcional es sostener 50 Hz (20 ms por paso de control).

## Comparativa con modelos similares

| Modelo | Tipo | Entradas / salidas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sephu/ppo_rough_astra_v4` | Política PPO para cuadrúpedo `astra_stance3` | 45 / 12 | Un paso (50 Hz) | TODO | Hugging Face, ONNX |
| Políticas de locomoción de Unitree (p. ej. `unitree_rl_gym`) | Políticas PPO para cuadrúpedos Unitree | Variable | Un paso | Según repositorio | Repositorios públicos |
| `legged_gym` / `rsl_rl` (ETH Zúrich) | Framework de entrenamiento y políticas base | Variable | Un paso | BSD-3 (framework) | GitHub |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada, por lo que la comparación se limita a tipo de artefacto, interfaz y licencia.

## Limitaciones y advertencias

- Licencia sin definir (`TODO`): no hay autorización explícita para uso comercial ni para redistribución; conviene contactar con el autor antes de cualquier uso en producción.
- Modelo específico del robot `astra_stance3`: las posiciones por defecto, el orden de articulaciones, las convenciones de motor y las ganancias PD están fijados a esa plataforma; no es transferible a otro cuadrúpedo sin reentrenamiento o recalibración.
- El commit de entrenamiento no quedó registrado en la configuración de la ejecución, lo que dificulta la reproducibilidad exacta del entrenamiento.
- Rango de comandos limitado: vx en [-0,2; 0,3] m/s, vy en [-0,15; 0,15] m/s y wz en [-0,5; 0,5] rad/s; fuera de ese rango el comportamiento no está garantizado.
- Dependencia de la convención de motor: la model card advierte que el mapeo `q_motor = offset + sign * q_policy` solo es correcto si el firmware usa el cero del URDF, y pide verificarlo en banco.
- La normalización está integrada en el ONNX: alimentar observaciones ya normalizadas o con recorte produce acciones incorrectas.
- Riesgo de caída: la evaluación define el fin de un intento en la primera caída; no se documentan mecanismos de recuperación.
- No hay datos publicados de sesgos, alucinación ni rendimiento en benchmarks en la información disponible; al no ser un modelo de lenguaje, esas categorías no aplican del mismo modo, pero la ausencia de métricas numéricas limita la evaluación objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sephu/ppo_rough_astra_v4
- MuJoCo Warp (mjlab): no disponible en la información proporcionada
- Repositorio del proyecto `quadruped-locomotion`: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
