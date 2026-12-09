# PrathamNabira/go2-progressive-degradation

## Resumen

Go2 Progressive-Degradation Survival es un conjunto de artefactos de aprendizaje por refuerzo (checkpoints, configuraciones, logs de entrenamiento y telemetría de evaluación) para el control de locomoción tolerante a fallos del robot cuadrúpedo Unitree Go2, entrenado en MuJoCo XLA (MJX) sobre JAX. Lo desarrolla PrathamNabira y se publica bajo licencia MIT. El objetivo es que la política sea capaz de estimar en línea el estado de salud de los actuadores a partir de información propioceptiva y de mantener la locomoción incluso cuando estos degradan su rendimiento de forma progresiva.

El paquete incluye tres variantes de política: `dr_baseline` (entrenamiento con domain randomization sin modelado explícito de fallos), `binary_fault` (fallos binarios) y `continuous_health` (degradación continua con estimación de salud). Cada variante se distribuye como checkpoint en formato msgpack junto con su configuración JSON, logs de entrenamiento en CSV y resultados de un barrido de degradación (`degradation_sweep.csv`), además de telemetría y vídeos a un 70 % de pérdida de capacidad.

No es un modelo de lenguaje ni un modelo generativo: es un artefacto de política de control para robótica. Por tanto, muchas de las filas habituales de una ficha de modelo (contexto, cuantización, idiomas) no aplican y se marcan como no disponibles. Su relevancia está en el ámbito del sim-to-real y la tolerancia a fallos en robótica de patas, donde la estimación implícita de salud de actuadores es un problema abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo entrenada en MuJoCo XLA (MJX) sobre JAX; arquitectura de red no especificada en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | msgpack (checkpoints `<variant>.msgpack` con `<variant>_config.json`) |
| Variantes | `dr_baseline`, `binary_fault`, `continuous_health` |
| Entorno de entrenamiento | MuJoCo XLA (MJX) / JAX |
| Robot objetivo | Unitree Go2 (cuadrúpedo) |
| Tarea | Locomoción tolerante a fallos con estimación de salud de actuadores |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de red de la política (número de capas, tamaño de las capas ocultas, tipo de observaciones o acciones). Lo que sí se especifica es el marco de entrenamiento: aprendizaje por refuerzo en MuJoCo XLA (MJX), la implementación acelerada en JAX del simulador MuJoCo, lo que permite entrenamiento vectorizado en GPU/TPU. El dominio es la locomoción del Unitree Go2.

El elemento diferenciador es la progresión en el modelado de fallos entre las tres variantes. `dr_baseline` usa domain randomization convencional; `binary_fault` introduce fallos binarios de actuador; y `continuous_health` modela una degradación continua con estimación de salud propioceptiva en línea. El paquete incluye un barrido de evaluación de degradación (`eval/degradation_sweep.csv`) y telemetría al 70 % de pérdida (`eval/<variant>_70pct_telemetry.json`), lo que sugiere una evaluación sistemática a lo largo de un continuo de degradación. No se especifican en la información proporcionada el número de pasos de entrenamiento, la composición del dataset de entrenamiento ni si se emplearon técnicas de RL concretas (PPO, SAC, etc.).

## Capacidades

- Locomoción de un cuadrúpedo Unitree Go2 en simulación (MJX).
- Estimación en línea del estado de salud de los actuadores a partir de información propioceptiva (variante `continuous_health`).
- Tolerancia a fallos: mantenimiento de la locomoción bajo degradación progresiva de actuadores.
- Comparación de estrategias de robustez mediante tres variantes entrenadas con distintos modelos de fallo.
- Evaluación reproducible mediante barrido de degradación y telemetría exportada.
- No soporta tool calling, agentes, multilingüismo ni generación de texto: no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en tolerancia a fallos de robots de patas: usar las tres variantes para comparar el efecto de modelar fallos binarios frente a degradación continua en la robustez de la política.
- Desarrollo de estimadores de salud de actuadores: la variante `continuous_health` sirve como referencia para estudiar la estimación propioceptiva del estado de los motores sin sensores adicionales.
- Sim-to-real en Unitree Go2: los checkpoints y configuraciones permiten reproducir el entrenamiento en MJX y transferir la política al robot físico para pruebas de degradación controlada.
- Mantenimiento predictivo en robótica: la telemetría al 70 % de pérdida puede usarse para diseñar umbrales de alerta y políticas de parada segura antes de un fallo total.
- Docencia y reproducción de experimentos de RL: el paquete incluye logs de entrenamiento en CSV y un notebook de demostración solo-CPU (Molab), útil para cursos y validación de pipelines de RL en JAX.
- Benchmarking interno de algoritmos de RL robusto: el barrido de degradación (`degradation_sweep.csv`) proporciona una base de comparación para nuevas políticas sobre el mismo robot y entorno.
- Prototipado de control tolerante a fallos en cuadrúpedos de inspección: emplear la política como línea base antes de portar el control a hardware con actuadores propensos a desgaste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paquete incluye `eval/degradation_sweep.csv` y `eval/<variant>_70pct_telemetry.json`, pero su contenido numérico no se detalla en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño de la red de la política, no especificado).
- GPU recomendadas: no disponible para inferencia; para reentrenamiento en MJX/JAX se beneficia de GPU NVIDIA con soporte CUDA (A100, H100, RTX 4090) o TPU.
- ¿Cabe en GPU de consumo? No disponible; el notebook de demostración indicado es solo-CPU (Molab), lo que sugiere que la inferencia de la política puede ejecutarse en CPU.
- Opciones de despliegue: carga de checkpoints msgpack con el código del repositorio `zero-mile`; notebook de showcase en Molab para CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros artefactos de políticas de locomoción tolerante a fallos para el Unitree Go2 con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP (MMLU, HumanEval, etc.).
- La model card no documenta la arquitectura de red, el algoritmo de RL ni los hiperparámetros, lo que dificulta la reproducibilidad completa.
- El entrenamiento y la evaluación se realizan en simulación (MJX); el rendimiento en el robot físico (sim-to-real) no está cuantificado en la información disponible.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta: sin validación comunitaria.
- La licencia MIT permite uso comercial, pero no se especifican garantías ni condiciones adicionales sobre el hardware o los datos.
- No se documentan sesgos (no aplica en el sentido de NLP) ni riesgos de alucinación; el riesgo principal es la brecha sim-to-real y el sobreajuste a los modelos de fallo entrenados.
- No se especifican los tipos de degradación cubiertos (desgaste, sobrecalentamiento, pérdida de par, etc.) más allá de la descripción genérica.

## Enlaces

- Hugging Face: https://huggingface.co/PrathamNabira/go2-progressive-degradation
- Código: https://github.com/PrathamNabira/zero-mile
- Demostración solo-CPU (Molab): https://molab.marimo.io/github/PrathamNabira/zero-mile/blob/main/notebooks/02_showcase_molab.py
