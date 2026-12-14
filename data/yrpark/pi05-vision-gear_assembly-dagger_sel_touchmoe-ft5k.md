# yrpark/pi05-vision-gear_assembly-dagger_sel_touchmoe-ft5k

## Resumen

pi05_vision_gear_assembly_dagger_sel_touchmoe (ft5k) es un modelo de política robótica (vision-language-action, VLA) derivado de pi0.5 y entrenado para una tarea concreta de ensamblaje de engranajes en un entorno simulado. Lo desarrolla el usuario yrpark sobre su propio repositorio de investigación (tactile_base) y combina una arquitectura de mezcla de expertos (MoE) con entrada táctil, de modo que el backbone principal es puramente visual y solo recibe información de contacto a través de un experto táctil dedicado.

La innovación central es la separación estricta entre percepción visual y táctil: el backbone vision-only de pi0.5 nunca ve las señales de tacto, y los tokens táctiles de AnyTouch2 llegan a la acción únicamente por el experto táctil, mezclados mediante enrutamiento denso (top_k=3) con los expertos de cámara superior y cámara de pinza. El modelo se ha afinado con datos DAgger durante 5000 pasos partiendo de un checkpoint vision-only previo, con un tokenizador táctil y un MoE inicializados desde cero.

Es relevante como ejemplo de investigación en políticas robóticas multimodales que integran tacto de forma controlada, y permite estudiar qué peso asigna el router a la modalidad táctil como medida del uso efectivo del tacto por parte de la política. La evaluación en simulador está pendiente según la model card, y el repositorio ocupa 9,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (vision-only backbone) con MoE de expertos por modalidad (top_k=3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con enrutamiento denso top_k=3) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (params, norm stats y train_state en `4999/`) |

## Arquitectura y entrenamiento

El modelo parte del backbone vision-only de pi0.5 y añade un sistema MoE v2 descrito en docs/moe.md del repositorio tactile_base (commits 1914d09 y 8f209b7). El backbone nunca recibe entrada táctil (`tactile_prefix=False`); los tokens táctiles de AnyTouch2 se procesan en un experto táctil independiente que se mezcla con los expertos de cámara superior y cámara de pinza mediante enrutamiento denso con top_k=3 y sin sense dropout. El router usa utilidad 0.01, solo 0.1 y balance 0 (commit 8f209b7), lo que permite interpretar el peso del router táctil como una medida del uso del tacto por parte de la política.

El entrenamiento se realizó mediante DAgger sobre el checkpoint vision-only `yrpark/pi05-vision-gear_assembly-dagger_sel-r1` en el paso 4999, durante 5000 pasos, con LR coseno de 2.5e-5 a 2.5e-6 (warmup 200), batch 64 y semilla 42. El tokenizador táctil y el MoE se inicializan desde cero. El repositorio incluye params, norm stats, train_state para reanudar, train_log.txt y un directorio contribution/ con los resultados de scripts/sense_contribution.py sobre fotogramas de entrenamiento.

## Capacidades

- Generación de acciones robóticas para ensamblaje de engranajes a partir de observaciones visuales (cámara superior y cámara de pinza).
- Integración de percepción táctil mediante AnyTouch2 a través de un experto MoE dedicado.
- Enrutamiento denso por modalidad (top_k=3) que mezcla expertos visuales y táctiles.
- Política entrenada con DAgger, orientada a corregir desviaciones del comportamiento del experto.
- Análisis de contribución de sentidos mediante scripts de sense_contribution sobre fotogramas de entrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Investigación en políticas VLA táctiles: el modelo sirve para estudiar cómo un router aprende a ponderar la modalidad táctil frente a la visual en una tarea de contacto físico, usando el peso del router como proxy del uso del tacto.
- Ensamblaje de precisión en simulación: adecuado para experimentos de inserción de engranajes donde la cámara de pinza y el tacto aportan información complementaria sobre el ajuste.
- Evaluación de arquitecturas MoE por modalidad: permite comparar el enrutamiento denso top_k=3 frente a alternativas con sense dropout en tareas que requieren contacto.
- Reproducción de experimentos DAgger: al incluir train_state y train_log.txt, facilita reanudar o extender el entrenamiento con nuevas rondas de corrección.
- Análisis de atribución de sentidos: los scripts de contribution/ permiten cuantificar qué fracción de la acción depende de cada cámara y del tacto.
- Base para transferencia a tareas de manipulación con contacto: el checkpoint vision-only de partida y el MoE táctil separado permiten sustituir el experto táctil por otro adaptado a una tarea distinta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 9,7 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; depende del tamaño real del backbone pi0.5 y de la cuantización, datos no publicados.
- Opciones de despliegue: no disponible; el modelo se distribuye como checkpoint de entrenamiento (params, norm stats, train_state) para el framework openpi, no como artefacto de inferencia empaquetado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_vision_gear_assembly_dagger_sel_touchmoe (ft5k) | no disponible | no disponible | Ensamblaje de engranajes con tacto (MoE) | other | Hugging Face (yrpark) |
| yrpark/pi05-vision-gear_assembly-dagger_sel-r1 | no disponible | no disponible | Ensamblaje de engranajes vision-only (DAgger) | other | Hugging Face (yrpark) |
| pi0.5 (modelo base) | no disponible | no disponible | Política VLA generalista | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La evaluación en simulador está pendiente, por lo que no hay evidencia publicada de éxito en la tarea.
- El modelo está especializado en una única tarea (ensamblaje de engranajes) y un único entorno; no es un modelo generalista.
- La licencia es "other": es necesario revisar los términos exactos antes de cualquier uso comercial.
- El backbone no recibe información táctil directamente; si el experto táctil o el router no aprenden una ponderación adecuada, el tacto puede quedar infrautilizado.
- El tokenizador táctil y el MoE se inicializaron desde cero, lo que puede implicar menor madurez que el backbone preentrenado.
- No se documentan idiomas, sesgos, tasas de alucinación ni límites de contexto; al ser una política de acción, los riesgos se refieren a comportamiento físico incorrecto más que a generación de texto.
- El repositorio incluye estado del optimizador y estadísticas de normalización, lo que exige gestionar correctamente estos artefactos para reproducir la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-gear_assembly-dagger_sel_touchmoe-ft5k
- Checkpoint de partida (vision-only DAgger): https://huggingface.co/yrpark/pi05-vision-gear_assembly-dagger_sel-r1
- Repositorio tactile_base (documentación MoE en docs/moe.md): https://github.com/YuriPark0123/tactile_base
