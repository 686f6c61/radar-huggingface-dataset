# yrpark/pi05-vision-empty_can_selection-dagger_touchmoe-ft5k

## Resumen

pi05_vision_empty_can_selection_dagger_touchmoe (ft5k) es un modelo de política robótica (visión-lenguaje-acción) desarrollado por el usuario yrpark, derivado del modelo base pi0.5 de Physical Intelligence. El modelo está especializado en una tarea concreta de manipulación robótica: la selección de latas vacías ("empty can selection"), entrenado con datos de DAgger y una arquitectura de mezcla de expertos (MoE) que incorpora información táctil.

La innovación principal reside en la separación estricta entre visión y tacto: el backbone es el modelo pi0.5 vision-only, que nunca ve las señales táctiles, mientras que los tokens táctiles de AnyTouch2 llegan a la acción únicamente a través de un experto táctil dedicado, mezclado mediante enrutamiento denso (top_k=3) con los expertos de cámara superior y cámara del gripper. De este modo, el peso del router para el experto táctil refleja directamente el uso que la política hace del tacto.

El modelo se publica con pesos en formato de parámetros (params), estadísticas de normalización y estado de entrenamiento para reanudación, con un tamaño de repositorio de 9,7 GB. La evaluación en simulador está pendiente según la model card, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (pi0.5 vision-only) con mezcla de expertos (MoE) para fusión táctil |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con enrutamiento denso top_k=3) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | params (formato propio de openpi), norm stats en assets, train_state para reanudacion |

## Arquitectura y entrenamiento

El modelo parte del backbone pi0.5 en su variante vision-only, que procesa las imágenes de la cámara superior y de la cámara del gripper. Sobre esta base se añade un sistema MoE v2 (documentado en docs/moe.md del repositorio tactile_base, commits 1914d09 y 8f209b7) en el que los tokens táctiles de AnyTouch2 se incorporan exclusivamente a través de un experto táctil. El enrutamiento es denso con top_k=3, sin sense dropout, y mezcla los expertos de cámara superior, cámara del gripper y tacto. Los hiperparámetros del router son utility 0.01, solo 0.1 y balance 0 (commit 8f209b7).

El entrenamiento parte del modelo vision-only de DAgger yrpark/pi05-vision-empty_can_selection-dagger-r2 en el paso 4999, y se ejecuta durante 5000 pasos con LR coseno de 2.5e-5 a 2.5e-6 (warmup de 200 pasos), batch de 64 y semilla 42. El tokenizador táctil y el MoE se inicializan desde cero. Los datos de entrenamiento son datos de DAgger. El repositorio incluye train_log.txt y un directorio contribution/ con los resultados de scripts/sense_contribution.py sobre los fotogramas de entrenamiento.

## Capacidades

- Control robótico de manipulación para la tarea de selección de latas vacías.
- Fusión multimodal de visión (cámara superior y cámara del gripper) y tacto (tokens AnyTouch2) para la generación de acciones.
- Enrutamiento MoE que permite interpretar el uso del tacto a través del peso del router del experto táctil.
- Entrenamiento con DAgger, lo que aporta correcciones humanas sobre las trayectorias del modelo.
- No se dispone de información sobre tool calling, agentes multi-paso, capacidades multilingües ni otras capacidades generales, al tratarse de un modelo de política robótica especializado.

## Casos de uso

- Selección de latas vacías en entornos de laboratorio: el modelo está entrenado específicamente para esta tarea y puede ejecutar la política de manipulación sobre las cámaras superior y del gripper, usando el tacto para confirmar el agarre.
- Investigación en fusión táctil-visual: el diseño de "touch only through the MoE" permite analizar cuánto peso asigna la política al tacto mediante el router, útil para estudiar el papel de la modalidad táctil en manipulación.
- Reentrenamiento y ajuste fino: al incluir train_state con el optimizador, el modelo sirve como punto de partida para reanudar el entrenamiento o afinar sobre nuevos datos de DAgger.
- Reproducción de experimentos MoE: los scripts de contribución por sentido permiten auditar qué expertos se activan en los fotogramas de entrenamiento, útil para validación de arquitecturas MoE en robótica.
- Base para comparativas de arquitecturas de fusión: al derivar del modelo vision-only de DAgger r2, permite comparar el rendimiento de la política con y sin tacto en la misma tarea.
- Prototipado en pipelines openpi: al seguir el formato openpi, puede integrarse en flujos de evaluación y despliegue de políticas pi0.5 dentro de ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente ("Simulator evaluation: pending").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 9,7 GB, lo que da una cota inferior aproximada del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el modelo sigue el formato openpi, pero no se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Tacto | Enrutamiento | Licencia | Estado de evaluacion |
|---|---|---|---|---|---|
| pi05_vision_empty_can_selection_dagger_touchmoe (ft5k) | pi0.5 vision-only + DAgger r2 | Si, via experto MoE | Denso top_k=3 | other | Pendiente |
| yrpark/pi05-vision-empty_can_selection-dagger-r2 | pi0.5 vision-only | No | No aplica | no disponible | no disponible |
| pi0.5 (base de Physical Intelligence) | Modelo vision-lenguaje-accion | No especificado | No especificado | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado únicamente para la tarea de selección de latas vacías, no es un modelo de propósito general.
- Evaluación pendiente: no hay resultados de simulador ni de robot real publicados, por lo que su rendimiento real es desconocido.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial; no se especifican restricciones concretas en la información disponible.
- Dependencia de hardware específico: requiere las cámaras superior y del gripper y un sensor táctil compatible con AnyTouch2 para funcionar según el diseño previsto.
- Riesgo de sobreajuste a los datos de DAgger y a la configuración del laboratorio de origen.
- Sin información sobre sesgos, alucinación o cobertura idiomática, dado que no es un modelo de lenguaje general.
- El tokenizador táctil y el MoE se inicializaron desde cero, lo que puede implicar un entrenamiento táctil menos maduro que el backbone visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-empty_can_selection-dagger_touchmoe-ft5k
- Modelo base DAgger r2: https://huggingface.co/yrpark/pi05-vision-empty_can_selection-dagger-r2
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
