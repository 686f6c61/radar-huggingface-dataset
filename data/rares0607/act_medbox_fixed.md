# Rares0607/act_medbox_fixed

## Resumen

`Rares0607/act_medbox_fixed` es una política de imitación basada en el método Action Chunking with Transformers (ACT), publicada por el usuario Rares0607 a través del ecosistema LeRobot de Hugging Face. A diferencia de un modelo de lenguaje, este artefacto es un controlador robótico entrenado para una única tarea de manipulación: coger una caja de medicamentos y colocarla en una bandeja. Consume una observación de estado de 6 dimensiones y una imagen RGB de 480x640, y produce una acción de 6 dimensiones.

El modelo tiene 51.668.614 parámetros totales y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en el rango de políticas ligeras aptas para inferencia en tiempo real sobre hardware modesto. Emplea la arquitectura ACT, que predice fragmentos de acciones (action chunks) en lugar de pasos individuales, una técnica que reduce el error de acumulación y mejora la estabilidad en tareas de imitación.

Su relevancia es acotada: se trata de un checkpoint de investigación o prototipo, con cero descargas y cero likes en el momento de la consulta, entrenado sobre un dataset propio de 52 episodios y 18.094 fotogramas a 30 FPS. No es un modelo de propósito general ni un modelo de lenguaje, por lo que su evaluación debe hacerse en el contexto de robótica de imitación y no frente a benchmarks de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | omx_f |
| Camaras | camera1 |
| Entrada de estado | observation.state, shape (6,) |
| Entrada visual | observation.images.rgb.camera1, shape (3, 480, 640) |
| Salida | action, shape (6,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual, un transformer y un decodificador que predice secuencias de acciones (chunks) en lugar de una sola acción por paso. Esta formulación, descrita en el paper arXiv:2304.13705, mitiga el problema de la acumulación de errores en el control paso a paso y permite generar trayectorias más suaves y coherentes. El modelo consume el estado del robot (6 dimensiones) y una imagen RGB de 480x640, y emite un vector de acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `Rares0607/medbox_fixed`, compuesto por 52 episodios y 18.094 fotogramas a 30 FPS, todos ellos correspondientes a la tarea "pick up the medicine box and place it in the tray". La configuración reportada incluye 100.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo; se trata de aprendizaje supervisado a partir de demostraciones teleoperadas.

## Capacidades

- Control robótico de manipulación: ejecuta una tarea concreta de pick-and-place sobre un robot de tipo `omx_f`.
- Predicción de chunks de acción: genera secuencias de acciones coordinadas en lugar de pasos aislados, lo que mejora la estabilidad del movimiento.
- Fusión multimodal estado-visión: integra el estado proprioceptivo de 6 dimensiones con una imagen RGB de 480x640.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- Inferencia en tiempo real: el tamaño reducido (51,7 M de parámetros) permite ejecución a la frecuencia de control del robot (30 FPS en la captura de datos).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger una caja de medicamentos y depositarla en una bandeja, adecuado para prototipos de manipulación repetitiva en entornos controlados.
- Base para fine-tuning en tareas similares: al estar entrenado con LeRobot, puede servir como punto de partida para reentrenar con nuevos datasets de manipulación usando `lerobot-train`.
- Validación de pipelines de imitación: útil para verificar la integración de hardware `omx_f`, cámaras y el stack LeRobot antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: permite reproducir el método ACT y comparar configuraciones de entrenamiento (pasos, batch, learning rate) sobre un caso concreto.
- Demostración educativa: sirve para ilustrar el flujo completo de grabación de datos, entrenamiento y despliegue con LeRobot en un robot de bajo coste.
- Pruebas de robustez visual: al depender de una única cámara, permite estudiar la sensibilidad del modelo a cambios de iluminación, posición de objetos y distractores en el entorno.
- Benchmark interno de políticas ligeras: con 51,7 M de parámetros, es un candidato para medir latencia y throughput en GPUs de consumo frente a políticas más pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), la huella en memoria es inferior a 1 GB en precisión completa y aún menor en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se espera funcionamiento en GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100 o H100 sin problemas de memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Rares0607/act_medbox_fixed`), integración con el stack de Hugging Face; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; dependen del hardware, de la resolución de la cámara (480x640) y de la frecuencia de control del robot (30 FPS en la captura).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rares0607/act_medbox_fixed | 51,7 M | no aplica | Pick-and-place de caja de medicamentos | no disponible | Hugging Face (0 descargas) |
| Políticas ACT de LeRobot (genéricas) | variable (decenas de M) | no aplica | Manipulación diversa | según repo | Hugging Face |
| Políticas Diffusion Policy | variable (mayor) | no aplica | Manipulación diversa | según repo | Hugging Face / repos de investigación |
| Políticas VLA (p. ej. OpenVLA) | miles de M | varios miles de tokens | Manipulación generalista | según modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 52 episodios de un único operador y entorno, el modelo puede sobreajustarse a posiciones, iluminación y objetos específicos del dataset.
- Riesgo de alucinación: no aplica en el sentido de NLP, pero existe riesgo de acciones erráticas o fallos de agarre fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural ni texto.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede garantizar su uso comercial sin consultar al autor.
- Caveat de producción: no se han publicado evaluaciones en robot real; la tasa de éxito es desconocida.
- Dependencia de hardware específico: entrenado para el robot `omx_f` y una cámara `camera1` con resolución 480x640; requiere calibración y nombres de cámara coincidentes con las claves de observación.
- Tarea única: no generaliza a otras tareas sin reentrenamiento.
- Dataset pequeño: 52 episodios y 18.094 fotogramas son insuficientes para garantizar robustez ante variaciones ambientales.
- Sin mantenimiento aparente: cero descargas y cero likes sugieren un artefacto de prototipo sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rares0607/act_medbox_fixed
- Dataset de entrenamiento: https://huggingface.co/datasets/Rares0607/medbox_fixed
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Rares0607/medbox_fixed
