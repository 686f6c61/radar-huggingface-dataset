# sari-abdan/vial-sort-pi05-ws220-b-v1-4000

## Resumen

`vial-sort-pi05-ws220-b-v1-4000` es un checkpoint de investigación de robótica publicado en Hugging Face por el usuario sari-abdan. Se trata de una copia de solo pesos (weights-only backup) de un modelo de política visuomotora basado en la arquitectura pi05 (π0.5) del stack LeRobot, entrenado para una tarea concreta de manipulación: clasificar viales con un brazo robótico SO-101. No es un modelo de lenguaje de propósito general, sino una política de control entrenada por imitación sobre demostraciones teleoperadas.

El modelo parte de un fine-tune previo (`vial-sort-pi05-ws100-canon-12000`) y se entrena durante 4.000 pasos con batch 16 sobre el conjunto de 220 demostraciones `vial-sort-ws220_canon_trim`. El autor documenta un problema técnico relevante: la fusión de datasets de LeRobot amplió un 36 % el rango de normalización de la pinza respecto al checkpoint de partida, lo que provocó fallos de agarre en 14 de 35 intentos. Se probaron dos variantes con cuantiles corregidos (`004000_q37` y `004000_q37g`), y el propio autor indica que este checkpoint fue sustituido por `sari-abdan/vial-sort-pi05-ws220-b-16000`.

Su relevancia es acotada: sirve como referencia de reproducibilidad y trazabilidad de un pipeline de entrenamiento robótico con LeRobot, no como modelo desplegable en producción. El repo ocupa 9,4 GB e incluye configuraciones, pesos y procesadores con sus estadísticas de normalización, pero no el estado de entrenamiento (optimizador, scheduler, RNG), por lo que no se puede reanudar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (π0.5), política visuomotora sobre LeRobot; detalles internos no disponibles |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tarea | clasificación de viales con brazo SO-101 |
| Pasos de entrenamiento | 4.000 (batch 16) |
| Dataset | `sari-abdan/vial-sort-ws220_canon_trim` (220 demostraciones) |
| Tamano del repo | 9,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es una política pi05 (π0.5) implementada en LeRobot, orientada a control robótico por imitación. El checkpoint se obtiene por fine-tuning del modelo `sari-abdan/vial-sort-pi05-ws100-canon-12000` sobre el dataset `vial-sort-ws220_canon_trim`, que contiene 220 demostraciones teleoperadas de la tarea de clasificación de viales con un brazo SO-101. El entrenamiento se ejecutó en el run `pi05_full_vial-sort-ws220_canon_ft012000`, con 4.000 pasos y batch 16, y finalizó el 4 de noviembre de 2026.

El detalle técnico más relevante documentado por el autor es un desajuste de normalización: la fusión de datasets de LeRobot ensanchó un 36 % el rango de normalización de la pinza respecto al checkpoint de partida, lo que degradó el comportamiento de agarre. Para mitigarlo se generaron dos variantes con cuantiles fijados a los del checkpoint inicial: `004000_q37` (cuantiles fijados en pinza y wrist_flex), que logró 9 de 10 agarres correctos, y `004000_q37g` (solo pinza), que empeoró el resultado con 0 de 4. El repo incluye únicamente los ficheros de normalización/desnormalización que difieren entre variantes; el resto de pesos es idéntico. No se documentan datos sobre composición del dataset, número de tokens ni uso de RLHF/DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Control visuomotor de un brazo robótico SO-101 para la tarea de clasificación de viales.
- Ejecución de políticas de imitación entrenadas sobre demostraciones teleoperadas.
- Variantes con corrección de normalización para el agarre (`004000_q37`, `004000_q37g`).
- Integración con el ecosistema LeRobot para carga de checkpoints y rollout.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de agentes de lenguaje.
- Capacidades multilingües: no aplicable (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Reproducción de experimentos de robótica: permite restaurar el checkpoint en `outputs/pi05_full_vial-sort-ws220_canon_ft012000/checkpoints/004000` mediante `tools/backup_model_hf.py pull` y volver a ejecutar `rollout.sh` para comparar resultados con el checkpoint original.
- Análisis de fallos de agarre: las variantes `004000_q37` y `004000_q37g` permiten estudiar el impacto de la normalización de la pinza en el éxito de agarre (9/10 frente a 0/4), útil para depurar pipelines de LeRobot.
- Punto de partida para nuevos fine-tunes: el autor indica que el checkpoint puede iniciar un nuevo fine-tune, aunque no se puede reanudar el entrenamiento por falta de `training_state/`.
- Docencia e investigación en imitación robótica: sirve como ejemplo documentado de un ciclo completo de entrenamiento, evaluación y corrección de normalización con LeRobot y SO-101.
- Auditoría de trazabilidad de datasets: el repo conserva config, pesos, procesadores con estadísticas de normalización y `train_config`, lo que facilita reconstruir las condiciones exactas del entrenamiento.
- Comparación de checkpoints en una misma tarea: al ser una copia de solo pesos, se puede contrastar con el modelo sustituido (`vial-sort-pi05-ws220-b-16000`) para evaluar la mejora introducida por más pasos de entrenamiento.

## Benchmarks y rendimiento

El autor reporta resultados de rollout cualitativos, no benchmarks estandarizados:

| Variante | Resultado de agarre |
|---|---|
| Checkpoint base (004000) | 14 de 35 intentos fallidos en el agarre |
| `004000_q37` (cuantiles fijados en pinza y wrist_flex) | 9 de 10 agarres correctos |
| `004000_q37g` (cuantiles fijados solo en pinza) | 0 de 4 agarres correctos |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 9,4 GB en safetensors, por lo que se requiere al menos ese espacio en disco y memoria suficiente para cargar los pesos (orientativamente, una GPU con 16-24 GB podría ser suficiente, pero no está confirmado por el autor).
- GPU recomendadas: no especificadas por el autor; al ser una política pi05 de 4.143 millones de parámetros, se recomienda una GPU de gama alta (A100, H100 o RTX 4090) para rollout en tiempo real, sin dato oficial.
- ¿Cabe en GPU de consumo? No confirmado; probablemente sí en RTX 4090 o superiores, pero no hay dato del autor.
- Opciones de despliegue: LeRobot (`rollout.sh`), descarga vía `hf download` o `tools/backup_model_hf.py pull`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vial-sort-pi05-ws220-b-v1-4000` | 4.143.404.816 | no disponible | Clasificación de viales (SO-101) | gemma | Hugging Face (0 descargas) |
| `sari-abdan/vial-sort-pi05-ws220-b-16000` | no disponible | no disponible | Clasificación de viales (SO-101) | no disponible | Hugging Face (sustituye al anterior) |
| `sari-abdan/vial-sort-pi05-ws100-canon-12000` | no disponible | no disponible | Clasificación de viales (SO-101) | no disponible | Hugging Face (checkpoint de partida) |

No se dispone de datos de benchmarks comparativos entre estos checkpoints más allá de los resultados de agarre reportados por el autor.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un producto; el propio autor lo califica así.
- El checkpoint base presenta fallos de agarre frecuentes (14 de 35 intentos) por el desajuste de normalización de la pinza introducido por la fusión de datasets.
- La variante `004000_q37g` empeora el resultado (0 de 4 agarres), por lo que no debe usarse como sustituto del checkpoint base.
- No incluye `training_state/` (optimizador, scheduler, RNG): puede iniciar un nuevo fine-tune, pero no reanudar el entrenamiento.
- Fue sustituido por `sari-abdan/vial-sort-pi05-ws220-b-16000`; no se recomienda su uso en producción.
- Licencia `gemma`: conviene revisar las restricciones de uso comercial asociadas a dicha licencia antes de cualquier despliegue.
- Sin descargas ni likes: no hay evidencia de validación externa por parte de la comunidad.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas, ya que no es un modelo de lenguaje.
- El repositorio está especializado en una única tarea y un único hardware (SO-101); no es generalizable a otras tareas sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sari-abdan/vial-sort-pi05-ws220-b-v1-4000
- Checkpoint de partida: https://huggingface.co/sari-abdan/vial-sort-pi05-ws100-canon-12000
- Modelo sustituto: https://huggingface.co/sari-abdan/vial-sort-pi05-ws220-b-16000
- Dataset de entrenamiento: https://huggingface.co/datasets/sari-abdan/vial-sort-ws220_canon_trim
- LeRobot (librería): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
- Informe de rollout citado por el autor: `ee/ROLLOUT_ws220_ft4000_4nov.md` (ruta local, no enlazable)
