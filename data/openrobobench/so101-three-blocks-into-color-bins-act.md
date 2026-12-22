# openrobobench/so101-three-blocks-into-color-bins-act

## Resumen

`openrobobench/so101-three-blocks-into-color-bins-act` es una política de robótica basada en LeRobot ACT (Action Chunking with Transformers) entrenada por OpenRoboBench como referencia para la misión pública M02 (`so101_back_sim.three_blocks_into_color_bins_row_shuffled`) del banco de pruebas OpenRoboBench. El modelo resuelve una tarea de manipulación concreta: colocar tres bloques en contenedores de colores usando el brazo robótico SO-ARM101 en simulación.

La política combina un backbone visual ResNet-18 con un transformer que predice fragmentos de 100 acciones. Toma como entrada imágenes de dos cámaras (frontal y de muñeca) más las 6 posiciones articulares actuales, y devuelve 6 objetivos articulares. Con 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo ligero pensado para ejecutarse en CPU o en GPU de consumo.

Su relevancia radica en que actúa como línea base reproducible del leaderboard de OpenRoboBench: permite a desarrolladores validar su servidor de políticas, su conexión y su pipeline de evaluación local antes de sustituirlo por su propio checkpoint. La puntuación oficial de esta línea base es del 69 % (138/200 episodios en las semillas ocultas de la evaluación oficial, con un intervalo del 95 % de 62-75 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeRobot ACT (Action Chunking with Transformers) con backbone visual ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; ventana de observación fija con 2 cámaras y 6 posiciones articulares) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT de LeRobot: un backbone visual ResNet-18 (inicializado desde pesos ImageNet de torchvision, BSD-3-Clause) procesa las imágenes de las cámaras frontal y de muñeca, y un transformer predice por trozos (chunks) de 100 acciones. Las entradas son las imágenes de las dos cámaras y las 6 posiciones articulares; las salidas son 6 objetivos articulares. En ejecución local con LeRobot (`select_action`) se aplica ensamblado temporal con coeficiente 0,05: se predice un nuevo chunk en cada paso y se promedian las predicciones solapadas para suavizar el movimiento. En cambio, un servidor de políticas que envía chunks completos (`predict_action_chunk`) no realiza ese promediado.

El entrenamiento se realizó sobre 360 demostraciones de la misión grabadas en simulación (164.072 fotogramas a 30 fps), durante 60.000 pasos con batch 16, optimizador AdamW y tasa de aprendizaje 1e-05. El backbone entrenado está incluido dentro de `model.safetensors`, por lo que `pretrained_backbone_weights` está vacío y no se descarga nada adicional al cargar el modelo. Se carga con LeRobot v0.7.0 mediante `lerobot-policy-server --model.repo_or_path=<carpeta>`.

## Capacidades

- Generación de trayectorias de control robótico: predice chunks de 100 acciones articulares a partir de observaciones visuales y propioceptivas.
- Percepción visual dual: procesa simultáneamente las cámaras frontal y de muñeca mediante el backbone ResNet-18.
- Control de 6 grados de libertad: emite 6 objetivos articulares para el brazo SO-ARM101.
- Ejecución en simulación: validada en los episodios de práctica de la misión M02 de OpenRoboBench, puntuados por el mismo juez que el leaderboard oficial.
- Ensamblado temporal: suavizado del movimiento mediante promediado de predicciones solapadas cuando se ejecuta con `select_action`.
- Integración con servidor de políticas LeRobot: compatible con `lerobot-policy-server` y con el flujo de envío de OpenRoboBench.
- No dispone de capacidades de lenguaje, tool calling, agentes, visión general ni multilingüismo: es una política de robótica específica de una tarea.

## Casos de uso

- Validación de infraestructura de evaluación: ejecutar la política sobre los episodios de práctica de la misión M02 en local (Linux o Mac con Apple Silicon) para comprobar que el servidor de políticas, la conexión y el evaluador funcionan antes de entrenar o desplegar un modelo propio.
- Línea base de comparación en el leaderboard: usar la puntuación oficial del 69 % como referencia para medir si un checkpoint propio mejora el rendimiento en la tarea de colocar tres bloques en contenedores de colores.
- Desarrollo de pipelines de imitación robótica: servir como ejemplo reproducible de entrenamiento ACT con 360 demostraciones y 60.000 pasos, útil para calibrar hiperparámetros en tareas de manipulación similares.
- Pruebas de integración con LeRobot v0.7.0: verificar la carga de checkpoints ACT, el formato safetensors y los preprocesadores/postprocesadores incluidos (`policy_preprocessor.json`, `policy_postprocessor.json` y sus normalizadores).
- Evaluación de estrategias de ejecución: comparar el comportamiento con ensamblado temporal (`select_action`, coeficiente 0,05) frente al envío de chunks completos (`predict_action_chunk`) para decidir qué modo usar en producción.
- Investigación en aprendizaje por imitación en simulación: analizar cómo una política ligera de 51,7 M de parámetros generaliza entre las semillas públicas y las ocultas de una tarea de clasificación de bloques por color.
- Docencia y prototipado: demostrar el ciclo completo observación-predicción-acción en robótica con un modelo de 0,2 GB ejecutable en equipos de consumo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---|---|
| OpenRoboBench M02 (evaluación oficial, semillas ocultas) | 69 % (138/200 episodios) | Intervalo del 95 %: 62-75 %; chunks de 100 acciones, como en el leaderboard |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un repositorio de 0,2 GB, la huella en memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: no se especifican en la información disponible; el modelo está pensado para ejecutarse en local en Linux o Mac con Apple Silicon, lo que sugiere que funciona en CPU y en GPU integradas o de gama media.
- Cabe en GPU de consumo: sí, por tamaño (51,7 M de parámetros); no hay lista de modelos concretos publicada.
- Opciones de despliegue: `lerobot-policy-server` (LeRobot v0.7.0) con `--model.repo_or_path`; ejecución local con LeRobot (`select_action`) y con el kit de práctica `so101_back_sim.three_blocks_into_color_bins_row_shuffled.tar.gz`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia cuantitativa es la propia línea base de OpenRoboBench (69 % en la misión M02), pensada para ser superada por checkpoints propios de los participantes.

## Limitaciones y advertencias

- Es una línea base no optimizada para ganar: el autor indica explícitamente que no está ajustada para maximizar la puntuación, sino para validar el flujo de evaluación.
- Específica de una tarea y un entorno: entrenada únicamente para la misión `so101_back_sim.three_blocks_into_color_bins_row_shuffled` en simulación; no se garantiza su transferencia a un robot físico ni a otras tareas.
- Dominio simulado: las 360 demostraciones provienen de simulación (164.072 fotogramas a 30 fps), por lo que puede existir brecha simulación-real.
- Diferencia de comportamiento según el modo de ejecución: el ensamblado temporal (coeficiente 0,05) solo se aplica con `select_action`; el envío de chunks completos por servidor de políticas no promedia predicciones, lo que puede cambiar la suavidad del movimiento.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria ("OpenRoboBench baseline (so101_m02_act)"). LeRobot (Apache-2.0) no está incluido en el repositorio; el backbone parte de pesos ResNet-18 de torchvision (BSD-3-Clause).
- Sin capacidades de lenguaje ni multilingüismo: no es aplicable a tareas de texto, y los campos de idiomas no están disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el riesgo equivalente es la predicción de trayectorias erróneas fuera de la distribución de entrenamiento.
- No se han publicado datos de sesgos, cuantización ni latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openrobobench/so101-three-blocks-into-color-bins-act
- Misión M02 y leaderboard: https://openrobobench.org/board/10?utm_source=huggingface&utm_medium=card
- Página principal de OpenRoboBench: https://openrobobench.org
- Página de envío: https://openrobobench.org/submit
- Guía paso a paso: https://openrobobench.org/guide
- Kit de práctica: https://openrobobench.org/kits/so101_back_sim.three_blocks_into_color_bins_row_shuffled.tar.gz
- Dataset: openrobobench/so101-three-blocks-into-color-bins
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
