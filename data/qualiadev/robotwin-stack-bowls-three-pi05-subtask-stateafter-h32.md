# qualiadev/robotwin-stack-bowls-three-pi05-subtask-stateafter-h32

## Resumen

El modelo `qualiadev/robotwin-stack-bowls-three-pi05-subtask-stateafter-h32` es un fine-tune experimental del modelo base `lerobot/pi05_base`, un modelo vision-language-action (VLA) de tipo pi0.5. Lo desarrolla el usuario qualiadev y está diseñado exclusivamente para evaluar políticas de investigación (q-research) en el simulador RoboTwin 2.0, en la tarea concreta `stack_bowls_three` con el embodiment aloha-agilex. La variante "stateafter" es jerárquica: primero genera la subtarea de etapa experta a partir de las imágenes y la instrucción de tarea, sin estado del robot, y después produce acciones incorporando el estado.

El modelo se ha afinado sobre 50 demostraciones expertas del dataset `qualiadev/robotwin2-stack-bowls-three-clean50-subtasks`, en escenas limpias (sin aleatorización), y emplea acciones delta en espacio de articulaciones con control de posición articular. El checkpoint final corresponde al paso 9999. Su relevancia es acotada: sirve como referencia reproducible para comparar políticas en un benchmark de manipulación simulado, no como modelo de propósito general.

Se trata de un artefacto de investigación con licencia "other", sin métricas de benchmarks publicadas en la información disponible más allá de su uso previsto en el simulador. El repositorio ocupa 122,8 GB, lo que refleja el tamaño del modelo base pi0.5 y de los pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) jerárquico basado en pi0.5 (pi05), fine-tune del modelo base lerobot/pi05_base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés) |
| Licencia | other |
| Formato de pesos | safetensors |
| Librería | openpi |
| Embodiment | aloha_agilex (cámaras head, left_wrist y right_wrist) |
| Acciones | delta en espacio de articulaciones (joint-space), control de posición |
| Checkpoint | paso 9999 |
| Tamaño del repositorio | 122,8 GB |
| Dataset de entrenamiento | qualiadev/robotwin2-stack-bowls-three-clean50-subtasks (50 demostraciones, escenas limpias) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA de tipo pi0.5, y se afina mediante fine-tuning supervisado sobre 50 demostraciones expertas de la tarea `stack_bowls_three` en RoboTwin 2.0, con el embodiment aloha-agilex y tres cámaras (head y dos muñecas). La variante es jerárquica y "state after subtask": en una primera etapa genera la subtarea de etapa experta a partir de las imágenes y la instrucción de tarea, sin el estado del robot; en una segunda etapa produce las acciones incorporando el estado. Las acciones son deltas en espacio de articulaciones.

El entrenamiento se realizó sobre escenas limpias (demo_clean), sin aleatorización de apariencia ni de posiciones, y el checkpoint final es el paso 9999. No se dispone de información sobre número de tokens, composición detallada del dataset ni uso de RLHF/DPO. El modelo se condiciona a un conjunto cerrado de prompts exactos (20 prompts documentados en la model card, uno por episodio o par de episodios); el servidor rechaza cualquier otro prompt.

## Capacidades

- Generación de acciones de manipulación robótica en espacio de articulaciones para el embodiment aloha-agilex.
- Comprensión de instrucciones de tarea en inglés para la tarea de apilar tres cuencos (`stack_bowls_three`).
- Razonamiento jerárquico en dos etapas: inferencia de la subtarea experta a partir de imágenes e instrucción, y generación de acciones con el estado del robot.
- Procesamiento de tres vistas de cámara simultáneas (head, muñeca izquierda, muñeca derecha).
- Condicionamiento cerrado a 20 prompts predefinidos; no admite instrucciones libres.
- No dispone de tool calling, function calling, capacidades de agente multi-paso generales ni capacidades multilingües documentadas.
- No dispone de visión general, audio ni modo de razonamiento textual.

## Casos de uso

- Evaluación de políticas de investigación en RoboTwin 2.0: el modelo sirve como referencia fija para comparar políticas q-research en la tarea `stack_bowls_three`, ejecutando el checkpoint en el simulador con el embodiment aloha-agilex.
- Reproducción de experimentos de apilamiento de cuencos: permite replicar el resultado del paso 9999 sobre las 50 demostraciones limpias y medir la tasa de éxito en el entorno simulado.
- Estudio de arquitecturas jerárquicas VLA: al separar la generación de subtarea (sin estado) de la generación de acciones (con estado), facilita analizar el efecto de la información de estado en el rendimiento.
- Benchmarking de control en espacio de articulaciones: útil para comparar políticas que emiten deltas articulares frente a otras representaciones de acción en el mismo simulador.
- Análisis de sensibilidad a prompts: al estar condicionado a 20 prompts exactos, permite estudiar cómo varía el comportamiento entre instrucciones equivalentes de la misma tarea.
- Validación de pipelines openpi: sirve para probar la integración de la librería openpi con checkpoints pi05 y el servidor de inferencia asociado.
- Docencia e investigación en manipulación simulada: como ejemplo acotado y reproducible de fine-tuning VLA sobre pocas demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (122,8 GB) sugiere pesos de gran tamaño, pero no se especifica la huella en memoria.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: librería openpi y servidor de inferencia propio del modelo (rechaza prompts fuera del conjunto permitido); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Entorno de ejecución: simulador RoboTwin 2.0 con embodiment aloha-agilex y tres cámaras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualiadev/robotwin-stack-bowls-three-pi05-subtask-stateafter-h32 | no disponible | no disponible | stack_bowls_three en RoboTwin 2.0 (simulación) | other | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA base pi0.5, propósito general | no disponible | Hugging Face |
| Otras variantes qualiadev de pi05 sobre RoboTwin | no disponible | no disponible | tareas RoboTwin 2.0 | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: entrenado y evaluado únicamente en el simulador RoboTwin 2.0; no debe desplegarse en hardware real.
- Una sola tarea: especializado en `stack_bowls_three`; no generaliza a otras tareas de manipulación.
- Escenas limpias: entrenado sobre 50 demostraciones sin aleatorización; el rendimiento en escenas con variaciones no está validado.
- Prompts cerrados: solo acepta los 20 prompts documentados; el servidor rechaza cualquier otra instrucción.
- Riesgo de sobreajuste: 50 demostraciones y un checkpoint de paso 9999 en un modelo grande implican riesgo de memorización del dataset.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso, incluido el comercial.
- Idiomas: las instrucciones están en inglés y no se documentan capacidades multilingües.
- Sin benchmarks publicados: no hay métricas de éxito, latencia ni robustez disponibles para evaluar su calidad.
- Riesgo de alucinación en la generación de subtareas: la primera etapa infiere la subtarea a partir de imágenes sin estado del robot, lo que puede producir subtareas inconsistentes en escenas fuera de distribución.
- Tamaño del repositorio elevado (122,8 GB): requiere almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robotwin-stack-bowls-three-pi05-subtask-stateafter-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robotwin2-stack-bowls-three-clean50-subtasks
- Librería openpi: no disponible en la información proporcionada
- Simulador RoboTwin 2.0: no disponible en la información proporcionada
