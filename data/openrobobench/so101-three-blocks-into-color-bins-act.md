# openrobobench/so101-three-blocks-into-color-bins-act

## Resumen

`openrobobench/so101-three-blocks-into-color-bins-act` es una política de robótica de imitación entrenada con el algoritmo ACT (Action Chunking Transformer) de LeRobot y publicada por OpenRoboBench. No es un modelo de lenguaje: recibe imágenes de dos cámaras (frontal y de muñeca) y las seis posiciones articulares actuales de un brazo SO-ARM101, y devuelve seis objetivos articulares para ejecutar la tarea de colocar tres bloques en contenedores de colores.

Es el modelo de referencia (baseline) de la misión pública M02 de OpenRoboBench, `so101_back_sim.three_blocks_into_color_bins_row_shuffled`. Su función principal es servir de punto de control para validar que el servidor de políticas, la conexión y la evaluación de práctica funcionan antes de sustituirlo por un modelo propio; no está ajustado para ganar la competición.

Tiene 51.668.614 parámetros almacenados en `model.safetensors`, un repo de 0,2 GB y se carga con LeRobot v0.7.0 mediante `lerobot-policy-server`. La relevancia actual es ser un baseline reproducible y con licencia permisiva (CC BY 4.0) para evaluación comparativa de políticas robóticas en simulación, con una puntuación oficial del 69 % (138/200 episodios, rango del 95 %: 62–75 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone visual ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; trabaja con fragmentos de 100 acciones por predicción (chunk) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponibles (modelo de robótica, no de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (`model.safetensors`), con preprocesador y postprocesador en JSON y safetensors |

## Arquitectura y entrenamiento

ACT es un transformer de imitación con backbone visual ResNet-18 inicializado con pesos ImageNet de torchvision. Ejecuta fragmentos completos de 100 acciones por predicción sin ensamblado temporal, tal como se usa en la tabla de clasificación. Es posible activar el ensamblado temporal ajustando `temporal_ensemble_coeff` a 0,05 y `n_action_steps` a 1 en `config.json`; en ese caso predice en cada paso, recomienda GPU y puede perder éxito en misiones precisas como M03 (apilamiento).

El entrenamiento se realizó con 360 demostraciones de la misión grabadas en simulación (164.072 fotogramas a 30 fps), durante 60.000 pasos con tamaño de lote 16, optimizador AdamW y tasa de aprendizaje 1e-05. Las entradas son imágenes de cámara frontal y de muñeca más las seis posiciones articulares, y la salida son seis objetivos articulares. No se describe uso de RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Control robótico por imitación para la tarea concreta de colocar tres bloques en contenedores de colores (misión M02).
- Predicción de fragmentos de 100 acciones (action chunking) a partir de dos vistas de cámara y el estado articular.
- Salida de seis objetivos articulares para un brazo SO-ARM101.
- Ejecución en simulación mediante el kit público `so101_back_sim.three_blocks_into_color_bins_row_shuffled`.
- Integración con LeRobot v0.7.0 vía `lerobot-policy-server`.
- Ensamblado temporal opcional configurable en `config.json`.
- Sin capacidades de lenguaje, visión general, tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Validación de infraestructura de evaluación: antes de subir un modelo propio, sirve para comprobar que el servidor de políticas, la conexión y las semillas de práctica funcionan, ejecutando diez episodios con `run_public_seeds.py`.
- Reproducción del baseline de la misión M02: permite replicar la puntuación oficial del 69 % (138/200 episodios) con los mismos fragmentos de 100 acciones que la tabla de clasificación.
- Comparativa controlada de políticas propias: al ser la referencia fija de la tabla, cualquier checkpoint de LeRobot puede sustituirlo en el mismo kit y compararse en igualdad de condiciones.
- Desarrollo de pipelines de imitación con ACT: sirve como ejemplo de configuración completa (preprocesador, normalizador, postprocesador y pesos) para entrenar variantes en nuevas misiones.
- Aprendizaje y docencia en robótica: permite estudiar el comportamiento de action chunking y ensamblado temporal en una tarea de manipulación concreta sin necesidad de robot físico.
- Prueba de flujos de envío a competición: siguiendo la guía de envío y el `server.yaml` de la página de submit, permite ensayar de extremo a extremo el proceso de participación en la tabla de clasificación.

## Benchmarks y rendimiento

Puntuación oficial del baseline en la misión M02 de OpenRoboBench:

| Benchmark | Resultado |
|---|---|
| Misión M02, semillas ocultas de la evaluación oficial | 69 % (138/200 episodios), rango del 95 %: 62–75 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican) en la información disponible.

## Requisitos de hardware

- Con el kit de evaluación, `UV_TORCH_BACKEND=auto` instala la versión CUDA de PyTorch si hay controlador de NVIDIA y la versión de CPU en caso contrario; el README indica Linux o Mac con Apple silicon.
- Para ejecutar fragmentos de 100 acciones sin ensamblado temporal no se especifica GPU como requisito; con ensamblado temporal activado (`n_action_steps` = 1) se recomienda GPU.
- VRAM estimada: no disponible. El repo ocupa 0,2 GB y los pesos pesan 51,7 M de parámetros, pero no se detalla el pico de memoria por episodio.
- GPU concretas recomendadas: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / accion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openrobobench/so101-three-blocks-into-color-bins-act | 51.668.614 | fragmentos de 100 acciones | 69 % en misión M02 | CC BY 4.0 | Hugging Face, LeRobot v0.7.0 |
| Checkpoints de usuarios de LeRobot en la misión M02 | no disponible | no disponible | no disponible | no disponible | tabla de clasificación de OpenRoboBench |
| Otros modelos de la misma categoría (políticas robóticas SO-101) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de comparación detallados en la información proporcionada más allá de las referencias cruzadas de las misiones M02 y M03 de OpenRoboBench.

## Limitaciones y advertencias

- Modelo de tarea específica: solo está entrenado para la misión de los tres bloques en contenedores de colores sobre SO-ARM101 en simulación; no generaliza a otras tareas ni a hardware real sin datos adicionales.
- No es un modelo de lenguaje: no tiene capacidades de texto, multilingües ni de razonamiento simbólico.
- Al ser un baseline no ajustado, su 69 % deja margen de mejora; no debe interpretarse como rendimiento máximo de ACT.
- El ensamblado temporal puede degradar misiones precisas como el apilamiento (M03).
- Riesgo de sobreajuste a la distribución de las 360 demostraciones simuladas; no se reportan pruebas en entorno físico.
- Licencia CC BY 4.0: permite uso comercial y derivados, pero exige atribución con el texto indicado ("OpenRoboBench baseline (so101_m02_act)").
- LeRobot (Apache-2.0) no se incluye en el repo; el backbone Visual parte de pesos ImageNet ResNet-18 (BSD-3-Clause) ya integrados en `model.safetensors`.
- Requiere uv 0.8 o superior para ejecutar el kit de práctica.
- No se han documentado sesgos ni tasas de fallo por tipo de error en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openrobobench/so101-three-blocks-into-color-bins-act
- Dataset: https://huggingface.co/datasets/openrobobench/so101-three-blocks-into-color-bins
- Misión M02 y tabla de clasificación: https://openrobobench.org/board/10?utm_source=huggingface&utm_medium=card
- Guía de envío y evaluación: https://openrobobench.org/guide
- Página de envío: https://openrobobench.org/submit
- Sitio principal: https://openrobobench.org
- Kit de práctica: https://openrobobench.org/kits/so101_back_sim.three_blocks_into_color_bins_row_shuffled.tar.gz
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
