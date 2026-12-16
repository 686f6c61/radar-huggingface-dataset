# Teo-Bou/eflowdepth-experiments

## Resumen

`Teo-Bou/eflowdepth-experiments` es un repositorio de experimentos de entrenamiento e inferencia para E-FlowDepth, un modelo de visión por computador orientado a la estimación conjunta de flujo óptico, disparidad estéreo y scene flow a partir de cámaras de eventos. Lo publica el usuario Teo-Bou en Hugging Face con la librería PyTorch y un tamaño de repositorio de 3,6 GB, lo que indica que los pesos y estados de entrenamiento están incluidos en el propio repo.

El problema que aborda es el entrenamiento no supervisado de estimación de movimiento y profundidad en dominios de cámaras de eventos, evaluado sobre los conjuntos `emotion` y `dsec`. La model card actúa como informe de entrenamiento y benchmark: documenta una única entrada en el historial (step 0) con métricas de error de flujo (EPE), disparidad (MAE), profundidad (MAE en metros) y scene flow (EPE en m/s).

Es relevante ahora porque los modelos de visión basados en eventos están ganando tracción para robótica, conducción autónoma y visión de alta velocidad con bajo consumo, y este repo expone checkpoints reanudables y pesos solo de inferencia (`weights_only.pth`) listos para reproducir o continuar el entrenamiento. La información pública disponible es muy limitada: no hay pipeline declarado, ni licencia, ni idiomas, ni arquitectura detallada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión para flujo óptico, disparidad estéreo y scene flow; implementado en PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pth`) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pth` (`best.pth`, `latest.pth`, `weights_only.pth`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de E-FlowDepth más allá de las etiquetas del repositorio: `event-cameras`, `optical-flow`, `stereo-disparity` y `scene-flow`. Las tareas declaradas son `both`, lo que sugiere un entrenamiento conjunto de flujo óptico y disparidad/profundidad. El entrenamiento es no supervisado (así lo indica el título "Unsupervised Training & Benchmark Report"), con un parámetro `w_cycle: 0.0` en la configuración del run `emotion_scratch_p1`, lo que indica que el término de consistencia cíclica estaba desactivado en este experimento.

El historial de benchmark registra únicamente el paso 0, es decir, las métricas iniciales antes de entrenamiento significativo: DSEC Flow EPE de 12,377 px, DSEC Disp MAE de 10,478 px, E-MOTION Flow EPE de 581,80 px/s, E-MOTION IMO Flow EPE de 613,94, E-MOTION Depth MAE de 5,757 m y E-MOTION SceneFlow EPE de 3,978 m/s. No se documentan el número de tokens, la composición del dataset, ni si hubo etapas de ajuste fino con supervisión.

## Capacidades

- Estimación de flujo óptico a partir de datos de cámaras de eventos.
- Estimación de disparidad estéreo.
- Estimación de profundidad (depth MAE en metros sobre E-MOTION).
- Estimación de scene flow (EPE en m/s sobre E-MOTION).
- Evaluación sobre los conjuntos DSEC y E-MOTION.
- Entrenamiento no supervisado con checkpoints reanudables (`latest.pth`) y pesos de solo inferencia (`weights_only.pth`).
- Registro de métricas con TensorBoard.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo, coherente con un modelo puramente de visión.

## Casos de uso

- Investigación en visión con cámaras de eventos: el repo sirve como base reproducible para experimentos de entrenamiento no supervisado de flujo y profundidad, con checkpoints reanudables y métricas registradas en TensorBoard.
- Robótica de baja latencia: el flujo óptico y el scene flow sobre eventos permiten estimar movimiento en escenas dinámicas con alta tasa temporal, útil en control de drones o brazos robóticos.
- Conducción autónoma y ADAS: la combinación de disparidad estéreo y scene flow sobre DSEC (dataset orientado a conducción) es directamente aplicable a percepción de entorno y detección de movimiento de objetos.
- Reconstrucción 3D y profundidad: la salida de depth MAE en metros sobre E-MOTION permite integrar el modelo en pipelines de reconstrucción de escena.
- Benchmarking de métodos no supervisados: el historial de métricas (EPE, MAE) facilita comparar variantes de entrenamiento (`w_cycle`, datasets) frente a líneas base.
- Prototipado académico: al incluir `weights_only.pth`, se puede cargar el modelo para inferencia sin arrastrar el estado completo del optimizador, simplificando la integración en notebooks de investigación.
- Análisis de movimiento en escenarios de alta velocidad: las cámaras de eventos capturan cambios rápidos donde las cámaras RGB convencionales sufren motion blur, y este modelo está diseñado para ese régimen.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas del paso 0 del run `emotion_scratch_p1` (estado inicial, no convergido):

| Metrica | Valor (step 0) |
|---|---|
| DSEC Flow EPE (px) | 12,377 |
| DSEC Disp MAE (px) | 10,478 |
| E-MOTION Flow EPE (px/s) | 581,80 |
| E-MOTION IMO Flow EPE | 613,94 |
| E-MOTION Depth MAE (m) | 5,757 |
| E-MOTION SceneFlow EPE (m/s) | 3,978 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 3,6 GB, lo que da una cota superior del espacio en disco de los checkpoints, pero no se especifica el tamaño del modelo ni la VRAM necesaria.
- GPU recomendadas: no disponible. Al tratarse de un modelo de visión con entrenamiento en PyTorch, se espera que requiera GPU con soporte CUDA, pero no se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; los checkpoints son `.pth` de PyTorch, por lo que el despliegue pasaría por cargar `weights_only.pth` en un entorno PyTorch. No hay mención a vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían métodos de flujo óptico y scene flow basados en eventos (por ejemplo, enfoques evaluados sobre DSEC y E-MOTION), pero no se incluyen datos de parámetros, contexto, rendimiento ni licencia de alternativas en la información disponible, por lo que la comparativa queda como no disponible.

## Limitaciones y advertencias

- La model card solo registra el paso 0 del entrenamiento; no hay evidencia de convergencia ni de calidad final del modelo.
- No se especifica la licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier uso en producción.
- No se documenta la arquitectura, el número de parámetros ni los datos de entrenamiento, lo que dificulta evaluar sesgos y generalización.
- El modelo está especializado en cámaras de eventos y tareas de flujo/disparidad/scene flow; no es un modelo de lenguaje y no ofrece capacidades de texto, tool calling ni agentes.
- Las métricas reportadas corresponden a un único run (`emotion_scratch_p1`) con `w_cycle: 0.0`; no hay validación cruzada ni comparación con líneas base.
- No hay información sobre sesgos conocidos, riesgo de alucinación (no aplica en el sentido de LLM, pero sí posibles artefactos en predicciones de flujo/profundidad) ni limitaciones de contexto o idioma.
- El repositorio tiene 0 descargas y 2 likes, lo que indica que es un experimento personal sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Teo-Bou/eflowdepth-experiments
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
