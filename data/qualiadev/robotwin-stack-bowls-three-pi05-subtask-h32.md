# qualiadev/robotwin-stack-bowls-three-pi05-subtask-h32

## Resumen

robotwin-stack-bowls-three-pi05-subtask-h32 es un ajuste fino (fine-tune) del modelo vision-language-action pi0.5 de Physical Intelligence, publicado por el usuario qualiadev sobre el checkpoint base lerobot/pi05_base. El modelo está especializado en una única tarea del simulador RoboTwin 2.0: apilar tres cuencos (stack_bowls_three) con el embodiment aloha-agilex, controlando las articulaciones en espacio de posiciones con acciones delta. Se trata de un modelo jerárquico que primero genera la subtarea de la etapa experta y después emite las acciones motoras correspondientes.

El interés de esta ficha es fundamentalmente metodológico: sirve como referencia para investigaciones de políticas robóticas (q-research) que necesitan un baseline reproducible dentro de RoboTwin 2.0. El repositorio ocupa 122,8 GB y contiene el checkpoint final del paso 9999, entrenado con 50 demostraciones expertas en escenas limpias (demo_clean) y sin aleatorización.

No es un modelo de propósito general ni está pensado para robótica real: la propia model card restringe su uso a evaluación en simulación y advierte explícitamente de que no debe desplegarse en hardware. Su valor, por tanto, es acotado y experimental, no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) jerárquica derivada de pi0.5; genera primero la subtarea experta y después las acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (las instrucciones de la model card están en inglés) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (librería openpi) |
| Tarea | stack_bowls_three en RoboTwin 2.0 |
| Embodiment | aloha_agilex (dos brazos, cámaras head + dos wrist) |
| Espacio de acción | posiciones articulares con acciones delta (joint-space) |
| Checkpoint | paso 9999 (final) |
| Datos de entrenamiento | 50 demostraciones expertas, escenas clean, dataset qualiadev/robotwin2-stack-bowls-three-clean50-subtasks |
| Tamaño del repositorio | 122,8 GB |

## Arquitectura y entrenamiento

El modelo parte de pi0.5 (lerobot/pi05_base), un VLA que combina un codificador visual multi-cámara con un modelo de lenguaje que condiciona la generación de acciones. En este fine-tune la arquitectura se organiza de forma jerárquica: el modelo produce primero una descripción de la subtarea de la etapa experta y, a continuación, genera la secuencia de acciones en espacio de articulaciones con deltas. Las observaciones incluyen tres cámaras en el orden base_0_rgb, left_wrist_0_rgb y right_wrist_0_rgb, almacenadas en la vista recortada del dataset.

El entrenamiento se realizó sobre 50 demostraciones del dataset qualiadev/robotwin2-stack-bowls-three-clean50-subtasks, en el escenario demo_clean del simulador RoboTwin 2.0 (sin aleatorización de escenas). La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de lo que aporta la base pi0.5.

Un detalle operativo relevante es que el modelo solo acepta los prompts exactos con los que fue condicionado, uno por frame del dataset; el servidor rechaza cualquier otra instrucción. La model card enumera 21 prompts con sus recuentos de frames y episodios, lo que convierte al modelo en un artefacto muy cerrado a su distribución de entrenamiento.

## Capacidades

- Generación de acciones motoras en espacio de articulaciones (joint-space) con deltas para el robot aloha_agilex.
- Generación jerárquica de subtareas: primero describe la etapa experta y después ejecuta las acciones.
- Percepción visual multi-cámara: cabeza y dos muñecas (base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb).
- Ejecución de la tarea de apilado de tres cuencos en el simulador RoboTwin 2.0.
- Condicionamiento por lenguaje natural limitado a un conjunto cerrado de 21 prompts predefinidos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso generales, matemáticas, código ni capacidades de audio.
- Capacidades multilingües: no disponibles; las instrucciones de la model card están en inglés.

## Casos de uso

- Benchmark de políticas robóticas en RoboTwin 2.0: sirve como baseline reproducible para comparar políticas de q-research en la tarea stack_bowls_three bajo el ajuste demo_clean.
- Evaluación de generalización a variaciones de prompt: al disponer de 21 instrucciones distintas para la misma tarea, permite medir la sensibilidad del modelo a la formulación lingüística.
- Estudio de arquitecturas jerárquicas VLA: la separación entre generación de subtarea y generación de acciones facilita analizar el impacto de cada etapa en el éxito final.
- Reproducción de experimentos de fine-tuning: el checkpoint del paso 9999 y el dataset de 50 demostraciones permiten replicar el entrenamiento y comparar curvas de aprendizaje.
- Investigación en control en espacio de articulaciones: útil para estudiar acciones delta en robots bimanuales simulados con tres vistas.
- Docencia y formación en robótica simulada: como ejemplo completo de pipeline openpi con embodiment aloha_agilex, cámaras y prompts cerrados.
- Análisis de robustez frente a escenas no aleatorizadas: permite documentar la brecha entre entrenamiento en escenas limpias y evaluación en escenarios con variabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de 122,8 GB sugiere pesos de gran tamaño, pero no se especifica el número de parámetros ni la cuantización.
- GPU recomendadas: no disponible; por el tamaño del checkpoint, se presume necesario hardware de centro de datos (A100, H100) o GPUs de alta memoria, sin confirmación del autor.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: librería openpi (según la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-stack-bowls-three-pi05-subtask-h32 | no disponible | no disponible | stack_bowls_three (RoboTwin 2.0) | other | Hugging Face (openpi) |
| lerobot/pi05_base (modelo base) | no disponible | no disponible | VLA generalista | no disponible | Hugging Face |
| Otras políticas RoboTwin 2.0 | no disponible | no disponible | tareas del simulador | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: entrenado y evaluado exclusivamente en RoboTwin 2.0; la model card prohíbe explícitamente su despliegue en hardware real.
- Una única tarea: especializado en stack_bowls_three, sin capacidad de generalizar a otras tareas del simulador.
- Distribución cerrada de prompts: el servidor rechaza cualquier instrucción que no sea una de las 21 predefinidas, lo que limita su uso como modelo de lenguaje o de instrucciones abiertas.
- Entrenamiento en escenas limpias: 50 demostraciones sin aleatorización (demo_clean), por lo que el rendimiento en escenas con variabilidad no está caracterizado.
- Riesgo de sobreajuste a la distribución de entrenamiento: con solo 50 demostraciones y prompts fijos, la generalización es muy limitada.
- Licencia "other": no se especifican los términos exactos de uso comercial; debe consultarse al autor antes de cualquier uso productivo.
- Sesgos y alucinaciones: no documentados; en un VLA de simulación el riesgo relevante es la ejecución de acciones incorrectas, no la generación de texto.
- Idiomas: no disponibles; el condicionamiento lingüístico está en inglés y limitado a los prompts listados.
- Sin datos de benchmarks ni de rendimiento publicados, lo que impide una evaluación cuantitativa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robotwin-stack-bowls-three-pi05-subtask-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robotwin2-stack-bowls-three-clean50-subtasks
- Librería openpi: no disponible en la información proporcionada
- Paper o blog de pi0.5: no disponible en la información proporcionada
- Repositorio de RoboTwin 2.0: no disponible en la información proporcionada
