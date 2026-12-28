# urdfbase/quadruped-locomotion-policy

## Resumen

`urdfbase/quadruped-locomotion-policy` es una política de locomoción para robots cuadrúpedos entrenada mediante aprendizaje por refuerzo (PPO sobre MuJoCo) y distribuida como un único grafo ONNX. Su rasgo diferencial es la transferencia entre morfologías: la misma red de 47 entradas y 12 salidas controla 15 modelos distintos de robots (Unitree Go2, B2, A1, AlienGo, Boston Dynamics Spot, ANYmal B/C/D, Barkour, etc.), con masas comprendidas entre 11,5 kg y 74,6 kg, sin ajuste manual por robot y con seis de ellos nunca vistos en entrenamiento.

La clave técnica es que las observaciones se normalizan en la escala propia de cada robot (velocidades, articulaciones y consignas se expresan en unidades relativas al cuerpo), de modo que la política no percibe metros ni kilogramos absolutos y generaliza entre plataformas de tamaños muy dispares. Además, la política no observa su velocidad real: su entrada se limita a giróscopo, dirección de la gravedad, estados articulares, acción previa, consigna y señal de reloj, lo que permite medir todo lo necesario con sensores presentes en un robot real.

Es relevante ahora porque elimina la necesidad de reentrenar una política por cada chasis: un único archivo ONNX de unos pocos cientos de miles de parámetros, ejecutable a 50 Hz con `onnxruntime`, y un `policy.yaml` por robot que mapea las entradas y salidas a articulaciones, ganancias y límites de par. El autor advierte explícitamente de que no existe todavía validación documentada en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (MLP) entrenada con PPO; capas de 128, 128 y 64 neuronas |
| Parametros totales | No disponible (no se declara el cómputo; la topología es de 47-128-128-64-12) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control sin contexto textual; bucle cerrado por paso con acción previa) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX en precisión nativa; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de robótica; la documentación está en inglés) |
| Licencia | Apache 2.0 para la red y el código; los archivos `robot.xml` heredan la licencia del modelo original de cada fabricante |
| Formato de pesos | ONNX (`policy.onnx`); escenas MuJoCo en XML por robot (`robots/<robot>/robot.xml`) y configuración YAML (`robots/<robot>/policy.yaml`) |

## Arquitectura y entrenamiento

La política es una MLP pequeña (128, 128 y 64 neuronas ocultas) que consume 47 números y produce 12 salidas a 50 Hz. La entrada comprende lectura de giróscopo, dirección de la gravedad, posiciones y estados articulares, la acción emitida en el paso anterior, la consigna de movimiento y una señal de metronomía. La salida se interpreta según el `policy.yaml` de cada robot, donde se definen los nombres de las articulaciones así como las ganancias y los límites de par. El entrenamiento emplea PPO en MuJoCo de forma simultánea sobre nueve robots (Go2, A1, AlienGo, B1, B2, ANYmal B, ANYmal D, Spot y Barkour vB), con aleatorización de masas, motores, fricción y cargas, e interrupciones (empujones) durante el aprendizaje.

El elemento innovador es la representación invariante a la escala: las consignas y las observaciones cinemáticas se expresan en unidades relativas al propio robot, lo que permite que una misma red opere sobre chasis de 11,5 kg a 74,6 kg sin recalibración. La evaluación declarada en MuJoCo sobre suelo plano consta de 15 consignas por robot (partiendo del reposo y de una marcha previa) y 16 empujones de 1 m/s en ocho direcciones: 445 de 450 marchas superadas y 224 de 240 empujones absorbidos.

## Capacidades

- Generación de marcha cuadrúpeda hacia delante con seguimiento de consignas de velocidad y dirección en 15 morfologías distintas.
- Generalización entre plataformas: seis de los quince robots evaluados no estuvieron en el entrenamiento.
- Resistencia a perturbaciones externas: absorbe empujones de 1 m/s aplicados en ocho direcciones.
- Adaptación a diferentes masas y parámetros de motor mediante normalización por escala y `policy.yaml`.
- Control a 50 Hz con un grafo ONNX de 47 entradas y 12 salidas, adecuado para inferencia en CPU en tiempo real.
- Flujo de trabajo para integrar el propio URDF, Xacro o MJCF: la herramienta web del autor identifica las cuatro patas por su geometría y deriva el `policy.yaml` correspondiente.
- Reentrenamiento opcional (fine-tuning con RL) a partir de esta política en el navegador, sin GPU, según el autor.
- Uso de visión: no soportado; la política es ciega y solo emplea propiocepción más metronomía.
- Soporte de tool calling, agentes, razonamiento textual o capacidades multilingües: no aplica; no es un modelo de lenguaje.

## Casos de uso

- Simulación de validación en MuJoCo: clonar el repositorio y ejecutar `python play.py` o `python exam.py` para reproducir la locomoción de Go2 o Spot y recalcular la tabla de evaluación antes de pasar a hardware.
- Control real de un robot cuadrúpedo comercial: mapear las salidas de 12 actuaciones en `policy.yaml` a las articulaciones del Go2 o del Spot, aplicar las ganancias y límites de par declarados y ejecutar el grafo ONNX a 50 Hz en la computadora de a bordo.
- Prototipado de nuevos chasis: para una plataforma nueva, la herramienta del autor extrae las cuatro patas del URDF/Xacro/MJCF y genera el `policy.yaml`, lo que permite probar la política compartida antes de invertir tiempo en entrenamiento específico.
- Fine-tuning de políticas específicas: partir de este checkpoint como inicialización en un entorno MuJoCo propio para acelerar el aprendizaje de marchas adaptadas, tal como propone el flujo de reentrenamiento del autor.
- Investigación en transferencia entre morfologías: la política sirve como línea base para estudiar representaciones invariantes a escala en RL locomotor, comparando plataformas de 11 kg frente a 75 kg con una misma red.
- Demostraciones interactivas y educación: ejecutar la locomoción completa sin instalación en el simulador de navegador del autor, lo que permite enseñar conceptos de RL, URDF y control articular sin infraestructura de GPU.
- Integración en pipelines de simulación a gran escala: al ser un único artefacto ONNX con 50 inferencias por segundo de coste reducido, se puede replicar en bancos de pruebas con muchos robots simulados simultáneamente en CPU.

## Benchmarks y rendimiento

Los siguientes resultados proceden de la tabla de evaluación del autor, medida en MuJoCo sobre suelo plano. Cada robot recibe 15 consignas (partiendo del reposo y desde una marcha en curso) y 16 empujones de 1 m/s en ocho direcciones. No se han publicado resultados de benchmarks estandarizados adicionales en la información disponible.

| Robot | Peso | Velocidad maxima | Marchas superadas | Desvio respecto a la consigna | Empujones absorbidos |
|---|---|---|---|---|---|
| Google Barkour v0 (no visto en entrenamiento) | 11,5 kg | 1,03 m/s | 30 de 30 | 0,04 m/s | 16 de 16 |
| Unitree A1 | 12,5 kg | 1,16 m/s | 30 de 30 | 0,06 m/s | 15 de 16 |
| Unitree Go1 (no visto en entrenamiento) | 12,7 kg | 1,16 m/s | 30 de 30 | 0,04 m/s | 14 de 16 |
| Google Barkour vB | 14,5 kg | 1,25 m/s | 30 de 30 | 0,08 m/s | 16 de 16 |
| Unitree Go2 | 15,2 kg | 1,15 m/s | 30 de 30 | 0,03 m/s | 16 de 16 |
| Unitree As2 (no visto en entrenamiento) | 17,6 kg | 1,04 m/s | 30 de 30 | 0,10 m/s | 16 de 16 |
| Unitree AlienGo | 24,9 kg | 1,35 m/s | 30 de 30 | 0,09 m/s | 14 de 16 |
| Unitree Laikago (no visto en entrenamiento) | 25,2 kg | 1,39 m/s | 25 de 30 | 0,28 m/s | 7 de 16 |
| ANYbotics ANYmal B | 33,3 kg | 1,49 m/s | 30 de 30 | 0,13 m/s | 16 de 16 |
| Unitree A2 (no visto en entrenamiento) | 40,1 kg | 1,40 m/s | 30 de 30 | 0,08 m/s | 16 de 16 |
| ANYbotics ANYmal C (no visto en entrenamiento) | 45,0 kg | 1,17 m/s | 30 de 30 | 0,13 m/s | 16 de 16 |
| Boston Dynamics Spot | 50,3 kg | 1,59 m/s | 30 de 30 | 0,13 m/s | 14 de 16 |
| ANYbotics ANYmal D | 57,0 kg | 1,47 m/s | 30 de 30 | 0,13 m/s | 16 de 16 |
| Unitree B1 | 62,6 kg | 1,64 m/s | 30 de 30 | 0,10 m/s | 16 de 16 |
| Unitree B2 | 74,6 kg | 1,55 m/s | 30 de 30 | 0,09 m/s | 16 de 16 |

Totales agregados: 445 de 450 marchas superadas y 224 de 240 empujones absorbidos. La excepción es Unitree Laikago (25,2 kg), que no estuvo en entrenamiento y necesita ajuste propio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 47 entradas, 12 salidas y capas de 128, 128 y 64 neuronas, el artefacto ONNX es del orden de decenas de miles de parámetros (el repositorio ocupa 0,0 GB), por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se requiere GPU; el ejecutable ONNX funciona en CPU con `onnxruntime`. Cualquier GPU (incluidas GTX/RTX de gama baja) es sobrada para una MLP de este tamaño.
- Cabe en GPU de consumo: sí, y también en CPU y en computadoras embebidas tipo Raspberry Pi o placas con acelerador neural, siempre que sean capaces de ejecutar `onnxruntime` a 50 Hz.
- Opciones de despliegue: `onnxruntime` (Python), MuJoCo para simulación; el repositorio incluye `play.py`, `exam.py` y la clase `Policy` en `dog.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Flujo de reentrenamiento: el autor indica que su entorno web permite reentrenar en el navegador sin GPU (500 instancias en paralelo según la documentación del autor).
- Latencia y throughput estimados: la política se diseña para ejecutarse a 50 Hz (paso de 20 ms); no se publican mediciones de latencia por paso ni throughput en hardware concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Transferencia entre robots | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `urdfbase/quadruped-locomotion-policy` | Política RL cuadrúpeda (ONNX, PPO) | No disponible (MLP 47-128-128-64-12) | Sí: 15 robots, 9 en entrenamiento y 6 no vistos | Apache 2.0 (red y código); `robot.xml` bajo licencia del fabricante | Hugging Face, descargas: 0, likes: 0 |
| Políticas de locomoción de legged_gym / Isaac Gym | Políticas RL cuadrúpedas entrenadas por morfología | No disponible | Normalmente una política por robot | No disponible en la información proporcionada | Repositorios académicos |
| Políticas entrenadas específicamente para Unitree Go2 | Política RL de un solo robot | No disponible | No | No disponible en la información proporcionada | Repositorios de la comunidad |
| MuJoCo Menagerie | Modelos de robots (no políticas) | No aplica | No aplica | Según el fabricante de cada modelo | Open source |

No se dispone de datos de comparación cuantitativa con otras políticas en la información proporcionada.

## Limitaciones y advertencias

- No validada en hardware real: el propio autor declara que no tiene constancia de ninguna ejecución de esta red en un robot físico. Debe tratarse como no probada y comenzar en simulación propia, después con el robot sujeto en un soporte, con límites de par reducidos y una persona junto al interruptor de emergencia.
- Solo suelo plano: el entrenamiento y la evaluación se realizan en MuJoCo sobre una superficie plana; no se documenta rendimiento en escaleras, terrenos irregulares ni resbaladizos.
- Política ciega: no recibe información de visión, elevación del terreno ni obstáculos; cualquier capacidad de navegación depende de módulos externos.
- Dependencia estricta de `policy.yaml`: la política asume las rigideces y los amortiguamientos configurados en ese archivo; cambiar ganancias, límites de par o masas fuera de los rangos de entrenamiento puede invalidar el comportamiento.
- Rendimiento desigual en un robot no visto: Unitree Laikago obtiene 25 de 30 marchas y 7 de 16 empujones absorbidos; el autor indica que necesita entrenamiento específico.
- Sesgos y alucinaciones: no aplican en el sentido habitual, al no ser un modelo generativo de texto; el riesgo equivalente es una marcha inestable o no fiable fuera de la distribución de entrenamiento.
- Restricciones de licencia: la red y el código se publican bajo Apache 2.0, pero cada `robot.xml` deriva del modelo original del fabricante y queda sujeto a la licencia de dicho modelo, presente junto al archivo. Los nombres de los robots pertenecen a sus fabricantes y no suponen respaldo del proyecto.
- Repositorio recién creado (subido el 2026-12-28) con 0 descargas y 0 "likes"; no hay historial de versiones, informes de la comunidad ni pruebas independientes.
- Idiomas: la documentación y las herramientas del proyecto están en inglés; no hay traducción publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/urdfbase/quadruped-locomotion-policy
- Simulador de perro robot en navegador: https://urdfbase.com/robot-dog-simulator/
- Aprendizaje por refuerzo para robótica (reentrenamiento de la política): https://urdfbase.com/reinforcement-learning-robotics/
- Simulador de 15 humanoides: https://urdfbase.com/humanoid-robot-simulator/
- Visor de URDF: https://urdfbase.com/viewer/
- Editor de URDF: https://urdfbase.com/urdf-editor/
- Conversor URDF a MJCF, SDF y USD: https://urdfbase.com/convert/
- Servicio de entrenamiento de robots: https://urdfbase.com/robot-training-service/
- Sitio del proyecto: https://urdfbase.com
- Contacto declarado en la model card: hello@urdfbase.com
- Paper, arXiv o repositorio de código adicional: no disponible en la información proporcionada.
