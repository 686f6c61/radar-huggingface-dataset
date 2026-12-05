# qualiadev/pi05-cupid-v6-clean-20261118

## Resumen

`pi05-cupid-v6-clean-20261118` es un checkpoint de vision-language-action (VLA) desarrollado por el usuario qualiadev, consistente en un fine-tune del modelo pi0.5 (pi05) sobre el brazo robótico bimanual `openarm`. Se trata del brazo "clean" (sin contaminación sintética de datos) de un estudio controlado de contaminación de datos en simulación denominado CUPID v6, y corresponde al checkpoint final del paso 4999 de entrenamiento.

El modelo resuelve una tarea concreta de manipulación: devolver un cartón desde la estantería inferior hasta la tote de origen, condicionado por un prompt de texto único y fijo, con tres cámaras RGB (vista superior y dos muñecas) y 16 canales de articulación/pinza. La arquitectura pi05 combina un backbone Gemma de 2B parámetros con un cabezal de acción Gemma de 300M, ambos en bfloat16, y emplea flow matching como objetivo de entrenamiento principal.

Es relevante como artefacto de investigación reproducible: documenta de forma exhaustiva la representación de datos (acciones delta en espacio de articulaciones, chunk de 35 pasos a 30 Hz), las estadísticas de normalización y el procedimiento de servicio mediante un servidor de políticas openpi. No obstante, es un checkpoint experimental sin evaluación publicada ni validación en robot físico, por lo que su interés es académico y de comparación en simulación, no de despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action): backbone gemma_2b + cabezal de accion gemma_300m, bfloat16 |
| Parametros totales | no disponible (componentes: 2B + 300M segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max token length 200 |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; safetensors) |
| Idiomas soportados | no disponible (condicionado a un unico prompt en ingles) |
| Licencia | other |
| Formato de pesos | safetensors (directorio `pytorch/` con `config.json`) y pesos JAX en `params/` |
| Tamano del repo | 118.2 GB |
| Pipeline | robotics |
| Libreria | openpi |
| Modelo base | qualiadev/pi05-openarm-restock-sequences (commit 727526e44d32d168b044d5f1ba2fb8e44865f9ab) |
| Dataset de entrenamiento | qualiadev/cupid-v6-clean-train-20261118 (LeRobot v2.1, commit d831f66d9b41894db01fbf608f0dd664c03a065d) |
| Paso de entrenamiento | 4999 (5000 pasos totales, guardado cada 1000) |
| Frecuencia de control | 30 Hz |
| Horizonte de accion | 35 acciones (1.17 s) |
| Anchura de accion | 16 (padding a 32 interno); mascara delta `1111111011111110` |
| Camaras | base_0_rgb (top), left_wrist_0_rgb (wrist_left), right_wrist_0_rgb (wrist_right); sin recorte |
| Perdidas | flow matching 1.0, subtask 0.0, FAST 0.0 |
| Estado discreto de entrada | True |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5, un VLA que acopla un modelo de lenguaje Gemma de 2B parámetros (codificador de instrucciones e imágenes) con un cabezal de acción Gemma de 300M que genera secuencias de acciones mediante flow matching. La entrada combina tres imágenes RGB (vista superior y dos muñecas) con el estado articular absoluto actual (16 dimensiones, tratado como entrada discreta), y la salida es un chunk de 35 acciones a 30 Hz. Las 14 dimensiones de articulación se predicen como deltas respecto al estado consultado (target − state en cada fila del chunk contra el mismo estado), mientras que las dos dimensiones de pinza (`left_gripper`, `right_gripper`) se predicen como objetivos absolutos; el servidor reconstruye los objetivos absolutos sumando el estado a cada delta.

El entrenamiento parte del checkpoint `qualiadev/pi05-openarm-restock-sequences` y se ejecuta durante 5000 pasos sobre el dataset `cupid-v6-clean-train-20261118` (56.033 frames, 80 episodios, una única tarea). Solo se activa la pérdida de flow matching (peso 1.0), con subtask y FAST a 0.0, lo que indica que el modelo no aprende predicción auxiliar de subtareas ni tokenización FAST. La normalización emplea la misma regla de envolvente del modelo padre, aunque las estadísticas numéricas por brazo pueden diferir. Se trata de un único seed de entrenamiento, sin validación en robot físico y con contaminación sintética de fallos en waypoints de pinza en el brazo contrario del estudio.

## Capacidades

- Generación de acciones motoras bimanuales en espacio de articulaciones para el robot `openarm` (7 articulaciones por brazo más pinza).
- Condicionamiento por prompt de texto: acepta únicamente el prompt exacto "Return the carton from the lower shelf to the source tote."; el servidor rechaza cualquier otro.
- Percepción visual multi-cámara: procesa simultáneamente vista superior y dos vistas de muñeca sin recorte.
- Predicción de chunks de acción de 35 pasos (1.17 s) a 30 Hz, con salida de objetivos absolutos reconstruidos por el servidor.
- Control bimanual coordinado (flag `bimanual: true` en la configuración de entrenamiento).
- No soporta tool calling, function calling, razonamiento multi-paso genérico ni generación de texto libre: es un modelo de política robótica, no un LLM conversacional.
- No dispone de modo thinking, visión general, audio ni capacidades multilingües más allá del prompt fijo en inglés.

## Casos de uso

- Estudio controlado de contaminación de datos en simulación: el checkpoint sirve como brazo "clean" de referencia frente al brazo contaminado del estudio CUPID v6, permitiendo comparar curvas de rendimiento bajo condiciones idénticas de entrenamiento y evaluación.
- Reproducción de experimentos de fine-tuning VLA: al estar documentados el dataset, el commit de código (`03dc1094...-dirty`), el checkpoint base y la configuración de ejecución, un investigador puede replicar el entrenamiento y verificar los resultados del paso 4999.
- Benchmark de tareas de manipulación de estantería inferior: la tarea preservada (devolver el cartón a la tote de origen) permite medir éxito en cuatro familias de condiciones retenidas con rollouts repetidos, evaluando la robustez del modelo ante variaciones de escena.
- Validación de pipelines openpi: el modelo incluye pesos JAX y PyTorch convertidos, lo que permite probar el servidor de políticas (`start_policy_server.sh`) y el flujo de conversión JAX→PyTorch en un caso real con 118 GB de artefactos.
- Investigación en representación de acciones delta: el uso de deltas respecto al estado con máscara `1111111011111110` y reconstrucción absoluta en el servidor es un caso de estudio para quienes diseñan esquemas de acción en VLAs bimanuales.
- Docencia y divulgación sobre VLAs: la model card exhaustiva (orden de articulaciones, cámaras, recortes, estadísticas de normalización, tasa de control) lo convierte en un ejemplo didáctico de cómo documentar un checkpoint robótico reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Evaluation: Not evaluated." y el directorio `eval/` solo contendría resultados cuando se evalúe.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 118.2 GB e incluye pesos JAX y PyTorch en bfloat16, lo que sugiere que la carga completa requiere memoria muy superior a una GPU de consumo. Los componentes declarados (gemma_2b + gemma_300m en bfloat16) apuntan a un mínimo del orden de decenas de GB solo para pesos, antes de activaciones y buffers de imágenes.
- GPU recomendadas: no disponibles en la información; por el tamaño del artefacto y la naturaleza del servidor openpi, se orienta a GPU de datacenter (A100, H100) más que a consumer.
- Cabe en GPU de consumo: no confirmado; la información no permite afirmarlo.
- Opciones de despliegue: servidor de políticas openpi mediante `start_policy_server.sh` con `CHECKPOINT=<dir>/pytorch`; descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VLA de este tipo).
- Latencia y throughput: no disponibles; solo se conoce la frecuencia de control objetivo de 30 Hz y el horizonte de 35 acciones (1.17 s por chunk).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-cupid-v6-clean-20261118 | gemma_2b + gemma_300m | 200 tokens | VLA bimanual openarm, tarea unica | other | Hugging Face (repo 118.2 GB) |
| pi05-openarm-restock-sequences (modelo base) | gemma_2b + gemma_300m | 200 tokens | VLA bimanual openarm, reponer secuencias | no disponible | Hugging Face |
| Brazo contaminado del estudio CUPID v6 | no disponible | no disponible | misma tarea, datos con contaminacion sintetica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card advierte que el brazo de datos por sí solo no es evidencia de recuperación; su valor depende de la comparación con el brazo contaminado.
- Sin validación en robot físico: todos los resultados son de simulación.
- Un único seed de entrenamiento, lo que limita la significación estadística de cualquier comparación.
- Contaminación sintética de fallos en waypoints de pinza presente en el estudio; el brazo clean busca aislar ese efecto, pero las estadísticas numéricas por brazo pueden diferir pese a usar la misma regla de normalización del modelo padre.
- Prompt único y rígido: el servidor rechaza cualquier instrucción distinta de la entrenada, lo que impide reutilizarlo para otras tareas sin reentrenamiento.
- Contexto máximo de 200 tokens y ausencia de capacidades lingüísticas generales: no es un modelo de propósito general.
- Licencia "other": no se especifican términos de uso comercial; debe consultarse antes de cualquier despliegue productivo.
- Riesgo de sobreajuste a la tarea y a las condiciones de simulación: no hay evaluación publicada que cuantifique la generalización a las cuatro familias de condiciones retenidas.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución más allá de las advertencias de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/pi05-cupid-v6-clean-20261118
- Modelo base: https://huggingface.co/qualiadev/pi05-openarm-restock-sequences
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/cupid-v6-clean-train-20261118
- Repositorio del dataset (árbol): https://huggingface.co/datasets/qualiadev/cupid-v6-clean-train-20261118/tree/d831f66d9b41894db01fbf608f0dd664c03a065d
- Librería openpi (referenciada en la model card): no disponible como enlace directo en la información proporcionada.
