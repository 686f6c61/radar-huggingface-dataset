# Teo-Bou/eflowdepth-experiments

## Resumen

E-FlowDepth es una arquitectura de visión por computador para estimación conjunta de flujo óptico, disparidad estéreo y scene flow a partir de cámaras de eventos y fotogramas. El repositorio `Teo-Bou/eflowdepth-experiments`, publicado por el usuario Teo-Bou bajo licencia MIT, no contiene un modelo final sino un conjunto de checkpoints y registros de entrenamiento y adaptación no supervisada sobre los conjuntos de datos DSEC y E-MOTION.

La arquitectura emplea bloques Mamba-1 con 7,08 millones de parámetros, un tamaño muy reducido que la sitúa en la categoría de modelos ligeros para percepción embebida. El trabajo explora la adaptación sin etiquetas de un modelo preentrenado en DSEC hacia el dominio de E-MOTION, evaluando distintas variantes (3 vistas, 4 vistas, consistencia izquierda-derecha y ciclo de 4 vistas) con una descomposición experimental de cuatro brazos.

El repositorio es relevante como material de investigación reproducible: incluye código de evaluación, métricas por secuencia y una discusión explícita sobre los sesgos de los protocolos de evaluación de scene flow. No obstante, se declara explícitamente como trabajo en curso, con un único seed por ejecución y un conjunto de desarrollo contaminado por inspección repetida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-1 (modelo de espacio de estados) para flujo óptico, disparidad y scene flow |
| Parametros totales | 7,08 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `latest.pth`) |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoints/latest.pth`) |

## Arquitectura y entrenamiento

El modelo, denominado `EFlowDisp` en el código, se construye sobre bloques Mamba-1 y recibe una entrada de 15 canales (`n_first_channels=15`), coherente con la combinación de representaciones de eventos y fotogramas. Con 7,08 M de parámetros, el diseño apunta a inferencia de bajo coste en plataformas con recursos limitados, algo habitual en robótica y drones.

El entrenamiento parte de un modelo supervisado en DSEC y se adapta de forma no supervisada a E-MOTION mediante pérdidas de reconstrucción SSIM + Charbonnier. Las ejecuciones de adaptación comparadas comparten pesos preentrenados, seed 42, 9 secuencias de entrenamiento, batch 4 y 1 500 pasos. Se evalúan cuatro variantes: A (3 vistas), B (4 vistas sin pérdida de consistencia), D (4 vistas más consistencia izquierda-derecha) y E (4 vistas más consistencia izquierda-derecha más ciclo de 4 vistas). La consistencia izquierda-derecha es el término que limita la deriva de profundidad; el ciclo de 4 vistas mejora el flujo óptico global pero empeora el flujo de objetos en movimiento y la disparidad en DSEC.

## Capacidades

- Estimación de flujo óptico denso a partir de cámaras de eventos y fotogramas.
- Estimación de disparidad estéreo y profundidad métrica.
- Estimación de scene flow (movimiento 3D) en escenas dinámicas.
- Adaptación de dominio no supervisada entre conjuntos de datos de percepción (DSEC a E-MOTION).
- Evaluación reproducible con métricas por secuencia y comparación de protocolos (máscara por predicción frente a máscara por ground truth).
- No dispone de capacidades de lenguaje, tool calling, agentes ni multimodalidad texto-imagen.

## Casos de uso

- Percepción para drones y robots móviles: el modelo estima flujo óptico y profundidad a partir de sensores de eventos, adecuado para plataformas con restricciones de potencia gracias a sus 7,08 M de parámetros.
- Investigación en adaptación de dominio sin etiquetas: el repositorio proporciona checkpoints y scripts para reproducir experimentos de adaptación no supervisada entre dominios de percepción.
- Navegación en condiciones de alta dinámica: las cámaras de eventos capturan movimiento rápido sin desenfoque, y el modelo estima flujo y disparidad en esos escenarios.
- Detección de objetos en movimiento: la métrica de flujo de objetos en movimiento permite evaluar la capacidad del modelo para segmentar movimiento independiente del ego-movimiento.
- Benchmarking de protocolos de evaluación: el repositorio documenta cómo la máscara de scene flow basada en predicción (corte a 30 m/s) puede favorecer a modelos con predicciones erróneas, útil para diseñar evaluaciones más robustas.
- Comparación con estéreo clásico: el material incluye una comparación con OpenCV semi-global matching sobre imágenes de conteo de eventos, útil como línea base para nuevos métodos.

## Benchmarks y rendimiento

Evaluación con máscara basada en ground truth sobre 3 secuencias de E-MOTION (116 fotogramas) y 2 de DSEC. Menor es mejor en todas las columnas.

| Modelo | E-MOTION flow (px/s) | Moving-object flow (px/s) | Depth MAE (m) | Moving-object depth (m) | DSEC flow (px) | DSEC disparity (px) | Scene flow median (m/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Trivial (flujo cero, profundidad 3 m) | 543,4 | 556,8 | 3,89 | 0,93 | 11,91 | 10,09 | 1,98 |
| Supervisado en DSEC, sin adaptación | 89,8 | 145,0 | 0,71 | 2,33 | 0,45 | 0,48 | 2,77 |
| A: adaptado, 3 vistas | 80,1 | 102,8 | 1,22 | 0,76 | 1,10 | 1,22 | 4,11 |
| B: adaptado, 4 vistas, sin consistencia | 80,2 | 103,4 | 1,19 | 0,74 | 1,09 | 1,17 | 3,59 |
| D: adaptado, 4 vistas + consistencia izq.-der. | 81,5 | 102,8 | 0,91 | 0,66 | 1,10 | 1,32 | 1,99 |
| E: adaptado, 4 vistas + consistencia + ciclo 4 vistas | 76,4 | 115,1 | 0,96 | 0,78 | 1,19 | 1,69 | 1,67 |

Observaciones del autor: la adaptación mejora el flujo óptico y la profundidad de objetos en movimiento, pero degrada la profundidad global (de 0,71 m a 0,91 m en el mejor caso) y la precisión en DSEC (olvido catastrófico). El scene flow métrico no está resuelto: predecir movimiento cero da un error medio de 2,0 m/s y todos los modelos son peores en la media. El estéreo clásico (OpenCV semi-global matching sobre imágenes de conteo de eventos) responde en el 65 % de los píxeles con 0,64 m de error, y con huecos rellenos por la mediana del fotograma alcanza 1,00 m, peor que el modelo D adaptado (0,91 m). Los modelos no se han puntuado sobre ese mismo 65 % de píxeles, por lo que no se establece ranking.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 7,08 M de parámetros y checkpoints PyTorch, el modelo es muy ligero y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con soporte CUDA (incluidas RTX 3060/4060 en adelante) es suficiente.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el reducido número de parámetros.
- Opciones de despliegue: PyTorch nativo (carga mediante `EFlowDisp` y `load_pretrained_weights`); no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama (no aplica a modelos de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El único punto de comparación documentado es el estéreo clásico (OpenCV semi-global matching sobre imágenes de conteo de eventos), con 0,64 m de error en el 65 % de píxeles donde responde y 1,00 m tras rellenar huecos, frente a 0,91 m del modelo D adaptado. No se establece ranking entre ambos por diferencias en el subconjunto de píxeles evaluado.

## Limitaciones y advertencias

- Trabajo en curso: el propio autor lo declara explícitamente; los checkpoints y resultados pueden cambiar.
- Conjunto de evaluación contaminado: las 3 secuencias de E-MOTION y las 2 de DSEC se inspeccionaron repetidamente durante el desarrollo; es un conjunto de desarrollo, no un test limpio.
- Un único seed (42) por ejecución de adaptación; no hay estimación de varianza entre semillas.
- Una de las 9 secuencias de entrenamiento (`drone_normal_1`) pertenece al split oficial de test de E-MOTION, usada sin etiquetas.
- El protocolo oficial de scene flow (corte a 30 m/s sobre la predicción) elimina entre el 4 % y el 26 % de píxeles según el modelo y puede favorecer a modelos con predicciones erróneas; los números oficiales deben leerse junto a los de máscara por ground truth.
- El scene flow métrico no está resuelto: todos los modelos son peores que predecir movimiento cero en error medio.
- La profundidad se puntúa sobre ground truth en [0,5, 13] m, distinto del script oficial (estimación en [2, 13] m).
- Parte del error medio sin recorte proviene de disparidades predichas cerca del suelo de 1 px (profundidad hasta unos 358 m), que la métrica de profundidad recorta a 20 m pero el cálculo de scene flow no.
- Licencia MIT: permite uso comercial, pero el estado experimental y la falta de validación en test limpio desaconsejan su uso en producción sin una reevaluación propia.
- No se documentan sesgos demográficos ni de otro tipo, al no ser un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Teo-Bou/eflowdepth-experiments
- Repositorio GitHub mencionado en la model card: no se proporciona URL directa; se citan los ficheros `benchmark.py` y `scripts/eval/p0_rescore_benchmark.py`.
- Utilidades oficiales de evaluación de E-MOTION: `heudiasyc/emotion_utils` (script `eval_scene_flow.py`).
- Conjuntos de datos: DSEC y E-MOTION (no se incluyen URLs en la información proporcionada).
- Paper, blog o demo: no disponibles en la información proporcionada.
