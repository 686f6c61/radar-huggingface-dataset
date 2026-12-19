# yrpark/openvtla-empty_can_selection-dagger_sense_nodrop-ftbest

## Resumen

`openvtla_empty_can_selection-dagger_sense_nodrop-ftbest` es un checkpoint de investigación publicado por el usuario `yrpark` para tareas de manipulación robótica con entrada táctil. Se trata de un modelo de política visio-táctil-lenguaje-acción (VTLA) construido sobre la base `pi0.5` dentro del ecosistema `openpi`, con una arquitectura de mezcla de expertos (MoE) por sentido, entrenado mediante DAgger sobre un conjunto de demostraciones de la tarea "empty_can_selection".

El modelo parte de un checkpoint ya entrenado con DAgger (`yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1`, paso 4999) y se somete a un ajuste fino adicional de 2000 pasos con una configuración sin dropout ("nodrop"), alcanzando el paso 5000. El repositorio ocupa 19,5 GB e incluye parámetros, estadísticas de normalización, estado del optimizador, registros de entrenamiento y scripts de análisis de contribución por sentido. La evaluación en simulador está pendiente según la model card.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto experimental para investigación en aprendizaje por imitación con DAgger y fusión multimodal táctil. No se han publicado resultados de benchmarks ni métricas de éxito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE por sentido sobre base `pi0.5` (openpi); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en formato de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia detallado en la model card) |
| Formato de pesos | parámetros del framework openpi (`params/` y `assets/`), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo se describe como un MoE "per-sense" (mezcla de expertos por sentido), documentado en `docs/moe.md` del repositorio `https://github.com/YuriPark0123/tactile_base`, y etiquetado con los tags `openpi`, `pi0.5`, `openvitac`, `dagger`, `tactile` y `moe`. La base `pi0.5` pertenece a la familia de modelos de política de `openpi`, orientados a mapear observaciones (visión, táctil, instrucciones) a acciones robóticas. No se detallan el número de parámetros, la composición del dataset ni el esquema exacto de expertos.

El entrenamiento sigue un proceso en dos fases. Primero se parte del checkpoint `yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1` en el paso 4999, que ya había sido entrenado con DAgger. Sobre él se ejecuta un ajuste fino de 2000 pasos adicionales con `--resume --num-train-steps 5000 --lr-schedule.decay-steps 5000`, partiendo de un learning rate de aproximadamente 1,1e-5 en el paso 3000 y decayendo hasta 2,5e-6 en el paso 5000. La model card advierte explícitamente de que este `4999/` no equivale a una ejecución continua de 5000 pasos, ya que el LR del tramo previo (3k pasos, cosine de 2,5e-5 a 2,5e-6) se reactivó al reanudar. El repositorio incluye `train_log.txt` (0-3k) y `train_log_5k.txt` (3k-5k), además de carpetas `contribution/` y `contribution_5k/` con análisis de contribución por sentido generados con `scripts/sense_contribution.py`.

## Capacidades

- Generación de acciones robóticas a partir de observaciones multimodales (visión y táctil), en el marco de `openpi`/`pi0.5`.
- Fusión de información táctil mediante una arquitectura MoE por sentido, con análisis de contribución por sentido incluido en el repositorio.
- Aprendizaje por imitación con DAgger, orientado a la tarea específica `empty_can_selection`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No se documentan capacidades multilingües ni modo de razonamiento explícito.
- No se documenta soporte de visión generalista ni audio; la visión se emplea como entrada de política, no como tarea de descripción.

## Casos de uso

- Investigación en aprendizaje por imitación con DAgger: el checkpoint sirve como punto de partida para reproducir o extender experimentos de recogida iterativa de datos en la tarea `empty_can_selection`, aprovechando que ya incorpora un tramo de entrenamiento DAgger.
- Estudio de fusión táctil por sentido: las carpetas `contribution/` y `contribution_5k/` permiten analizar qué expertos por sentido contribuyen más a la política, útil para diseñar ablaciones en modelos táctiles.
- Comparación de configuraciones de regularización: el sufijo `nodrop` y la referencia a `vdrop_wrist` permiten contrastar el efecto de eliminar dropout frente a variantes con dropout en la misma tarea.
- Base para ajuste fino en tareas de selección de objetos: al estar entrenado sobre una tarea concreta de selección de latas vacías, puede reutilizarse como inicialización para tareas similares de pick-and-place con entrada táctil.
- Integración en pipelines de `openpi`: el formato de parámetros y estadísticas de normalización es compatible con el ecosistema openpi, lo que facilita su carga en el mismo entorno de entrenamiento e inferencia.
- Análisis de sensibilidad al learning rate en reanudaciones: los registros `train_log.txt` y `train_log_5k.txt` documentan el efecto de reanudar con `decay-steps` extendido, útil como referencia metodológica en experimentos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación en simulador está pendiente ("Simulator evaluation: pending") y que el modelo no es directamente comparable con ejecuciones de 5000 pasos desde la base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 19,5 GB, pero incluye estado del optimizador (`train_state`), estadísticas de normalización y registros; solo `params/` y `assets/` son necesarios para inferencia, por lo que el peso real de inferencia es menor que el tamaño total del repo, sin cifra publicada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo está asociado al ecosistema `openpi`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openvtla_empty_can_selection-dagger_sense_nodrop-ftbest` | no disponible | no disponible | sin benchmarks publicados (evaluación en simulador pendiente) | other | Hugging Face, 0 descargas, 0 likes |
| `yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1` (checkpoint base, paso 4999) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de la familia `pi0.5`/`openpi` | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card advierte de que este modelo no es directamente comparable con ejecuciones de 5000 pasos desde la base, lo que limita cualquier comparación cuantitativa con otros checkpoints de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero no hay evaluación de fiabilidad de la política en el mundo real ni en simulador.
- Limitaciones de contexto e idioma: no disponibles; el modelo no es de texto generalista.
- Restricciones de licencia: la licencia es `other` y la model card no incluye el texto de la licencia, por lo que el uso comercial queda sin determinar y requiere consultar al autor o al repositorio de origen.
- El checkpoint `4999/` no equivale a un entrenamiento continuo de 5000 pasos: el learning rate se reactivó al reanudar desde el paso 3000, lo que introduce una discontinuidad en el calendario de LR.
- El modelo parte de un checkpoint ya entrenado con DAgger, no de la base solo con demostraciones, por lo que los resultados no son comparables con ejecuciones de 5k pasos desde la base.
- La evaluación en simulador está pendiente; no hay evidencia publicada de éxito en la tarea.
- El repositorio incluye estado del optimizador y registros de entrenamiento; para inferencia solo deben cargarse `params/` y `assets/`, y el tamaño total de 19,5 GB no refleja el peso de inferencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin señales de adopción ni mantenimiento comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_sense_nodrop-ftbest
- Checkpoint base: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1
- Repositorio de código y documentación MoE: https://github.com/YuriPark0123/tactile_base (documento `docs/moe.md` y script `scripts/sense_contribution.py`)
