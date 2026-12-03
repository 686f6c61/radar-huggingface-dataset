# ussssss/classify_tokens_2x2_policy

## Resumen

`classify_tokens_2x2_policy` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. El modelo lo publica el usuario `ussssss` en Hugging Face mediante la librería LeRobot de Hugging Face y está entrenado sobre el dataset `ussssss/classify_tokens_2x2`.

El modelo resuelve el problema clásico de control robótico por imitación: a partir de observaciones visuales y del estado del robot, genera comandos de acción de baja dimensión para ejecutar tareas manipulativas aprendidas de demostraciones teleoperadas. ACT se apoya en un transformer con un codificador visual y un decodificador que produce un horizonte de acciones de forma paralela, lo que reduce el error de acumulación típico de las políticas paso a paso.

Con 51.586.694 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware modesto. Su relevancia radica en que ejemplifica el flujo actual de LeRobot: entrenar políticas de imitación con un comando y desplegarlas en robots de bajo coste como el SO-100, sin necesidad de infraestructura de entrenamiento a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.586.694 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un backbone de visión (habitualmente ResNet) que codifica las imágenes de las cámaras con un transformer encoder-decoder que fusiona la observación visual con el estado propioceptivo del robot (posiciones articulares) y predice un chunk de acciones futuras de forma conjunta. Esta predicción por chunks mitiga el problema de la varianza en la predicción paso a paso y permite un control más estable.

El entrenamiento se realiza sobre el dataset `ussssss/classify_tokens_2x2`, compuesto por episodios teleoperados recogidos con LeRobot. El nombre del dataset sugiere una tarea de clasificación o manipulación de tokens en una disposición 2x2, aunque la model card no detalla la composición exacta, el número de episodios ni el número de tokens de entrenamiento. No se documenta el uso de RLHF, DPO ni de técnicas de refinamiento posteriores; se trata de aprendizaje supervisado por imitación puro. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de comandos de acción robótica de baja dimensión a partir de observaciones visuales y del estado del robot.
- Predicción de chunks de acciones (horizonte corto) para control manipulativo estable.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- Ejecución en robots tipo SO-100 follower mediante `lerobot-record`.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingües, de visión general ni de audio.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Manipulación de objetos en disposición 2x2: el modelo ejecuta la tarea de clasificación o colocación de tokens para la que fue entrenado, recibiendo imágenes de cámara y devolviendo comandos articulares.
- Investigación en aprendizaje por imitación: sirve como política de referencia para comparar variantes de ACT, cambios en el dataset o configuraciones de entrenamiento dentro de LeRobot.
- Prototipado rápido de robots de bajo coste: con 51,6 M de parámetros y 0,4 GB de pesos, se puede desplegar en un SO-100 conectado a un PC con GPU consumer para validar pipelines completos.
- Evaluación reproducible de políticas: el flujo `lerobot-record` con prefijo `eval_` permite generar datasets de evaluación estandarizados y medir tasas de éxito.
- Docencia y formación: ejemplo didáctico de extremo a extremo de un pipeline de robótica con imitación, desde la recogida de datos teleoperados hasta la inferencia.
- Base para fine-tuning en tareas similares: al ser un checkpoint ACT de tamaño reducido, puede reentrenarse con nuevos datasets de manipulación sin grandes requisitos de cómputo.
- Automatización de tareas repetitivas de pick-and-place en entornos controlados de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precisión completa (51,6 M de parámetros en safetensors, 0,4 GB de pesos); el consumo real depende del backbone visual y del tamaño de las imágenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; se ha documentado el uso de `--policy.device=cuda` en el flujo de LeRobot.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), PyTorch nativo; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada; en ACT la latencia viene dominada por el backbone visual y el tamaño del chunk de acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| classify_tokens_2x2_policy (ACT) | 51,6 M | no aplica | Imitación robótica (chunks de acción) | apache-2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable (decenas de M) | no aplica | Imitación robótica | apache-2.0 | Hugging Face |
| Políticas Diffusion Policy | variable | no aplica | Imitación robótica (difusión) | variable | Hugging Face |
| Políticas VQ-BeT / BET | variable | no aplica | Imitación robótica (discretización) | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo específico para una única tarea (`classify_tokens_2x2`); no generaliza a otras tareas sin reentrenamiento.
- Sin datos publicados sobre sesgos, tasas de éxito ni robustez ante cambios de iluminación, posición de cámara u objetos.
- Riesgo de fallo por sobreajuste al dataset de demostraciones, especialmente si la distribución de estados en producción difiere de la de entrenamiento.
- No procesa lenguaje ni texto; las etiquetas de idioma no aplican.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en entornos reales.
- No se documentan limitaciones de contexto en el sentido de los LLM, pero la ventana de observación y el horizonte de acciones están fijados por la configuración de entrenamiento.
- Para producción se recomienda validar la política en el robot objetivo y monitorizar la tasa de éxito antes de desplegarla de forma autónoma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ussssss/classify_tokens_2x2_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/ussssss/classify_tokens_2x2
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
