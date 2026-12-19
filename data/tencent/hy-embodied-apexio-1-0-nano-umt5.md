# tencent/Hy-Embodied-Apexio-1.0-nano-umt5

## Resumen

Hy-Embodied-Apexio-1.0-nano-umt5 es el núcleo PerAction preentrenado del tier `nano` de la familia Hy-Embodied-Apexio-1.0 (Hy-Apexio), desarrollada por Tencent Robotics X en colaboración con Futian Laboratory y Tencent Hy Team. Se trata de un modelo orientado a robótica y IA encarnada (embodied AI) que actúa como referencia de capacidad text-only dentro de la familia, combinando un núcleo PerAction de tipo Mixture-of-Transformers con un codificador UMT5-small recortado a 32k tokens como módulo Cognition-Sys1 congelado.

El modelo se entrena desde cero sobre el espacio estado–acción `pose100` de 100 dimensiones para cuerpo completo, compartido por todos los preentrenamientos de la familia, y está pensado como punto de partida para postentrenamiento en un robot concreto: se recorta a la morfología del robot objetivo y se ajusta con demostraciones en formato LeRobot v3. Su relevancia radica en que separa percepción, acción y predicción en expertos diferenciados dentro de una arquitectura MoT compacta (0,47B parámetros PerAction, latencia de acción de 7,8 ms), lo que permite desplegar control reactivo de baja latencia en hardware modesto antes de especializar el modelo.

Los pesos completos del repositorio suman 394.746.333 parámetros en bf16 (aproximadamente 1,0 GB), con licencia Apache-2.0 y pipeline declarado `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + encoder UMT5-small-trim32k con Perceiver pool de profundidad 2 (Cognition-Sys1) |
| Parametros totales | 394.746.333 (metadatos del Hub); 0,47B PerAction + ~35M del encoder UMT5 recortado |
| Parametros activos | No disponible (arquitectura MoT con expertos Perception/Action/Prediction; no se detalla el reparto de activación) |
| Longitud de contexto | No disponible (vocabulario recortado a 32k tokens; no se especifica ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible (modelo text-only orientado a instrucciones; no se listan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, format_version 4) |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers de anchura 768 y profundidad 16 con 12 cabezas de atención, que reparte el cómputo en tres tipos de expertos con multiplicadores de FFN distintos: Perception (×4), Action (×6) y Prediction (×2), sumando 0,47B parámetros PerAction. El módulo Cognition-Sys1 es un encoder UMT5-small con vocabulario recortado a 32k tokens (unos 35M parámetros), cuyo estado se lee mediante un Perceiver pool de profundidad 2 sobre la instrucción en texto plano; en esta variante el encoder está congelado y sus tokens de objetivo se cachean fuera del bucle de control, de modo que la latencia de acción (7,8 ms) no depende de reprocesar la instrucción en cada paso.

El modelo se entrena desde cero sobre el espacio estado–acción `pose100` de 100 dimensiones para cuerpo completo, compartido por todas las encarnaciones de preentrenamiento de la familia, lo que permite transferir el conocimiento a cualquier robot tras un recorte de las proyecciones y un postentrenamiento con demostraciones LeRobot v3. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon etapas de RLHF o DPO; tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El repositorio incluye un `manifest.json` con procedencia y SHA256 de cada fichero, y una configuración YAML con la receta de postentrenamiento de RoboTwin 2.0.

## Capacidades

- Generación de acciones de control robótico en el espacio `pose100` de 100 dimensiones para cuerpo completo, con salida de baja latencia (7,8 ms por acción en el tier `nano`).
- Separación explícita de percepción, acción y predicción mediante expertos especializados dentro del Mixture-of-Transformers.
- Condicionamiento por instrucciones en lenguaje natural a través del encoder UMT5 congelado y su Perceiver pool.
- Modelado de dinámica tipo world model: el experto Prediction sugiere capacidad de anticipar estados futuros, aunque la model card no detalla su uso concreto.
- Punto de partida para postentrenamiento: recorte de proyecciones a la morfología del robot (`apexio-peraction checkpoint init --embodiment`) y ajuste con demostraciones LeRobot v3.
- Soporte de entrenamiento distribuido con `torchrun` (receta de 8 procesos en la documentación).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión ni audio; el modelo es text-only y su salida es acción motora, no texto generativo.

## Casos de uso

- Postentrenamiento para un robot manipulador concreto: descargar los pesos, recortar las proyecciones de 100 dimensiones a la morfología del robot (por ejemplo `robotwin_joint14`) con `apexio-peraction checkpoint init` y ajustar con demostraciones LeRobot v3; el modelo preentrenado aporta una inicialización que evita entrenar desde cero en espacios de acción de alta dimensión.
- Control reactivo de brazos robóticos en tareas de pick-and-place: la latencia de acción de 7,8 ms permite cerrar el bucle de control a frecuencias compatibles con servos de robot de sobremesa, usando la instrucción en texto como condición cacheada fuera del bucle.
- Investigación en world models para robótica: el experto Prediction puede emplearse para estudiar predicción de estados futuros dentro de un pipeline de planificación, comparando el comportamiento de los expertos Perception/Action/Prediction.
- Benchmarking de transferencia entre encarnaciones: al compartir el espacio `pose100`, el checkpoint sirve como referencia text-only para medir cuánto conocimiento transferible aporta el preentrenamiento frente a modelos entrenados solo con el encoder UMT5 congelado o con encoders entrenados (HY-Embodied-0.5, RynnBrain1.1).
- Prototipado en simulación con RoboTwin 2.0: el repositorio incluye la configuración y la receta de postentrenamiento para este simulador, lo que permite validar el pipeline completo (descarga, recorte, entrenamiento, evaluación) antes de pasar a hardware real.
- Base para destilación o ablaciones de arquitectura: al ser el tier más pequeño (0,47B PerAction) y tener el encoder congelado, es adecuado para experimentos de ablación sobre el tamaño del encoder o sobre el número de expertos sin requerir grandes presupuestos de cómputo.
- Integración en pipelines de investigación con requisitos de licencia permisiva: la licencia Apache-2.0 facilita su uso en proyectos académicos e industriales sin restricciones de copyleft, siempre que se respete la dependencia gated de DINOv3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la latencia de acción por tier (7,8 ms para `nano`, 17,5 ms para `s` y 28,1 ms para `m`), sin métricas de éxito en tareas, ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 1,0 GB (394,7M parámetros); con activaciones y el encoder UMT5 congelado, la inferencia cabe holgadamente en GPUs consumer de 8 GB o incluso en GPUs de 4-6 GB si se usa precisión reducida, aunque no se publican cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte bf16 (Ampere o posterior); para postentrenamiento la receta oficial usa `torchrun --nproc_per_node 8`, lo que sugiere nodos de 8 GPU (A100/H100 o similares) para el ajuste completo.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores para inferencia; el postentrenamiento con 8 procesos requiere hardware de datacenter o estaciones multi-GPU.
- Opciones de despliegue: el paquete oficial `apexio-peraction` (instalable con `pip install -e "packages/apexio-peraction[train]"` desde el repositorio de GitHub) sobre PyTorch con `device="cuda"` y `dtype=torch.bfloat16`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no es un LLM generativo de texto sino un núcleo de acción.
- Latencia y throughput estimados: latencia de acción de 7,8 ms por paso en el tier `nano` según la model card; no se publica throughput ni latencia de extremo a extremo incluyendo percepción visual.
- Dependencia externa: el encoder DINOv3 es un repositorio gated que requiere iniciar sesión con `hf auth login` y tener acceso concedido por Meta.

## Comparativa con modelos similares

| Modelo | Tier | Encoder Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-umt5 (este) | nano | UMT5-small-trim32k (congelado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | UMT5-small-trim32k (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |

La comparativa natural es dentro de la propia familia: este checkpoint es la variante text-only de referencia con encoder congelado, frente a las variantes con encoder entrenado (HY-Embodied-0.5 o RynnBrain1.1) y frente a los tiers superiores `s` y `m`, que multiplican los parámetros PerAction y la latencia. No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes, ni de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado, no un agente listo para producción: requiere recorte a la morfología del robot y postentrenamiento con demostraciones antes de usarse en una tarea real.
- No se documentan sesgos conocidos, pero al entrenarse sobre un espacio de acción compartido y sin detalle del dataset, el comportamiento fuera de la distribución de `pose100` es incierto.
- No se especifica la ventana de contexto ni el número de tokens de entrenamiento, lo que dificulta estimar el alcance de las instrucciones que puede manejar.
- No se listan idiomas soportados; el encoder UMT5 recortado a 32k tokens puede degradar el rendimiento en idiomas distintos de los dominantes en su vocabulario.
- Dependencia de un repositorio gated (DINOv3) para el pipeline completo, lo que puede bloquear el despliegue si no se obtiene acceso de Meta.
- Licencia Apache-2.0 permisiva para uso comercial, pero deben respetarse las licencias de los componentes externos (DINOv3 y UMT5).
- No hay soporte documentado para servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama), por lo que la integración en producción exige usar el paquete `apexio-peraction`.
- El número de descargas y likes del repositorio es muy bajo (0 descargas, 1 like en el momento de la consulta), lo que indica que el modelo es reciente y con poca validación comunitaria.
- La latencia de 7,8 ms corresponde solo al núcleo PerAction; no incluye el coste de percepción visual ni de comunicación con el robot.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
- Colección de modelos Hy-Embodied-Apexio-1.0: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Paper (arXiv:2612.13810): https://arxiv.org/abs/2612.13810
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Documentación de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Checkpoint hermano nano-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Checkpoint hermano s-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Checkpoint hermano m-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Checkpoint postentrenado m-hy05-RoboTwin: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
