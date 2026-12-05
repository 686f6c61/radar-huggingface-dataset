# wwqcleverghost/v6-flow_h16_s8_progdeltainc

## Resumen

`v6-flow_h16_s8_progdeltainc` es una política de control visuomotor para robótica entrenada con el framework LeRobot de Hugging Face y publicada por el usuario `wwqcleverghost`. Se trata de una Diffusion Policy, un enfoque que modela el control motor como un proceso generativo de difusión: en lugar de predecir una acción única, genera trayectorias de acción multimodales y suaves, lo que resulta especialmente útil en tareas de manipulación con contacto rico (contact-rich manipulation) donde los métodos deterministas tienden a promediar modos de acción incompatibles.

El modelo tiene 271.206.835 parámetros (dato extraído de los pesos en safetensors) y un tamaño de repositorio de 1,1 GB. El nombre del checkpoint sugiere una variante con horizonte de predicción de 16 pasos (`h16`), 8 pasos de ejecución o submuestreo (`s8`) y una codificación de delta de progreso (`progdeltainc`), aunque estos detalles no están documentados explícitamente en la model card. Se entrenó durante 140.000 pasos el 8 de noviembre de 2026 sobre un dataset local no publicado en el Hub.

Su relevancia es acotada pero específica: es un artefacto reproducible de investigación en aprendizaje por imitación robótico, con licencia Apache 2.0, que ilustra el flujo de trabajo completo de LeRobot (entrenamiento, registro y evaluación con un robot SO-100). No es un modelo de lenguaje ni un modelo fundacional generalista; su ámbito es exclusivamente el control de robots manipuladores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (control visuomotor generativo basado en difusión) |
| Parametros totales | 271.206.835 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre observaciones y horizonte de acción) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | `wwqcleverghost/v6-handover-curated-cumprog` (referenciado; la model card indica que el dataset de entrenamiento es local y no está en el Hub) |
| Pasos de entrenamiento | 140.000 |
| Fecha de entrenamiento | 2026-11-08 |
| Tamano del repositorio | 1,1 GB |
| Descargas | 9 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es una Diffusion Policy, descrita en el paper arXiv:2303.04137. El modelo trata el control visuomotor como un proceso de difusión generativo: aprende a denoizar trayectorias de acción a partir de observaciones visuales y propioceptivas del robot, produciendo secuencias de acción multimodales y temporalmente coherentes. Este diseño supera a las políticas deterministas en tareas que requieren contacto físico preciso, ya que evita el promediado de modos de acción contradictorios.

El entrenamiento se realizó con LeRobot (commit 5c82a505, con "stage progress feedback") durante 140.000 pasos, según la model card. El dataset referenciado es `wwqcleverghost/v6-handover-curated-cumprog`, aunque el autor indica que el dataset de entrenamiento es local y no está publicado en Hugging Face. No se documentan el número de tokens (no aplica), la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). El sufijo del nombre del checkpoint sugiere un horizonte de predicción de 16 pasos y un submuestreo de 8, así como una codificación de delta de progreso, pero estos parámetros no están confirmados en la documentación.

## Capacidades

- Generación de trayectorias de acción para control visuomotor de robots manipuladores.
- Manipulación con contacto rico: el proceso de difusión produce acciones suaves y multimodales adecuadas para tareas de agarre y transferencia de objetos (handover, según el nombre del dataset).
- Control basado en observaciones visuales (política visuomotora).
- Ejecución en robots del ecosistema LeRobot, con ejemplo explícito para el robot `so100_follower`.
- Registro y evaluación de episodios mediante `lerobot-record`.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües, modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el pipeline completo de LeRobot (entrenamiento con `lerobot-train`, evaluación con `lerobot-record`) para comparar variantes de Diffusion Policy sobre el mismo dataset de handover.
- Manipulación con contacto rico en laboratorio: usar la política para tareas de agarre y transferencia de objetos donde los métodos deterministas fallan por promediado de modos de acción, aprovechando la naturaleza generativa de la difusión.
- Evaluación comparativa de checkpoints: servir como referencia base (271 M parámetros, 140 K pasos) frente a otras variantes del mismo autor o configuraciones de horizonte y submuestreo.
- Prototipado en robot SO-100: desplegar la política en un `so100_follower` mediante `lerobot-record` con `--policy.path` apuntando al checkpoint, para validar el comportamiento en hardware de bajo coste.
- Generación de datos de evaluación: grabar episodios etiquetados como `eval_` para construir conjuntos de validación reproducibles y comparar políticas sobre ellos.
- Docencia y formación en robótica: ilustrar de forma práctica el ciclo de vida de una política de difusión, desde el entrenamiento hasta la inferencia en un robot real, con licencia permisiva para uso académico y comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 271 M parámetros en precisión de 32 bits, los pesos ocupan aproximadamente 1,1 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo; sin embargo, el consumo real depende del codificador visual y del proceso iterativo de difusión, que no están documentados.
- GPU recomendadas: no especificadas por el autor. El comando de entrenamiento de LeRobot usa `--policy.device=cuda`, lo que implica una GPU NVIDIA; para evaluación en robot se puede usar CPU o GPU según la configuración de LeRobot.
- GPU de consumo: por tamaño de pesos, es plausible que quepa en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 4090), pero no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de checkpoints locales o del Hub. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `v6-flow_h16_s8_progdeltainc` | 271.206.835 | no aplica | no disponible | Apache 2.0 | Hugging Face (9 descargas) |
| Otras políticas LeRobot (ACT, Diffusion Policy estándar) | variable | no aplica | no disponible | generalmente Apache 2.0 | Hugging Face / LeRobot |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparaciones publicadas que permitan establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de robótica especializado: no genera texto, no razona simbólicamente y no tiene capacidades lingüísticas; no debe evaluarse con benchmarks de LLM.
- El dataset de entrenamiento es local y no está publicado, lo que impide reproducir el entrenamiento exactamente y auditar la composición de los datos.
- El nombre del checkpoint sugiere hiperparámetros (horizonte 16, submuestreo 8, codificación de delta de progreso) que no están documentados en la model card; cualquier uso en producción requiere validarlos empíricamente.
- Riesgo de sobreajuste al entorno y al robot concretos del dataset (handover); el rendimiento en otras tareas, objetos o configuraciones de cámara no está garantizado.
- La evaluación publicada es inexistente: no hay métricas de éxito, curvas de aprendizaje ni comparaciones, lo que limita la confianza para uso en producción.
- Sesgos conocidos: no documentados; en robótica, los sesgos suelen manifestarse como dependencia de la iluminación, la posición de la cámara o la distribución de objetos del dataset.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar los términos del dataset referenciado si se redistribuye.
- Con solo 9 descargas y 0 likes, el modelo no tiene validación comunitaria; trátese como artefacto de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwqcleverghost/v6-flow_h16_s8_progdeltainc
- Dataset referenciado: https://huggingface.co/datasets/wwqcleverghost/v6-handover-curated-cumprog
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
