# tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin

## Resumen

Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin es el núcleo PerAction del modelo Hy-Embodied-Apexio-1.0, desarrollado por Tencent Robotics X, Futian Laboratory y Tencent Hy Team, y post-entrenado sobre el conjunto de datos RoboTwin 2.0 (50 tareas con el robot bimanual aloha-agilex). Pertenece a la familia de modelos de mundo y agentes encarnados ("embodied X-agent") orientados a operaciones interactivas continuas, con arquitectura de flow matching para la generación de acciones.

El modelo combina un núcleo PerAction de tipo Mixture-of-Transformers (ancho 1664, profundidad 28, 26 cabezas de atención) con expertos separados de percepción, acción y predicción, que suma 3,26 mil millones de parámetros, y un módulo Cognition-Sys1 basado en el VLM HY-Embodied-0.5 (4B totales, 2,2B activos) que procesa las instrucciones en lenguaje natural y las imágenes de cámara. El resultado es un sistema listo para servir que recibe observaciones multimodales (tres cámaras RGB y estado articular de 14 dimensiones) y devuelve trayectorias de acciones en el espacio articular bimanual.

Su relevancia radica en que es un checkpoint específicamente ajustado para el benchmark RoboTwin 2.0 y liberado con todo lo necesario para su reproducción: pesos en bf16, configuración de ejecución, estadísticas de normalización z-score y procesador de Cognition-Sys1. La latencia de acción declarada es de 28,1 ms por paso, lo que lo sitúa en el rango de control en tiempo real para brazos robóticos bimanuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + VLM HY-Embodied-0.5 como Cognition-Sys1; flow matching para generación de acciones |
| Parametros totales | 3,26B en el núcleo PerAction; Cognition-Sys1 (HY-Embodied-0.5) con 4B totales y 2,2B activos |
| Parametros activos | 2,2B en Cognition-Sys1 (MoE); el núcleo PerAction no se describe como MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos en fp32 bajo autocast bf16 en la configuración de evaluación RoboTwin 2.0); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (las instrucciones se dan en inglés en los ejemplos de la model card) |
| Licencia | Apache-2.0, con LICENSE_Tencent_HY adicional (Tencent HY Community License derivada de HY-Embodied-0.5) y NOTICE |
| Formato de pesos | safetensors (checkpoint_step_20000.safetensors, bf16, format_version 4) + normalization_stats.safetensors + config.yaml |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos niveles. El núcleo PerAction es un Mixture-of-Transformers con ancho 1664 y profundidad 28 (26 cabezas de atención) que contiene tres tipos de expertos: Perception, Action y Prediction. La generación de acciones emplea flow matching con 10 pasos de denoising en la configuración de evaluación (parámetro `num-denoise-steps`). El módulo Cognition-Sys1 es el VLM HY-Embodied-0.5, un Mixture-of-Transformers con 4B parámetros totales y 2,2B activos, que incorpora 32 tokens de registro (register tokens) y se entrena junto al núcleo; los tokens de objetivo (goal tokens) se cachean por subobjetivo para evitar recodificarlos en cada paso.

El post-entrenamiento se realizó sobre RoboTwin 2.0, con el embodiment `robotwin_joint14` (brazo izquierdo 6 articulaciones + pinza izquierda + brazo derecho 6 articulaciones + pinza derecha, en unidades crudas) y 50 tareas. El repositorio incluye las estadísticas z-score de los datos de entrenamiento (media, desviación estándar, mínimo, máximo, cuantiles q01 y q99, y recuento) bajo el grupo `robotwin_joint14`, de modo que el servidor normaliza el estado y desnormaliza las acciones automáticamente. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La decodificación se realiza con 10 pasos de denoising y un horizonte de replanificación de 15 pasos (`replan_steps` 15).

## Capacidades

- Generación de trayectorias de acción bimanual en espacio articular de 14 dimensiones a partir de instrucciones en lenguaje natural.
- Percepción multimodal con tres cámaras RGB (cabeza, muñeca izquierda y muñeca derecha) procesadas por Cognition-Sys1.
- Comprensión de instrucciones de manipulación de objetos, incluyendo referencias a atributos (por ejemplo, "botella con estrías cerca de la base, boca arriba, con el brazo derecho").
- Control en bucle cerrado con planificación por subobjetivos y caché de tokens de objetivo.
- Ejecución de tareas de manipulación bimanual sobre el benchmark RoboTwin 2.0 (50 tareas).
- Servicio mediante protocolo cliente-servidor (`PolicyClient` sobre el puerto 8848) con mensajes de handshake, reset y observación.
- No se documentan capacidades de tool calling, agentes multi-paso en sentido genérico, visión general fuera del dominio robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación reproducible en RoboTwin 2.0: el checkpoint está post-entrenado y configurado para el benchmark, con el adaptador en `examples/benchmarks/robotwin` y los parámetros exactos de evaluación (10 pasos de denoising, 15 pasos de replanificación, sin compilación, pesos en fp32 con autocast bf16). Sirve como referencia para comparar métodos de manipulación bimanual.
- Control de robots bimanuales aloha-agilex en laboratorio: el modelo recibe el estado articular de 14 dimensiones y tres cámaras, y devuelve objetivos articulares crudos; su latencia de 28,1 ms por paso permite bucles de control a decenas de hercios.
- Investigación en modelos de mundo y flow matching aplicado a robótica: el núcleo separa expertos de percepción, acción y predicción, lo que facilita estudiar el efecto de cada componente y del número de pasos de denoising.
- Post-entrenamiento sobre datos propios: el repositorio incluye `normalization_stats.safetensors` y `config.yaml`, de modo que un equipo puede recalcular estadísticas z-score para un nuevo embodiment y ajustar el modelo con su propio dataset.
- Integración en pipelines de simulación y evaluación: el servidor `apexio-peraction serve core` expone un protocolo de mensajes JSON que se puede conectar a XPolicyLab o a un simulador propio para pruebas de bucle cerrado.
- Desarrollo de asistentes de manipulación con instrucciones en lenguaje natural: Cognition-Sys1 traduce instrucciones verbales en tokens de objetivo que guían al núcleo PerAction, útil para interfaces de programación por demostración o por lenguaje en células de trabajo.
- Selección de variante según presupuesto de latencia: la familia incluye tiers nano (0,47B, 7,8 ms), s (1,46B, 17,5 ms) y m (3,26B, 28,1 ms), lo que permite desplegar la variante que cumpla el límite de latencia del robot.

## Benchmarks y rendimiento

La información disponible solo incluye un dato agregado del modelo insignia con Cognition-Sys2 generativo (que edita la vista inicial de cámara): 87,4 % Clean-to-Clean y 71,3 % Clean-to-Random en RoboTwin 2.0, con una media del 79,4 %. No se han publicado en la información disponible resultados de benchmarks específicos para este checkpoint `m-hy05-RoboTwin` ni comparativas numéricas con otros modelos.

| Modelo | Clean-to-Clean | Clean-to-Random | Media |
|---|---|---|---|
| Hy-Embodied-Apexio-1.0 insignia (con Cognition-Sys2 generativo) | 87,4 % | 71,3 % | 79,4 % |
| Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin (este checkpoint) | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 13,6 GB, lo que incluye pesos PerAction y Cognition-Sys1 en bf16, estadísticas de normalización y procesador. Con pesos en fp32 bajo autocast bf16 (configuración de evaluación RoboTwin 2.0) el consumo es mayor; no se proporciona una cifra exacta de VRAM.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño de pesos y la necesidad de ejecutar un VLM de 4B junto al núcleo de 3,26B, son razonables GPUs de centro de datos (A100, H100) o GPUs de consumo de gama alta con suficiente memoria; no hay confirmación del autor.
- Cabe en GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: servidor propio `apexio-peraction serve core` del repositorio Hy-Embodied-Apexio-1.0 (instalación con `bash scripts/setup_env.sh`), con cliente `PolicyClient` en Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 28,1 ms por paso de acción para el tier `m` (frente a 7,8 ms del `nano` y 17,5 ms del `s`). Throughput no disponible.
- Requisito adicional: el codificador DINOv3 es un repositorio con acceso restringido; es necesario `hf auth login` con una cuenta autorizada por Meta.

## Comparativa con modelos similares

| Modelo | Tier | Parámetros PerAction | Latencia de acción | Cognition-Sys1 | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | 0,47B | 7,8 ms | HY-Embodied-0.5 (entrenado) | Apache-2.0 + Tencent HY |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | 1,46B | 17,5 ms | HY-Embodied-0.5 (entrenado) | Apache-2.0 + Tencent HY |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | 3,26B | 28,1 ms | HY-Embodied-0.5 (entrenado) | Apache-2.0 + Tencent HY |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | 1,46B | 17,5 ms | RynnBrain1.1-2B (entrenado) | Apache-2.0 + Tencent HY |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | 0,47B | 7,8 ms | UMT5-small-trim32k (congelado) | Apache-2.0 + Tencent HY |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | 1,46B | 17,5 ms | UMT5-small-trim32k (entrenado) | Apache-2.0 + Tencent HY |
| Hy-Embodied-Apexio-1.0-m-umt5 | m | 3,26B | 28,1 ms | UMT5-small-trim32k (congelado) | Apache-2.0 + Tencent HY |
| Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin (este) | m | 3,26B | 28,1 ms | HY-Embodied-0.5 (entrenado) | Apache-2.0 + Tencent HY |

No se dispone de comparativas con modelos de terceros de la misma categoría (políticas robóticas bimanuales) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en el embodiment `robotwin_joint14` y en las 50 tareas de RoboTwin 2.0; su uso fuera de ese dominio requiere post-entrenamiento y nuevas estadísticas de normalización.
- La licencia incluye, además de Apache-2.0, la Tencent HY Community License y un NOTICE obligatorio; conviene revisar sus restricciones antes de uso comercial.
- El codificador DINOv3 es un repositorio con acceso restringido que exige autorización de Meta; sin acceso, el despliegue no es posible.
- La configuración de evaluación RoboTwin 2.0 usa pesos fp32 con autocast bf16 y sin CUDA graphs, lo que implica mayor consumo de memoria que una ejecución en bf16 puro.
- No se documentan sesgos, tasas de alucinación, idiomas soportados ni límites de contexto; al ser un modelo de acción y no de texto libre, el riesgo de alucinación se traduce en trayectorias inválidas o inseguras para el robot.
- El checkpoint tiene 76 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmark específicos para él; la validación en producción debe hacerse por cuenta propia.
- La información sobre el modelo insignia con Cognition-Sys2 (87,4 % / 71,3 %) no es directamente atribuible a este checkpoint, que usa HY-Embodied-0.5 como Cognition-Sys1.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Artículo arXiv: https://arxiv.org/abs/2612.13810
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Adaptador de evaluación RoboTwin: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/tree/main/examples/benchmarks/robotwin
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Checkpoint base m-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
