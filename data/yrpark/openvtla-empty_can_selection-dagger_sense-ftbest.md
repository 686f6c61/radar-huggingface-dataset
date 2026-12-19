# yrpark/openvtla-empty_can_selection-dagger_sense-ftbest

## Resumen

`yrpark/openvtla-empty_can_selection_dagger_sense-ftbest` es un checkpoint de política robótica (visión-lenguaje-acción, VLA) desarrollado por el usuario de Hugging Face `yrpark`, dentro del ecosistema `openpi`/`pi0.5` y de su proyecto `tactile_base`. El modelo está orientado a una tarea concreta de manipulación: la selección de una lata vacía (`empty_can_selection`), entrenada mediante DAgger (Dataset Aggregation) sobre datos de demostración y de política en ejecución.

El checkpoint se deriva por fine-tuning de `yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1` (paso 4999), que ya había sido entrenado con DAgger, y no de la base demo-only descrita en `docs/moe.md`. Incorpora una arquitectura MoE "per-sense" (expertos separados por modalidad sensorial, incluyendo entrada táctil) y se distribuye en un repositorio de 19,5 GB con pesos, estadísticas de normalización, estado de entrenamiento y registros de entrenamiento.

La relevancia es acotada: no es un modelo de propósito general, sino un experimento de investigación sobre mezcla de expertos por modalidad sensorial en políticas robóticas con señal táctil. La evaluación en simulador está pendiente según la propia model card, por lo que no hay métricas de éxito publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE per-sense sobre política VLA (familia `openpi` / `pi0.5`), con entrada táctil |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de control robótico, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; condiciones no detalladas en la información disponible) |
| Formato de pesos | no disponible (el repo contiene carpetas `params/`, `assets/`, `train_state` y `contribution/`; el formato concreto de los ficheros de pesos no se especifica) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de política VLA de la familia `openpi`/`pi0.5`, con una variante MoE "per-sense": según la model card, se trata de un MoE por modalidad sensorial documentado en `docs/moe.md` del repositorio `github.com/YuriPark0123/tactile_base`. Esto implica que distintas entradas sensoriales (incluida la señal táctil) disponen de expertos dedicados. El tamaño del repositorio (19,5 GB) incluye pesos, estadísticas de normalización y el estado del optimizador (`train_state`), por lo que el tamaño real de los parámetros de inferencia no puede deducirse directamente.

El entrenamiento se realizó en dos fases sobre un modelo ya entrenado con DAgger en el paso 4999: primero 3000 pasos con un schedule coseno de learning rate de 2,5e-5 a 2,5e-6, y después una reanudación de 2000 pasos adicionales (`--resume --num-train-steps 5000 --lr-schedule.decay-steps 5000`). La model card advierte explícitamente de que, al reanudar con `decay-steps 5000`, el LR volvió a subir a aproximadamente 1,1e-5 en el paso 3000 antes de decaer de nuevo a 2,5e-6 en el paso 5000; por tanto, la carpeta `4999/` no equivale a un entrenamiento continuo de 5000 pasos. El autor señala también que estos resultados no son directamente comparables con ejecuciones de 5000 pasos partiendo del modelo base. Se incluyen scripts de análisis de contribución por sentido (`contribution/` y `contribution_5k/`, generados con `scripts/sense_contribution.py` sobre fotogramas de entrenamiento).

## Capacidades

- Control robótico de manipulación para la tarea específica de selección de lata vacía, con política de acción entrenada por imitación (DAgger).
- Procesamiento multimodal con entrada táctil además de las entradas visuales/propioceptivas habituales en políticas VLA de la familia `openpi`.
- Mezcla de expertos por modalidad sensorial (per-sense MoE), con scripts de análisis de contribución de cada sentido incluidos en el repositorio.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, razonamiento multi-paso, generación de texto libre, capacidades multilingües ni modos de "thinking".

## Casos de uso

- Investigación en políticas robóticas con señal táctil: el checkpoint sirve como punto de partida para reproducir o extender experimentos de MoE per-sense en tareas de picking, comparando la contribución de cada modalidad mediante los scripts de `contribution/`.
- Evaluación de DAgger en manipulación: permite analizar cómo evoluciona una política entrenada con agregación de datos frente a una política solo de demostración, ya que el modelo parte de un checkpoint DAgger previo.
- Recogida de datos y despliegue en simulador: el checkpoint está pensado para inferencia en el entorno de simulación de la tarea `empty_can_selection` una vez completada la evaluación pendiente.
- Estudio de schedules de learning rate en fine-tuning robótico: los logs `train_log.txt` y `train_log_5k.txt` documentan el efecto de reanudar con `decay-steps` extendido, útil como referencia metodológica.
- Base para fine-tuning en tareas de selección de objetos similares: al ser un modelo de política especializado, puede adaptarse a variantes de la tarea con datos propios de DAgger.
- Análisis de ablación por modalidad sensorial: los directorios de contribución permiten cuantificar el peso de cada sentido en las decisiones de la política durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación en simulador está pendiente ("Simulator evaluation: pending") y no incluye tasas de éxito ni métricas de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 19,5 GB, pero incluye el estado del optimizador (`train_state`), por lo que el tamaño de los pesos de inferencia es menor y no cuantificable con los datos proporcionados.
- GPU recomendadas: no disponibles. Para inferencia solo se necesitan las carpetas `params/` y `assets/`, según la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se integra en el ecosistema `openpi` (familia `pi0.5`); no se documentan en la información disponible soportes de vLLM, llama.cpp, Ollama o TGI, que además no son el marco habitual para políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `yrpark/openvtla-empty_can_selection_dagger_sense-ftbest` | Política VLA MoE per-sense con táctil | no disponible | no disponible | Evaluación en simulador pendiente | other | Hugging Face (0 descargas, 0 likes) |
| `yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1` | Política VLA predecesora (DAgger, paso 4999) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `openpi` / `pi0.5` (base) | Política VLA de propósito general | no disponible | no disponible | no disponible | no disponible | Repositorio openpi |

La comparación cuantitativa no es posible con la información disponible: no hay métricas publicadas para ninguno de los modelos citados y el autor advierte de que los resultados de este checkpoint no son directamente comparables con ejecuciones desde el modelo base.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea (`empty_can_selection`) y no es un modelo de propósito general; no debe esperarse transferencia fuera de ese dominio sin fine-tuning.
- Evaluación incompleta: la evaluación en simulador está pendiente, por lo que no existe evidencia publicada de su tasa de éxito en la tarea.
- Entrenamiento no homogéneo: la reanudación con `decay-steps 5000` provocó un repunte del learning rate en el paso 3000, de modo que `4999/` no equivale a un entrenamiento continuo de 5000 pasos; el autor lo advierte explícitamente.
- Comparabilidad limitada: al partir de un checkpoint ya entrenado con DAgger, los resultados no son comparables con ejecuciones de 5000 pasos desde el modelo demo-only.
- Licencia `other`: las condiciones concretas de uso comercial no están detalladas en la información disponible; es necesario consultar el texto de la licencia en el repositorio antes de cualquier uso en producción.
- Repositorio pesado (19,5 GB): incluye estado del optimizador y logs; para inferencia solo se requieren `params/` y `assets/`, pero la descarga completa es costosa.
- Sin métricas de sesgo, alucinación o comportamiento fuera de distribución publicadas; al tratarse de una política de control, los riesgos relevantes son de seguridad física en el entorno robótico, no de generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_sense-ftbest
- Modelo predecesor: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1
- Repositorio del proyecto (documentación MoE en `docs/moe.md` y `scripts/sense_contribution.py`): https://github.com/YuriPark0123/tactile_base
- Ecosistema `openpi`: no se proporciona URL en la información disponible.
