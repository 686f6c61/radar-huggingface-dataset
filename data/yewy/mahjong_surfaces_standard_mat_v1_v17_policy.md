# Yewy/mahjong_surfaces_standard_mat_v1_v17_policy

## Resumen

`mahjong_surfaces_standard_mat_v1_v17_policy` es una política de aprendizaje por imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot y publicada por el usuario Yewy en Hugging Face. No es un modelo de lenguaje: es un controlador robótico que traduce observaciones visuales y el estado del robot en secuencias cortas de acciones (chunks), pensado para manipular piezas de mahjong sobre una superficie estándar. El modelo se distribuye en formato safetensors con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación reproducible, no de un modelo de propósito general. Su interés radica en que ejemplifica el flujo completo de LeRobot (entrenamiento desde un dataset propio, publicación en el Hub y evaluación con `lerobot-record`) aplicado a una tarea de manipulación concreta con el brazo SO-101 y la plataforma LeKiwi. La licencia Apache 2.0 facilita su reutilización y modificación.

La información disponible es la de la model card y los metadatos del Hub; no se han publicado resultados de benchmarks, detalles del dataset de entrenamiento ni métricas de éxito en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de aprendizaje por imitación |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo opera por pasos de control, no por ventana de tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB, librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705 que predice chunks de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y suele elevar la tasa de éxito en tareas de manipulación. La política combina un codificador visual con un transformer que genera secuencias de acciones; en este caso concreto, el modelo está asociado a la tarea de manipular superficies y piezas de mahjong con el robot SO-101 y la plataforma LeKiwi.

El entrenamiento se realizó con LeRobot a partir del dataset `Yewy/mahjong_surfaces_standard_mat_v1_v17_224`, presumiblemente capturado mediante teleoperación. No se dispone en la información proporcionada del número de episodios, de la composición del dataset, de si hubo aumento de datos ni de la configuración exacta de hiperparámetros (tamaño de chunk, resolución de entrada, número de cámaras). Tampoco se documenta si se aplicaron técnicas adicionales de regularización o *temporal ensembling* en la inferencia.

## Capacidades

- Control robótico por imitación: genera chunks de acciones a partir de observaciones visuales y del estado del robot.
- Manipulación de objetos sobre superficie plana: la tarea declarada es el manejo de piezas y superficies de mahjong.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Compatibilidad con el brazo SO-101 (el ejemplo de evaluación usa `robot.type=so100_follower`) y con la plataforma LeKiwi según las etiquetas del modelo.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de imitación: sirve como punto de partida para replicar el pipeline de ACT con LeRobot y comparar configuraciones de entrenamiento sobre el mismo dataset.
- Automatización de tareas de pick-and-place con SO-101: el modelo puede desplegarse en un brazo SO-101 para recoger y colocar piezas de mahjong sobre una superficie estandarizada, siempre que el entorno coincida con el de entrenamiento.
- Base para *fine-tuning* en tareas de manipulación similares: al ser Apache 2.0 y estar en safetensors, se puede reentrenar con un dataset propio de objetos planos y reutilizar la arquitectura ACT.
- Evaluación de políticas en laboratorio: útil para medir tasas de éxito con `lerobot-record` y `--episodes=10` antes de escalar a configuraciones mayores.
- Docencia y demostraciones de aprendizaje por imitación: el tamaño reducido (0,2 GB) y los 51,7 M de parámetros permiten ejecutarlo en hardware modesto para clases o talleres.
- Integración en pipelines de investigación con LeKiwi: como política de referencia para tareas de manipulación móvil en las que el robot debe operar sobre superficies delimitadas.
- Pruebas de robustez ante variaciones de iluminación o posición: al ser un modelo pequeño, es adecuado para experimentos controlados de *domain randomization* sin un coste computacional elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (51,7 M de parámetros en safetensors, repo de 0,2 GB); no se dispone de cifras oficiales de consumo en runtime.
- GPU recomendadas: cualquier GPU con CUDA compatible con PyTorch; el ejemplo de la model card usa `--policy.device=cuda`. Para entrenamiento se recomienda al menos una GPU de gama media; no se especifica modelo concreto.
- Cabe en GPU de consumo: sí, por el tamaño del modelo, aunque el cuello de botella real será el codificador visual y el bucle de control en tiempo real.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de checkpoints locales o del Hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yewy/mahjong_surfaces_standard_mat_v1_v17_policy | ACT | 51,7 M | no aplica | Apache 2.0 | Hugging Face |
| Políticas ACT genéricas de LeRobot | ACT | variable según checkpoint | no aplica | según checkpoint | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | Diffusion Policy | variable | no aplica | según checkpoint | Hugging Face |
| Políticas VQ-BeT (LeRobot) | VQ-BeT | variable | no aplica | según checkpoint | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una tarea y un entorno concretos (superficie estándar de mahjong); fuera de esa distribución su tasa de éxito será previsiblemente baja.
- Sin métricas publicadas: no hay tasas de éxito, curvas de aprendizaje ni comparaciones con baselines, lo que impide evaluar su calidad sin reproducir la evaluación.
- Dependencia de la configuración hardware: cambios en la cámara, la iluminación, la altura o el robot pueden degradar el rendimiento; no se documenta el *setup* exacto de captura.
- Riesgo de sobreajuste al dataset: con un único dataset y sin información sobre su tamaño, es probable que la política memorice posiciones y trayectorias específicas.
- Sin capacidades de lenguaje ni razonamiento simbólico: no debe emplearse para tareas de NLP, tool calling o agentes conversacionales.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar las obligaciones de atribución.
- Fecha de creación futura en los metadatos (2026-11-28): conviene verificar la integridad del repositorio antes de usarlo en producción.
- Sin información sobre sesgos: al ser un modelo robótico, los sesgos relevantes serían de distribución de datos (posiciones, colores, texturas) y no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yewy/mahjong_surfaces_standard_mat_v1_v17_policy
- Dataset asociado: https://huggingface.co/datasets/Yewy/mahjong_surfaces_standard_mat_v1_v17_224
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
