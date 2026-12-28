# singhh5050/steer-replication-20261115-pi05

## Resumen

`singhh5050/steer-replication-20261115-pi05` es un conjunto de 12 políticas robóticas π0.5 (pi0.5), desarrolladas por el usuario singhh5050 y derivadas mediante ajuste fino del checkpoint público de RoboCasa (`robocasa/robocasa365_checkpoints`, concretamente `pi05_pretrain_human300/multitask_learning/75000`). El objetivo es replicar el experimento de ablación de la variante del 13 de noviembre de 2026 (`singhh5050/steer-ablation-20261113-pi05`) sobre dos tareas adicionales de RoboCasa: OrganizeVegetables y AfterwashSorting.

La aportación central es un estudio controlado de *language steering*: dentro de cada tarea, todos los brazos comparten datos y plan de entrenamiento y difieren únicamente en el campo "Current subtask" del caption usado en el entrenamiento. Se entrena cada brazo durante 4.000 pasos y se evalúa la influencia de distintos campos (qué objeto primero, destino, altura de transporte, o los tres) frente a un control con captions barajados entre episodios.

El modelo tiene relevancia para la comunidad de robótica de manipulación porque explora si el condicionamiento lingüístico explícito en forma de subtareas mejoradas mejora la ejecución de políticas VLA (visión-lenguaje-acción) en entornos simulados. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (pi0.5), política VLA basada en transformer con codificador visual PaliGemma y cabeza de acciones (arquitectura concreta no disponible en detalle) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 200 tokens (`max_token_len=200` en la config `pi05_pretrain_human300`) |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en formato Orbax/OCDBT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax/OCDBT (formato openpi), con `assets/norm_stats.json` para normalización |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 (pi0.5) en su implementación de openpi (fork de RoboCasa, `robocasa-benchmark/openpi` @ `5a6beda9`). Emplea el tokenizador PaliGemma, que no se incluye en el repositorio y se obtiene por separado desde `gs://big_vision/paligemma_tokenizer.model`. El prompt de inferencia tiene el formato `<task instruction>\nCurrent subtask: <caption>`. La configuración usada es `pi05_pretrain_human300` con `max_token_len=200` y normalización a partir de `checkpoint_<step>/assets/`.

El ajuste fino parte del checkpoint público `robocasa/robocasa365_checkpoints` (`pi05_pretrain_human300/multitask_learning/75000`) y se ejecuta durante 4.000 pasos por brazo. Hay 12 brazos en total: seis para OrganizeVegetables (`ov`) y seis para AfterwashSorting (`aw`), cada uno con una variante de campos del caption en entrenamiento: `action_only` (solo acción), `plus_o` (más objeto primero), `plus_d` (más destino), `plus_h` (más altura de transporte), `all` (los tres campos) y `all_shuffled` (los tres campos con captions barajados entre episodios, usado como control). Cada brazo contiene el checkpoint final de inferencia, `assets/norm_stats.json` y `MANIFEST.json` con hashes SHA-256; en algunos brazos, también `run/` con procedencia de entrenamiento.

## Capacidades

- Generación de acciones de manipulación robótica en simulación RoboCasa, condicionadas por instrucción de tarea y caption de subtarea actual.
- Ejecución de políticas de control visual-lenguaje-acción (VLA) en dos tareas específicas: OrganizeVegetables y AfterwashSorting.
- Condicionamiento lingüístico (*language steering*) mediante el campo "Current subtask" del prompt, con distintos niveles de granularidad de caption según el brazo.
- Inferencia en formato openpi con tokenizador PaliGemma y normalización desde `assets/norm_stats.json`.
- No dispone de soporte de tool calling, agentes, generación de código, matemáticas, visión generalista ni capacidades multilingües documentadas fuera de su uso como política robótica.

## Casos de uso

- Investigación de *language steering* en políticas VLA: comparar el efecto de distintos campos del caption sobre la ejecución de tareas de manipulación, manteniendo constantes datos y plan de entrenamiento.
- Ablaciones controladas de condicionamiento lingüístico en robótica: usar el brazo `all_shuffled` como control negativo para aislar el efecto real de los captions frente al ruido.
- Replicación de experimentos en RoboCasa: reproducir el diseño experimental del 13 de noviembre de 2026 sobre dos tareas adicionales (OrganizeVegetables y AfterwashSorting).
- Línea base para ajuste fino posterior en tareas nuevas de RoboCasa: partir de un brazo concreto (`all` o `plus_o`, por ejemplo) y continuar el entrenamiento o evaluar su transferibilidad.
- Análisis de robustez de prompt de subtarea: medir cuánto mejora o empeora la tasa de éxito cuando se varía el nivel de detalle del caption (objeto, destino, altura).
- Benchmarking de pipelines openpi en simulación: usar los checkpoints como fixtures reproducibles para validar la carga de configuraciones, normalización y `max_token_len=200`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que la tasa de éxito de la tarea es baja en muchos brazos y que los checkpoints son de investigación y solo para simulación (RoboCasa). No se proporcionan cifras concretas de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 149,3 GB, correspondiente a los 12 brazos, no a un único modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: stack openpi (fork de RoboCasa, `robocasa-benchmark/openpi` @ `5a6beda9`), configuración `pi05_pretrain_human300`, `max_token_len=200`. Entorno de simulación RoboCasa dentro del cual se ejecutan las políticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados con otros modelos en la información proporcionada; comparativa no disponible. Los artefactos comparables más cercanos serían el checkpoint base `robocasa/robocasa365_checkpoints` y el conjunto de ablación previo `singhh5050/steer-ablation-20261113-pi05`, pero no se ofrecen resultados numéricos para establecer una comparación.

## Limitaciones y advertencias

- Checkpoints de investigación procedentes de experimentos individuales; la tasa de éxito es baja en varios brazos según la propia model card.
- Uso limitado a simulación (RoboCasa); no validado en robots reales.
- No se almacenó procedencia `run/` junto a todos los brazos; algunos brazos contienen únicamente checkpoint y manifest.
- La longitud de contexto está limitada a 200 tokens, lo que restringe la complejidad de las instrucciones y captions.
- El tokenizador PaliGemma no está incluido en el repositorio y debe descargarse por separado desde `gs://big_vision/paligemma_tokenizer.model`.
- El formato Orbax/OCDBT de openpi no es directamente compatible con vLLM, llama.cpp, Ollama o TGI; requiere el stack openpi.
- La licencia Apache 2.0 permite uso comercial, pero los checkpoints se declaran de investigación y solo simulados; deben tratarse con cautela antes de cualquier uso en producción.
- La model card no documenta sesgos, idiomas soportados ni evaluaciones de alucinación para este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/singhh5050/steer-replication-20261115-pi05
- Checkpoint base: `robocasa/robocasa365_checkpoints` (`pi05_pretrain_human300/multitask_learning/75000`)
- Ablación previa de referencia: `singhh5050/steer-ablation-20261113-pi05`
- Repositorio openpi (fork RoboCasa, commit `5a6beda9`): `robocasa-benchmark/openpi`
- Tokenizador PaliGemma: `gs://big_vision/paligemma_tokenizer.model`
