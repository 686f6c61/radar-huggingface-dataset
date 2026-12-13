# xiangxin0923/pi05_lora_tacfield_realworld_replayed_task820_nostate

## Resumen

Este repositorio contiene un checkpoint de ajuste fino mediante LoRA del modelo pi05 (π0.5) de Physical Intelligence, adaptado a una tarea concreta de manipulación robótica: recogida y colocación (pick and place) en un entorno simulado con un campo táctil de 4x4. El autor del artefacto es el usuario de Hugging Face xiangxin0923, y el modelo se distribuye como pesos de política (policy) para el ecosistema openpi, la librería de referencia de Physical Intelligence para modelos de visión-lenguaje-acción (VLA).

El modelo resuelve un problema muy específico: generar acciones de robot (trayectorias de efector final) a partir de observaciones visuales y, presumiblemente, señales táctiles, sin depender de un vector de estado discreto del robot (de ahí el sufijo `nostate` y el campo `discrete_state_input=False`). No es un modelo de propósito general ni un LLM conversacional: es una política entrenada sobre un dataset concreto (`xiangxin0923/taco_pick_and_place_sim_replay_4x4`) y pensada para ser servida con el script `server.sh` del repositorio T2-VLA.

Su relevancia es acotada pero técnica: sirve como ejemplo reproducible de cómo se ajusta un VLA de última generación (pi05) a una tarea nueva con LoRA, se empaqueta con sus estadísticas de normalización y se sirve mediante la infraestructura openpi. El tamaño del repositorio (20,7 GB) sugiere que incluye los pesos completos del modelo base más los adaptadores LoRA, no solo los adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en pi05 (π0.5) de Physical Intelligence; ajuste fino con LoRA |
| Parametros totales | no disponible (el repo pesa 20,7 GB, compatible con un modelo base de varios miles de millones de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la entrada es visual y tactil, no textual conversacional) |
| Licencia | no disponible |
| Formato de pesos | no disponible de forma explícita; checkpoint en formato openpi (JAX/Flax, presumiblemente Orbax) |
| Entrada de estado discreto | `False` (`discrete_state_input=False`) |
| Checkpoint | `29999` (paso 29.999 del entrenamiento) |
| Dataset de entrenamiento | `xiangxin0923/taco_pick_and_place_sim_replay_4x4` |
| Libreria | openpi |

## Arquitectura y entrenamiento

El modelo parte de pi05 (π0.5), un VLA de Physical Intelligence que combina un codificador visual, un modelo de lenguaje preentrenado y un cabezal de acciones (action expert) que emite trayectorias de efector final en forma de chunks de acciones. Sobre esta base se aplica un ajuste fino con LoRA (Low-Rank Adaptation), lo que congela los pesos originales e introduce matrices de bajo rango entrenables; esto reduce drásticamente el coste de adaptación y permite conservar las capacidades generales del modelo base mientras se especializa en la tarea objetivo.

El entrenamiento se realiza sobre el dataset `taco_pick_and_place_sim_replay_4x4`, un conjunto de demostraciones de pick and place en simulación con un campo táctil de 4x4, y presumiblemente con repetición (replay) de episodios. El checkpoint publicado corresponde al paso 29.999, e incluye las estadísticas de normalización (`norm_stats.json`) necesarias para desnormalizar las acciones en inferencia. Un detalle relevante es `discrete_state_input=False`: la política no recibe un vector de estado discreto del robot, de modo que debe inferir la configuración a partir de las observaciones (imágenes y, por el nombre del artefacto, señal táctil). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de manipulación (pick and place) a partir de observaciones visuales.
- Procesamiento de señal táctil procedente de un campo de sensores 4x4 (implícito en el nombre `tacfield`).
- Control de política sin vector de estado discreto explícito (`nostate`), lo que simplifica la interfaz de observación.
- Ejecución de una tarea única y especializada; no es un modelo generalista.
- Servido mediante la infraestructura openpi (`server.sh`) para integración con un cliente de robot.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni multilingüismo.

## Casos de uso

- Investigación en manipulación táctil: el modelo permite reproducir experimentos de pick and place con realimentación táctil 4x4 en simulación, sirviendo de línea base para comparar estrategias de fusión viso-táctil.
- Ajuste fino de VLAs con LoRA: el artefacto es un ejemplo completo de cómo adaptar pi05 a una tarea nueva conservando el checkpoint base y publicando las estadísticas de normalización, útil como plantilla para otros equipos.
- Evaluación de políticas sin estado: al no requerir vector de estado discreto, el modelo es adecuado para entornos donde la propiocepción es ruidosa o no está disponible y debe inferirse de la percepción.
- Despliegue en pipelines openpi: puede servirse con `server.sh` y conectarse a un cliente de robot para pruebas de extremo a extremo en laboratorio.
- Reproducción de resultados: el checkpoint en el paso 29.999 y el dataset asociado permiten replicar el entrenamiento y verificar métricas de éxito en la tarea.
- Docencia y formación: sirve como caso práctico de ciclo completo (dataset, LoRA, normalización, servido) en cursos de robótica aprendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 20,7 GB, por lo que la inferencia en precisión completa requiere al menos una GPU con 24-40 GB de memoria, dependiendo del modelo base y del framework.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del artefacto, se requiere una GPU de datacenter (A100 40/80 GB, H100) o una consumer de gama alta con suficiente VRAM (RTX 4090 24 GB) si se aplica cuantización o se sirve solo el adaptador.
- ¿Cabe en consumer GPU? No confirmado; probablemente solo con cuantización o cargando únicamente los adaptadores LoRA sobre una base ya cuantizada.
- Opciones de despliegue: openpi (`server.sh`), con cliente de robot compatible; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_lora_tacfield_realworld_replayed_task820_nostate (este) | no disponible | no disponible | Pick and place simulado con tacto 4x4 | no disponible | Hugging Face (0 descargas) |
| pi05 base (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible | Pesos no publicados abiertamente (consultar) |
| OpenVLA | ~7B | no disponible | VLA generalista | Licencia abierta (consultar) | Hugging Face |
| RT-2 / RT-X | no disponible | no disponible | VLA generalista | no disponible | No público |

La comparación directa es limitada: este artefacto es una especialización de pi05 para una tarea concreta, no un modelo generalista, por lo que las métricas de tareas distintas no son trasladables.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea (pick and place en simulación con campo táctil 4x4); no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Sin vector de estado: al usar `discrete_state_input=False`, el modelo depende por completo de la percepción para inferir la configuración del robot; errores de percepción se propagan directamente a las acciones.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Procedencia y validación: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente ni de métricas de éxito publicadas.
- Riesgo de sobreajuste al dataset: al ser un ajuste LoRA sobre un dataset concreto, es probable que el rendimiento caiga fuera de la distribución de entrenamiento (por ejemplo, cambios de iluminación, textura o posición inicial).
- Simulación frente a realidad: el nombre indica `sim_replay`; no hay garantía de transferencia al mundo real (sim-to-real gap), especialmente en la señal táctil.
- Sin documentación de sesgos, alucinación o multilingüismo: no aplica en el sentido conversacional, pero tampoco se documenta el comportamiento ante entradas anómalas.
- Repositorio de gran tamaño (20,7 GB): la descarga y el almacenamiento pueden ser costosos para equipos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiangxin0923/pi05_lora_tacfield_realworld_replayed_task820_nostate
- Dataset asociado: https://huggingface.co/datasets/xiangxin0923/taco_pick_and_place_sim_replay_4x4
- Librería openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Repositorio T2-VLA (referenciado en la model card): no disponible como enlace directo en la información proporcionada
