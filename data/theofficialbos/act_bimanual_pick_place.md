# TheOfficialBos/act_bimanual_pick_place

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación robótica. Este repositorio concreto, `TheOfficialBos/act_bimanual_pick_place`, es una política entrenada con LeRobot sobre un robot bimanual de tipo `bi_so_follower` para la tarea de recoger objetos de una mesa y depositarlos en una caja.

El modelo tiene 51.680.908 parámetros (aproximadamente 51,7 millones) y consume tres cámaras RGB de 360x640 píxeles (`workspace`, `overhead_1`, `overhead_2`) junto con un vector de estado de 12 dimensiones, produciendo un vector de acción también de 12 dimensiones. Se entrenó durante 20.000 pasos con un batch size de 8 y un learning rate de 1e-5 sobre un dataset de 50 episodios y 32.375 fotogramas a 30 FPS.

Es relevante como ejemplo práctico de política de imitación bimanual reproducible con el stack LeRobot, aunque su alcance es muy acotado: una única tarea, un único tipo de robot y sin resultados de evaluación publicados. No es un modelo de lenguaje ni un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.680.908 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; ventana de observación por paso, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | `bi_so_follower` (bimanual) |
| Entradas | `observation.state` (12,), `observation.images.workspace` (3, 360, 640), `observation.images.overhead_1` (3, 360, 640), `observation.images.overhead_2` (3, 360, 640) |
| Salidas | `action` (12,) |
| Libreria | lerobot |
| Version de LeRobot | 0.7.1 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que, en lugar de predecir una única acción por paso, genera un chunk de acciones futuras a partir de las observaciones actuales. Esta estrategia de "action chunking" mitiga el problema de la acumulación de errores típico de las políticas que predicen paso a paso y mejora la estabilidad en tareas de manipulación fina. La política incorpora además una técnica de regularización temporal (temporal ensembling) descrita en el paper original (arXiv:2304.13705) para suavizar las predicciones entre chunks consecutivos.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `TheOfficialBos/bimanual_pick_place_20261211_152112`, compuesto por 50 episodios teleoperados (32.375 fotogramas a 30 FPS) de la tarea "Pick up items from the table and place them in a box". Se usaron 20.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni datos adicionales fuera del dataset citado.

## Capacidades

- Control robótico bimanual de recogida y colocación de objetos sobre una mesa.
- Fusión de tres vistas de cámara (workspace, overhead_1, overhead_2) con estado propioceptivo de 12 dimensiones.
- Predicción de chunks de acciones de 12 dimensiones para un robot `bi_so_follower`.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso simbólico ni agentes conversacionales.
- No tiene capacidades multilingües.
- No dispone de modo "thinking", visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Automatización de pick-and-place bimanual en laboratorio: la política puede ejecutar la tarea de recoger objetos y depositarlos en una caja sobre un robot `bi_so_follower` calibrado, usando las tres cámaras y el estado de 12 dimensiones como entrada.
- Base para fine-tuning en tareas de manipulación similares: al ser una política ACT entrenada con LeRobot, sirve como punto de partida para reentrenar con nuevos datasets manteniendo la arquitectura y el pipeline (`lerobot-train --policy.type=act`).
- Prototipado rápido de flujos de imitación: permite validar el pipeline completo de LeRobot (grabación, entrenamiento, rollout) en un caso real de dos brazos antes de escalar a tareas más complejas.
- Investigación en action chunking: útil para reproducir experimentos del paper ACT y comparar variantes de regularización temporal o de tamaño de chunk.
- Evaluación de robustez ante cambios de iluminación o posiciones de objetos: el modelo puede desplegarse con `lerobot-rollout` para medir tasas de éxito en condiciones controladas y documentar límites.
- Demostraciones educativas de aprendizaje por imitación: sirve para ilustrar el ciclo completo teleoperación → dataset → entrenamiento → despliegue en un robot bimanual de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y entradas de tres imágenes de 360x640, el modelo es ligero y probablemente quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica una GPU NVIDIA.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de parámetros es plausible, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles. El dataset se grabó a 30 FPS, pero no se especifica la frecuencia de inferencia en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheOfficialBos/act_bimanual_pick_place | 51,7 M | no aplica | Pick-and-place bimanual | no disponible | Hugging Face |
| Políticas ACT genéricas de LeRobot | variable | no aplica | Manipulación diversa | según repo | Hugging Face / LeRobot |
| Diffusion Policy (referencia) | variable | no aplica | Manipulación por imitación | según repo | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sin resultados de evaluación publicados: no se conoce la tasa de éxito real de la política.
- Entrenada sobre un único dataset de 50 episodios y una única tarea; probablemente no generaliza a otras tareas, objetos o entornos.
- Depende de la calibración exacta del robot `bi_so_follower` y de las tres cámaras con los nombres y resoluciones usados en el entrenamiento.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Riesgo de sobreajuste al entorno de grabación (iluminación, posiciones de objetos, fondo).
- No es un modelo de lenguaje: no admite prompts textuales libres, tool calling ni razonamiento simbólico.
- Sin datos sobre sesgos, alucinación o comportamiento fuera de distribución más allá de lo esperable en políticas de imitación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheOfficialBos/act_bimanual_pick_place
- Dataset de entrenamiento: https://huggingface.co/datasets/TheOfficialBos/bimanual_pick_place_20261211_152112
- Visualizar dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=TheOfficialBos/bimanual_pick_place_20261211_152112
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
