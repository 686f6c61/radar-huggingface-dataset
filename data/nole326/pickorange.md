# Nole326/PickOrange

## Resumen

PickOrange es un modelo de aprendizaje por imitación orientado a robótica, publicado por el usuario Nole326 en Hugging Face. No se trata de un modelo de lenguaje: es una política (policy) entrenada con la arquitectura ACT (Action Chunking Transformer) para ejecutar una tarea concreta de manipulación robótica, presumiblemente recoger una naranja, sobre el entorno de simulación LeIsaac con el robot SO101. El repositorio incluye pesos en formato safetensors con 51.581.574 parámetros y un dataset asociado (Nole326/LeIsaac-SO101-PickOrange).

El modelo se enmarca en el ecosistema GR00T N1.5 (NVIDIA) y las etiquetas indican compatibilidad con flujos de imitation-learning y reinforcement-learning. Su relevancia es acotada: sirve como ejemplo reproducible de entrenamiento de políticas visomotoras para brazos robóticos de bajo coste, no como modelo generalista. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

La información pública disponible es muy limitada: no hay model card descriptiva, licencia declarada ni resultados de benchmarks. Los datos de esta ficha provienen exclusivamente de los metadatos del repositorio y de los papers referenciados en las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), según etiqueta `act`; integrado en el ecosistema GR00T N1.5 |
| Parametros totales | 51.581.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política visomotora, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | etiquetas `zh` y `en` (probablemente idioma de documentación, no capacidad generativa) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | recogida de objeto (PickOrange) en simulación LeIsaac con robot SO101 |
| Dataset asociado | Nole326/LeIsaac-SO101-PickOrange |
| Tamano del repositorio | 2.5 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La etiqueta `act` apunta a Action Chunking Transformer, la arquitectura propuesta en el paper "Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware" (arXiv:2304.13705). ACT es un transformer encoder-decoder que predice secuencias de acciones (chunks) a partir de observaciones visuales y del estado propioceptivo del robot, con una cabeza de decodificación estilo CVAE para capturar la multimodalidad de las demostraciones humanas. El paper de CVAE referenciado (arXiv:1812.05905) y el de redes residuales (arXiv:1512.03385) encajan con ese diseño: encoder visual ResNet y componente variacional.

El entrenamiento es de imitación supervisada sobre el dataset LeIsaac-SO101-PickOrange, generado en el simulador LeIsaac con el robot SO101. No hay información pública sobre número de demostraciones, número de tokens o pasos de entrenamiento, composición del dataset, ni sobre si se aplicó RLHF/DPO (poco probable en este dominio). La etiqueta `gr00t_n1_5` sugiere que el modelo se ha producido o evaluado dentro del pipeline de GR00T N1.5 de NVIDIA (arXiv:2503.14734), un modelo fundacional para robots humanoides, aunque no se detalla el grado de integración.

## Capacidades

- Ejecución de una política visomotora de manipulación: recogida de un objeto (naranja) en el entorno simulado LeIsaac con el robot SO101.
- Predicción de secuencias de acciones (action chunking) a partir de observaciones de cámara y estado del robot.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Compatible con flujos de reinforcement-learning según las etiquetas del repositorio (sin detalle de implementación).
- No soporta generación de texto, código, matemáticas ni razonamiento simbólico.
- No dispone de tool calling ni function calling.
- No es un modelo de agentes conversacionales ni multi-step reasoning en el sentido de LLM.
- Capacidades multilingües no aplicables; las etiquetas `zh`/`en` se refieren probablemente a la documentación.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el pipeline ACT completo (dataset, entrenamiento, evaluación) sobre una tarea de pick-and-place con un brazo de bajo coste, usando el dataset LeIsaac-SO101-PickOrange como referencia.
- Benchmark de políticas robóticas en simulación: comparar variantes de ACT o de políticas GR00T N1.5 sobre la misma tarea y el mismo robot SO101, con métricas de éxito de recogida.
- Sim-to-real en robótica educativa: servir de punto de partida para transferir la política a un SO101 físico tras ajuste fino con datos reales, dado el reducido tamaño del modelo (51,6 M de parámetros).
- Generación de datos sintéticos: utilizar el simulador LeIsaac para aumentar el dataset con variaciones de iluminación, posición del objeto y ruido, y reentrenar la política.
- Docencia en robótica y visión por computador: ejemplo compacto y ejecutable de un transformer visomotor con CVAE, adecuado para prácticas de posgrado.
- Evaluación de infraestructura de entrenamiento: el tamaño del repositorio (2,5 GB) y los 51,6 M de parámetros permiten entrenar y desplegar en una sola GPU consumer, útil para validar pipelines de experimentación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (51,6 M de parámetros, unos 206 MB de pesos) más el coste del encoder visual y los buffers de observación; en la práctica, menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors; integración en el stack LeIsaac/Isaac Sim para evaluación en simulación; no aplican vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. En inferencia con action chunking, la latencia por chunk depende del hardware y del tamaño del chunk, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PickOrange (Nole326) | 51,6 M | Pick-and-place SO101 en LeIsaac | no aplica | no disponible | gated en HF |
| ACT original (Zhao et al., 2023) | ~80 M (según configuración del paper) | Manipulación bimanual de bajo coste | no aplica | MIT (código) | GitHub público |
| Diffusion Policy (Chi et al., 2023) | variable según configuración | Políticas visomotoras por difusión | no aplica | MIT (código) | GitHub público |
| GR00T N1.5 (NVIDIA) | miles de millones (no confirmado) | Modelo fundacional humanoide | no aplica | no disponible | gated en HF |

La comparación con ACT y Diffusion Policy es aproximada: los parámetros exactos dependen de la configuración del encoder visual y de la dimensionalidad de las acciones. PickOrange es una instancia concreta y de pequeño tamaño, no un modelo fundacional.

## Limitaciones y advertencias

- Modelo específico de una única tarea (recoger una naranja) y un único robot (SO101); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Entrenado en simulación (LeIsaac); el rendimiento en el mundo real no está documentado y requeriría ajuste fino y calibración.
- Sin model card, sin licencia declarada y sin resultados de evaluación: riesgo alto de uso en producción sin validación previa.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la auditoría externa.
- Riesgo de sobreajuste al dataset de demostraciones y de fallo ante variaciones de iluminación, posición del objeto o del robot no presentes en el entrenamiento.
- Las etiquetas `zh` y `en` no implican capacidades lingüísticas; no debe interpretarse como modelo multilingüe.
- No apto para generación de texto, código ni tareas de razonamiento general.
- Sin información sobre sesgos, pero al ser un modelo robótico los sesgos relevantes son de distribución de datos (posiciones, objetos, condiciones de simulación), no sociales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nole326/PickOrange
- Dataset asociado: https://huggingface.co/datasets/Nole326/LeIsaac-SO101-PickOrange
- Paper ACT (Action Chunking Transformer): https://arxiv.org/abs/2304.13705
- Paper CVAE (Learning Structured Output Representation): https://arxiv.org/abs/1812.05905
- Paper Soft Actor-Critic: https://arxiv.org/abs/1812.05905
- Paper Deep Residual Learning (ResNet): https://arxiv.org/abs/1512.03385
- Paper GR00T N1.5: https://arxiv.org/abs/2503.14734
