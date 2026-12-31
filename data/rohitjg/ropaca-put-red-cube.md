# rohitjg/ropaca-put-red-cube

## Resumen
`rohitjg/ropaca-put-red-cube` es un modelo de política robótica (policy) de tipo ACT (Action Chunking Transformer) desarrollado por el usuario rohitjg, orientado a controlar brazos robóticos simulados para colocar un cubo rojo en una zona objetivo. El modelo se integra con ropaca, un framework que abstrae la morfología del brazo: la red nunca ve el brazo real en la imagen de cámara, sino una mano virtual superpuesta, y solo predice el destino de la mano; ropaca se encarga de resolver la cinemática de los joints concretos del robot.

Con 51,6 millones de parámetros y ~0,2 GB de tamaño de repositorio, es un modelo pequeño pensable para demostraciones, prototipado rápido de pipelines de manipulación y experimentos de transferencia entre morfologías. La arquitectura ACT es relativamente ligera y permite inferencia en tiempo real en GPUs de consumo, pero el contexto de uso es estrictamente simulado: el autor advierte explícitamente que no se ha probado en ningún brazo real.

Es relevante ahora por dos motivos: por un lado, muestra un enfoque de "política agnóstica al brazo" mediante renderizado de una mano genérica que evita reentrenar por cada robot; por otro, publica tasas de éxito por morfología (62-100 % según brazo) que ilustran el problema de generalización en robótica. La licencia Apache 2.0 facilita su reutilización.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.586.694 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico; sin idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería LeRobot) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura ACT (Action Chunking Transformer), un transformer de imitación que predice secuencias de acciones ("chunks") a partir de observaciones visuales y de estado. En este caso, la particularidad es que la observación de la cámara no muestra el brazo real: ropaca superpone una mano simple y universal, de modo que la red no aprende características ligadas a una morfología concreta de brazo. La red predice hacia dónde debe ir la mano, y ropaca traduce esa predicción a ángulos de joints del robot destino.

El entrenamiento se realizó sobre 600 ejemplos simulados generados por un programa, cubriendo cuatro tipos de brazo. En muchos de esos ejemplos se añadió ruido posicional (la mano aparece ligeramente desviada respecto a su trayectoria) y se rellenaron las zonas ocultas por el brazo con la última observación disponible. Partió de los pesos de `ropaca-pick-red-cube`, un modelo previamente entrenado para recoger el cubo rojo, de modo que no incorpora pesos de terceros. La tarea aprendida es: colocar un cubo rojo de 2 a 3 cm en una zona de 12 x 10 cm situada entre 16 y 28 cm delante del brazo y 6 a 16 cm a la izquierda, con hasta dos cubos adicionales sobre la mesa.

## Capacidades
- Manipulación robótica simulada: colocar un cubo rojo en una zona objetivo definida.
- Generalización a morfologías de brazo no vistas en entrenamiento (ViperX 300 S, UFACTORY xArm 7, Kinova Gen3 lite, ARX L5) gracias al renderizado de una mano genérica.
- Tolerancia a cubos distractores: la tarea admite hasta dos cubos adicionales en la mesa.
- Control de brazos con al menos 5 joints, dos dedos con apertura de 35 mm y cámara.
- Funcionamiento en simulación mediante la CLI de ropaca (`ropaca run put-red-cube --arm <modelo> --sim`).
- No es un modelo de texto, código, visión general ni de razonamiento lingüístico: es una policy robótica.

## Casos de uso
- **Verificación de viabilidad de un brazo en simulación**: antes de aplicar una política a hardware real, se ejecuta con `ropaca test` sobre el brazo destino para estimar la tasa de éxito en 100 escenas u otro lote simulado.
- **Prototipado rápido de tareas pick-and-place**: sirve como base de partida en investigación para validar pipelines de control y datos sintéticos en un entorno reproducible antes de invertir en datos reales.
- **Banco de pruebas de transferencia entre morfologías**: por su diseño agnóstico al brazo, permite comparar cómo una misma política se comporta en robots con distintas cinemáticas.
- **Integración en un pipeline de entrenamiento ACT**: al estar soportado por LeRobot y safetensors, se puede usar como inicialización para fine-tuning con datos propios.
- **Demostraciones educativas**: por su tamaño reducido (~0,2 GB) y simplicidad, es práctico para cursos sobre robótica basada en aprendizaje e imitación.
- **Evaluación de robustez frente a ruido y distracciones**: los datos de entrenamiento incluyen ruido posicional y cubos distractores, lo que permite usarlo en experimentos sobre robustez de políticas.

## Benchmarks y rendimiento
Tasas de éxito reportadas por el autor en simulación, con 100 escenas nuevas por brazo mediante `ropaca test`:

| Brazo | ¿En entrenamiento? | Éxito |
|---|---|---|
| SO-101 | Sí | 62/100 |
| ReactorX-200 | Sí | 99/100 |
| WidowX 250 S | Sí | 98/100 |
| Franka Panda | Sí | 68/100 |
| ViperX 300 S | No | 100/100 |
| UFACTORY xArm 7 | No | 97/100 |
| Kinova Gen3 lite | No | 78/100 |
| ARX L5 | No | 100/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; este es un modelo de robótica y no aplica ese tipo de evaluación. El autor indica que, cuando falla, los modos típicos son no haber agarrado el cubo o agotar el tiempo límite.

## Requisitos de hardware
- **VRAM de inferencia**: no disponible como dato oficial; con 51,6 M de parámetros y safetensors de ~0,2 GB, la inferencia en FP32 ronda los 200 MB de pesos más overhead, cómodo en cualquier GPU con ≥4 GB.
- **GPU recomendadas**: no disponibles como dato oficial; por tamaño, cualquier RTX 3060 o superior es suficiente. No requiere A100 ni H100.
- **GPU de consumo**: cabe con holgura en GPUs integradas y dedicadas de gama media y baja.
- **Despliegue**: soportado por la librería LeRobot; se ejecuta a través de la CLI de ropaca (`uv tool install ropaca`; `ropaca run put-red-cube --arm vx300s --sim`). No se mencionan vLLM, llama.cpp ni TGI (no aplican a una policy ACT).
- **Latencia y throughput**: no disponibles.
- **Requisitos adicionales en simulación**: al menos 5 joints, dos dedos con 35 mm de apertura, cámara y capacidad de apuntar una mano recta hacia abajo a 17-30 cm de la base del brazo (verificable con `ropaca check`).

## Comparativa con modelos similares
| Modelo | Arquitectura | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ropaca-put-red-cube | ACT | 51,6 M | No disponible | Colocar cubo rojo en zona (simulado) | Apache-2.0 | Hugging Face |
| ropaca-pick-red-cube | ACT | No disponible | No disponible | Recoger cubo rojo (simulado) | No disponible | Hugging Face |
| Otros modelos ACT en LeRobot | ACT | No disponible | No disponible | Manipulación de imitación | Variable | Hugging Face |

No hay datos disponibles de modelos comparables concretos de robótica con arquitectura y licencia equivalentes en la información proporcionada. `ropaca-pick-red-cube` es el predecesor directo del modelo descrito, ya que este partió de sus pesos.

## Limitaciones y advertencias
- **Cero validación real**: todo es simulado; el autor advierte que no se ha probado en ningún brazo real y que es esperable que falle en hardware físico.
- **Solo simulación en entrenamiento**: la red únicamente ha visto imágenes simuladas; distribuciones visuales reales (iluminación, ruido de cámara, texturas) no están cubiertas.
- **Tarea muy acotada**: 1 objeto (cubo rojo de 2-3 cm), zona fija de 12 x 10 cm, con hasta 2 cubos distractores. No generaliza a otras tareas ni objetos.
- **Tasas de éxito heterogéneas**: en SO-101 (62 %) y Franka Panda (68 %) el fallo es reseñable, aunque estuvieran en entrenamiento; en Kinova Gen3 lite llega al 78 %. En ViperX 300 S y ARX L5 alcanza el 100 %, pero se aclara que ropaca se ajustó con ayuda de estos dos, por lo que su estado de "no visto" es parcial.
- **Requisitos físicos estrictos**: brazos con menos de 5 joints, dedos con apertura insuficiente o sin cámara no son compatibles.
- **Ventana de acción y tiempo**: fallos frecuentes por no agarrar el cubo o agotar el tiempo disponible.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial y modificación, pero la ausencia de validación real limita su aplicabilidad en entornos productivos.
- **Caveat de producción**: el propio flujo de ropaca exige al menos 50 % de éxito en 20 ensayos simulados en un brazo nuevo antes de permitirle mover hardware real.

## Enlaces
- Hugging Face: https://huggingface.co/rohitjg/ropaca-put-red-cube
- Repositorio ropaca: https://github.com/rohitjg13/ropaca
- Experimento 1 (any-picture): https://github.com/rohitjg13/ropaca/blob/main/experiments/any-picture/README.md
- Experimento 2 (stack): https://github.com/rohitjg13/ropaca/blob/main/experiments/stack/README.md
- Modelo predecesor (pick-red-cube): https://huggingface.co/rohitjg/ropaca-pick-red-cube
