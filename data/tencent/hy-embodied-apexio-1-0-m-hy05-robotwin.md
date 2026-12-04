# tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin

## Resumen

Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin es un checkpoint de robótica encarnada (embodied AI) desarrollado por Tencent Robotics X, Futian Laboratory y Tencent Hy Team. Se trata del núcleo PerAction del modelo Hy-Embodied-Apexio-1.0 en su variante de tamaño `m`, sometido a post-entrenamiento específico sobre el benchmark RoboTwin 2.0 (configuración aloha-agilex, 50 tareas) en espacio articular bimanual. El modelo está publicado como "listo para servir" mediante el paquete `apexio-peraction`.

La arquitectura combina un núcleo PerAction basado en Mixture-of-Transformers (anchura 1664, profundidad 28, 26 cabezas de atención) con expertos separados de Percepción, Acción y Predicción, sumando 3,26B parámetros en el núcleo PerAction. Este núcleo se apoya en Cognition-Sys1, un VLM MoT de la familia HY-Embodied-0.5 con 4B parámetros totales y 2,2B activos, que actúa como sistema cognitivo de nivel 1 y cuyos goal tokens se cachean por subobjetivo.

Su relevancia radica en que ofrece un pipeline completo de política visomotora bimanual con latencia de acción declarada de 28,1 ms, pesos en safetensors, estadísticas de normalización incluidas y un servidor de inferencia con protocolo de cliente definido, lo que facilita la reproducción de la evaluación sobre RoboTwin 2.0 y el post-entrenamiento sobre datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) con expertos de Perception / Action / Prediction; núcleo PerAction + Cognition-Sys1 (VLM MoT) |
| Parametros totales | 3,26B en el núcleo PerAction; Cognition-Sys1 con 4B totales |
| Parametros activos | 2,2B activos en Cognition-Sys1 (el núcleo PerAction no se declara como MoE disperso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; el servicio admite fp32 bajo autocast bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con LICENSE_Tencent_HY adicional, derivada de HY-Embodied-0.5) |
| Formato de pesos | safetensors (bf16, format_version 4) + config.yaml + normalization_stats.safetensors |

## Arquitectura y entrenamiento

El modelo se estructura en dos componentes acoplados. El primero es el núcleo PerAction, un Mixture-of-Transformers de anchura 1664 y profundidad 28 con 26 cabezas de atención, que separa explícitamente expertos de percepción, acción y predicción; genera acciones mediante flow matching con 10 pasos de denoising y produce secuencias de 15 acciones de 14 dimensiones (6 articulaciones por brazo más pinza, en espacio articular conjunto bimanual). El segundo es Cognition-Sys1, un VLM MoT de 4B parámetros totales y 2,2B activos, con 32 register tokens, que codifica la instrucción y el primer fotograma de cada episodio y cachea goal tokens por subobjetivo.

El post-entrenamiento se realizó sobre RoboTwin 2.0, con el embodiment `robotwin_joint14` y 50 tareas en configuración aloha-agilex. El repositorio incluye las estadísticas z-score (mean, std, min, max, q01, q99, count) del conjunto de entrenamiento, de modo que el servidor normaliza el estado y desnormaliza las acciones, y el cliente opera siempre con valores articulares crudos. No se detalla en la información disponible el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones motoras bimanuales en espacio articular (14 dimensiones) a partir de instrucciones en lenguaje natural.
- Control visomotor cerrado con tres cámaras RGB: cabeza, muñeca izquierda y muñeca derecha.
- Razonamiento de subobjetivos mediante Cognition-Sys1, con caché de goal tokens por subobjetivo.
- Ejecución de 50 tareas del benchmark RoboTwin 2.0 en configuración aloha-agilex.
- Predicción de trayectorias de acción mediante flow matching con 10 pasos de denoising.
- Replanificación periódica cada 15 pasos (`replan_steps` 15).
- Servicio cliente-servidor con handshake que expone layout, cámaras y tamaño de imagen del checkpoint.
- Post-entrenamiento sobre datos propios mediante la herramienta `apexio-peraction data stats`.
- Soporte de tool calling, agentes multi-step genéricos, visión general, audio o modo thinking: no disponible (el modelo es una política robótica, no un LLM conversacional).

## Casos de uso

- Manipulación bimanual en laboratorio: el modelo ejecuta tareas como "Pick the bottle with ridges near base head-up using the right arm" recibiendo estado articular crudo y tres imágenes RGB, lo que permite montar un banco de pruebas con un robot aloha-agilex real o simulado.
- Reproducción de benchmarks de robótica: integrado en XPolicyLab mediante el adaptador de `examples/benchmarks/robotwin`, permite replicar la evaluación de RoboTwin 2.0 con los parámetros declarados (10 pasos de denoising, replanificación cada 15 pasos, sin CUDA graphs).
- Investigación en políticas visomotoras: al incluir estadísticas de normalización y configuración del run, sirve como línea base reproducible para comparar variantes nano, s y m, o sustituciones del sistema cognitivo (HY-Embodied-0.5, RynnBrain1.1, UMT5).
- Post-entrenamiento sobre dominios propios: el pipeline `apexio-peraction data stats` permite recalcular estadísticas z-score para un embodiment distinto y afinar el núcleo PerAction sobre nuevos datos de manipulación.
- Prototipado de servicios de política robótica: el servidor `apexio-peraction serve core` expone un protocolo JSON con handshake, reset y observaciones, adecuado para conectar un cliente propio en Python y medir latencia de extremo a extremo.
- Evaluación de latencia en tiempo real: con 28,1 ms de latencia de acción declarada para el tier `m`, el modelo es apto para bucles de control que requieran frecuencias del orden de decenas de hercios, siempre que el hardware de inferencia acompañe.
- Estudio de arquitecturas MoT en robótica: la separación en expertos de percepción, acción y predicción, junto con el acoplamiento a un VLM cognitivo, permite analizar el reparto de cómputo entre cognición y control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara la latencia de acción del tier `m` (28,1 ms), sin métricas de tasa de éxito por tarea sobre RoboTwin 2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 13,6 GB en safetensors bf16, por lo que se requiere al menos esa cantidad de memoria más overhead de activaciones y del codificador DINOv3.
- El servicio se ejecuta con pesos fp32 bajo autocast bf16 y sin CUDA graphs en la configuración de evaluación de RoboTwin 2.0, lo que incrementa el consumo respecto a una carga bf16 pura.
- GPU recomendadas: no disponibles en la información proporcionada. Por volumen de pesos, se necesita una GPU con al menos 16-24 GB de VRAM; una RTX 4090 (24 GB) es el mínimo razonable para bf16, y A100/H100 para fp32 o para servir con holgura.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 y modelos con 24 GB o más; no confirmado para GPUs de 16 GB.
- Opciones de despliegue: servidor propio `apexio-peraction serve core` (puerto configurable, por defecto 8848) con cliente `apexio.wire.policy.PolicyClient`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia declarada: 28,1 ms por acción en el tier `m`. Throughput no disponible.
- Dependencia adicional: el codificador DINOv3 es un repositorio con acceso restringido (gated) y requiere autenticación con una cuenta autorizada por Meta.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | HY-Embodied-0.5 (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1-2B (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | UMT5-small-trim32k (congelado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | UMT5-small-trim32k (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-umt5 | m | UMT5-small-trim32k (congelado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin (este) | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 + Tencent HY |

No se dispone de comparación con políticas robóticas de otros desarrolladores (por ejemplo, RT-2, OpenVLA o π0) en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está post-entrenado específicamente sobre RoboTwin 2.0 (50 tareas, aloha-agilex, espacio articular bimanual); su generalización a otros robots, morfologías o tareas no está documentada.
- La licencia Apache-2.0 convive con LICENSE_Tencent_HY, derivada de HY-Embodied-0.5, y con un NOTICE obligatorio; es necesario revisar ambas antes de un uso comercial.
- El codificador DINOv3 es un repositorio gated: sin acceso autorizado por Meta, el modelo no puede servirse.
- El servicio de referencia usa pesos fp32 bajo autocast bf16 y sin CUDA graphs, lo que puede limitar el throughput en producción.
- No se publican métricas de tasa de éxito por tarea ni evaluaciones de robustez ante cambios de iluminación, oclusión o variaciones de los objetos.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al tratarse de una política visomotora, el fallo se manifiesta como acciones incorrectas o trayectorias inviables más que como texto erróneo.
- Idiomas soportados no disponibles; las instrucciones del ejemplo están en inglés y no se documenta cobertura multilingüe.
- Longitud de contexto no disponible; el modelo opera por episodios con caché de goal tokens por subobjetivo, no como un LLM de contexto largo.
- El estado se intercambia en unidades crudas y el servidor aplica las estadísticas z-score del conjunto RoboTwin; usar el modelo con otro embodiment sin recalcular estadísticas producirá acciones mal escaladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
- Colección Hy-Embodied-Apexio-1.0: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Informe técnico (PDF): https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/Hy-Embodied-Apexio-1.0.pdf
- Adaptador de evaluación RoboTwin: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/tree/main/examples/benchmarks/robotwin
- Checkpoint nano-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Checkpoint s-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Checkpoint m-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Checkpoint s-rynn1.1: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
- Checkpoint nano-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
- Checkpoint s-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Checkpoint m-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
