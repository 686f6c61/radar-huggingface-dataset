# xinyue-zhu/agentic-data-curation

## Resumen

Agentic Data Curation es un repositorio de checkpoints de políticas de robótica publicados por xinyue-zhu junto con el artículo *Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates*. No se trata de un modelo de lenguaje generativo, sino de una colección de políticas de imitación entrenadas para tareas de manipulación robótica en entornos simulados (robomimic, MimicGen, RoboTwin 2.0, LIBERO-Long, ManiSkill3, ALOHA, entre otros).

El repositorio agrupa los checkpoints en tres columnas que corresponden a las condiciones experimentales del artículo: `benchmark_data` (datos de referencia del benchmark), `initial_code` (datos generados con el código inicial) y `final_code` (datos generados tras la curación agéntica). Cada carpeta contiene la política resultante para un par tarea/arquitectura concreto, lo que permite reproducir la comparación entre datos curados por agentes de código y datos de benchmark.

La relevancia del artefacto es metodológica: demuestra que agentes de código pueden generar y curar datos de demostración para entrenar políticas que alcanzan tasas de éxito comparables a las obtenidas con datos privilegiados de benchmark. El repo ocupa 57,1 GB y usa licencia MIT, lo que facilita su reutilización en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiples: BC-RNN, BC-Transformer, Diffusion Policy, ACT, SmolVLA, π0.5 |
| Parametros totales | no disponible (depende de cada checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura única, sino que recopila políticas de imitación de varias familias. Incluye métodos basados en estado como BC-RNN y BC-Transformer (implementados sobre robomimic), métodos de difusión como Diffusion Policy (en variantes RoboTwin y LeRobot), métodos de imitación con transformers como ACT (variantes oficial, LeRobot y ALOHA) y modelos visión-lenguaje-acción como SmolVLA (LeRobot) y π0.5 (openpi, con ajuste fino completo).

El entrenamiento se organiza en tres condiciones de datos: `benchmark_data` usa las demostraciones originales del benchmark; `initial_code` usa datos generados por el código inicial del pipeline; `final_code` usa datos generados tras la curación agéntica descrita en el artículo. La innovación central es el uso de agentes de código para producir y refinar datos de entrenamiento, evaluando si las políticas resultantes alcanzan tasas de éxito de código privilegiado. No se detalla en la model card el número de tokens, la composición exacta de los datasets ni si hubo RLHF o DPO.

## Capacidades

- Control de políticas de imitación para manipulación robótica en simulación.
- Cobertura de tareas: Square, Three Piece Assembly, Pick dual bottles, Kitchen, Put pot on cooktop, Insertion, Coffee, Scissor hanging, LiftPegUpright, Insert Plate, Tape in Drawer, 10 tareas de LIBERO-Long y 5 tareas de RoboTwin 2.0.
- Soporte de observaciones de estado (BC-RNN, BC-Transformer) y de imagen (Diffusion Policy, ACT, SmolVLA, π0.5).
- Políticas de acción basadas en difusión y en transformers de imitación.
- Modelos visión-lenguaje-acción (SmolVLA, π0.5) para tareas con instrucciones en lenguaje natural.
- Reproducción de experimentos de curación de datos comparando tres condiciones de entrenamiento.
- No soporta tool calling, function calling, agentes conversacionales ni generación de texto.

## Casos de uso

- Reproducción de experimentos del artículo: cargar los checkpoints de `benchmark_data`, `initial_code` y `final_code` para verificar las tasas de éxito reportadas en cada tarea y arquitectura.
- Evaluación de curación de datos: comparar políticas entrenadas con datos de benchmark frente a datos generados por agentes de código para medir la brecha de rendimiento.
- Investigación en imitación robótica: usar los checkpoints de Diffusion Policy y ACT como líneas base en entornos MimicGen, RoboTwin 2.0 y ManiSkill3.
- Estudio de modelos visión-lenguaje-acción: emplear los checkpoints de SmolVLA en LIBERO-Long y de π0.5 en RoboTwin 2.0 para analizar el ajuste fino completo en tareas largas.
- Desarrollo de pipelines de generación de datos sintéticos: usar el código del repositorio de GitHub para replicar la generación de datos con agentes de código en nuevas tareas.
- Docencia y divulgación: comparar arquitecturas de política (BC, difusión, ACT, VLA) sobre tareas estandarizadas con checkpoints ya entrenados.
- Validación de infraestructura de simulación: probar los checkpoints en robomimic, LeRobot, openpi y RoboTwin para verificar compatibilidad de entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de la arquitectura de cada checkpoint (BC-RNN y BC-Transformer son ligeros, mientras que π0.5 con ajuste fino completo y SmolVLA requieren más memoria).
- GPU recomendadas: no disponible en la información proporcionada; los modelos VLA (π0.5, SmolVLA) suelen requerir GPU con memoria suficiente para inferencia en imagen, pero no se especifica.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: los checkpoints están en safetensors; el despliegue depende del framework de cada política (robomimic, LeRobot, openpi, RoboTwin). No se documentan opciones como vLLM, llama.cpp u Ollama, que no aplican a políticas robóticas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agentic Data Curation | Colección de políticas de imitación | 13 configuraciones en 8 entornos | MIT | Hugging Face (57,1 GB) |
| robomimic (políticas BC-RNN/BC-Transformer) | Políticas de imitación de referencia | robomimic, MimicGen | MIT | GitHub |
| LeRobot (ACT, Diffusion Policy, SmolVLA) | Framework y políticas | Múltiples entornos | Apache 2.0 | GitHub, Hugging Face |
| openpi (π0.5) | Modelo visión-lenguaje-acción | Tareas de manipulación | no disponible | GitHub, Hugging Face |

La comparativa es aproximada porque Agentic Data Curation no es un modelo único sino un conjunto de checkpoints de distintas familias; la comparación directa solo es posible por arquitectura y tarea.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes conversacionales.
- Los checkpoints están entrenados en simulación; no se documenta transferencia a robots reales.
- El rendimiento depende del entorno y de la condición de datos (`benchmark_data`, `initial_code`, `final_code`); usar el checkpoint equivocado invalida la comparación.
- La model card no detalla hiperparámetros, semillas ni número de demostraciones por checkpoint.
- El repositorio ocupa 57,1 GB, lo que exige espacio de almacenamiento considerable.
- Licencia MIT permite uso comercial, pero la información sobre los datasets subyacentes y sus licencias no está disponible.
- Riesgo de sobreajuste a las tareas y entornos concretos incluidos; no se garantiza generalización a nuevas tareas.
- No se documentan sesgos ni limitaciones idiomáticas porque el artefacto no procesa lenguaje de forma generativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xinyue-zhu/agentic-data-curation
- Código e instrucciones: https://github.com/XinyueZhuXY/agentic-data-curation
- Demostraciones: https://huggingface.co/datasets/xinyue-zhu/agentic-data-curation-demos
