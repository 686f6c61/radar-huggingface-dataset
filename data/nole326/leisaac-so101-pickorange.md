# Nole326/LeIsaac-SO101-PickOrange

## Resumen

LeIsaac-SO101-PickOrange es una política de imitación para robótica manipulativa publicada por el usuario Nole326 en Hugging Face. No es un modelo de lenguaje: se trata de un checkpoint entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre el pipeline de aprendizaje por imitación de LeIsaac, orientado a la tarea concreta de recoger una naranja con un brazo robótico SO-101. El repositorio incluye pesos en formato safetensors con 51.581.574 parámetros y un tamaño total de 2,5 GB, lo que sugiere que el checkpoint incorpora también el estado del optimizador o artefactos auxiliares del entrenamiento.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación reproducible más que de un modelo de propósito general. Su interés reside en que ejemplifica el flujo completo de LeIsaac (entorno de simulación para robótica de código abierto) combinado con ACT, un método de chunking de acciones que predice secuencias de acciones futuras en lugar de pasos individuales, lo que mejora la estabilidad en tareas de manipulación de precisión. El modelo está etiquetado con los papers de ACT (arXiv:2304.13705), DDPG (arXiv:1812.05905), domain randomization (arXiv:1812.03201), ResNet (arXiv:1512.03385) y GR00T N1.5 (arXiv:2503.14734).

El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia no está declarada en la información disponible, lo que impide determinar si su uso comercial está permitido. El modelo declara etiquetas de idioma zh y en, aunque al tratarse de una política robótica esta etiqueta probablemente refleje el idioma de la documentación y no capacidades lingüísticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) sobre backbone ResNet, pipeline LeIsaac / GR00T N1.5 |
| Parametros totales | 51.581.574 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones y estados de robot) |
| Tipos de cuantizacion | no disponible (solo safetensors publicados) |
| Idiomas soportados | no disponible como capacidad del modelo; etiquetas zh y en en el repo |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 2,5 GB |
| Pipeline declarado | reinforcement-learning |
| Acceso | restringido (gated) |
| Tarea | pickorange (recoger una naranja) sobre brazo SO-101 |

## Arquitectura y entrenamiento

La arquitectura corresponde a ACT, un transformer codificador-decodificador que mapea observaciones visuales (procesadas por un backbone ResNet, según la referencia arXiv:1512.03385) y el estado de las articulaciones a un chunk de acciones futuras. Esta predicción por chunks, en lugar de acción a acción, reduce el error de acumulación y mitiga el problema de las decisiones multimodales en el que un controlador reactivo promedia comportamientos incompatibles. El checkpoint está etiquetado con gr00t_n1_5, lo que indica integración o inspiración en el framework GR00T N1.5 de NVIDIA para políticas robóticas.

El entrenamiento es de imitación (imitation-learning) sobre el dataset Nole326/LeIsaac-SO101-PickOrange, generado presumiblemente mediante teleoperación o demostraciones en el simulador LeIsaac. Las etiquetas incluyen reinforcement-learning y referencias a DDPG (arXiv:1812.05905) y a domain randomization (arXiv:1812.03201), lo que sugiere que el pipeline pudo combinar demostraciones con aleatorización de dominio para mejorar la transferencia sim-a-real. No se dispone de información sobre el número de episodios, horas de demostración, composición exacta del dataset ni si se aplicó RLHF o ajuste posterior.

## Capacidades

- Manipulación robótica de precisión: ejecuta la tarea pickorange (aproximación, agarre y elevación de una naranja) con un brazo SO-101.
- Aprendizaje por imitación: reproduce políticas aprendidas de demostraciones, no razonamiento simbólico.
- Predicción de chunks de acción: genera secuencias de acciones temporales coherentes, lo que estabiliza el control.
- Entrada multimodal: observaciones visuales más estado proprioceptivo del robot.
- Integración con el ecosistema LeIsaac y GR00T N1.5 para evaluación en simulación.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto.
- No dispone de capacidades multilingües, de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de imitación en robótica: cargar el checkpoint en LeIsaac para replicar la tarea pickorange y comparar curvas de éxito frente a otras políticas, aprovechando que el repo incluye el dataset asociado.
- Benchmark de algoritmos de chunking: usar ACT como línea base frente a políticas reactivas en tareas de agarre, midiendo tasa de éxito y suavidad de trayectoria.
- Estudio de transferencia sim-a-real: evaluar si la política entrenada en simulación generaliza a un SO-101 físico, aplicando domain randomization como sugiere la referencia arXiv:1812.03201.
- Docencia en aprendizaje por imitación: ejemplo completo y descargable de un pipeline ACT con dataset, pesos y tarea definida, útil en cursos de robótica.
- Desarrollo de pipelines de evaluación: integrar el checkpoint en un harness automatizado que ejecute N episodios y registre métricas de éxito, latencia de inferencia y consumo de GPU.
- Punto de partida para fine-tuning: reentrenar el modelo sobre variaciones de la tarea (otros objetos, posiciones) usando el mismo dataset como inicialización.
- Prueba de integración con GR00T N1.5: validar la compatibilidad del formato de pesos y de la interfaz de observación con el framework de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,6 M de parámetros en fp32, los pesos ocupan aproximadamente 206 MB; el repo de 2,5 GB sugiere artefactos adicionales (optimizador, checkpoints intermedios). La inferencia real requiere además el backbone visual y los buffers de observación.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 e incluso GPUs integradas con suficiente memoria compartida para el modelo, aunque la latencia dependerá del preprocesado de imagen.
- GPU recomendadas para entrenamiento o evaluación masiva: RTX 4090, A100 o H100 si se paralelizan múltiples entornos de simulación.
- Opciones de despliegue: carga directa con PyTorch y safetensors; integración con LeIsaac e Isaac Sim/Isaac Lab; no aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del simulador y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeIsaac-SO101-PickOrange | 51,6 M | no aplica | pickorange (SO-101) | no disponible | gated en HF |
| Políticas ACT genéricas (referencia arXiv:2304.13705) | variable | no aplica | manipulación diversa | según repo original | pública |
| GR00T N1.5 (NVIDIA) | no disponible | no aplica | políticas robóticas generales | no disponible | según NVIDIA |
| Políticas difusión (diffusion policy) | variable | no aplica | manipulación | según implementación | pública |

La comparación es limitada porque no se han publicado métricas de este checkpoint frente a alternativas. La principal diferencia frente a políticas generales es su especialización en una única tarea y su integración con el simulador LeIsaac.

## Limitaciones y advertencias

- Modelo especializado en una sola tarea (pickorange); no generaliza a otros objetos o entornos sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona simbólicamente y no soporta tool calling.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o revisar las condiciones del acceso gated.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad automática en CI.
- Riesgo de sobreajuste al simulador: sin datos de evaluación sim-a-real, la transferencia al robot físico es incierta.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito ni de robustez ante variaciones de iluminación o posición.
- Dataset y política vinculados al autor Nole326; la calidad del dataset subyacente no está documentada en la información disponible.
- Posibles sesgos de dominio: el comportamiento aprendido refleja las condiciones de las demostraciones (posiciones, objetos, iluminación) y puede fallar fuera de ellas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nole326/LeIsaac-SO101-PickOrange
- Dataset asociado: https://huggingface.co/datasets/Nole326/LeIsaac-SO101-PickOrange
- Paper ACT: https://arxiv.org/abs/2304.13705
- Paper DDPG: https://arxiv.org/abs/1812.05905
- Paper domain randomization: https://arxiv.org/abs/1812.03201
- Paper ResNet: https://arxiv.org/abs/1512.03385
- Paper GR00T N1.5: https://arxiv.org/abs/2503.14734
