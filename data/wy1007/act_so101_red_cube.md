# WY1007/act_so101_red_cube

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación robótica. Este repositorio concreto, `WY1007/act_so101_red_cube`, es una política entrenada con LeRobot sobre el robot `so_follower` (SO-101) para la tarea "Pick up and place the red cube".

El modelo consume el estado articular de 6 dimensiones y dos cámaras (vista superior y vista de muñeca, ambas a 480x640) y produce un vector de acción de 6 dimensiones. Con 51,6 millones de parámetros, es un modelo compacto pensado para inferencia en tiempo real a 30 FPS sobre hardware modesto, no para razonamiento general.

Su relevancia es acotada: se trata de una política de imitación específica de tarea, entrenada con solo 53 episodios (25.512 frames) y sin resultados de evaluación publicados. Es útil como referencia reproducible del flujo LeRobot (grabación de datos, entrenamiento ACT, despliegue con `lerobot-rollout`) más que como componente de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; consume observaciones por frame) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje; recibe una instrucción de tarea como texto fijo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes) con un transformer que fusiona las observaciones (estado articular y dos cámaras) y genera un chunk de acciones futuras, lo que mitiga el problema de la predicción paso a paso y la varianza en datos de teleoperación. El modelo sigue el paper arXiv:2304.13705 y se entrena y despliega mediante la librería LeRobot.

El entrenamiento se realizó sobre el dataset `WY1007/so101_cube_red_v1_20261203_184603`: 53 episodios, 25.512 frames a 30 FPS, tarea única "Pick up and place the red cube". Configuración: 25.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000, LeRobot 0.7.0. No se documentan aumentos de datos, RLHF/DPO ni innovaciones adicionales más allá del propio método ACT.

## Capacidades

- Control robótico de manipulación: predice acciones de 6 dimensiones (estado articular) a partir de observaciones.
- Percepción visual multimodal: procesa dos flujos de imagen (cámara superior y de muñeca) a 480x640.
- Aprendizaje por imitación: reproduce la política aprendida de teleoperación para la tarea de recoger y colocar el cubo rojo.
- Ejecución en bucle cerrado a 30 FPS mediante `lerobot-rollout`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Recogida y colocación de objetos en un banco de trabajo: la política ejecuta la tarea "Pick up and place the red cube" sobre el SO-101, adecuada para demostraciones de manipulación pick-and-place.
- Reproducción de pipelines de imitación: sirve como ejemplo de referencia para validar el flujo completo de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas propias.
- Prototipado de robótica de bajo coste: con 51,6 M de parámetros y dos cámaras USB, es viable en un PC con GPU de consumo para experimentación en laboratorio.
- Benchmark interno de políticas ACT: permite comparar hiperparámetros (pasos, batch, learning rate) frente a otras políticas entrenadas con el mismo dataset.
- Educación y formación: útil para enseñar conceptos de action chunking, teleoperación y evaluación de políticas en cursos de robótica.
- Base para fine-tuning en tareas similares: punto de partida para adaptar la política a variantes de la tarea (otros objetos o posiciones) con datos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han aportado resultados de evaluación en robot real (trials, éxitos, tasa de éxito).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 51,6 M de parámetros; en la práctica el cuello de botella es el procesamiento de dos imágenes de 480x640 por frame.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para margen; RTX 3060/4060, RTX 4090, A100 o H100 funcionan sobradamente.
- Cabe en GPU de consumo: sí, prácticamente en cualquier GPU moderna; también es viable en CPU para pruebas lentas.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), scripts de LeRobot en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles de forma oficial; el dataset y el despliegue operan a 30 FPS, por lo que la inferencia debe sostener ese ritmo para un control fluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WY1007/act_so101_red_cube | 51,6 M | estado 6D + 2 camaras 480x640 | pick-and-place cubo rojo | no disponible | Hugging Face |
| ACT (paper original, 2304.13705) | no disponible | no disponible | manipulacion general (referencia metodologica) | no disponible | paper |
| Otras politicas LeRobot (p. ej. diffusion policy, VQ-BeT) | variable | variable | manipulacion por imitacion | variable | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo ejecuta la tarea "Pick up and place the red cube"; no generaliza a otros objetos, posiciones o entornos sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito medida, por lo que no puede validarse su fiabilidad en producción.
- Dataset pequeño: 53 episodios y 25.512 frames limitan la robustez frente a variaciones de iluminación, distractores o cambios de posición.
- Dependencia de calibración: requiere el robot `so_follower` calibrado y cámaras con nombres e índices que coincidan con las claves de observación (`observation.images.top`, `observation.images.wrist`).
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Riesgo de sobreajuste y fallos silenciosos: al ser imitación pura, puede reproducir comportamientos erráticos ante estados fuera de distribución sin señal de alarma.
- Sin capacidades de lenguaje ni razonamiento: no admite instrucciones dinámicas, tool calling ni agentes.
- Idiomas: no aplica; la única entrada textual es la etiqueta de tarea fija.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WY1007/act_so101_red_cube
- Dataset de entrenamiento: https://huggingface.co/datasets/WY1007/so101_cube_red_v1_20261203_184603
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cube_red_v1_20261203_184603
