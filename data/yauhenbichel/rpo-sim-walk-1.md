# YauhenBichel/rpo-sim-walk-1

## Resumen

rpo-sim walk-1 es una política de control entrenada con aprendizaje por refuerzo (PPO) para que el humanoide open source Roboto Origin (RPO) de RoboParty camine siguiendo comandos de joystick en el simulador MuJoCo. La desarrolla YauhenBichel y se publica bajo licencia Apache 2.0 como un artefacto de investigación reproducible: el modelo, la configuración de entrenamiento, las métricas y los informes de evaluación van incluidos en el repositorio.

El interés del trabajo está en su economía de medios: se entrenó con MJX, MuJoCo Playground y Brax sobre la CPU de un único servidor doméstico (AMD Ryzen AI Max+ 395, JAX con 16 dispositivos), completando 100,27 millones de pasos de entorno en unas 6 horas a unos 5.000 pasos por segundo, sin GPU. La política resultante aguanta 20 segundos caminando a 0,3 m/s o girando en el sitio a ±0,5 rad/s, y supera además pruebas de sim-to-sim en MuJoCo estándar con retardo de acción de 20 ms y ruido sensorial.

No es un modelo de lenguaje: es un checkpoint de pesos de una red de política y valor (MLP 512-256-128) para un robot de 23 articulaciones y 33,8 kg, con observaciones de 85 valores a 50 Hz. Resulta relevante para quienes investigan locomoción bípeda con recursos limitados y quieren una referencia reproducible de sim-to-sim sin depender de clústeres de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (política y valor) entrenada con PPO y actor-crítico asimétrico; redes 512-256-128 |
| Parametros totales | no disponible (no se indica el recuento de parámetros de las MLP) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de un único frame de 85 valores a 50 Hz |
| Tipos de cuantizacion | no disponible (pesos serializados como pickle de Brax; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `params-best.pkl` (pickle de Python con parámetros de Brax PPO: normalizador de observaciones, redes de política y valor) |

## Arquitectura y entrenamiento

La política es una MLP con capas 512-256-128 que mapea una observación de 85 valores a 23 offsets de posición articular (escala de acción 0,25 rad). La observación incluye velocidad lineal de la base, giroscopio, vector de gravedad, comando (vx, vy, yaw rate), posiciones articulares relativas a la pose por defecto, velocidades articulares, última acción y fase de marcha (coseno y seno por pie). El control se ejecuta a 50 Hz con paso de física de 2 ms, sobre el humanoide Roboto Origin de 23 articulaciones (6 por pierna, 1 de cintura, 5 por brazo), base flotante y 33,8 kg, con objetivos de posición PD y las ganancias de RoboParty.

El entrenamiento usó PPO (Brax 0.14.2) con actor-crítico asimétrico: el crítico ve un estado privilegiado de 180 valores. Se ejecutaron 4.096 mundos en paralelo durante 100.270.080 pasos de entorno, con lr 3e-4, descuento 0,97, unroll 20, batch 256, 32 minibatches, 4 actualizaciones por batch, entropía 0,005 y clip 0,2. El entorno se adapta de la tarea joystick del Booster T1 de MuJoCo Playground e incorpora aleatorización de dominio (fricción del suelo 0,4-1,0, fricción articular, armature, masas de eslabones ±2%, masa del torso ±1 kg, offsets articulares ±0,05 rad, amortiguación de actuadores), ruido de observación y empujones aleatorios de 0,1 a 1,0 m/s cada 5-10 s. La recompensa de evaluación pasó de 0,45 a 28,17 y la longitud media de episodio de 49 a 740 pasos sobre 1.000.

## Capacidades

- Locomoción bípeda con comandos de joystick: avance a 0,3 m/s y giro en el sitio a ±0,5 rad/s durante 20 s sin caer.
- Seguimiento de comandos de velocidad lineal (vx, vy) y velocidad angular de guiñada (yaw rate) dentro de los rangos de entrenamiento: vx en [-0,4, 0,6] m/s, vy en [-0,4, 0,4] m/s, yaw rate en [-0,8, 0,8] rad/s.
- Mantenimiento de postura estática (escenario de pie), aunque no se evalúa formalmente.
- Robustez a retardo de acción de 20 ms (un paso de control) en simulación.
- Robustez a ruido de observación al nivel usado en entrenamiento.
- Robustez a perturbaciones físicas aleatorias (empujones de 0,1 a 1,0 m/s) y a variaciones de parámetros físicos del dominio.
- Transferencia sim-to-sim: la misma política funciona en MJX y en MuJoCo 3.13.0 estándar.
- No soporta tool calling, agentes, multilingüismo, visión ni audio; es una política de control motor.

## Casos de uso

- Investigación en locomoción bípeda con hardware modesto: sirve como línea base reproducible para comparar algoritmos de RL (PPO frente a alternativas) sin necesidad de GPU, ya que el entrenamiento completo se documenta en unas 6 horas de CPU.
- Validación de pipelines sim-to-sim: el repositorio incluye informes de evaluación en MJX y en MuJoCo estándar con condiciones de retardo y ruido, útiles para comprobar que una pila de simulación propia reproduce los resultados antes de portar la política a otro simulador.
- Pruebas de robustez de controladores: los escenarios con retardo de 20 ms y ruido sensorial permiten evaluar la tolerancia de un robot o de una pila de control ante latencias reales de comunicación.
- Docencia y formación en RL aplicado a robótica: el par política + configuración completa (`config.json`) permite estudiar el efecto de la aleatorización de dominio, los empujones y el actor-crítico asimétrico sobre el comportamiento aprendido.
- Base para ajuste fino de tareas de marcha: al estar bajo Apache 2.0 y con la configuración expuesta, se puede reentrenar o modificar la recompensa y los comandos para nuevas tareas de locomoción sobre el mismo robot.
- Evaluación comparativa de simuladores: la política se comporta de forma casi idéntica en MJX y en MuJoCo (errores de velocidad lineal de 0,009-0,042 m/s en nominal), lo que la hace útil como referencia para medir discrepancias entre motores de física.
- Demostración de transferencia a hardware en laboratorios con el Roboto Origin: los pesos y las condiciones de evaluación permiten planificar pruebas en el robot físico con expectativas cuantificadas de seguimiento de comandos.

## Benchmarks y rendimiento

Evaluación en MJX (simulador de entrenamiento), política determinista, 20 s tras 2 s de calentamiento:

| Escenario | Comando (vx, vy, wz) | Superado | Supervivencia | vx media | vy media | wz media | Error vel. lineal | Error yaw |
|---|---|:-:|---:|---:|---:|---:|---:|---:|
| forward | 0,3, 0, 0 | sí | 20 s | 0,305 | -0,007 | 0,044 | 0,009 | 0,044 |
| turn left | 0, 0, +0,5 | sí | 20 s | -0,008 | -0,024 | 0,579 | 0,026 | 0,079 |
| turn right | 0, 0, -0,5 | sí | 20 s | 0,042 | 0,003 | -0,491 | 0,042 | 0,009 |
| stand | 0, 0, 0 | (no juzgado) | 20 s | 0,000 | 0,000 | -0,002 | 0,000 | 0,002 |

Sim-to-sim en MuJoCo 3.13.0 estándar (mismos escenarios, cuatro condiciones):

| Condición | Escenario | Superado | Supervivencia | vx media | vy media | wz media | Error vel. lineal | Error yaw |
|---|---|:-:|---:|---:|---:|---:|---:|---:|
| nominal | forward | sí | 20 s | 0,305 | -0,007 | 0,045 | 0,009 | 0,045 |
| nominal | turn left | sí | 20 s | -0,007 | -0,024 | 0,578 | 0,025 | 0,078 |
| nominal | turn right | sí | 20 s | 0,042 | 0,004 | -0,492 | 0,042 | 0,008 |
| delay 20 ms | forward | sí | 20 s | 0,332 | 0,001 | 0,084 | 0,032 | 0,084 |
| delay 20 ms | turn left | sí | 20 s | 0,025 | 0,000 | 0,592 | 0,025 | 0,092 |
| delay 20 ms | turn right | sí | 20 s | 0,040 | 0,005 | -0,402 | 0,041 | 0,098 |
| noise | forward | sí | 20 s | 0,305 | -0,009 | 0,024 | 0,010 | 0,024 |
| noise | turn left | sí | 20 s | 0,017 | -0,019 | 0,553 | 0,025 | 0,053 |
| noise | turn right | sí | 20 s | 0,034 | -0,005 | -0,491 | 0,035 | 0,009 |
| delay + noise | forward | sí | 20 s | 0,332 | 0,001 | 0,061 | 0,032 | 0,061 |

Datos adicionales de la evaluación: caminando hacia delante recorre 5,9 m en 20 s, la base se mantiene a 0,74 m o más de altura y el par articular máximo es de 42 Nm (los límites de cadera y rodilla son 120 Nm). La recompensa de evaluación durante el entrenamiento alcanzó 28,17 a los 100 M de pasos, con longitud media de episodio de 740 sobre 1.000.

## Requisitos de hardware

- Entrenamiento: se completó en CPU con un AMD Ryzen AI Max+ 395, JAX 0.9.2 con 16 dispositivos, a unos 5.000 pasos/s y unas 6 horas (21.497 s) para 100 M de pasos. No requiere GPU.
- Inferencia: al ser una MLP 512-256-128, la inferencia es muy ligera; el coste dominante es el simulador de física (MuJoCo/MJX) o el robot real, no la red. No se publican cifras de VRAM ni de latencia de inferencia.
- GPU: no se documenta ninguna GPU recomendada; el trabajo se diseñó explícitamente para funcionar sin GPU.
- Cabe en GPU de consumo: no aplica como requisito; la política es lo bastante pequeña para ejecutarse en CPU.
- Despliegue: el formato es un pickle de Brax (`params-best.pkl`), por lo que la pila natural es JAX + Brax + MuJoCo/MJX (MuJoCo 3.13.0, Playground 0.2.0, Brax 0.14.2). No se documentan exportaciones a ONNX, TorchScript ni otros formatos.
- Latencia y throughput: control a 50 Hz con paso de física de 2 ms; no se publican cifras de latencia de la política aislada.

## Comparativa con modelos similares

| Modelo | Tipo | Robot / tarea | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rpo-sim walk-1 | Política PPO (MLP) | Roboto Origin, marcha con joystick | 100 M pasos, CPU, ~6 h | Apache 2.0 | Hugging Face + GitHub |
| Políticas del Booster T1 joystick (MuJoCo Playground) | Política PPO en entorno de referencia | Booster T1, marcha con joystick | No disponible en la información proporcionada | No disponible | MuJoCo Playground |
| Otras políticas de locomoción para humanoides open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables de otras políticas en la información proporcionada; la comparación directa de rendimiento con alternativas no está disponible.

## Limitaciones y advertencias

- Entrenada exclusivamente en simulación: no se documentan pruebas en el robot físico, solo sim-to-sim; el salto a hardware real no está validado.
- Los comandos de evaluación están dentro de los rangos de entrenamiento (vx en [-0,4, 0,6] m/s, yaw rate en [-0,8, 0,8] rad/s); fuera de esos rangos el comportamiento no está caracterizado.
- La evaluación se limita a 20 s por escenario y a tres comandos (avance, giro izquierda, giro derecha); no cubre terrenos irregulares, escaleras, pendientes ni obstáculos.
- El escenario de pie se reporta pero no se juzga, por lo que no hay garantía formal de estabilidad estática.
- La robustez se demuestra con retardo de 20 ms y ruido al nivel de entrenamiento; retardos o ruidos mayores no se han evaluado.
- Los pesos se distribuyen como pickle de Python (`params-best.pkl`); la propia model card advierte que deserializar un pickle puede ejecutar código, así que debe cargarse solo desde una fuente y revisión de confianza.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no se ofrece ninguna garantía ni soporte; el autor no documenta mantenimiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, tool calling ni multilingüismo, y no debe evaluarse con benchmarks de NLP.
- Sesgos: no se documentan sesgos de comportamiento más allá de los derivados de la aleatorización de dominio y de la distribución de comandos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YauhenBichel/rpo-sim-walk-1
- Repositorio de código, entrenamiento y evaluación: https://github.com/YauhenBichel/rpo-sim (commit `53e96ac`)
- MuJoCo Playground: https://github.com/google-deepmind/mujoco_playground
- Brax: https://github.com/google/brax
- MuJoCo / MJX: https://github.com/google-deepmind/mujoco
- Roboto Origin (RoboParty): no disponible en la información proporcionada
