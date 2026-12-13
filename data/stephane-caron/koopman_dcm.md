# stephane-caron/koopman_dcm

## Resumen

Koopman DCM es una colección de tres modelos neuronales en formato ONNX desarrollados por Stéphane Caron que aprenden las componentes divergentes del movimiento (DCM, *divergent component of motion*) de robots con patas. Cada modelo es un observable de Koopman: una red neuronal que mapea un historial corto de medidas y acciones a la DCM, entrenada conjuntamente con su frecuencia natural ω de modo que la DCM sea una eigenfunción inestable del operador de Koopman. El trabajo se publicó en CoRL 2026 bajo el título "Koopman DCM: Unstable Eigenfunctions as Data-driven Representations for Legged Balancing".

Los tres modelos cubren escenarios distintos: equilibrio lateral de un bípedo con ruedas (Cookie) en robot real a 100 Hz, el mismo robot simulado en PyBullet, y el humanoide Unitree G1 de 29 grados de libertad en PyBullet con doble apoyo a 240 Hz. Las frecuencias naturales aprendidas son 3.873 rad/s, 4.728 rad/s y 1.906 rad/s respectivamente.

La relevancia del modelo es doble: por un lado, sustituye la DCM lineal clásica, que requiere un modelo dinámico exacto, por una representación aprendida de datos que captura la dinámica no lineal del robot; por otro, los modelos son ligeros (redes pequeñas en ONNX) y están pensados para ejecutarse en el lazo de control en tiempo real, lo que los hace directamente desplegables en robótica de equilibrio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward que aproxima un observable de Koopman; entrada como *delay embedding* de 10 pasos |
| Parametros totales | no disponible (el tamaño del repositorio es 0.0 GB, lo que sugiere redes de pocos miles de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de historial fija de H = 10 pasos de control |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX float32 |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`) |
| Entrada Cookie | `history`, float32, shape `[1, 120]` (10 medidas de 10 valores + 10 acciones de 1 valor + medida actual) |
| Entrada G1 | `history`, float32, shape `[1, 373]` (10 medidas de 33 valores + 10 acciones de 1 valor + medida actual) |
| Salida | `dcm`, float32, shape `[1]` |
| Frecuencia de control | 100 Hz (Cookie), 240 Hz (G1) |
| Frecuencia natural aprendida ω | 3.873 rad/s (Cookie real), 4.728 rad/s (Cookie PyBullet), 1.906 rad/s (G1) |

## Arquitectura y entrenamiento

Cada modelo aproxima la DCM como una eigenfunción inestable del operador de Koopman asociado a la dinámica del robot. La entrada es un *delay embedding* de H = 10 pasos de control que concatena en orden cronológico las medidas `y` y las acciones `u` pasadas junto con la medida actual, siguiendo el esquema `(y[k-10], u[k-10], ..., y[k-1], u[k-1], y[k])`. Para Cookie, `y` incluye los ángulos de las 6 articulaciones actuadas (cadera, rodilla y rueda de cada lado), la posición del centro de masas en el marco de anclaje centrado entre los contactos de las ruedas y la coordenada lateral normalizada del CoM. Para G1, `y` incluye los 29 ángulos articulares, la posición del CoM relativa al punto de anclaje (punto medio entre pies filtrado paso bajo) y la coordenada lateral normalizada.

La innovación clave es que la red se entrena conjuntamente con su frecuencia natural ω, de forma que la salida se comporte como eigenfunción del operador de Koopman con valor propio asociado a la inestabilidad del equilibrio. Esto convierte la DCM clásica, que exige un modelo dinámico linealizado exacto, en una representación aprendida de datos que captura la dinámica no lineal. Los datos de entrenamiento están publicados en el repositorio de dataset `stephane-caron/koopman_dcm`. No se detalla en la información disponible el número de trayectorias, la composición exacta del dataset ni si se empleó regularización adicional.

## Capacidades

- Estimación de la DCM lateral de un robot a partir de un historial corto de medidas y acciones, en tiempo real (100 Hz para Cookie, 240 Hz para G1).
- Aprendizaje de la frecuencia natural ω como parámetro entrenable junto con la red, sin necesidad de modelo dinámico explícito.
- Generalización a dos morfologías distintas: bípedo con ruedas (Cookie) y humanoide de 29 DoF (Unitree G1).
- Transferencia sim-a-real validada: existe un modelo entrenado en PyBullet y otro entrenado con datos del robot real Cookie.
- Integración en lazos de control MPC para equilibrio (los comandos `evaluate-mpc` del repositorio de código ejecutan la evaluación de la Tabla 2 del paper).
- Ejecución en formato ONNX, lo que permite desplegarlo con runtimes ligeros en el bucle de control.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo específico de robótica.

## Casos de uso

- Equilibrio lateral de un bípedo con ruedas en robot real: el modelo `dcm-cookie.onnx` se ejecuta a 100 Hz sobre el historial de articulaciones y CoM para estimar la DCM y alimentar el controlador de equilibrio, permitiendo cambiar entre DCMs con el joystick (`pixi run real-balance`).
- Control predictivo (MPC) basado en DCM aprendida: el comando `pixi run evaluate-mpc` usa `dcm-pybullet-cookie.onnx` para reproducir la Tabla 2 del paper, sustituyendo la DCM lineal por la aprendida en el lazo de MPC.
- Validación en simulación antes de desplegar en hardware: `dcm-pybullet-cookie.onnx` permite iterar el controlador en PyBullet con interfaz viser en el navegador (`pixi run pybullet-balance`) antes de transferir al robot real.
- Equilibrio de humanoides de doble apoyo: `dcm-pybullet-g1.onnx` estima la DCM lateral del Unitree G1 a 240 Hz, adecuado para controladores de equilibrio en fases de doble apoyo.
- Identificación de la dinámica inestable de un robot: la frecuencia natural aprendida (3.873 rad/s en Cookie real, 1.906 rad/s en G1) sirve como parámetro de diseño para sintonizar controladores.
- Investigación en representaciones de Koopman para robótica: los modelos y el dataset permiten reproducir los experimentos del paper y comparar observables aprendidos frente a DCM analíticas.
- Prototipado rápido de controladores de equilibrio: al ser ONNX de tamaño reducido, se pueden integrar en pipelines de simulación o en bucles de control embebidos sin dependencias pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia la Tabla 1 y la Figura 2 (sección 4 del paper) para el modelo Cookie real y la Tabla 2 para los modelos en PyBullet (Cookie y G1), pero no se incluyen los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el repositorio ocupa 0.0 GB y las entradas son de 120 o 373 valores float32, por lo que el modelo cabe holgadamente en cualquier GPU, CPU o incluso microcontrolador con runtime ONNX.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (RTX 4090, RTX 3060, etc.) o CPU moderna es suficiente. Para el lazo de control a 100-240 Hz, una CPU es adecuada.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en hardware embebido.
- Opciones de despliegue: ONNX Runtime (recomendado por el formato), y los comandos `pixi run` del repositorio de código para simulación y robot real.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la frecuencia de control (100 Hz y 240 Hz) impone cotas superiores de latencia de 10 ms y 4.17 ms respectivamente.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de DCM aprendida o equilibrio de robots con patas.

## Limitaciones y advertencias

- Modelo específico de robótica: no procesa lenguaje, imágenes ni audio; no debe evaluarse con benchmarks de LLM.
- Entrenado para morfologías concretas (Cookie y Unitree G1); no se garantiza su transferencia a otros robots sin reentrenamiento.
- La DCM estimada es lateral y en coordenadas normalizadas; no cubre equilibrio sagital ni movimientos tridimensionales completos.
- Requiere el historial completo de H = 10 pasos con el orden y la normalización exactos descritos; un preprocesado incorrecto invalida la salida.
- Los modelos entrenados en PyBullet pueden sufrir la brecha sim-a-real si se despliegan directamente en hardware; para Cookie real existe un modelo específico entrenado con datos del robot.
- Riesgo de alucinación no aplica en el sentido de LLM, pero la red puede producir estimaciones fuera de rango ante distribuciones de entrada no vistas durante el entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el paper y el código asociado deben citarse según el BibTeX de la model card.
- No se documentan sesgos ni limitaciones idiomáticas porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stephane-caron/koopman_dcm
- Dataset de entrenamiento: https://huggingface.co/datasets/stephane-caron/koopman_dcm
- Paper (arXiv): https://arxiv.org/abs/2607.18760
- Paper (OpenReview PDF): https://openreview.net/pdf?id=mday00WZFr
- Código: https://github.com/stephane-caron/koopman_dcm
