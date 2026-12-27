# PruthviGeedh/lerobot-act-yolo26n-aloha-transfer

## Resumen

`lerobot-act-yolo26n-aloha-transfer` es una política de imitación robótica publicada por PruthviGeedh que sustituye el backbone ResNet18 de ACT (Action Chunking with Transformers, versión 0.4.4 sin modificar de LeRobot) por el backbone y el cuello de un detector YOLO26n preentrenado con pesos COCO. El modelo recibe una imagen RGB de 480 x 640 y 14 posiciones articulares de dos brazos y predice los siguientes 100 objetivos de posición conjunta para ambos brazos. Es un proyecto independiente, no afiliado a Ultralytics, LeRobot ni al equipo original de ACT.

La política completa tiene 42,6 millones de parámetros, de los cuales 2,3 millones corresponden al encoder YOLO26n. Se entrenó durante 80.000 pasos con el conjunto de datos `lerobot/aloha_sim_transfer_cube_human` (50 demostraciones humanas en simulación ALOHA con una sola cámara RGB) y alcanza un 67,4 % de éxito en 500 episodios de prueba (intervalo del 95 %: 63 %–71 %), frente al 83,0 % reportado por LeRobot para su ACT publicado con las mismas posiciones iniciales.

Su relevancia es metodológica más que de rendimiento: explora si un backbone de detección preentrenado en COCO puede sustituir a un backbone ImageNet en un transformer de imitación, y documenta el resultado con intervalos de confianza y registro completo de experimentos en un repositorio público. El modelo es de simulación, una sola tarea y una sola semilla de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone y cuello YOLO26n sustituyendo a ResNet18 |
| Parametros totales | 42,6 M (política completa); encoder YOLO26n: 2,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación por observación; salida de 100 pasos de acción por inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin entrada/salida de texto) |
| Licencia | AGPL-3.0 (heredada de Ultralytics) |
| Formato de pesos | checkpoint de PyTorch (librería `pytorch`); tamaño del repo 0,7 GB, con checkpoints adicionales en `checkpoints/` (pasos 20.000, 40.000 y 60.000) |

## Arquitectura y entrenamiento

Se parte del ACT estándar de LeRobot (versión 0.4.4), un transformer de imitación por troceado de acciones (action chunking) que mapea observaciones a bloques de acciones futuras. La única modificación es el encoder visual: el ResNet18 original se reemplaza por el backbone y el neck de `yolo26n.pt` preentrenado con pesos COCO de Ultralytics. La entrada es una imagen RGB de 480 x 640 más 14 posiciones articulares (dos brazos ALOHA); la salida son los 100 objetivos de posición articular siguientes para ambos brazos.

El entrenamiento utiliza 50 demostraciones humanas de `lerobot/aloha_sim_transfer_cube_human` (tarea de traspaso de cubo entre dos brazos en simulación MuJoCo, licencia MIT). Configuración: 80.000 pasos, batch de 8, optimizador AdamW, tasa de aprendizaje 1e-5, semilla 1000, 6,7 horas en backend `mps`. No se mencionan RLHF, DPO ni otros ajustes por preferencias; el método es imitación supervisada pura. El autor publica checkpoints intermedios cada 20.000 pasos para reproducir la curva de aprendizaje.

## Capacidades

- Control robótico de imitación en simulación: genera bloques de 100 pasos de acción articular para dos brazos a partir de una imagen y el estado de las articulaciones.
- Traspaso de cubo entre brazos en el entorno ALOHA simulado (`aloha_sim_transfer_cube_human`), con una única cámara RGB.
- Extracción de características visuales mediante un backbone de detección YOLO26n preentrenado en COCO.
- Evaluación reproducible con `./run.sh lerobot-benchmark`, que permite medir el éxito sobre episodios generados por el simulador.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, soporte de agentes ni capacidades multilingües: la pipeline declarada es `robotics`.

## Casos de uso

- Investigación en backbones visuales para imitación: comparar el efecto de un backbone preentrenado en detección (YOLO26n, COCO) frente a uno preentrenado en clasificación (ResNet18, ImageNet) en una misma tarea y con las mismas demostraciones.
- Reproducción de experimentos de ACT: el repositorio `pgeedh/yolo-act` incluye script de instalación (`lerobot-setup`) y de benchmark (`lerobot-benchmark`), de modo que un laboratorio puede replicar la curva de éxito a 20.000, 40.000, 60.000 y 80.000 pasos.
- Análisis de curvas de aprendizaje en imitación: los checkpoints intermedios permiten estudiar cuándo satura el rendimiento (52,0 % a 20.000 pasos; 72,0 % a 80.000 pasos en evaluaciones de 50 episodios).
- Prototipado de políticas de manipulación bimanual en simulación antes de invertir en hardware: el modelo sirve como línea base cuantificada (67,4 % en 500 episodios) frente a la que medir variantes.
- Estudio de la sustitución de encoders en transformers de acción: el modelo aísla el cambio de encoder manteniendo intacto el resto de ACT, lo que facilita atribuir diferencias de rendimiento.
- Evaluación de costes de licencia y despliegue: permite medir el impacto práctico de adoptar un componente AGPL-3.0 (Ultralytics) en una pipeline de robótica, antes de decidir si se integra en un producto.

## Benchmarks y rendimiento

| Modelo | Episodios | Tasa de éxito | Intervalo del 95 % |
|---|---|---|---|
| Este modelo (ACT + YOLO26n) | 500 | 337/500 (67,4 %) | 63 %–71 % |
| ACT publicado por LeRobot (`lerobot/act_aloha_sim_transfer_cube_human`) | 500 | 415/500 (83,0 %) | 79 %–86 % |

Curva de evaluación durante el entrenamiento (50 episodios por punto):

| Pasos | Éxito | Intervalo del 95 % |
|---|---|---|
| 20.000 | 26/50 (52,0 %) | 39 %–65 % |
| 40.000 | 33/50 (66,0 %) | 52 %–78 % |
| 60.000 | 35/50 (70,0 %) | 56 %–81 % |
| 80.000 | 36/50 (72,0 %) | 58 %–83 % |

No se han publicado benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a una política robótica) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La política tiene 42,6 M de parámetros, por lo que en fp32 ocupa del orden de 170 MB de pesos; con la imagen de 480 x 640 y los buffers de ACT el requisito real debería ser bajo, pero el autor no publica mediciones.
- GPU recomendadas: no disponible. El entrenamiento se realizó en `mps` (Apple Silicon), lo que indica que la carga de entrenamiento cabe en hardware de consumo Mac.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 42,6 M de parámetros; no hay confirmación explícita del autor.
- Opciones de despliegue: el flujo documentado es `run.sh lerobot-setup` y `run.sh lerobot-benchmark` sobre el repositorio `pgeedh/yolo-act`, con LeRobot como librería. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles. El único dato temporal es el coste de entrenamiento (6,7 horas en `mps` para 80.000 pasos).

## Comparativa con modelos similares

| Modelo | Arquitectura / encoder | Parámetros | Tarea y conjunto de datos | Éxito | Licencia |
|---|---|---|---|---|---|
| Este modelo | ACT + YOLO26n (2,3 M en el encoder) | 42,6 M | `aloha_sim_transfer_cube_human`, 50 demostraciones | 67,4 % (337/500) | AGPL-3.0 |
| `lerobot/act_aloha_sim_transfer_cube_human` | ACT + ResNet18 | no disponible en la información | Mismo conjunto y tarea | 83,0 % (415/500) | MIT (según LeRobot) |
| ACT original (repositorio `tonyzhaozh/act`) | ACT + ResNet18 | no disponible en la información | Tareas ALOHA | no disponible | MIT (según el repositorio original) |

El gráfico de resultados del autor compara cinco modelos, pero en la información disponible solo se detallan las cifras de los dos primeros.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no se ha probado en un robot real.
- Una sola tarea (traspaso de cubo en ALOHA simulado, una cámara RGB) y una sola semilla de entrenamiento (1000); no hay evidencia de generalización a otras tareas, cámaras o configuraciones.
- Rendimiento inferior al ACT de referencia: 67,4 % frente a 83,0 %, una diferencia de unos 16 puntos porcentuales con intervalos de confianza del 95 % no solapados.
- Riesgo de alucinación: no aplica en sentido lingüístico, pero sí existe riesgo de acciones aberrantes fuera de la distribución de las 50 demostraciones de entrenamiento.
- Sesgos: no disponibles. El único sesgo estructural identificable es la dependencia de una cámara y de posiciones iniciales concretas; las pruebas comparativas se realizaron "con las mismas posiciones iniciales".
- Restricción de licencia: AGPL-3.0, heredada de Ultralytics YOLO. Es una licencia copyleft de red que impone obligaciones de publicación de código modificado también en servicios en red, lo que puede bloquear su uso en productos propietarios; no es apta si se requiere integración comercial cerrada.
- No hay datos de cuantización ni de latencia, de modo que cualquier despliegue en tiempo real en un robot físico requeriría mediciones propias.
- Los vídeos `preview` muestran solo éxitos; únicamente `eval_rollouts_80000.mp4` muestra los dos primeros episodios de prueba sin selección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PruthviGeedh/lerobot-act-yolo26n-aloha-transfer
- Código, comparativas y registro de experimentos: https://github.com/pgeedh/yolo-act
- Conjunto de datos: https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_human
- ACT de referencia publicado por LeRobot: https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human
- Implementación original de ACT: https://github.com/tonyzhaozh/act
- LeRobot: https://github.com/huggingface/lerobot
- Ultralytics: https://github.com/ultralytics/ultralytics
- Vídeo de vista previa: https://huggingface.co/PruthviGeedh/lerobot-act-yolo26n-aloha-transfer/resolve/main/videos/preview.mp4
- Vídeo de evaluación: https://huggingface.co/PruthviGeedh/lerobot-act-yolo26n-aloha-transfer/resolve/main/videos/eval_rollouts_80000.mp4
