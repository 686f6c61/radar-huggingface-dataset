# tencent/Hy-Embodied-Apexio-1.0-s-hy05

## Resumen

Hy-Embodied-Apexio-1.0-s-hy05 es un modelo preentrenado de robótica y IA encarnada (embodied AI) desarrollado por Tencent Robotics X, Futian Laboratory y el equipo Tencent Hy. Forma parte de la familia Hy-Embodied-Apexio-1.0 y corresponde al tier `s`, con HY-Embodied-0.5 como módulo de cognición (Cognition-Sys1). Su propósito es servir como punto de partida para el postentrenamiento en un robot objetivo: el modelo se entrena desde cero en un espacio de estado-acción de cuerpo completo de 100 dimensiones denominado `pose100`, compartido por todos los cuerpos de preentrenamiento, y después se recorta a la morfología del robot concreto.

Arquitectura: el núcleo PerAction es un Mixture-of-Transformers de anchura 1024 y profundidad 28 (16 cabezas), con expertos de percepción, acción y predicción (multiplicadores FFN 4/6/2) y 1,46B de parámetros PerAction. El módulo Cognition-Sys1 es un VLM MoT HY-Embodied-0.5 (4B totales, 2,2B activos) que se lee como 32 tokens de registro en secuencia. Los pesos totales del repositorio suman 4.966.301.368 parámetros en bf16 (10,0 GB).

Es relevante porque propone un enfoque de modelo del mundo con flow-matching y una interfaz de acción latente de 17,5 ms de latencia, orientado a operaciones interactivas continuas ("always-on") en robótica, con una familia de checkpoints de distintos tamaños (nano, s, m) y distintas opciones de módulo de cognición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core: width 1024 x depth 28, 16 heads) + Cognition-Sys1 VLM MoT (HY-Embodied-0.5) |
| Parametros totales | 4.966.301.368 (pesos completos en el Hub, bf16) |
| Parametros activos | 1,46B en PerAction; 2,2B activos de 4B totales en Cognition-Sys1 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con LICENSE_Tencent_HY y NOTICE adicionales derivados de HY-Embodied-0.5) |
| Formato de pesos | safetensors (bf16, format_version 4) |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers con tres tipos de expertos (Perception, Action y Prediction) con multiplicadores FFN de 4, 6 y 2 respectivamente, anchura 1024, profundidad 28 y 16 cabezas de atención. El módulo Cognition-Sys1 es un VLM MoT HY-Embodied-0.5 (4B totales, 2,2B activos) que se lee como 32 tokens de registro insertados en secuencia; sus embeddings de vocabulario se mantienen congelados y se entrena con una tasa de aprendizaje de 0,1x. Los tokens de objetivo (goal tokens) de Cognition-Sys1 se cachean fuera del bucle de control, de modo que no penalizan la latencia de acción.

El modelo se entrena desde cero sobre el espacio de estado-acción `pose100` de 100 dimensiones, compartido por todos los cuerpos de preentrenamiento, y utiliza flow-matching como formulación de modelado. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es la separación entre un módulo de cognición de alto nivel (que aporta objetivos y contexto visual) y un núcleo de acción de baja latencia (17,5 ms), con un proceso de postentrenamiento específico por robot mediante recorte de las proyecciones de 100 dimensiones y ajuste en demostraciones LeRobot v3.

## Capacidades

- Generación de acciones motoras de cuerpo completo en el espacio `pose100` de 100 dimensiones.
- Percepción visual y codificación de imágenes mediante el VLM Cognition-Sys1 (HY-Embodied-0.5) y un encoder DINOv3.
- Razonamiento de alto nivel para objetivos y planificación a través del módulo de cognición.
- Modelado de mundo y predicción de estados futuros mediante el experto Prediction y flow-matching.
- Operación continua ("always-on") con latencia de acción de 17,5 ms por paso.
- Postentrenamiento y adaptación a morfologías robóticas concretas mediante `apexio-peraction checkpoint init` y recorte de proyecciones.
- Soporte de demostraciones en formato LeRobot v3 para ajuste fino.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible (el modelo no es un LLM de texto general).
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Postentrenamiento para un robot humanoide o manipulador concreto: se descarga el checkpoint, se recorta el espacio `pose100` a la morfología del robot con `apexio-peraction checkpoint init --embodiment` y se ajusta en las demostraciones del robot. Es el flujo previsto por el autor y aprovecha el preentrenamiento compartido entre cuerpos.
- Manipulación robótica en simulación (RoboTwin 2.0): el repositorio incluye la receta de postentrenamiento para RoboTwin con `robotwin_joint14`, lo que permite entrenar políticas de manipulación bimanual en entornos simulados antes de transferir a hardware.
- Control de robots de servicio en operaciones interactivas continuas: la latencia de 17,5 ms por paso y el diseño "always-on" permiten bucles de control de alta frecuencia con percepción visual continua.
- Investigación en modelos del mundo para robótica: el experto Prediction y la formulación flow-matching permiten estudiar la predicción de estados futuros y la planificación basada en modelo.
- Evaluación comparativa de módulos de cognición: la familia ofrece variantes con HY-Embodied-0.5, RynnBrain1.1-2B y UMT5-small-trim32k, lo que permite medir el impacto del módulo de cognición en el rendimiento de la política.
- Generación de trayectorias y poses para animación o simulación física: el espacio `pose100` de cuerpo completo puede alimentar simuladores y pipelines de captura de movimiento.
- Prototipado de agentes encarnados con objetivos de alto nivel: Cognition-Sys1 procesa instrucciones y contexto visual y los traduce en tokens de objetivo que el núcleo PerAction ejecuta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,0 GB en bf16; en inferencia con pesos bf16 se estima un mínimo de ~10-12 GB de VRAM para el conjunto completo (PerAction + Cognition-Sys1), aunque no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, una GPU con 16-24 GB (RTX 4090, A10G, L40S) debería ser suficiente para inferencia en bf16; para postentrenamiento se recomienda multi-GPU (el ejemplo del autor usa `torchrun --nproc_per_node 8`).
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) y GPUs de 16 GB o más, aunque no hay confirmación oficial.
- Opciones de despliegue: el paquete `apexio-peraction` del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no es un LLM de texto).
- Latencia: 17,5 ms por paso de acción en el tier `s` (dato del autor); throughput no disponible.
- Requisito adicional: el encoder DINOv3 es un repositorio con acceso restringido (gated) y requiere autenticación con una cuenta autorizada por Meta.

## Comparativa con modelos similares

| Modelo | Tier | Parametros PerAction | Latencia de accion | Cognition-Sys1 | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | 0,47B | 7,8 ms | HY-Embodied-0.5 (entrenado) | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 (este) | s | 1,46B | 17,5 ms | HY-Embodied-0.5 (entrenado) | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | 3,26B | 28,1 ms | HY-Embodied-0.5 (entrenado) | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | 1,46B | 17,5 ms | RynnBrain1.1-2B (entrenado) | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | 1,46B | 17,5 ms | UMT5-small-trim32k (entrenado) | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin | m | 3,26B | 28,1 ms | HY-Embodied-0.5 (entrenado, postentrenado) | Apache-2.0 |

No se dispone de comparativas con modelos de otras familias (por ejemplo, políticas robóticas de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no un modelo listo para producción: requiere postentrenamiento en el robot objetivo antes de usarse en hardware real.
- El espacio de acción `pose100` debe recortarse a la morfología del robot; usar el modelo sin recorte no produce acciones válidas para un robot concreto.
- Las cabezas de lectura (readout) se inicializan desde cero en el postentrenamiento, por lo que el rendimiento inicial tras el recorte puede ser bajo.
- Licencia Apache-2.0, pero el repositorio incluye LICENSE_Tencent_HY (derivada de HY-Embodied-0.5) y NOTICE; es necesario revisar ambas para uso comercial y redistribución.
- El encoder DINOv3 tiene acceso restringido (gated) y requiere autorización de Meta, lo que puede bloquear el despliegue en entornos sin cuenta autorizada.
- No se han publicado datos sobre sesgos, riesgo de alucinación, cobertura idiomática ni longitud de contexto.
- No hay benchmarks públicos en la información disponible, por lo que no es posible validar el rendimiento frente a alternativas.
- El modelo está orientado a robótica y no es un LLM de texto general; no debe esperarse soporte de tool calling, chat multi-turno ni generación de texto libre.
- El tamaño del repositorio (10,0 GB) y el requisito de multi-GPU para postentrenamiento implican costes de infraestructura considerables.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Paper (arXiv): https://arxiv.org/abs/2612.13810
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Documentación de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Checkpoint nano: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Checkpoint m: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Checkpoint s con RynnBrain1.1: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
- Checkpoint m postentrenado en RoboTwin: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
