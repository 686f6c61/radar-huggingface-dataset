# sscc22/selection-cue-smolvla

## Resumen

selection-cue-smolvla es un conjunto de checkpoints de investigación publicados por el usuario sscc22 sobre el modelo base lerobot/smolvla_base. Se trata de un fine-tuning de SmolVLA, un modelo de visión-lenguaje-acción (VLA) orientado a robótica, empleado para estudiar cómo afecta la forma de señalar el objetivo de una tarea (la "selection cue") a la tasa de éxito del aprendizaje por imitación. El repositorio acompaña a un artículo académico sobre el análisis de éxito en aprendizaje VLA cuando la instrucción lingüística no revela de forma explícita qué objeto debe manipularse.

El modelo no es un artefacto de producción: es un banco de checkpoints experimentales que documenta distintas variantes de entrenamiento (instrucción lingüística primaria y secundaria, coloreado redundante, segmentación por etapas, diversificación y enfoque en un único objeto) junto con sus tasas de éxito en un conjunto de 20 comandos. La variante más destacada, `v6focus_20k`, alcanza 19/20 aciertos, frente a los 2/20 de la variante inicial `v1_20k`.

La relevancia actual reside en que expone de forma cuantitativa una cuestión abierta en robótica con modelos VLA: la dependencia del éxito de la política respecto a la claridad de la señal visual de selección y a la composición del dataset de entrenamiento, no solo respecto al tamaño del modelo o al número de pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (transformador visión-lenguaje-acción con experto de acciones; codificador visual SigLIP y conector) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones del dataset experimental están en coreano) |
| Licencia | other (licencia personalizada; consultar términos del autor) |
| Formato de pesos | safetensors, en formato LeRobot `pretrained_model` |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base` y se ajusta con el pipeline de LeRobot. Según la model card, a partir de la variante `v4phvis` se entrenan únicamente el experto de acciones, el codificador visual SigLIP y el conector, manteniendo congelado el modelo de lenguaje. La política opera con un horizonte de acción (*action chunk*) de 50 pasos y 10 pasos de ejecución.

Las variantes documentadas difieren en la estrategia de datos y en la duración del entrenamiento: `v1_20k` (instrucción lingüística primaria, 20 000 pasos), `v2_60k` (instrucción lingüística secundaria, 60 000 pasos), `v3hl_60k` (coloreado redundante inicial, 60 000 pasos), `v4phvis_20k` (segmentación por etapas con coloreado redundante, 20 000 pasos), `v5div_20k` y `v5div_40k` (coloreado redundante más diversificación, 20 000 y 40 000 pasos acumulados) y `v6focus_20k` (coloreado único más diversificación, 20 000 pasos). El repositorio incluye además un segmentador de partes `yolo11s_seg_parts/best.pt` entrenado 60 épocas a 512 px. No se detalla en la información disponible el número total de tokens, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones a partir de observaciones visuales e instrucciones en lenguaje natural.
- Percepción visual integrada mediante codificador SigLIP para localizar objetos y partes relevantes en la escena.
- Condicionamiento por instrucción lingüística, con sensibilidad documentada a la forma en que se especifica el objetivo.
- Segmentación de partes de objetos mediante el modelo YOLO11s-seg incluido en el repositorio.
- Evaluación reproducible: cada carpeta es un `pretrained_model` de LeRobot evaluable con `scripts/eval_smolvla.py --ckpt <carpeta>`.
- Soporte de *tool calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo ejecuta políticas de manipulación de horizonte fijo.
- Capacidades multilingües: no documentadas; el dataset experimental usa comandos en coreano.
- Capacidades especiales: variantes experimentales de *selection cue* (coloreado redundante, único, segmentación por etapas) orientadas al análisis de éxito.

## Casos de uso

- Investigación en aprendizaje por imitación para robótica: reproducir el experimento comparando las variantes `v1_20k` a `v6focus_20k` y analizar la relación entre la señal de selección y la tasa de éxito (2/20 frente a 19/20).
- Estudio de la dependencia lingüística en políticas VLA: usar `v2_60k` frente a `v1_20k` para medir el efecto de reformular la instrucción sobre el rendimiento.
- Diseño de datasets de manipulación: emplear los resultados de las variantes con coloreado redundante (`v3hl_60k`, `v4phvis_20k`, `v5div_20k`) para decidir si conviene marcar visualmente el objeto objetivo durante la recogida de datos.
- Segmentación de partes de objetos en pipelines robóticos: integrar `yolo11s_seg_parts/best.pt` como módulo de percepción previo a la política.
- Evaluación comparativa de checkpoints: usar `scripts/eval_smolvla.py` para validar cada carpeta sobre el conjunto de 20 comandos antes de desplegar una política.
- Docencia y divulgación en VLA: el repositorio ofrece un caso concreto y medible de cómo la formulación del problema afecta al éxito del entrenamiento, útil en cursos de robótica e IA.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las tasas de éxito sobre 20 comandos del experimento del artículo (criterio de evaluación previo a la regla de 8 mm):

| Checkpoint | Variante | Entrenamiento | Éxito (20 comandos) |
|---|---|---|---|
| `v1_20k` | Instrucción lingüística primaria | 20 000 pasos | 2/20 |
| `v2_60k` | Instrucción lingüística secundaria | 60 000 pasos | 7/20 |
| `v3hl_60k` | Coloreado redundante inicial | 60 000 pasos | 6/20 |
| `v4phvis_20k` | Segmentación por etapas (coloreado redundante) | 20 000 pasos | 5/20 |
| `v5div_20k` | Coloreado redundante + diversificación | 20 000 pasos | 2/20 |
| `v5div_40k` | Coloreado redundante + diversificación (2x) | 40 000 pasos acumulados | 4/20 |
| `v6focus_20k` | Coloreado único + diversificación | 20 000 pasos | 19/20 |
| `yolo11s_seg_parts/best.pt` | Segmentador de partes | 60 épocas, 512 px | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 9,9 GB en safetensors, lo que da una referencia del orden de magnitud para cargar los pesos en precisión nativa.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del checkpoint, se requiere una GPU con al menos 16-24 GB de VRAM para cargar los pesos sin cuantización, aunque este dato no está confirmado.
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable en RTX 4090 (24 GB) si el modelo completo cabe, pero no hay dato oficial.
- Opciones de despliegue: LeRobot con `scripts/eval_smolvla.py` y el formato `pretrained_model`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| selection-cue-smolvla | no disponible | no disponible | 19/20 en el conjunto experimental propio | other | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | según LeRobot | Hugging Face |
| Otros VLA de robótica (p. ej. OpenVLA, RT-2) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no es un artefacto listo para producción; su validación se limita a 20 comandos en un entorno experimental concreto.
- Las tasas de éxito se calcularon con el criterio del artículo previo a la regla de 8 mm, por lo que no son directamente comparables con evaluaciones posteriores.
- Fuerte dependencia de la señal visual de selección: la diferencia entre 2/20 y 19/20 según la variante evidencia que el rendimiento es muy sensible al diseño del dataset y no solo al entrenamiento.
- Riesgo de sobreajuste a la escena y a los objetos del dataset de entrenamiento; no hay evidencia de generalización a otros entornos.
- Idiomas: las instrucciones del experimento están en coreano; el comportamiento con instrucciones en castellano no está documentado.
- Licencia "other": es imprescindible revisar los términos del autor antes de cualquier uso comercial o redistribución.
- No se documentan sesgos, alucinaciones ni límites de contexto; al tratarse de una política de control, el riesgo relevante es de ejecución física incorrecta, no de generación de texto.
- El repositorio incluye un checkpoint YOLO11s-seg cuya licencia (habitualmente AGPL en Ultralytics) puede imponer obligaciones adicionales; verificar antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sscc22/selection-cue-smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código del artículo: https://github.com/jvl2026vla/selection-cue-vla
- LeRobot: https://github.com/huggingface/lerobot
