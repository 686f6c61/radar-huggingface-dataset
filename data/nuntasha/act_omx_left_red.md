# nuntasha/act_omx_left_red

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para control robótico que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. Este repositorio concreto, `nuntasha/act_omx_left_red`, es una política entrenada con LeRobot sobre el dataset `nuntasha/omx_left_red` y publicada en Hugging Face con licencia Apache 2.0. El modelo está pensado para ser ejecutado sobre un robot seguidor tipo SO-100 (o similar) mediante el stack de LeRobot.

El modelo resuelve el problema de la manipulación robótica imitando demostraciones teleoperadas: en lugar de programar trayectorias a mano, se aprende una política que mapea observaciones visuales y de estado a comandos de actuadores. La predicción por chunks reduce el error de acumulación y mejora la estabilidad frente a métodos que predicen un único paso, a costa de requerir un horizonte de acción bien definido.

Con 51.668.614 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo pequeño que cabe holgadamente en GPUs de consumo. Su relevancia actual radica en que LeRobot está democratizando el entrenamiento de políticas robóticas de extremo a extremo, y este checkpoint es un ejemplo reproducible de ese flujo de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de observaciones configurada en LeRobot) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Dataset de entrenamiento | `nuntasha/omx_left_red` |
| Tarea | robotics (pipeline_tag) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

ACT es una arquitectura transformer diseñada para aprendizaje por imitación. En lugar de predecir una única acción por paso de tiempo, el modelo predice un chunk de acciones futuras a partir de una ventana de observaciones (típicamente imágenes de cámaras y estado de las articulaciones). Esta formulación mitiga el problema de la acumulación de errores en tareas de horizonte largo y permite un control más suave. La implementación concreta sigue la del paper *Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware* (arXiv:2304.13705) y se entrena a través del pipeline de LeRobot.

El entrenamiento se realizó sobre el dataset `nuntasha/omx_left_red`, cuyos detalles de composición (número de episodios, número de demostraciones, frecuencia de muestreo) no están documentados en la información disponible. No se especifica el número de tokens ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo de robótica por imitación supervisada. La innovación principal es el propio mecanismo de action chunking, que reduce la frecuencia efectiva de decisión y mejora la estabilidad de la política.

## Capacidades

- Control robótico por imitación: genera comandos de actuadores a partir de observaciones visuales y de estado.
- Predicción de chunks de acciones: emite secuencias cortas de acciones en lugar de pasos individuales.
- Integración con LeRobot: entrenamiento, evaluación e inferencia mediante `lerobot-train` y `lerobot-record`.
- Compatibilidad con robots seguidores tipo SO-100 (`so100_follower` en los ejemplos de la model card).
- Ejecución en GPU de consumo: el tamaño del modelo permite inferencia en tiempo real en hardware asequible.
- No soporta tool calling, agentes multi-paso, capacidades multilingües ni visión general: es un modelo específico de política robótica.

## Casos de uso

- Manipulación robótica de laboratorio: replicar tareas de pick-and-place aprendidas de demostraciones teleoperadas sobre un brazo SO-100, usando `lerobot-record` para evaluar la política en episodios controlados.
- Prototipado rápido de políticas: entrenar una política ACT desde cero con `lerobot-train` sobre un dataset propio y comparar la tasa de éxito con este checkpoint como línea base.
- Investigación en aprendizaje por imitación: usar este modelo como referencia reproducible para estudiar el efecto del action chunking frente a políticas de paso único.
- Automatización de tareas repetitivas de bajo coste: desplegar el modelo en un robot de sobremesa para tareas de clasificación o traslado de objetos en entornos controlados.
- Docencia y formación: emplear el checkpoint y el dataset asociado como ejemplo didáctico del flujo completo de LeRobot, desde la recogida de datos hasta la inferencia.
- Evaluación comparativa de datasets: al estar entrenado sobre `nuntasha/omx_left_red`, sirve para medir cómo varía el rendimiento al cambiar la composición de las demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (51,7 M de parámetros) y el tamaño del repositorio (0,4 GB); en la práctica el cuello de botella es el procesamiento de imágenes de las cámaras, no los pesos.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es lo suficientemente pequeño como para no necesitar hardware de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso podría ejecutarse en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch/CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la frecuencia de control del robot y del hardware de captura de imágenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuntasha/act_omx_left_red | 51,7 M | no disponible | Política ACT para SO-100 | Apache 2.0 | Hugging Face (134 descargas) |
| Políticas ACT de LeRobot (checkpoints oficiales) | variable | no disponible | Políticas ACT de referencia | Apache 2.0 | Hugging Face / docs LeRobot |
| Diffusion Policy (implementaciones LeRobot) | variable | no disponible | Políticas por difusión para manipulación | según implementación | Hugging Face / repositorios |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo es útil para la tarea y el robot con los que fue entrenado; no generaliza a otras morfologías ni entornos sin reentrenamiento.
- Dependencia del dataset: el rendimiento está acotado por la calidad y diversidad de `nuntasha/omx_left_red`, cuyos detalles no están documentados.
- Sin datos de evaluación: no se publican tasas de éxito, curvas de aprendizaje ni comparaciones, lo que dificulta valorar su idoneidad en producción.
- Riesgo de sobreajuste a condiciones de iluminación, posiciones de cámara y disposición de objetos presentes en las demostraciones.
- Sin capacidades lingüísticas ni de razonamiento simbólico: no admite instrucciones en lenguaje natural ni tool calling.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la procedencia del dataset antes de desplegar.
- Fecha de creación futura en los metadatos (2026-11-19): conviene confirmar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nuntasha/act_omx_left_red
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/nuntasha/omx_left_red
