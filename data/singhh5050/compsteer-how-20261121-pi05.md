# singhh5050/compsteer-how-20261121-pi05

## Resumen

`singhh5050/compsteer-how-20261121-pi05` es una coleccion de 24 politicas robotizadas basadas en π0.5 (pi0.5), un modelo de vision-lenguaje-accion (VLA) desarrollado originalmente por Physical Intelligence. El autor del repositorio, `singhh5050`, ha realizado fine-tuning de 2.000 actualizaciones (batch 32) sobre el checkpoint publico `robocasa/robocasa365_checkpoints` en su variante `pi05_pretrain_human300/multitask_learning/75000`, utilizando subconjuntos de un pool de episodios de la tarea `RecycleBottlesByType` de RoboCasa.

El objetivo del experimento es estudiar la cobertura de valores de altura de transporte (carry-height) mediante distintas estrategias de muestreo y objetivos de entrenamiento: fine-tuning plano, muestreo balanceado, muestreo balanceado con perdida contrastiva hinge sobre la caption de carry-height, y destilacion desde muestreo guiado. Las 24 ramas (arms) se nombran como `<method>_<training set>[_s<seed>]` y constituyen los checkpoints del 21 de noviembre de 2026 que se reevaluaron el 26 de noviembre sobre 120 escenas de test apartadas.

Es relevante porque documenta de forma reproducible como el sesgo de distribucion en datos de demostracion afecta a politicas VLA en robótica de manipulacion, y porque expone un formato de carga concreto (openpi/Orbax) y un esquema de prompting que incluye subtarea actual. El repo pesa 298,6 GB y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA π0.5 (pi0.5) sobre base PaliGemma con tokenizer PaliGemma; detalles internos del backbone no disponibles en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como ventana de contexto general; la configuracion de carga especifica `max_token_len=200` |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en formato Orbax/OCDBT sin cuantizar) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax/OCDBT en formato openpi (`checkpoint_<step>/params/`), con `assets/norm_stats.json` y manifiestos SHA-256 |

## Arquitectura y entrenamiento

Cada rama es un ajuste fino de 2.000 actualizaciones con tamano de lote 32 sobre el checkpoint publico de RoboCasa π0.5 (`pi05_pretrain_human300/multitask_learning/75000`). El modelo subyacente es una politica de vision-lenguaje-accion que consume una instruccion de tarea y una caption de subtarea actual, y produce acciones continuas; la card no detalla la arquitectura interna (atencion, capas, dimensiones) pero si el esquema de prompt: `<task instruction>` seguido de `Current subtask: <caption>`.

Los objetivos de entrenamiento varian por prefijo de rama. El prefijo `p` corresponde a fine-tuning plano con flow matching. El prefijo `b` aplica muestreo balanceado sobre los valores de carry-height. El prefijo `h` combina muestreo balanceado con una perdida contrastiva hinge sobre la caption de carry-height. Los prefijos `df` y `dfall` destilan desde muestreo guiado hacia un valor sin demostraciones, diferenciandose en el eje (un eje frente a todas las dimensiones de accion); los detalles estan en el `run/how.json` de cada rama. Los conjuntos de entrenamiento se denotan `full` (todas las alturas, aproximadamente un 8 por ciento bajas), `low00`, `low005` y `low02` (alturas bajas recortadas al 0 por ciento, 0,5 por ciento y 2 por ciento), y `high00` (alturas altas eliminadas).

El prerequisito de carga es el fork de openpi para RoboCasa (`robocasa-benchmark/openpi` en el commit `5a6beda9`), con configuracion `pi05_pretrain_human300`, `max_token_len=200` y normalizacion tomada de `checkpoint_<step>/assets/`. El tokenizer PaliGemma no se incluye en el repo y openpi lo descarga desde `gs://big_vision/paligemma_tokenizer.model`. No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de acciones roboticas continuas condicionadas a instruccion de tarea y caption de subtarea actual.
- Manipulacion en simulacion dentro del entorno RoboCasa, en particular la tarea `RecycleBottlesByType` (clasificacion de botellas por tipo).
- Control guiado por lenguaje mediante el campo `Current subtask: <caption>`, incluyendo la variante especifica de steerability sobre carry-height.
- Distintos regimenes de comportamiento segun la rama elegida: politica base ajustada, politica con cobertura balanceada de alturas, o politica destilada hacia un valor de carry-height sin demostraciones.
- Capacidades de vision, inferencia multilingue general, tool calling o agentes multi-paso: no disponibles o no declaradas en la informacion proporcionada.
- El modelo es una politica de inferencia unica por paso, no un asistente conversacional.

## Casos de uso

- Estudio de sesgo de distribucion en datos de demostracion: comparar las ramas `p_full` frente a `p_low00`, `p_low005`, `p_low02` y `p_high00` para medir como el porcentaje de alturas bajas en el entrenamiento afecta al exito en escenas de test.
- Investigacion sobre steerability por lenguaje: usar las ramas con prefijo `h` para evaluar si una perdida contrastiva hinge sobre la caption de carry-height mejora el control de la altura de transporte en entornos con poca cobertura.
- Destilacion desde muestreo guiado: reproducir los experimentos `df` y `dfall` para comparar la destilacion en un eje frente a todas las dimensiones de accion cuando no hay demostraciones del valor objetivo.
- Reproducibilidad de benchmarks de robotica: cargar los checkpoints en el fork `robocasa-benchmark/openpi` con la configuracion `pi05_pretrain_human300` y reevaluar sobre las 120 escenas de test apartadas del repo companion `singhh5050/compsteer-exp234-20261126-pi05`.
- Verificacion de integridad de artefactos: usar los `MANIFEST.json` con SHA-256 y tamanos para auditar cada checkpoint antes de desplegarlo en simulacion.
- Docencia sobre flujos de trabajo VLA: ilustrar el ciclo completo de fine-tuning (checkpoint base, norm stats, formato Orbax, prompt con subtarea) con 24 variantes controladas sobre una misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el exito en la tarea es bajo para muchas ramas y remite al repo companion `singhh5050/compsteer-exp234-20261126-pi05`, donde se reevaluaron el 26 de noviembre de 2026 sobre 120 escenas de test apartadas; no se aportan cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 298,6 GB en total para 24 ramas (aproximadamente 12 GB por rama en Orbax/OCDBT), pero la card no indica el tamano de parametros ni el consumo en inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi en su fork `robocasa-benchmark/openpi` (commit `5a6beda9`), con configuracion `pi05_pretrain_human300` y `max_token_len=200`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencia externa: el tokenizer PaliGemma se descarga de `gs://big_vision/paligemma_tokenizer.model`, por lo que se requiere acceso a Google Cloud Storage.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `singhh5050/compsteer-how-20261121-pi05` | VLA π0.5 ajustada (24 ramas, simulacion RoboCasa) | no disponible | `max_token_len=200` en carga | Apache 2.0 | Hugging Face, repo de 298,6 GB |
| `robocasa/robocasa365_checkpoints` | Checkpoint base π0.5 (`pi05_pretrain_human300`, paso 75000) | no disponible | no disponible | no disponible | Hugging Face |
| `singhh5050/compsteer-exp234-20261126-pi05` | Repo companion con la reevaluacion del 26 de noviembre de 2026 sobre 120 escenas | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de contexto, rendimiento ni licencia para los dos repositorios de referencia, y no hay otras alternativas identificadas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoints de investigacion procedentes de experimentos individuales, segun advierte el propio autor; el exito de la tarea es bajo en muchas ramas.
- Solo simulacion: las politicas se entrenaron y evaluaron exclusivamente en RoboCasa, sin validacion en robot fisico.
- Sesgo de distribucion probable: los conjuntos `low00`, `low005` y `low02` eliminan o reducen sustancialmente las alturas bajas, y `high00` elimina las altas, lo que puede degradar el rendimiento fuera de la distribucion de entrenamiento de cada rama.
- Riesgo de sobreajuste a la tarea unica `RecycleBottlesByType`: no hay evidencia en la informacion proporcionada de generalizacion a otras tareas.
- Riesgo de alucinacion de acciones o de interpretaciones erroneas de la caption de subtarea no cuantificado; no hay analisis de fallos en la card.
- Idioma de las instrucciones: no declarado; la card no especifica cobertura multilingue.
- Licencia Apache 2.0, sin clausulas adicionales declaradas aparte de la atribucion del modelo base `robocasa/robocasa365_checkpoints`, cuya licencia no se indica.
- El repo no incluye el tokenizer PaliGemma; la carga falla si no se dispone de acceso a `gs://big_vision/paligemma_tokenizer.model`.
- Pensado para usarse con una configuracion concreta de openpi (commit `5a6beda9`); cambios de version pueden romper la compatibilidad de pesos y normalizacion.
- No se distribuyen estados de optimizador ni pasos intermedios, lo que limita reanudar el entrenamiento desde estos checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/singhh5050/compsteer-how-20261121-pi05
- Repo companion de reevaluacion: `singhh5050/compsteer-exp234-20261126-pi05` (referenciado en la model card, sin URL directa en la informacion proporcionada)
- Checkpoint base: `robocasa/robocasa365_checkpoints` (referenciado como `base_model`, sin URL directa en la informacion proporcionada)
- Fork de openpi para RoboCasa: `robocasa-benchmark/openpi` en el commit `5a6beda9` (sin URL directa en la informacion proporcionada)
- Tokenizer PaliGemma: `gs://big_vision/paligemma_tokenizer.model`
