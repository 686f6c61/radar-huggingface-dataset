# openrobobench/so101-three-blocks-stacked-act

## Resumen

`openrobobench/so101-three-blocks-stacked-act` es una política robótica de imitación entrenada con el algoritmo ACT (Action Chunking with Transformers) de LeRobot y publicada por OpenRoboBench como línea base oficial de la misión M03 (apilado de tres bloques) para el brazo robótico SO-ARM101 en simulación. El modelo consume imágenes de dos cámaras (frontal y de muñeca) junto con las 6 posiciones articulares actuales, y predice trozos de 100 acciones consistentes en 6 objetivos articulares por paso.

Con 51.668.614 parámetros y un repositorio de 0,2 GB en formato safetensors, la política se entrenó sobre 357 demostraciones simuladas (198.048 fotogramas a 30 fps) mediante 20.000 pasos de optimización con AdamW y tasa de aprendizaje 1e-5. Su relevancia actual radica en que OpenRoboBench la emplea como referencia pública con una puntuación oficial de 69% (138/200 episodios en semillas ocultas, intervalo del 95% entre 62% y 75%), de modo que cualquier investigador puede validar su servidor de políticas y su tubería de evaluación antes de sustituirla por su propio checkpoint.

No es un modelo de lenguaje ni multimodal de propósito general: su pipeline en el Hub es `robotics` y su licencia es CC BY 4.0, lo que permite reutilizarla y adaptarla con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers de LeRobot), backbone de visión ResNet-18 y política basada en transformador |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el horizonte operativo es de 100 acciones por trozo (chunk) a 30 fps |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors sin variantes GGUF ni cuantizadas |
| Idiomas soportados | No disponible (política robótica, sin capacidades de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors (`model.safetensors`), con ficheros JSON de configuración y safetensors adicionales de normalización (pre/postprocesador) |

## Arquitectura y entrenamiento

La política sigue el diseño ACT de LeRobot: un codificador visual ResNet-18 (inicializado con pesos ImageNet de torchvision, BSD-3-Clause) procesa las observaciones de las cámaras frontal y de muñeca, y un transformador actúa como decodificador para predecir trozos (chunks) de 100 acciones. Las entradas son las dos imágenes de cámara y las 6 posiciones articulares actuales; las salidas son 6 objetivos articulares. El backbone entrenado queda integrado dentro de `model.safetensors`, por lo que `pretrained_backbone_weights` está vacío y no se descarga nada adicional al cargar el modelo.

El entrenamiento se realizó sobre 357 demostraciones de la misión `so101_back_sim.three_blocks_stacked_v2` grabadas en simulación, con un total de 198.048 fotogramas a 30 fps. Se ejecutaron 20.000 pasos con tamaño de lote 16 y optimizador AdamW con tasa de aprendizaje 1e-5. No se menciona en la model card el uso de RLHF, DPO ni aprendizaje por refuerzo; se trata de una política de clonación de comportamiento (imitación) supervisada. La carga requiere LeRobot v0.7.0 mediante `lerobot-policy-server --model.repo_or_path=<carpeta>`.

## Capacidades

- Generación de trayectorias de control articulares: predice 6 objetivos de articulación por paso en trozos de 100 acciones.
- Percepción visual con dos cámaras: utiliza la vista frontal y la de muñeca como entradas, codificadas por un ResNet-18.
- Condicionamiento en estado propioceptivo: incorpora las 6 posiciones articulares actuales como observación.
- Ejecución en simulación: diseñada para la tarea de apilado de tres bloques sobre el brazo SO-ARM101.
- Compatibilidad con el servidor de políticas de LeRobot v0.7.0 (`lerobot-policy-server`).
- Evaluación con el juez oficial de OpenRoboBench y con la misma métrica del leaderboard.
- Soporte de ejecución en CPU o GPU (el kit instala PyTorch con backend CUDA automáticamente si hay driver NVIDIA).
- No incluye generación de texto, visión generalista, tool calling, razonamiento multi-paso simbólico ni capacidades multilingües.

## Casos de uso

- Validación de infraestructura de evaluación robótica: sirve como referencia para comprobar que el servidor de políticas, la conexión y la evaluación de práctica funcionan antes de sustituirla por un modelo propio.
- Línea base para comparativas de leaderboard: permite medir la mejora de nuevas políticas frente al 69% oficial de la línea base en semillas ocultas.
- Investigación en clonación de comportamiento (imitation learning): útil para reproducir un entrenamiento ACT sobre datos simulados y analizar el efecto de cambios en el número de demostraciones o el tamaño del chunk.
- Desarrollo y depuración de tuberías de simulación a realidad: permite validar la interfaz de observación (dos cámaras + 6 posiciones) y los ficheros de normalización antes de trasladar el pipeline a hardware real.
- Prototipado de tareas de manipulación de bloques: base para reentrenar o afinar políticas en tareas cercanas (apilado, recogida, clasificación de objetos) reutilizando la arquitectura y el formato de datos.
- Pruebas de integración en CI/CD: como el repo pesa 0,2 GB y se puede ejecutar en CPU, encaja en pruebas periódicas de regresión de entornos LeRobot.
- Formación de nuevos investigadores en robótica: kit descargable con 10 episodios de ejemplo y evaluación automática, pensado para ejecutarse en Linux o Mac con Apple Silicon.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuación oficial en OpenRoboBench (semillas ocultas, trozos de 100 acciones) | 69% (138/200 episodios) |
| Intervalo del 95% | 62% – 75% |
| Tarea evaluada | SO-ARM101 Mission M03 (apilado de tres bloques) |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible; dichos benchmarks no aplican a una política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y pesos safetensors de aproximadamente 0,2 GB, cabe holgadamente en GPUs de gama baja y en CPU.
- GPU recomendada: cualquier GPU NVIDIA con driver actualizado (el kit instala la versión CUDA de PyTorch automáticamente); no se especifican modelos concretos.
- Cabe en GPU consumer: sí, con un peso en disco de 0,2 GB es compatible con prácticamente cualquier GPU consumer actual; también funciona en CPU.
- Sistemas operativos soportados por el kit: Linux y Mac con Apple Silicon, con Python 3.12 mediante `uv` 0.8 o superior.
- Opciones de despliegue: `lerobot-policy-server` de LeRobot v0.7.0; el kit de práctica se ejecuta con `run_public_seeds.py --policy openrobobench/so101-three-blocks-stacked-act --episodes 10 --video out/`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de otros modelos de la misma categoría para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Alcance muy restringido: la política está entrenada específicamente para la tarea de apilado de tres bloques sobre el brazo SO-ARM101 en simulación; no generaliza a otras tareas ni a entornos reales sin reentrenamiento o ajuste.
- No es un modelo de lenguaje ni multimodal generalista; no debe usarse para tareas de texto, código o razonamiento simbólico.
- Riesgo de alucinación en el sentido robótico: es una política de imitación entrenada sobre 357 demostraciones, por lo que puede fallar ante configuraciones de objetos o cámaras fuera de distribución.
- Dependencia de la versión de LeRobot: la model card indica carga con LeRobot v0.7.0; versiones distintas pueden presentar incompatibilidades de configuración o de ficheros de pre/postprocesado.
- La puntuación del 69% tiene un intervalo del 95% de 62% a 75%; no conviene interpretar diferencias pequeñas respecto a otras políticas como mejoras significativas sin repetir la evaluación.
- Restricciones de licencia: CC BY 4.0 permite uso comercial y modificaciones, pero exige atribución ("OpenRoboBench baseline (so101_m03_act)"). LeRobot (Apache-2.0) no está incluido en el repo; el backbone parte de pesos ImageNet ResNet-18 (BSD-3-Clause).
- Dependencias del sistema: el kit de práctica requiere `uv` 0.8 o posterior y Python 3.12; en sistemas sin driver NVIDIA se instala PyTorch CPU, lo que puede aumentar la latencia.
- Idiomas: no aplica, pero la documentación y los kits están en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openrobobench/so101-three-blocks-stacked-act
- Página de la misión M03 y leaderboard: https://openrobobench.org/board/11?utm_source=huggingface&utm_medium=card
- Sitio principal de OpenRoboBench: https://openrobobench.org
- Guía paso a paso: https://openrobobench.org/guide
- Página de envío: https://openrobobench.org/submit
- Kit de simulación: https://openrobobench.org/kits/so101_back_sim.three_blocks_stacked_v2.tar.gz
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset de demostraciones: openrobobench/so101-three-blocks-stacked (referenciado en la model card)
