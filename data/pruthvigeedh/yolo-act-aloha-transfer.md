# PruthviGeedh/yolo-act-aloha-transfer

## Resumen

YOLO-Act es una política robótica de imitación al estilo ACT, empaquetada en un único archivo (`vlam.py`), que combina un codificador de imagen YOLO (yolo26n, preentrenado con pesos COCO) con un transformer que predice los siguientes 100 comandos articulares para un entorno ALOHA de dos brazos. Lo desarrolla PruthviGeedh como proyecto independiente, no afiliado a Ultralytics, LeRobot ni al equipo de ACT.

El modelo resuelve la tarea de transferencia de un cubo entre dos brazos robóticos en simulación MuJoCo, a partir de una única cámara RGB (192x256) y 14 posiciones articulares como entrada. Con 13,5 millones de parámetros en total (2,3 millones del codificador YOLO), es un modelo muy ligero orientado a experimentación en robótica con aprendizaje por imitación, entrenado sobre 50 demostraciones humanas del dataset `lerobot/aloha_sim_transfer_cube_human`.

Su relevancia radica en que muestra una integración pragmática de YOLO como backbone visual dentro de una arquitectura tipo ACT, con código mínimo y reproducible (100.000 pasos de entrenamiento, 2,5 horas en `mps`), y publica comparativas honestas frente al ACT de referencia de LeRobot, incluidos checkpoints intermedios y vídeos de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de imitación tipo ACT: codificador visual YOLO (yolo26n) + transformer que predice 100 comandos articulares |
| Parámetros totales | 13,5 M (2,3 M del codificador YOLO) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada secuencial de imagen + 14 posiciones articulares) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (checkpoint cargado con `VLAMPolicy.from_pretrained`); subcarpetas `checkpoints/step_<N>` |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema ACT (Action Chunking with Transformers): un codificador de imagen YOLO preentrenado (yolo26n, 2,3 M de parámetros) extrae características visuales de una imagen RGB de 192x256, que se combinan con las 14 posiciones articulares actuales y se pasan a un transformer que predice los siguientes 100 objetivos de posición articular para ambos brazos. La salida en bloques de 100 comandos (action chunking) reduce el error de composición que aparece al encadenar predicciones paso a paso.

El entrenamiento se realizó sobre el dataset `lerobot/aloha_sim_transfer_cube_human` (50 demostraciones humanas, licencia MIT), durante 100.000 pasos con batch 8, optimizador AdamW, learning rate 0,0001 (×0,1 para el codificador), decaimiento coseno y semilla 0, invirtiendo 2,5 horas en `mps`. El autor publica checkpoints intermedios en los pasos 25.000 y 50.000, y no se menciona uso de RLHF, DPO ni fine-tuning por refuerzo.

## Capacidades

- Generación de comandos articulares: predice los siguientes 100 objetivos de posición para dos brazos robóticos a partir del estado actual.
- Percepción visual: procesa una imagen RGB (192x256) mediante un codificador YOLO preentrenado con pesos COCO.
- Aprendizaje por imitación: política entrenada a partir de demostraciones humanas (behavior cloning con action chunking).
- Ejecución en bucle cerrado en simulación: pensada para ser consultada repetidamente durante un episodio en el simulador ALOHA/MuJoCo.
- Integración mínima: un único archivo (`vlam.py`) con la clase `VLAMPolicy` y carga directa desde Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir y modificar la política para estudiar el efecto de sustituir el backbone visual (ACT clásico con ResNet) por un detector YOLO en tareas de manipulación bimanual.
- Benchmark de referencia en simulación: usar las métricas publicadas (372/500 aciertos, 74,4%) como línea base al comparar nuevas políticas en la tarea ALOHA de transferencia de cubo.
- Prototipado rápido de políticas robóticas: el tamaño (13,5 M de parámetros) y el entrenamiento en 2,5 horas en `mps` permiten iterar en un portátil con Apple Silicon sin GPU de datacenter.
- Educación en robótica: el código en un solo archivo y el script `run.sh` (setup, eval, benchmark) facilitan la demostración end-to-end de una política de imitación en MuJoCo.
- Estudio de action chunking: la predicción de 100 comandos por paso permite analizar el compromiso entre frecuencia de inferencia y estabilidad del control, con checkpoints intermedios (25k, 50k) para trazar curvas de aprendizaje.
- Integración como componente visual en pipelines de robótica: el codificador YOLO puede reutilizarse para tareas de detección en paralelo, aunque la política está especializada en la tarea de transferencia de cubo.

## Benchmarks y rendimiento

| Modelo | Éxito | Intervalo de confianza 95% |
|---|---|---|
| Este modelo (YOLO-Act) | 372/500 (74,4%) | 70% – 78% |
| ACT publicado por LeRobot (mismas posiciones iniciales) | 415/500 (83,0%) | 79% – 86% |

Progreso durante el entrenamiento (evaluaciones de 50 episodios):

| Pasos de entrenamiento | Éxito | Intervalo de confianza 95% |
|---|---|---|
| 25.000 | 31/50 (62,0%) | 48% – 74% |
| 50.000 | 30/50 (60,0%) | 46% – 72% |
| 100.000 | 35/50 (70,0%) | 56% – 81% |

## Requisitos de hardware

- El modelo tiene 13,5 M de parámetros: la inferencia cabe holgadamente en cualquier GPU consumer, e incluso en CPU, aunque no se han publicado cifras exactas de VRAM.
- GPU recomendadas: no aplica una GPU de datacenter; el autor entrenó en `mps` (Apple Silicon), lo que sugiere que una RTX 4090 o incluso una GPU integrada es más que suficiente para inferencia.
- Entrenamiento completo en 2,5 horas en `mps` con batch 8; en GPU NVIDIA dedicada sería previsiblemente más rápido, aunque no se han publicado medidas.
- Opciones de despliegue: librería PyTorch con `ultralytics` (dependencia obligatoria para el codificador YOLO); carga mediante `snapshot_download` y `VLAMPolicy.from_pretrained`; evaluación con el repo `pgeedh/yolo-act` (`./run.sh eval` para 50 episodios, `benchmark` para 500).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| YOLO-Act (este modelo) | 13,5 M (2,3 M encoder) | ALOHA transfer_cube, simulación | No disponible | 74,4% (372/500) | AGPL-3.0 |
| LeRobot ACT (`lerobot/act_aloha_sim_transfer_cube_human`) | No disponible | ALOHA transfer_cube, simulación | No disponible | 83,0% (415/500) | No disponible en la información proporcionada |
| Otros modelos de la comparativa del autor (figuras del repo) | No disponible | ALOHA transfer_cube | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo simulación: no se ha probado en un robot real.
- Una única tarea y una única semilla de entrenamiento (seed 0), lo que limita la generalización de las conclusiones.
- Rendimiento inferior al ACT publicado por LeRobot (74,4% frente a 83,0%), con intervalos de confianza que no se solapan.
- Entrada muy restringida: una cámara RGB de 192x256 y 14 posiciones articulares; no se documenta robustez a cambios de iluminación, fondo o cámara.
- Licencia AGPL-3.0 heredada de Ultralytics: implica obligaciones copyleft fuertes para uso comercial o distribución; quien integre el modelo en un producto debería revisar las implicaciones.
- Depende de `ultralytics`, lo que arrastra también sus términos de licencia y de uso.
- Los vídeos publicados muestran los dos primeros episodios de test en cada checkpoint, no una selección de los mejores; el autor lo advierte explícitamente.
- No hay datos de benchmarks en dominios generales (MMLU, HumanEval, GSM8K): no es un modelo de lenguaje.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí riesgo de predicciones de trayectoria erróneas fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/PruthviGeedh/yolo-act-aloha-transfer
- Repositorio de código y registro de experimentos: https://github.com/pgeedh/yolo-act
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_human
- ACT de referencia de LeRobot: https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human
- Ultralytics (codificador YOLO): https://github.com/ultralytics/ultralytics
- Repositorio original de ACT: https://github.com/tonyzhaozh/act
- LeRobot (datos y simulador): https://github.com/huggingface/lerobot
