# yeager1225/Emelia

## Resumen

Emelia es un checkpoint de política de control para locomanipulación humanoide, desarrollado por la Universidad de Zhejiang (repositorio de yeager1225) y asociado al artículo "Emelia: An Exploration–Mastery–Distillation Loop for Generalizable Humanoid Locomanipulation". No es un modelo de lenguaje: es una política entrenada mediante aprendizaje por refuerzo que controla un robot humanoide Unitree G1 de 29 grados de libertad para ejecutar tareas de locomoción y manipulación combinadas (transportar y empujar cajas de distintos tamaños).

El repositorio incluye dos artefactos: un checkpoint de despliegue en formato ONNX (`emelia_g1_policy.onnx`) que cubre las cinco tareas principales, y un conjunto de datos de referencia de 7.556 trayectorias robóticas ejecutables, muestreadas a 50 Hz y almacenadas como tensores PyTorch de forma (T, 630). El conjunto de datos documenta posiciones y velocidades del pelvis, articulaciones del robot, pose y velocidad del objeto, poses de enlaces e indicadores de contacto por cuerpo.

Su relevancia radica en que proporciona tanto la política desplegable como datos de trayectoria reproducibles para simulación y sim2sim, lo que facilita la evaluación y reproducción de métodos de locomanipulación generalizable en humanoides. El tamaño del repositorio es de 7,9 GB, dominado por el conjunto de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control de robot humanoide (no disponible el detalle de la red) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | ONNX (checkpoint de despliegue); trayectorias en PyTorch `.pt` (float32) |

## Arquitectura y entrenamiento

La información disponible indica que Emelia se entrena mediante un bucle de "exploración–maestría–destilación" (exploration–mastery–distillation) para lograr locomanipulación generalizable en un Unitree G1 de 29 DoF. El repositorio no detalla la arquitectura interna de la política (tipo de red, número de capas o parámetros) ni el número de tokens o episodios de entrenamiento, por lo que esos datos se consideran no disponibles.

El artefacto desplegable es una política "destination-only" en ONNX que cubre las cinco tareas principales. El conjunto de datos de referencia contiene 7.556 clips distribuidos en cinco tareas: `01_largebox_carry` (1.714), `02_smallbox_carry` (1.193), `03_plasticbox_push` (1.395), `09_largebox_push` (1.620) y `10_plasticbox_carry` (1.634). Cada trayectoria es un tensor float32 de forma (T, 630) a 50 Hz (`dt = 0.02 s`), con pelvis (posición, cuaternión xyzw, velocidad lineal y angular), articulaciones del G1 (posiciones y velocidades), objeto (posición, cuaternión, velocidades), poses y velocidades de enlaces, e indicadores de contacto por cuerpo.

## Capacidades

- Control de locomanipulación humanoide para el robot Unitree G1 (29 DoF).
- Ejecución de cinco tareas: transportar caja grande, transportar caja pequeña, empujar caja de plástico, empujar caja grande y transportar caja de plástico.
- Política de despliegue en ONNX lista para inferencia.
- Conjunto de datos de trayectorias de referencia reproducibles para simulación y evaluación.
- Flujo de sim2sim incluido en el repositorio de código (`deploy/sim2sim.py`).
- No dispone de capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de políticas de locomanipulación: usar el checkpoint ONNX como referencia para comparar el rendimiento de nuevas políticas en las cinco tareas documentadas, gracias a que las trayectorias de referencia permiten medir desviaciones de forma cuantitativa.
- Reproducción de experimentos: el conjunto de 7.556 clips a 50 Hz permite reproducir el entrenamiento o validar métodos de destilación en un entorno controlado con datos públicos.
- Sim2sim y validación previa al despliegue: el script `deploy/sim2sim.py` permite ejecutar la política en simulación antes de transferirla al robot físico, reduciendo el riesgo en pruebas reales.
- Desarrollo de controladores para humanoides: los tensores (T, 630) con pelvis, articulaciones, objeto y contactos sirven como base para entrenar modelos de imitación o predictores de dinámica.
- Investigación en manipulación de objetos: las tareas de transportar y empujar cajas de distintos tamaños y materiales (plástico vs. caja grande) permiten estudiar generalización ante variaciones de objeto.
- Benchmarking de aprendizaje por refuerzo en robótica: las cinco tareas y sus recuentos de clips ofrecen un protocolo reproducible para comparar algoritmos de RL en locomanipulación.
- Integración en pipelines de investigación: al estar bajo licencia MIT y en ONNX, la política puede incrustarse en entornos de simulación o en el stack de control del G1 sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de control en ONNX, el requisito depende del tamaño de la red, que no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. El repositorio no especifica hardware objetivo para inferencia.
- Cabe en GPU de consumo: no disponible; no se puede confirmar sin conocer el tamaño del modelo.
- Opciones de despliegue: inferencia ONNX (runtime ONNX), simulación mediante `deploy/sim2sim.py`, y despliegue en el robot Unitree G1 según el repositorio de código.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de locomanipulación humanoide ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El checkpoint está especializado en el robot Unitree G1 (29 DoF); no es transferible directamente a otras plataformas sin reentrenamiento.
- La política es "destination-only" y cubre únicamente las cinco tareas documentadas; no se garantiza generalización fuera de ellas.
- No se detalla la arquitectura ni el número de parámetros, lo que dificulta estimar requisitos de cómputo y latencia.
- El conjunto de datos está muestreado a 50 Hz con un formato de tensor fijo de 630 dimensiones; cambios en la configuración del robot o del objeto requieren adaptar el formato.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje). El riesgo relevante es de fallo de control o inestabilidad en simulación real.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las dependencias del repositorio de código y del simulador empleado.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; se trata de un artefacto de investigación reciente, no de un modelo ampliamente validado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yeager1225/Emelia
- Página del proyecto: https://nangongyeee.github.io/Emelia/
- arXiv: https://arxiv.org/abs/2612.16207
- PDF: https://arxiv.org/pdf/2612.16207
- Código y despliegue: https://github.com/Nangongyeee/Emelia
