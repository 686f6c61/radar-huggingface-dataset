# yrpark/openvtla-empty_can_selection-dagger_sense_nodrop_dense-ft5k

## Resumen

`openvtla-empty_can_selection-dagger_sense_nodrop_dense` es un modelo de política visomotora (vision-language-action, VLA) desarrollado por el usuario yrpark y publicado en Hugging Face. Se enmarca en el ecosistema openpi / pi0.5 y en el proyecto de investigación `tactile_base`, y está especializado en la tarea concreta de selección de una lata vacía ("empty can selection") a partir de entradas multimodales que combinan cámara superior, cámara de pinza y señal táctil.

La arquitectura es un transformer con mezcla de expertos (MoE) por modalidad sensorial: tres expertos (cámara superior, cámara de pinza y tacto) combinados mediante un enrutador con softmax y enrutamiento denso con top_k=3, de modo que la acción final integra siempre las tres fuentes ponderadas. El modelo se ha afinado con datos recogidos mediante DAgger (Dataset Aggregation) y sin dropout sensorial, partiendo de un checkpoint previo con enrutamiento top-2 y entrenando 5000 pasos adicionales con una tasa de aprendizaje cosenoidal.

El repositorio ocupa 9,7 GB y contiene los pesos, las estadísticas de normalización, el estado del optimizador y los registros de entrenamiento. No se han publicado resultados de evaluación en simulador (figuran como pendientes), por lo que la ficha se limita a lo que declara el autor y a inferencias prudentes a partir de los tags y la estructura del repo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) por modalidad sensorial; enrutamiento denso top_k=3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (todos los expertos participan en la acción por enrutamiento denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | no disponible (repo de 9,7 GB con `4999/` que incluye params, norm stats y train_state) |

## Arquitectura y entrenamiento

El modelo sigue la familia pi0.5 / openpi con una variante MoE específica: en lugar de un único tronco compartido, dispone de tres expertos asociados a tres sentidos (cámara superior, cámara de pinza y tacto). El enrutador calcula un softmax sobre los tres expertos y, con top_k=3, la acción se compone como combinación ponderada de las salidas de los tres, lo que el autor denomina enrutamiento denso. No hay dropout sensorial durante el entrenamiento, de modo que el modelo aprende a integrar siempre las tres modalidades en lugar de tolerar su ausencia.

El entrenamiento parte del checkpoint top-2 `yrpark/openvtla-empty_can_selection-dagger_sense_nodrop-ftbest` (su paso 4999) y continúa 5000 pasos más con top_k=3, una tasa de aprendizaje cosenoidal de 2,5e-5 a 2,5e-6 y 200 pasos de calentamiento, manteniendo los mismos datos y pesos de pérdida. Los datos proceden de DAgger sobre la tarea de selección de lata vacía. El repositorio incluye el estado del optimizador (`train_state`), las estadísticas de normalización y un directorio `contribution/` con el resultado de `scripts/sense_contribution.py` sobre los fotogramas de entrenamiento, que permite analizar cuánto aporta cada sentido.

## Capacidades

- Generación de acciones motoras para manipulación robótica a partir de observaciones visuales y táctiles (política visomotora, no un modelo de lenguaje conversacional).
- Fusión multimodal de tres sentidos: cámara superior, cámara de pinza y sensor táctil, con ponderación aprendida por el enrutador.
- Ejecución de la tarea específica de selección de lata vacía en un entorno de manipulación.
- Aprendizaje por imitación con DAgger, lo que implica robustez frente a estados de error recogidos durante el entrenamiento interactivo.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje de propósito general).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: enrutamiento denso por sentido y análisis de contribución sensorial incluido en el repo.

## Casos de uso

- Selección de piezas en línea de clasificación: el modelo puede gobernar un brazo robótico que debe identificar y recoger una lata vacía entre otras piezas, usando la cámara superior para localizarla y la cámara de pinza para el ajuste fino previo al agarre.
- Manipulación con realimentación táctil: en tareas donde el contacto importa (objetos ligeros o deformables), el experto táctil permite ajustar la fuerza de agarre más allá de lo que la visión puede resolver.
- Investigación en fusión sensorial: el directorio `contribution/` y el diseño MoE por sentido permiten estudiar cuantitativamente qué modalidad aporta más a la acción, útil para ablaciones académicas.
- Recolección de datos con DAgger: el modelo puede desplegarse como política inicial en un bucle de DAgger para que un operador corrija y amplíe el conjunto de datos de la tarea.
- Prototipado en robótica de laboratorio: al ser un checkpoint de investigación con estado del optimizador incluido, sirve para reanudar el entrenamiento con nuevos datos o nuevas modalidades.
- Benchmark interno de políticas VLA: sirve como referencia base para comparar variantes de enrutamiento (top-2 frente a top-3) sobre la misma tarea y los mismos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación en simulador está pendiente ("Simulator evaluation: pending"), por lo que no hay métricas de éxito, MMLU, HumanEval ni equivalentes para esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 9,7 GB e incluye pesos y estado del optimizador, por lo que el peso de los parámetros es inferior a esa cifra.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; depende del número de parámetros, que el autor no declara.
- Opciones de despliegue: el ecosistema de referencia es openpi (repositorio `YuriPark0123/tactile_base`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de política robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enrutamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla-empty_can_selection-dagger_sense_nodrop_dense (este) | no disponible | no disponible | MoE denso top_k=3 por sentido | other | Hugging Face, 0 descargas |
| yrpark/openvtla-empty_can_selection-dagger_sense_nodrop-ftbest | no disponible | no disponible | MoE top-2 por sentido | other | Hugging Face (checkpoint base) |
| Otras políticas VLA de openpi / pi0.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas variantes; la única diferencia documentada es el número de expertos activos en el enrutamiento (top-2 frente a top-3) y el número de pasos de afinado.

## Limitaciones y advertencias

- La licencia es "other": no se especifican los términos exactos, por lo que el uso comercial requiere consultar al autor antes de cualquier despliegue en producción.
- Es un modelo de política específico para una única tarea (selección de lata vacía) y un entorno concreto; no generaliza a otras tareas de manipulación sin reentrenamiento.
- No hay evaluación en simulador ni en robot real publicada; el rendimiento real es desconocido.
- El enrutamiento denso top_k=3 obliga a que las tres modalidades estén disponibles en inferencia; si falta un sensor, el comportamiento no está validado (no se entrenó con dropout sensorial).
- Riesgo de sobreajuste al conjunto de datos DAgger de la tarea, con posibles fallos ante objetos, iluminación o posiciones no vistas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües.
- Sesgos conocidos: no documentados; en robótica, los sesgos provienen de la distribución de demostraciones y del entorno de recogida de datos.
- El repositorio incluye el estado del optimizador, lo que infla el tamaño y no es necesario para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_sense_nodrop_dense-ft5k
- Checkpoint base (top-2): https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_sense_nodrop-ftbest
- Repositorio de referencia: https://github.com/YuriPark0123/tactile_base (documentación MoE en `docs/moe.md`, commit e7ef530)
