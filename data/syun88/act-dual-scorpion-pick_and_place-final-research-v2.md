# syun88/act-dual-scorpion-pick_and_place-final-research-v2

## Resumen

`act-dual-scorpion-pick_and_place-final-research-v2` es una política de imitación basada en Action Chunking with Transformers (ACT), entrenada con la librería LeRobot sobre un robot dual `dual_scorpion_follower` para la tarea "Pick and Place the cube". El modelo consume el estado propioceptivo de 16 dimensiones y tres cámaras RGB (cabeza y dos muñecas) a 480x640, y produce un vector de acción de 16 dimensiones. Fue desarrollado por el usuario syun88 y publicado en el Hub de Hugging Face.

ACT predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición y mejora la estabilidad en tareas de manipulación. Con 51.689.104 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real en robots de escritorio, no para procesamiento de lenguaje o visión general.

Su relevancia radica en que ejemplifica el flujo actual de entrenamiento de políticas robóticas reproducibles: dataset público de 100 episodios y 37.606 fotogramas a 30 FPS, configuración de entrenamiento documentada (100.000 pasos, batch 32, AdamW, lr 1e-05) y scripts de despliegue con `lerobot-rollout`. No obstante, no incluye resultados de evaluación en robot real y la licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.689.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por observación) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone visual con un transformer encoder-decoder. El codificador procesa las tres imágenes (cabeza, muñeca derecha, muñeca izquierda) junto con el estado de 16 dimensiones; el decodificador genera un chunk de acciones de 16 dimensiones por paso. Esta formulación mitiga el sesgo de compounding error típico de las políticas paso a paso y permite ejecutar acciones coherentes durante varios fotogramas.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `syun88/base-dual-scorpion-pick_and_place-final-research-v2`, compuesto por 100 episodios, 37.606 fotogramas a 30 FPS y la tarea única "Pick and Place the cube". Se usaron 100.000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 42. No se documenta composición del dataset, aumento de datos ni técnicas de regularización adicionales.

## Capacidades

- Generación de acciones de manipulación para un robot dual `dual_scorpion_follower` en la tarea de pick and place.
- Consumo de observaciones multimodales: estado propioceptivo de 16 dimensiones y tres cámaras RGB de 480x640.
- Predicción de chunks de acción de 16 dimensiones, apta para control en bucle cerrado a 30 FPS.
- Ejecución mediante `lerobot-rollout` con estrategia `base` y duración configurable.
- Reentrenamiento con `lerobot-train` sobre datasets propios en formato LeRobot.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Manipulación pick and place en laboratorio: el modelo ejecuta la tarea "Pick and Place the cube" sobre el robot `dual_scorpion_follower` usando las tres cámaras y el estado de 16 dimensiones, lo que permite validar políticas de imitación en entornos controlados.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, cambiar el número de episodios o ajustar hiperparámetros con `lerobot-train`.
- Prototipado de robots de escritorio: al tener 51,7 M de parámetros y 0,2 GB de pesos, puede desplegarse en un PC con GPU consumer conectado al robot, sin infraestructura de servidor.
- Recolección de datos y evaluación de calidad: el dataset asociado (100 episodios, 37.606 fotogramas) permite inspeccionar la distribución de demostraciones y detectar sesgos antes de reentrenar.
- Base para fine-tuning en tareas similares: el checkpoint puede reentrenarse con nuevos episodios de pick and place o variantes (posiciones, objetos, iluminación) para estudiar la transferencia de políticas ACT.
- Docencia y formación en robótica: el flujo completo (instalación de LeRobot, calibración de hardware, grabación y entrenamiento) está documentado y es adecuado para cursos prácticos de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y tres cámaras de 480x640, el modelo cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna con 8 GB o más; no se especifica el mínimo exacto.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=syun88/act-dual-scorpion-pick_and_place-final-research-v2`; entrenamiento con `lerobot-train`.
- Latencia y throughput estimados: no disponible; el control está pensado para 30 FPS según la tasa del dataset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syun88/act-dual-scorpion-pick_and_place-final-research-v2 | 51,7 M | no aplica | sin evaluación publicada | no disponible | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable | no aplica | variable según dataset | según repositorio | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | variable según dataset | según repositorio | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real; el éxito de la política no está verificado.
- La licencia no está declarada, por lo que el uso comercial queda sin autorización explícita.
- Entrenada para un único robot (`dual_scorpion_follower`), una única tarea ("Pick and Place the cube") y una configuración de cámaras concreta; no se espera generalización a otros robots, tareas u objetos.
- Depende de la coincidencia exacta de los nombres de cámara (`head`, `wrist_right`, `wrist_left`) y de las dimensiones 480x640; un desajuste en la configuración rompe la inferencia.
- El dataset de entrenamiento tiene solo 100 episodios, lo que limita la diversidad de posiciones, iluminación y distractores.
- Riesgo de sobreajuste a las condiciones de recogida de datos; no se documentan aumentos de datos ni validación cruzada.
- No es un modelo de lenguaje: no soporta instrucciones en texto libre, tool calling ni razonamiento multi-paso.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syun88/act-dual-scorpion-pick_and_place-final-research-v2
- Dataset asociado: https://huggingface.co/datasets/syun88/base-dual-scorpion-pick_and_place-final-research-v2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=syun88/base-dual-scorpion-pick_and_place-final-research-v2
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
