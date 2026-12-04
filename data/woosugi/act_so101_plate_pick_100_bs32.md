# woosugi/act_so101_plate_pick_100_bs32

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control robotico que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error acumulado y mejora la estabilidad en tareas de manipulacion. Este checkpoint concreto, `woosugi/act_so101_plate_pick_100_bs32`, ha sido entrenado con LeRobot sobre el dataset `woosugi/so101_plate_pick_50` para la tarea de recoger un plato con un robot SO101.

El modelo es un transformer pequeno (51,67 millones de parametros) que consume observaciones visuales y de estado del robot y produce comandos de accion de baja dimension. Es relevante para quien trabaja en robotica de bajo coste con brazos SO100/SO101, ya que permite reproducir un pipeline completo de entrenamiento e inferencia con herramientas open source (LeRobot) y pesos en safetensors.

Se trata de un artefacto de investigacion con cero descargas y sin metricas publicadas; su interes es practico como ejemplo reproducible de entrenamiento de politicas de imitacion, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer encoder-decoder con cabeza de prediccion de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: politica de imitacion, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT sigue el paper "Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware" (arXiv:2304.13705). La politica combina un backbone visual (tipo ResNet) que extrae caracteristicas de las imagenes de camara, un encoder transformer que fusiona observaciones visuales y el estado de las articulaciones, y un decoder transformer que genera un chunk de acciones futuras. Predecir chunks en lugar de pasos individuales mitiga el problema de compounding error tipico de las politicas reactivas y permite ejecutar movimientos mas suaves.

El entrenamiento es de imitacion supervisada sobre teleoperacion: el dataset `woosugi/so101_plate_pick_50` contiene demostraciones de la tarea de recoger un plato con un brazo SO101. El checkpoint se ha generado con `lerobot-train` usando `--policy.type=act`, batch size 32 (segun el nombre del repositorio) y 100 episodios o pasos de entrenamiento (la nomenclatura del ID sugiere `100` y `bs32`). No se dispone de informacion sobre numero de tokens, composicion del dataset, ni si se aplico RLHF o DPO (no aplica en este paradigma).

## Capacidades

- Generacion de chunks de acciones de control para un brazo robotico SO101 en la tarea de recoger un plato.
- Procesamiento de observaciones multimodales: imagenes de camara y estado de articulaciones del robot.
- Aprendizaje por imitacion a partir de demostraciones teleoperadas.
- Inferencia en tiempo real mediante `lerobot-record` con politica cargada desde checkpoint local o del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Recogida de objetos con brazo SO101: el modelo ejecuta la politica entrenada para aproximarse, agarrar y levantar un plato; es su unico dominio entrenado y el escenario de validacion directo.
- Reproduccion de experimentos de imitacion: sirve como checkpoint de referencia para comparar hiperparametros (batch size, numero de episodios) en el mismo dataset.
- Base para fine-tuning en tareas similares: al estar en formato safetensors y con licencia Apache 2.0, se puede reentrenar con `lerobot-train` sobre nuevos datasets de pick-and-place.
- Docencia y prototipado en robotica de bajo coste: permite montar un pipeline completo (dataset, entrenamiento, evaluacion) con hardware SO100/SO101 y LeRobot en laboratorios con presupuesto limitado.
- Evaluacion de robustez visual: al depender de camaras, se puede usar para medir como afectan cambios de iluminacion o posicion del objeto al exito de la politica.
- Integracion en bancos de pruebas de politicas: util como baseline ACT en comparativas contra otros metodos de LeRobot (diffusion policy, VQ-BeT) sobre la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,67 millones de parametros el modelo cabe holgadamente en GPUs de 4-8 GB en precision completa.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060, RTX 4090, A100, H100); para entrenamiento se recomienda al menos 8-16 GB de VRAM por el batch de imagenes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna; tambien es viable en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), con soporte de checkpoints locales o del Hub; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del hardware, la frecuencia de las camaras y el controlador del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_plate_pick_100_bs32 (este) | 51,67 M | no aplica | Pick de plato con SO101 | Apache 2.0 | Hugging Face (0 descargas) |
| ACT original (paper 2304.13705) | no disponible | no aplica | Manipulacion bimanual de bajo coste | no disponible | Codigo y pesos en el repo del paper |
| Diffusion Policy | no disponible | no aplica | Politicas de imitacion basadas en difusion | no disponible | Implementaciones en LeRobot y repos publicos |
| VQ-BeT | no disponible | no aplica | Politicas de imitacion con cuantizacion vectorial | no disponible | Implementacion en LeRobot |

## Limitaciones y advertencias

- Entrenado exclusivamente para una tarea (recoger un plato) y un robot (SO101); no generaliza a otros objetos, entornos o morfologias sin reentrenamiento.
- Sin benchmarks ni descargas: no hay evidencia publica de tasa de exito; el rendimiento debe validarse localmente con `lerobot-record`.
- Sensible a cambios de camara, iluminacion y posicion inicial del objeto; el dominio de entrenamiento es estrecho.
- Riesgo de sobreajuste con solo 50 episodios de dataset (segun el nombre del dataset) y posible compounding error si el chunk se ejecuta en entornos distintos.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad de seguridad en la operacion fisica del robot.
- No procesa lenguaje ni instrucciones textuales; no es adecuado como asistente conversacional ni para tareas de vision general.
- La fecha de creacion indicada (2026-12-04) es futura respecto a la informacion habitual del Hub; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woosugi/act_so101_plate_pick_100_bs32
- Dataset de entrenamiento: https://huggingface.co/datasets/woosugi/so101_plate_pick_50
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento de politicas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
