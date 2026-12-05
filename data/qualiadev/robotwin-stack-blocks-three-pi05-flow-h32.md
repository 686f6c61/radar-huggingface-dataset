# qualiadev/robotwin-stack-blocks-three-pi05-flow-h32

## Resumen

qualiadev/robotwin-stack-blocks-three-pi05-flow-h32 es un ajuste fino (fine-tune) del modelo vision-lenguaje-accion pi0.5 (pi05), desarrollado por el usuario qualiadev sobre la base lerobot/pi05_base. El modelo esta especializado en una unica tarea de manipulacion robotica: apilar tres bloques (rojo abajo, verde en medio, azul arriba) en el simulador RoboTwin 2.0, con el embodiment aloha-agilex y control de posicion articular. Se distribuye a traves de la libreria openpi en formato safetensors, con un repositorio de 118 GB.

El modelo parte de la arquitectura pi0.5, un transformer vision-lenguaje-accion que combina un codificador visual multi-camara con un modelo de lenguaje y un cabezal de acciones entrenado mediante flow matching. En este caso se ha realizado un ajuste "flow-only" sobre 50 demostraciones expertas del dataset qualiadev/robotwin2-stack-blocks-three-clean50-subtasks, generando acciones delta en espacio articular. El checkpoint final corresponde al paso 9999.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de evaluacion para investigacion en politicas roboticas dentro de RoboTwin. Resulta util como referencia reproducible para comparar estrategias de investigacion (q-research) en una tarea concreta de apilamiento, pero no esta pensado para uso en robots reales ni para tareas fuera de la simulacion descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion pi0.5 (flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en pi0.5, una politica vision-lenguaje-accion que procesa imagenes de tres camaras (base_0_rgb, left_wrist_0_rgb y right_wrist_0_rgb) junto con un prompt en lenguaje natural para generar acciones. En este ajuste se emplea una variante "flow-only", es decir, el cabezal de acciones se entrena exclusivamente mediante flow matching, sin componentes adicionales. Las acciones se representan como deltas en espacio articular para el robot aloha_agilex, lo que implica control de posicion de las articulaciones en lugar de comandos cartesianos.

El entrenamiento se realizo sobre 50 demostraciones expertas del dataset qualiadev/robotwin2-stack-blocks-three-clean50-subtasks, en escenas limpias (sin aleatorizacion) del simulador RoboTwin 2.0. El dataset incluye 19 prompts distintos asociados a subtareas, con entre 453 y 2.330 frames por prompt. El checkpoint final es el paso 9999. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas en espacio articular para el embodiment aloha_agilex, condicionadas a imagenes de tres camaras y a un prompt textual.
- Ejecucion de la tarea de apilamiento de tres bloques (rojo, verde, azul) en el simulador RoboTwin 2.0.
- Aceptacion de un conjunto cerrado de 19 prompts predefinidos; el servidor rechaza cualquier otro prompt.
- Procesamiento multimodal: entrada visual multi-camara (base y dos munecas) mas instruccion en lenguaje natural.
- No soporta tool calling, function calling ni razonamiento multi-paso general.
- No dispone de capacidades multilingues declaradas; los prompts estan en ingles.
- No incluye modo de pensamiento (thinking), vision general, audio ni otras capacidades especiales fuera de la politica de control.

## Casos de uso

- Evaluacion de politicas en RoboTwin 2.0: sirve como referencia reproducible para comparar el rendimiento de otras politicas de investigacion en la tarea stack_blocks_three bajo la configuracion demo_clean.
- Reproduccion de experimentos: permite replicar el ajuste fino de pi0.5 sobre 50 demostraciones y verificar resultados en el simulador con el embodiment aloha_agilex.
- Estudio de flow matching en robotica: al ser un ajuste "flow-only", facilita analizar el comportamiento del cabezal de acciones basado en flow matching frente a alternativas.
- Analisis de prompts en tareas de manipulacion: los 19 prompts documentados permiten estudiar como distintas formulaciones linguisticas de la misma tarea afectan a la politica entrenada.
- Benchmarking interno de infraestructura de simulacion: util para medir latencia y throughput de inferencia con openpi en un caso controlado de una sola tarea.
- Docencia e investigacion en VLA: como ejemplo acotado de fine-tune de un modelo vision-lenguaje-accion sobre un dataset pequeno y bien delimitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 118 GB, lo que sugiere pesos de gran tamano, pero no se detalla el desglose por fichero ni la precision.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio hace improbable su ejecucion en GPUs de consumo sin cuantizacion, pero no se confirma.
- Opciones de despliegue: libreria openpi (servidor de inferencia con validacion estricta de prompts). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-stack-blocks-three-pi05-flow-h32 | no disponible | no disponible | Apilamiento de 3 bloques en RoboTwin 2.0 | other | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | Politica VLA general (base) | no disponible | Hugging Face |
| Otros fine-tunes de pi0.5 para RoboTwin | no disponible | no disponible | Tareas de manipulacion en simulacion | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo simulacion: entrenado y evaluado exclusivamente en RoboTwin 2.0; no se ha probado en ningun robot real y el autor advierte explicitamente de no desplegarlo en hardware.
- Una unica tarea: especializado en stack_blocks_three; no generaliza a otras tareas de manipulacion.
- Dataset limitado: 50 demostraciones en escenas limpias, sin aleatorizacion; probable baja robustez ante variaciones visuales o de posicion.
- Prompts cerrados: el servidor rechaza cualquier prompt distinto de los 19 documentados, lo que restringe su uso a esas formulaciones exactas.
- Licencia "other": no se especifican los terminos de uso comercial; es necesario consultar las condiciones del autor y del modelo base antes de cualquier uso productivo.
- Riesgo de alucinacion y sesgos: no documentado, pero al ser una politica de control, los fallos se manifiestan como acciones incorrectas o inestables en la simulacion.
- Idiomas: prompts en ingles unicamente; no se declaran capacidades multilingues.
- Repositorio de gran tamano (118 GB): requiere infraestructura de almacenamiento y transferencia considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robotwin-stack-blocks-three-pi05-flow-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robotwin2-stack-blocks-three-clean50-subtasks
- Libreria openpi: no disponible en la informacion proporcionada
- Simulador RoboTwin 2.0: no disponible en la informacion proporcionada
