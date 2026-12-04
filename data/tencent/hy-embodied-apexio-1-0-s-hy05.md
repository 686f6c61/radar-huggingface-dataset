# tencent/Hy-Embodied-Apexio-1.0-s-hy05

## Resumen

Hy-Embodied-Apexio-1.0-s-hy05 es el núcleo PerAction preentrenado de la familia Hy-Embodied-Apexio-1.0 (Hy-Apexio), desarrollada por Tencent Robotics X, Futian Laboratory y el equipo Tencent Hy. Se trata de un modelo de robótica encarnada (embodied AI) orientado a la generación de acciones de cuerpo completo, no de un modelo de lenguaje generativo. Su función es servir como punto de partida para el postentrenamiento sobre un robot concreto: se recorta el espacio de estado-acción de 100 dimensiones (`pose100`) a la morfología del robot objetivo y se ajusta con demostraciones en formato LeRobot v3.

El modelo combina dos componentes: un núcleo PerAction de tipo Mixture-of-Transformers con tres expertos (Percepción, Acción y Predicción) y un módulo de cognición denominado Cognition-Sys1, basado en el VLM HY-Embodied-0.5 (4B totales, 2,2B activos), que se lee como 32 tokens de registro en secuencia. El checkpoint contiene 4.966.301.368 parámetros totales en safetensors, de los cuales 1,46B corresponden al núcleo PerAction.

Es relevante porque estandariza el espacio de acciones en 100 dimensiones para todas las morfologías de preentrenamiento, lo que permite reutilizar un mismo núcleo entre robots distintos y reduce el coste de adaptación. La latencia de acción declarada para esta variante `s` es de 17,5 ms, adecuada para bucles de control en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction) con expertos Perception / Action / Prediction; Cognition-Sys1 basado en VLM MoT HY-Embodied-0.5 |
| Parametros totales | 4.966.301.368 (checkpoint completo en safetensors) |
| Parametros activos | 1,46B en el nucleo PerAction; 2,2B activos en Cognition-Sys1 (4B totales) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con LICENSE_Tencent_HY adicional, licencia comunitaria derivada de HY-Embodied-0.5) |
| Formato de pesos | safetensors (bf16, format_version 4) |
| Anchura / profundidad | 1024 x 28 capas, 16 cabezas |
| Multiplicadores FFN | 4 (Perception), 6 (Action), 2 (Prediction) |
| Espacio de estado-accion | pose100 (100 dimensiones de cuerpo completo) |
| Latencia de accion | 17,5 ms |
| Tamano del repo | 10,0 GB |

## Arquitectura y entrenamiento

El nucleo PerAction es un Mixture-of-Transformers de anchura 1024 y profundidad 28 con 16 cabezas de atención, organizado en tres expertos con multiplicadores FFN distintos: Percepción (4), Acción (6) y Predicción (2). Este diseño separa el procesamiento perceptivo de la generación de acciones y de la predicción futura, lo que permite especializar cada rama sin multiplicar el coste computacional de forma lineal. El modelo se entrena desde cero sobre el espacio de estado-acción `pose100` de 100 dimensiones, compartido por todas las morfologías de preentrenamiento, lo que constituye la innovación central: un espacio de acciones unificado que abstrae la morfología del robot.

Cognition-Sys1 se apoya en el VLM HY-Embodied-0.5, un transformer de mezcla de expertos con 4B parámetros totales y 2,2B activos. Se lee como 32 tokens de registro insertados en la secuencia y se entrena con el embedding de vocabulario congelado y una tasa de aprendizaje de 0,1x. Sus tokens de objetivo se cachean fuera del bucle de control, de modo que el coste del VLM no penaliza la latencia del bucle de acción. El número de tokens de entrenamiento y la composición exacta del dataset no están disponibles en la información proporcionada. Tampoco se detalla si hubo RLHF, DPO u otras fases de alineación.

## Capacidades

- Generación de acciones de cuerpo completo en el espacio `pose100` de 100 dimensiones, con salida compatible con morfologías de robot diversas tras el recorte de proyecciones.
- Percepción visual integrada mediante el experto de Percepción y el codificador DINOv3 (repositorio con acceso restringido).
- Predicción de estados futuros a través del experto Prediction, útil para planificación a corto plazo.
- Condicionamiento por objetivos en lenguaje o imagen mediante Cognition-Sys1, que aporta 32 tokens de registro en secuencia.
- Postentrenamiento sobre demostraciones LeRobot v3 con recorte de embodiment mediante `apexio-peraction checkpoint init`.
- Control en tiempo real: latencia de acción declarada de 17,5 ms para la variante `s`.
- Soporte de entrenamiento distribuido con `torchrun` y configuración por ficheros YAML.

## Casos de uso

- Manipulación robótica de doble brazo: el modelo genera trayectorias de cuerpo completo en `pose100` y se recorta a la morfología del robot con `--embodiment`, lo que permite reutilizar el preentrenamiento en brazos de 7 o 14 grados de libertad sin partir de cero.
- Adaptación rápida a un robot nuevo: con un conjunto reducido de demostraciones en LeRobot v3 y el comando `apexio-peraction checkpoint init`, se obtiene un checkpoint inicial específico para la morfología y se postentrena en 8 GPUs con `torchrun`.
- Benchmark de manipulación RoboTwin 2.0: la model card incluye la receta `robotwin_joint14` como configuración de referencia, de modo que el modelo sirve para reproducir experimentos de manipulación bimanual sobre ese entorno.
- Navegación y locomoción con percepción visual: el experto de Percepción procesa imágenes mediante DINOv3 y el experto de Acción emite comandos articulares, adecuado para robots móviles con control a 17,5 ms por paso.
- Investigación en modelos del mundo (world models): el experto Prediction permite entrenar y evaluar la capacidad del modelo de anticipar estados futuros, útil en planificación basada en modelo.
- Sistemas de agentes encarnados interactivos: Cognition-Sys1 aporta condicionamiento semántico cacheado fuera del bucle de control, lo que permite combinar un VLM de 4B con un controlador de baja latencia en aplicaciones de asistencia doméstica o industrial.
- Evaluación comparativa de backends de cognición: la familia incluye variantes con HY-Embodied-0.5, RynnBrain1.1-2B y UMT5-small-trim32k, lo que permite aislar el efecto del módulo de cognición manteniendo fijo el núcleo PerAction.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara la latencia de acción por variante (7,8 ms para `nano`, 17,5 ms para `s`, 28,1 ms para `m`) y remite al informe técnico en PDF para las evaluaciones completas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en bf16 ocupa aproximadamente 10 GB, por lo que se necesitan al menos 12 GB de VRAM para cargarlo sin cuantización; el núcleo PerAction de 1,46B en bf16 ronda los 3 GB.
- GPU recomendadas: A100 o H100 para postentrenamiento con `torchrun --nproc_per_node 8`; RTX 4090 (24 GB) suficiente para inferencia del checkpoint completo en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB si se aplica cuantización, aunque no se documentan formatos cuantizados.
- Opciones de despliegue: el paquete `apexio-peraction` del repositorio de GitHub es la vía oficial (`pip install -e "packages/apexio-peraction[train]"`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo de lenguaje.
- Latencia: 17,5 ms por paso de acción en la variante `s`, según la model card.
- Throughput: no disponible.
- Requisito adicional: el codificador DINOv3 es un repositorio con acceso restringido que exige `hf auth login` con una cuenta autorizada por Meta.

## Comparativa con modelos similares

| Modelo | Tier | Cognicion-Sys1 | Parametros PerAction | Latencia | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 (este) | s | HY-Embodied-0.5 (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1-2B (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | UMT5-small-trim32k (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |

No se dispone de información sobre modelos comparables de otros autores (por ejemplo, políticas robóticas de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint es estrictamente preentrenado: las cabezas de lectura (`readout`) arrancan sin entrenar, por lo que no es utilizable directamente en un robot sin una fase de postentrenamiento.
- Requiere recortar el espacio `pose100` a la morfología objetivo con `apexio-peraction checkpoint init`; usarlo sin ese paso produce salidas dimensionalmente incompatibles con el robot.
- El codificador DINOv3 está sujeto a acceso restringido por parte de Meta, lo que puede bloquear el uso en entornos sin autorización.
- La licencia combina Apache-2.0 con la Tencent HY Community License, derivada de HY-Embodied-0.5; es necesario revisar `LICENSE_Tencent_HY` y `NOTICE` antes de un uso comercial, ya que pueden imponer condiciones adicionales.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática; al no ser un modelo de lenguaje, estos riesgos se trasladan al VLM de cognición, sobre el que no hay datos públicos en esta ficha.
- No hay información sobre el volumen ni la composición del dataset de entrenamiento, lo que impide evaluar la cobertura de escenas, objetos y morfologías.
- El rendimiento en robots distintos de los incluidos en el preentrenamiento depende críticamente de la calidad y cantidad de demostraciones de postentrenamiento; no se publican métricas de generalización.
- No se ofrecen formatos cuantizados ni soporte declarado para runtimes de inferencia estándar, lo que limita el despliegue fuera del ecosistema `apexio-peraction`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Colección de la familia: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Informe técnico (PDF): https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/Hy-Embodied-Apexio-1.0.pdf
- Guía de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Variante nano: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Variante m: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Variante s con RynnBrain1.1: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
- Variante nano con UMT5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
- Variante s con UMT5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Variante m con UMT5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Variante m postentrenada en RoboTwin: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
