# SFAgen/robotwin_dump_bin_bigbin_recorded_1_sfagen_49_3cam_setA_smolvla_b32

## Resumen

Este repositorio contiene una política SmolVLA fina ajustada por el usuario SFAgen sobre el modelo base `lerobot/smolvla_base`. SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) diseñado para robótica de imitación, que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones para producir comandos motores directamente desde observaciones multimodales. Con 450 millones de parámetros totales, está pensado para ejecutarse en hardware de consumo, algo poco habitual en el espacio de los modelos VLA.

En concreto, esta variante ha sido entrenada con el dataset `SFAgen/robotwin_dump_bin_bigbin_recorded_1_sfagen_49_3cam_setA` para la tarea "Take the simple tabletop trashbin using arm, pour contents inside", con 50 episodios, 9.709 fotogramas a 30 FPS y 20.000 pasos de entrenamiento. El modelo consume el estado del brazo (6 dimensiones) y tres cámaras de 256x256 píxeles, y predice un vector de acción de 14 dimensiones.

Es relevante ahora porque demuestra el flujo completo de LeRobot para ajustar políticas robóticas open source con licencia Apache 2.0, sin necesidad de clústeres de GPU, y porque el ecosistema LeRobot está estandarizando la interfaz de entrada/salida y el formato de pesos (safetensors) para facilitar la reproducibilidad en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es una política de imitación que integra percepción visual, comprensión del lenguaje y generación de acciones en un único modelo compacto. Según el paper asociado (arXiv:2506.01844), la arquitectura sigue el paradigma VLA: un codificador visual procesa las imágenes de las cámaras, un modelo de lenguaje condiciona la representación con la instrucción en lenguaje natural, y un cabezal de acciones produce el vector de control del robot. El modelo base `lerobot/smolvla_base` se ajusta de forma supervisada sobre demostraciones (behavior cloning) mediante LeRobot.

El entrenamiento de esta variante concreta se realizó con 20.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-4 y semilla 1000, usando LeRobot 0.6.2. El dataset contiene 50 episodios y 9.709 fotogramas a 30 FPS de la tarea de recoger un cubo de basura de sobremesa y verter su contenido. No se documentan innovaciones técnicas adicionales específicas de esta variante respecto al modelo base.

## Capacidades

- Generación de acciones robóticas de 14 dimensiones a partir de observaciones multimodales (estado del brazo + 3 cámaras).
- Condicionamiento por instrucción en lenguaje natural ("Take the simple tabletop trashbin using arm, pour contents inside").
- Percepción visual con tres cámaras simultáneas de 256x256.
- Ejecución de políticas de imitación en bucle cerrado a 30 FPS.
- Integración nativa con el ecosistema LeRobot (comandos `lerobot-rollout` y `lerobot-train`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión generalista ni audio.

## Casos de uso

- Manipulación robótica de sobremesa: la política puede ejecutar la tarea de recoger un cubo de basura y verter su contenido en un brazo robótico equipado con tres cámaras, usando el comando `lerobot-rollout` con `--strategy.type=base`.
- Investigación en imitación visual-motora: sirve como punto de partida para estudiar cómo afecta el número de cámaras, la resolución (256x256) y la frecuencia (30 FPS) al rendimiento de políticas VLA compactas.
- Fine-tuning sobre nuevos datasets: al estar construida sobre `lerobot/smolvla_base` con licencia Apache 2.0, puede reentrenarse con `lerobot-train` sobre datasets propios de tareas similares.
- Prototipado en hardware de consumo: sus 450 millones de parámetros permiten desplegar la política en estaciones de trabajo con GPU de gama media, sin infraestructura de servidor.
- Benchmarking de pipelines de datos robóticos: el dataset asociado (50 episodios, 9.709 fotogramas) y la política entrenada permiten reproducir experimentos de extremo a extremo y comparar configuraciones de entrenamiento (pasos, batch, learning rate).
- Educación y formación en robótica open source: el flujo completo (instalación de LeRobot, grabación de datos, entrenamiento y despliegue) está documentado y es reproducible con hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 0,9 GB, lo que sugiere que la inferencia en fp16/bf16 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; el paper de SmolVLA indica que puede desplegarse en hardware de consumo, pero no se especifican modelos concretos.
- Cabe en consumer GPU: sí, según la descripción del modelo base ("can be deployed on consumer-grade hardware"), aunque no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/...smolvla_b32 (este) | 450 M | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: no se conoce la tasa de éxito real de la política en la tarea.
- El dataset de entrenamiento es muy pequeño (50 episodios, 9.709 fotogramas), lo que limita la generalización a variaciones de posición, iluminación o distractores.
- La política está especializada en una única tarea ("Take the simple tabletop trashbin using arm, pour contents inside") y un único tipo de robot (`arm`); no se espera que funcione fuera de ese dominio.
- La instrucción de la tarea está fijada en el ejemplo de despliegue; cambios en el enunciado pueden degradar el comportamiento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no es de lenguaje generalista.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias del dataset y del modelo base antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación/actualización indicada (2026-12-31) es posterior a la fecha actual del conocimiento; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SFAgen/robotwin_dump_bin_bigbin_recorded_1_sfagen_49_3cam_setA_smolvla_b32
- Dataset: https://huggingface.co/datasets/SFAgen/robotwin_dump_bin_bigbin_recorded_1_sfagen_49_3cam_setA
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_dump_bin_bigbin_recorded_1_sfagen_49_3cam_setA
