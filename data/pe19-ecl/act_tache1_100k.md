# pe19-ecl/act_tache1_100k

## Resumen

`act_tache1_100k` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), publicada por el usuario `pe19-ecl` en Hugging Face mediante la librería LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación robótica, la recogida de piezas de LEGO (tarea `tache1_lego_pick`), y ha sido entrenado sobre el dataset `pe19-ecl/tache1_lego_pick`. No es un modelo de lenguaje ni un modelo multimodal de propósito general: es un controlador visuomotor que mapea observaciones (imágenes de cámara y estado del robot) a secuencias cortas de acciones articulares.

La arquitectura ACT, descrita en el artículo arXiv:2304.13705, predice *chunks* de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación de precisión. El checkpoint contiene 51.580.552 parámetros y se distribuye en formato safetensors dentro de un repositorio de 0,2 GB, lo que lo hace ligero y fácil de desplegar en hardware modesto.

Su relevancia actual es la de un ejemplo reproducible de *imitation learning* aplicado a robótica de bajo coste: el flujo de entrenamiento y evaluación con LeRobot permite replicar el pipeline con un robot SO-100/SO-101 y un dataset de teleoperación propio. La licencia Apache 2.0 facilita su reutilización comercial, aunque el modelo solo es válido para la tarea y el entorno con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.580.552 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana de observación definida por la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada/salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de *action chunking*: en lugar de predecir una acción por paso de control, el modelo genera un bloque de acciones futuras a partir de las observaciones actuales. Esto mitiga el problema de los errores compuestos en horizontes largos y permite un control más suave en tareas de manipulación. El artículo original (arXiv:2304.13705) describe también el uso de una técnica de *temporal ensembling* para suavizar las predicciones entre chunks consecutivos.

El entrenamiento se realizó con LeRobot sobre el dataset `pe19-ecl/tache1_lego_pick`, compuesto por demostraciones teleoperadas de la tarea de recogida de LEGO. No se dispone de información sobre el número de episodios, tokens de entrenamiento, composición exacta del dataset ni sobre el uso de RLHF/DPO (no aplicable en este contexto). El nombre del checkpoint (`100k`) sugiere 100.000 pasos de entrenamiento, pero este dato no está confirmado en la model card.

## Capacidades

- Control visuomotor para manipulación robótica: predice secuencias de acciones articulares a partir de observaciones visuales y del estado del robot.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Predicción de *action chunks* para reducir el error acumulado y mejorar la suavidad del movimiento.
- Integración nativa con el ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- Ejecución sobre robots de bajo coste tipo SO-100/SO-101 (según el ejemplo de la model card).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües: es una política específica de tarea.

## Casos de uso

- Recogida automatizada de piezas de LEGO: el modelo ejecuta la tarea `tache1_lego_pick` para la que fue entrenado, integrado en un robot SO-100/SO-101 mediante `lerobot-record` con `--policy.path` apuntando al checkpoint.
- Prototipado de pipelines de imitation learning: sirve como referencia reproducible para validar el flujo de entrenamiento y evaluación de LeRobot antes de entrenar políticas propias.
- Benchmark interno de manipulación: al ser un checkpoint ligero (0,2 GB, ~51,6 M de parámetros), permite comparar configuraciones de cámara,速率 de control o hardware sin grandes costes de infraestructura.
- Educación e investigación en robótica: útil en laboratorios y cursos para demostrar ACT con hardware asequible y datasets pequeños.
- Base para *fine-tuning* en tareas similares de pick-and-place: el checkpoint puede reentrenarse con un dataset propio de recogida de objetos pequeños.
- Pruebas de despliegue en el edge: su tamaño reducido permite ejecutar inferencia en GPUs de consumo o incluso en dispositivos embebidos con aceleración adecuada.
- Validación de entornos simulados: puede evaluarse en simuladores compatibles con LeRobot antes de transferir la política al robot físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 para 51,6 M de parámetros; en la práctica, el consumo depende del encoder visual y del tamaño de las imágenes de entrada (no disponible en la model card).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluidas GTX 1060/1660, RTX 2060/3060/4090; también es viable en CPU para inferencia a baja frecuencia.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del checkpoint (0,2 GB).
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pe19-ecl/act_tache1_100k` | 51,6 M | no disponible | Pick de LEGO (tarea única) | Apache 2.0 | Hugging Face |
| Políticas ACT de referencia en LeRobot | no disponible | no disponible | Manipulación genérica | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy | no disponible | no disponible | Manipulación visuomotora | según checkpoint | Hugging Face / LeRobot |
| Políticas VQ-BeT | no disponible | no disponible | Manipulación visuomotora | según checkpoint | Hugging Face / LeRobot |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con estas alternativas; la comparación es únicamente categórica (misma familia de políticas de imitación integradas en LeRobot).

## Limitaciones y advertencias

- Modelo específico de tarea: solo es válido para la tarea `tache1_lego_pick` y el entorno de entrenamiento; no generaliza a otros objetos, posiciones o robots sin reentrenamiento.
- Sin datos de evaluación publicados: no hay tasas de éxito ni métricas que permitan estimar su fiabilidad en producción.
- Sensible a cambios de dominio: variaciones de iluminación, fondo, cámara o calibración del robot pueden degradar el rendimiento.
- Riesgo de sobreajuste al dataset de teleoperación: el dataset es pequeño y de un único operador, por lo que puede heredar sesgos de estilo de manipulación.
- Sin capacidades de lenguaje, razonamiento ni tool calling: no debe emplearse fuera del contexto robótico.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la procedencia del dataset asociado antes de un despliegue comercial.
- Fecha de creación futura en el repositorio (2026-12-12): conviene verificar la integridad y vigencia del checkpoint antes de usarlo.
- Sin información sobre cuantizaciones ni despliegue en entornos de producción de alta frecuencia de control.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pe19-ecl/act_tache1_100k
- Dataset asociado: https://huggingface.co/datasets/pe19-ecl/tache1_lego_pick
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
