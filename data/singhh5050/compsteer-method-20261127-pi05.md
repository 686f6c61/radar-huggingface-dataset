# singhh5050/compsteer-method-20261127-pi05

## Resumen

`compsteer-method-20261127-pi05` es un paquete de checkpoints de investigación con cuatro políticas π0.5 (robótica de manipulación) afinadas a partir del checkpoint público de RoboCasa para la tarea de ordenar botellas (`dep100`). Lo publica el usuario `singhh5050` y su objetivo es validar una variante de entrenamiento con pérdida contrastiva condicionada por *support gate* (según la model card, "support-gated contrastive loss") frente a variantes equilibradas y sin *gate*.

Los cuatro "brazos" (`sg_dep100`, `sg_dep100_s2`, `sg_dep100_s3` y `fe_dep100`) comparten base, conjunto de entrenamiento y protocolo: 2.000 *updates* de fine-tuning sobre `pi05_pretrain_human300/multitask_learning/75000`. El conjunto `dep100` contiene solo un 2 % de "low carries", todos con botellas de vidrio, de modo que el modelo nunca ve un "low carry" de botella de plástico en entrenamiento. Este detalle es el eje del experimento: medir si una señal contrastiva basada en soporte logra generalizar a combinaciones no vistas.

Es relevante ahora porque publica artefactos reproducibles (checkpoint Orbax/OCDBT en formato openpi, manifiestos con SHA-256, receta deNormalización y procedencia de entrenamiento) de un experimento concreto y reciente (diciembre de 2026), útil para investigadores que comparan métodos de ajuste fino en manipulación simulada. El modelo está orientado exclusivamente a simulación en RoboCasa; su autor advierte que el éxito de tarea "es bajo en muchos brazos".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (política de robótica sobre backbone VLM PaliGemma, según el formato openpi `pi05_pretrain_human300`; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la carga de ejemplo fija `max_token_len=200`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Orbax/OCDBT (formato openpi), en `<arm>/checkpoint_<step>/params/` |

## Arquitectura y entrenamiento

El modelo es una política π0.5 que sigue la config `pi05_pretrain_human300` del fork de openpi usado por RoboCasa (`robocasa-benchmark/openpi` @ `5a6beda9`). El tokenizador corresponde a PaliGemma y se descarga desde `gs://big_vision/paligemma_tokenizer.model` (no se incluye en el repositorio). Los prompts siguen el formato `<task instruction>\nCurrent subtask: <caption>`, lo que indica un condicionamiento por instrucción y subtarea textual.

Cada brazo se obtuvo con 2.000 *updates* sobre el checkpoint público `robocasa/robocasa365_checkpoints` (`pi05_pretrain_human300/multitask_learning/75000`) y el conjunto `dep100` de botellas. El conjunto contiene un 2 % de "low carries" y todos son de vidrio: no hay ningún "low carry" de plástico en entrenamiento. Los brazos `sg_dep100`, `sg_dep100_s2` y `sg_dep100_s3` usan muestreo equilibrado y una pérdida contrastiva con margen (*contrastive hinge*) condicionada por *support gate*, con tres semillas. El brazo `fe_dep100` proviene de la misma ejecución y su configuración exacta se guarda en `fe_dep100/run/`. Las contrapartidas "plain", "balanced" y sin *gate* se publican por separado en `singhh5050/compsteer-exp234-20261126-pi05`. No se describe en la información disponible ni RLHF ni DPO, ni el tamaño del dataset en episodios.

## Capacidades

- Predicción de acciones robóticas de manipulación en simulación RoboCasa, condicionada por instrucción de tarea y subtarea actual.
- Ejecución de la tarea de ordenado de botellas (`dep100`) con la variante de generalización propuesta: extrapolación desde "low carries" solo con vidrio a objetos de plástico.
- Aprendizaje contrastivo con *support gate* (brazos `sg_*`) frente a variantes sin *gate* (`fe_*`), lo que permite comparar métodos de ajuste fino.
- Tres réplicas con semilla distinta (`sg_dep100`, `sg_dep100_s2`, `sg_dep100_s3`) para estimar varianza entre entrenamientos.
- No se documentan capacidades de chat, razonamiento general, código, matemáticas, visión de propósito general, audio ni *tool calling*; el artefacto está restringido al pipeline de política robótica.

## Casos de uso

- Investigación en aprendizaje contrastivo para robótica: comprobar si una pérdida de margen activada por *support gate* mejora la generalización a combinaciones de tarea y objeto ausentes en entrenamiento, usando las tres semillas para cuantificar la varianza.
- Reproducción de experimentos en manipulación simulada: el repositorio incluye manifiestos SHA-256 por archivo, `run/` con configuración y métricas, y `assets/norm_stats.json`, lo que permite volver a evaluar cada brazo en RoboCasa con el mismo protocolo.
- Ablación metodológica entre brazos: comparar `sg_dep100*` con `fe_dep100` y con las variantes publicadas en `compsteer-exp234-20261126-pi05` para aislar el efecto del *gate* y del muestreo equilibrado.
- Punto de partida para ajuste fino posterior en tareas de ordenado doméstico dentro de RoboCasa, reutilizando la receta de π0.5 (`pi05_pretrain_human300`, `max_token_len=200`) y la normalización incluida.
- Benchmark académico de la tarea `dep100`: servir como línea base "con gate" en publicaciones que evalúen éxito de tarea en el conjunto de ordenado de botellas.
- Validación de infraestructura openpi: probar el flujo completo de carga del checkpoint Orbax/OCDBT, descarga del tokenizador PaliGemma y formateo de prompts con subtarea, antes de desplegar políticas propias.
- Estudio de sesgos por ausencia de datos: medir la degradación al enfrentar "low carries" de plástico, un caso controlado de extrapolación a atributo no visto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte de que "el éxito de tarea es bajo en muchos brazos" y remite a las métricas registradas en `<arm>/run/` y a la publicación hermana `singhh5050/compsteer-exp234-20261126-pi05`, pero no incluye cifras en el material facilitado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 49,8 GB, pero incluye cuatro brazos y artefactos de procedencia, no un único checkpoint cuantizado.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible. Al tratarse de una política π0.5 con backbone VLM y pesos sin cuantizar (Orbax/OCDBT), no hay datos de consumo para RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: openpi, fork de RoboCasa (`robocasa-benchmark/openpi` @ `5a6beda9`), con carga de `checkpoint_<step>/params/`, normalización de `checkpoint_<step>/assets/`, `max_token_len=200` y tokenizador PaliGemma descargado de `gs://big_vision/paligemma_tokenizer.model`. No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y *throughput*: no disponibles. El autor menciona métricas de tiempo en `<arm>/run/`, pero no se incluyen valores en el material facilitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `compsteer-method-20261127-pi05` (este) | no disponible | no disponible | no disponible; el autor indica éxito bajo en varios brazos | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `singhh5050/compsteer-exp234-20261126-pi05` (brazos plain, balanced y sin gate) | no disponible | no disponible | no disponible en la información facilitada | no disponible | Hugging Face, citado por el autor |
| `robocasa/robocasa365_checkpoints` (base, `pi05_pretrain_human300/multitask_learning/75000`) | no disponible | no disponible | no disponible | no disponible | Hugging Face, citado por el autor |

## Limitaciones y advertencias

- Checkpoints de investigación procedentes de experimentos individuales; el propio autor advierte de que el éxito de tarea es bajo en muchos brazos.
- Solo simulación (RoboCasa). No hay validación documentada en robot físico ni en otros simuladores.
- Sesgo de datos controlado: el conjunto `dep100` solo contiene un 2 % de "low carries", todos con botellas de vidrio, por lo que la generalización a "low carries" de plástico no está garantizada y es precisamente el objeto del experimento.
- Riesgo de alucinación en el sentido de acciones incorrectas o inválidas: no hay datos de tasas de fallo ni de modos de error en la información disponible.
- Idiomas soportados no disponibles; el condicionamiento textual usa PaliGemma, pero no se documenta cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso, pero al derivar de `robocasa/robocasa365_checkpoints` conviene verificar la licencia y términos de la base antes de uso productivo.
- Los pesos están en formato Orbax/OCDBT (openpi), sin cuantizaciones publicadas; los costes de memoria e inferencia no están caracterizados.
- No se incluye estado del optimizador ni pasos intermedios; solo el checkpoint final por brazo, lo que impide estudiar la dinámica de entrenamiento a partir de este repositorio.
- El tokenizador PaliGemma no se distribuye en el repo y debe obtenerse del bucket de Google, lo que añade una dependencia externa al despliegue.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/singhh5050/compsteer-method-20261127-pi05
- Experimento hermano (brazos plain, balanced y sin gate): https://huggingface.co/singhh5050/compsteer-exp234-20261126-pi05
- Checkpoint base: https://huggingface.co/robocasa/robocasa365_checkpoints
- Fork de openpi de RoboCasa: `robocasa-benchmark/openpi` (commit `5a6beda9`)
- Tokenizador PaliGemma: `gs://big_vision/paligemma_tokenizer.model`
