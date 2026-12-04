# Soumojit048/rss-bookpair-r12a

## Resumen

`rss-bookpair-r12a` es un repositorio de checkpoints de robótica publicado por el usuario Soumojit048 en Hugging Face, no un modelo de lenguaje general. Contiene fine-tunes del modelo `pi05_droid`, la variante de política visión-lenguaje-acción (VLA) de openpi entrenada sobre el dataset DROID, aplicada a un conjunto reducido de seis tareas de manipulación con objetos (bolsa de papel y libro) en distintos escenarios de recogida.

El repositorio forma parte de un experimento comparativo entre dos ramas de entrenamiento —denominadas `planner` y `steered`— que comparten tareas, celdas y número de episodios (12 por celda). Cada brazo se entrena con un tronco de learning rate constante y genera ramas de "cooldown" bifurcadas en el paso N y entrenadas hasta 1,2 N con decaimiento del LR a cero. El objetivo es comparar ambas ramas en el mismo punto N.

La relevancia es acotada y experimental: se trata de un artefacto de investigación privado, con 0 descargas y 0 likes en el momento de la consulta, cuyo interés reside en la receta de fine-tuning (VLM en LoRA, experto de acción completo, mezcla 90 % simulación / 10 % real) y en la metodología de comparación de brazos. No es un modelo para uso general ni para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (pi05_droid): VLM PaliGemma con variante LoRA (`gemma_2b_lora`) + experto de acción (`gemma_300m`) fully fine-tuned |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en precisión de entrenamiento, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (prompts de tarea en inglés) |
| Licencia | other |
| Formato de pesos | `params/` con pesos EMA (formato nativo de openpi, no safetensors/GGUF declarado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un modelo visión-lenguaje-acción compuesto por un VLM PaliGemma que procesa observaciones visuales e instrucciones en lenguaje natural, y un experto de acción que genera las acciones motoras. En esta configuración concreta, el VLM se entrena con LoRA (`gemma_2b_lora`) mientras que el experto de acción (`gemma_300m`) se ajusta completamente. El horizonte de acción es 15 pasos.

La receta de entrenamiento emplea una mezcla de 90 % simulación y 10 % datos reales de DROID, batch de 32, EMA de 0,999 y learning rate constante de 5e-5 en el tronco. Sobre ese tronco se generan ramas de cooldown: se bifurca en el paso N y se entrena hasta 1,2 N con el LR decaído a cero. El experimento compara dos brazos (`planner` y `steered`) con 12 episodios por celda en seis tareas. En el momento de la consulta solo está subido el checkpoint `P_cd4000_step4800` (brazo planner, tronco en 4000, final en 4800); el resto figura como "not yet".

## Capacidades

- Control robótico de manipulación: recogida de una bolsa de papel (`bag_pick`) y de un libro (`book_pick`).
- Manipulación compuesta: deslizar o empujar un libro hasta el borde de una caja o plataforma y agarrarlo (`book_box_1`, `book_box_2`, `book_platform_1`, `book_platform_2`).
- Seguimiento de instrucciones en lenguaje natural mediante prompts de tarea fijos en inglés.
- Percepción visual integrada a través del VLM PaliGemma.
- Generación de acciones con horizonte de 15 pasos.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje por imitación: comparar el efecto de episodios generados por planner frente a episodios guiados (steered) sobre el rendimiento en las mismas tareas, usando los checkpoints emparejados en el mismo paso N.
- Estudio de schedules de learning rate: analizar el impacto de ramas de cooldown (LR decaído a cero) frente al tronco de LR constante en políticas VLA.
- Evaluación de mezclas sim/real: reproducir la receta 90 % simulación / 10 % DROID real para medir transferencia al dominio real en tareas de pick-and-place.
- Benchmark de manipulación de objetos deformables y rígidos: usar las seis tareas (bolsa, libro, caja, plataforma) como suite controlada de evaluación en simulación.
- Fine-tuning sobre DROID: servir como punto de partida para adaptar `pi05_droid` a nuevas tareas de recogida con pocos episodios por celda.
- Reproducibilidad de experimentos: el repo incluye `norm_stats.json` y metadatos de checkpoint para replicar exactamente las condiciones de entrenamiento y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 21,5 GB, lo que da una cota superior del tamaño de los artefactos almacenados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (`policy_config.create_trained_policy`), con la configuración `pi05_droid` y las variantes `paligemma_variant="gemma_2b_lora"` y `action_expert_variant="gemma_300m"`. El script estándar `serve_policy.py --policy.config=pi05_droid` no funciona tal cual porque el árbol de parámetros no coincide sin la variante LoRA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rss-bookpair-r12a` (este repo) | no disponible | no disponible | Manipulación robótica (6 tareas) | other | Público en HF, 0 descargas |
| `pi05_droid` (openpi base) | no disponible | no disponible | Política VLA general sobre DROID | no disponible | Público en openpi |
| `pi0` (openpi) | no disponible | no disponible | Política VLA general | no disponible | Público en openpi |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: es un conjunto de checkpoints de un experimento de investigación, no un modelo listo para producción.
- Solo un checkpoint subido: de los diez previstos, únicamente `P_cd4000_step4800` está disponible; el resto figura como "not yet", lo que impide completar la comparación entre brazos.
- Dominio muy restringido: seis tareas concretas de manipulación con prompts fijos en inglés; no generaliza a otras instrucciones ni objetos.
- Dependencia de openpi: requiere la configuración `pi05_droid` con variantes LoRA; el script de servicio estándar falla sin los ajustes indicados.
- Licencia "other": no se especifican términos de uso comercial; debe consultarse la licencia del modelo base `pi05_droid` y de DROID antes de cualquier uso.
- Idiomas: prompts de tarea únicamente en inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; en robótica, el riesgo principal es la ejecución de acciones incorrectas fuera de las condiciones de entrenamiento.
- Sin métricas publicadas: no hay benchmarks ni tasas de éxito reportadas, por lo que no es posible evaluar su rendimiento sin ejecutar las evaluaciones de simulación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soumojit048/rss-bookpair-r12a
- openpi (framework): https://github.com/Physical-Intelligence/openpi
- Dataset DROID: https://droid-dataset.github.io/
