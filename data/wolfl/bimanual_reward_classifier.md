# wolfL/bimanual_reward_classifier

## Resumen

`wolfL/bimanual_reward_classifier` es un clasificador de recompensa (reward classifier) para robótica, entrenado y publicado en el Hub mediante el framework LeRobot de Hugging Face. Se trata de una red neuronal convolucional (CNN) ligera que puntúa observaciones o trayectorias para estimar el éxito de una tarea, proporcionando una señal de recompensa aprendida o una evaluación offline cuando no existe una recompensa explícita definida por el entorno.

El modelo está orientado a tareas bimanuales (manipulación con dos brazos), como indica su nombre y el dataset asociado `wolfL/bimanual_classifier`. Con 8.448.065 parámetros y un repositorio de 0,2 GB en formato safetensors, está diseñado para integrarse en pipelines de aprendizaje por refuerzo o en bucles de evaluación de políticas robóticas dentro del ecosistema LeRobot.

Su relevancia actual radica en que permite cerrar el bucle de entrenamiento en escenarios donde definir una función de recompensa manual es costoso o inviable, y en que se distribuye con código de carga listo para usar (`lerobot.rewards.make_reward_model`), lo que reduce la fricción de adopción en investigación en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) |
| Parametros totales | 8.448.065 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión/clasificación, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | wolfL/bimanual_classifier |

## Arquitectura y entrenamiento

La arquitectura es una CNN ligera de aproximadamente 8,4 millones de parámetros, implementada dentro del framework LeRobot como `reward_model.type=reward_classifier`. El modelo consume observaciones (previsiblemente imágenes y/o estado del robot) y produce una puntuación de recompensa por observación o trayectoria. No se dispone de información detallada sobre el número de capas, canales, resolución de entrada ni sobre la composición exacta del dataset `wolfL/bimanual_classifier`.

El entrenamiento se realiza con el comando `lerobot-train`, configurando el tipo de modelo de recompensa como `reward_classifier`, el dispositivo (`cuda`) y el repositorio de salida, con seguimiento opcional mediante `trackio`. No se han publicado detalles sobre número de tokens, épocas, aumento de datos, ni sobre si se empleó algún esquema de ajuste fino o regularización. Tampoco hay información sobre innovaciones técnicas específicas más allá del propio paradigma de reward classifier aprendido.

## Capacidades

- Clasificación de recompensa: puntúa observaciones o trayectorias para estimar el éxito de una tarea robótica.
- Evaluación offline de políticas: permite valorar trayectorias grabadas sin necesidad de un entorno simulador activo.
- Señal de recompensa aprendida: puede alimentar algoritmos de aprendizaje por refuerzo cuando no hay recompensa explícita.
- Integración con LeRobot: carga directa mediante `make_reward_model(pretrained_path=...)` y método `compute_reward(batch)`.
- Orientación bimanual: el dataset asociado sugiere entrenamiento sobre tareas de manipulación con dos brazos.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No se ha documentado soporte de visión generalista, audio ni modos de razonamiento.

## Casos de uso

- Evaluación offline de políticas bimanuales: cargar el modelo con `make_reward_model` y puntuar lotes de trayectorias grabadas para estimar tasas de éxito sin re-ejecutar la política en el entorno, lo que acelera la comparación entre checkpoints.
- Aprendizaje por refuerzo con recompensa aprendida: usar `compute_reward(batch)` como señal densa en algoritmos de RL cuando la tarea (por ejemplo, plegar ropa o ensamblar piezas con dos brazos) no tiene una recompensa explícita fácil de definir.
- Filtrado de datos de demostración: aplicar el clasificador sobre un dataset de demostraciones para descartar episodios fallidos antes de entrenar una política de imitación, mejorando la calidad del conjunto de entrenamiento.
- Detección de éxito en tiempo de ejecución: integrar el clasificador en el bucle de control para marcar el final de un episodio cuando la puntuación supera un umbral, sustituyendo sensores o condiciones manuales.
- Priorización de datos para active learning: puntuar trayectorias no etiquetadas y seleccionar las de mayor incertidumbre o puntuación intermedia para revisión humana o re-etiquetado.
- Benchmark interno de políticas robóticas: usar el clasificador como métrica común y reproducible al comparar distintas políticas entrenadas sobre el mismo dataset bimanual, reduciendo la variabilidad de la evaluación manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una CNN de 8,4 millones de parámetros en safetensors (0,2 GB de repositorio), la inferencia en fp32 requiere del orden de decenas de megabytes de pesos; el consumo real dependerá del tamaño de lote y de la resolución de las observaciones de entrada, datos no disponibles.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente por el tamaño del modelo; el entrenamiento se documenta con `--reward_model.device=cuda`. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: por el reducido número de parámetros, es previsible que quepa en GPUs de consumo como RTX 3060 o superiores, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: la vía documentada es LeRobot (`lerobot-train` para entrenamiento y `lerobot.rewards.make_reward_model` para carga en Python). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, dentro del ecosistema LeRobot existen otros reward classifiers entrenados por la comunidad con la misma librería y pipeline `robotics`, pero no se han aportado datos concretos de parámetros, contexto ni rendimiento para establecer una comparativa numérica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolfL/bimanual_reward_classifier | 8.448.065 | no disponible | no disponible | no disponible | Hugging Face Hub |
| Alternativas LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre un dataset específico (`wolfL/bimanual_classifier`), el clasificador probablemente generaliza mal fuera de la distribución de tareas, objetos y condiciones de iluminación presentes en ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos o negativos en la puntuación de éxito, especialmente en trayectorias ambiguas o fuera de distribución.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto lingüística.
- Restricciones de licencia: la licencia no está especificada en la model card ("More Information Needed"), por lo que no se puede asumir uso comercial libre; es necesario contactar con el autor antes de desplegarlo en producción.
- Caveats para producción: el modelo tiene 101 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria; no hay benchmarks publicados, ni documentación de umbrales de decisión, ni de calibración de la puntuación. La fecha de creación y actualización (diciembre de 2026) es posterior a la fecha actual, lo que sugiere metadatos posiblemente erróneos o un entorno de pruebas; conviene verificar la integridad del repositorio antes de confiar en él.
- Dependencia de LeRobot: el uso está acoplado a la API de LeRobot, por lo que cambios en esa librería pueden romper la carga del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/wolfL/bimanual_reward_classifier
- Dataset asociado: https://huggingface.co/datasets/wolfL/bimanual_classifier
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
