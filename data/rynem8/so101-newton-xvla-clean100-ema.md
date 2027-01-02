# rynem8/so101-newton-xvla-clean100-ema

## Resumen

`rynem8/so101-newton-xvla-clean100-ema` es un checkpoint de política visomotora (VLA) para robótica de manipulación bimanual, obtenido por ajuste fino del modelo base `lerobot/xvla-base` con la librería LeRobot. El autor, `rynem8`, lo publica como artefacto de investigación exclusivamente en simulación (Isaac Lab 3.1.0 + Newton 1.9.0, física a 60 Hz y control a 20 Hz), entrenado sobre el dataset `rynem8/so101-newton-clean100-causal12`.

La tarea objetivo es la manipulación bimanual con brazos SO-101: recogida de un cubo, traspaso entre brazos y colocación en una cesta, con tres cámaras RGB de 480×480. El checkpoint corresponde a la iteración "v5 12K EMA" tras 192K draws de entrenamiento, y es el mejor de la ablación publicada en la model card: 24/40 (60,0 %) de éxito en el cohorte `locked40` frente a 21/40 (52,5 %) de la iteración de 8K y 16/40 (40,0 %) de la de 3K.

Su relevancia es metodológica: documenta de forma inusualmente detallada la ablación de pasos de entrenamiento, el efecto de la media móvil exponencial (PowerEMA), la latencia de inferencia (57,78 ms de media, 0,14× del presupuesto de chunk de 400 ms) y la auditoría de violaciones de límites articulares. No se reclama ninguna fiabilidad ni seguridad sobre robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X-VLA (política visomotora transformer; detalles internos no disponibles) |
| Parametros totales | 879.687.256 (~880 M) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (política con horizonte de acción H=8 ejecutado y chunk predicho de 30) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades de lenguaje declaradas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

Datos adicionales del repositorio: tamaño del repo 3,5 GB, pipeline `robotics`, modelo base `lerobot/xvla-base` (revisión `cdb7964e4fe842935d671bfab5a5ebe00a96648c`), dataset de entrenamiento `rynem8/so101-newton-clean100-causal12`. Fecha de creación: 2027-01-01; última actualización: 2027-01-01. Descargas y likes en el momento de la consulta: 0.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de X-VLA; solo identifica el modelo base (`lerobot/xvla-base`) y su naturaleza de política visomotora. El checkpoint consume tres cámaras RGB de 480×480 renderizadas con `ovrtx_pathtraced` y produce comandos articulares a 20 Hz, prediciendo chunks de acción de tamaño 30 de los que ejecuta 8 antes de replanificar (`H=8`, presupuesto de 400 ms). La inferencia se ejecuta con autocast en `bfloat16` y salida en `float32`.

El entrenamiento se realizó sobre el dataset `so101-newton-clean100-causal12` en el entorno Isaac Lab 3.1.0 con Newton 1.9.0 y `ov_physx` (física a 60 Hz), es decir, datos generados en simulación. El checkpoint publicado corresponde a 192K draws (iteración 12K) con media móvil exponencial de tipo PowerEMA. La ablación publicada cubre 3K, 8K, 12K y 16K con EMA, más variantes sin EMA, evaluadas todas con el mismo cohorte `locked40` y las mismas salvaguardas de seguridad. No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de alineación, lo cual es esperable en un modelo de robótica.

## Capacidades

- Manipulación bimanual en simulación: recogida, traspaso entre brazos y colocación en cesta de un cubo, con el robot SO-101.
- Control continuo a 20 Hz con planificación por chunks (predice 30 acciones, ejecuta 8 antes de replanificar).
- Política visomotora multi-cámara: procesa tres vistas RGB de 480×480.
- Evaluación con cohortes nominales y aleatorizados (dominio nominal: seeds 5000–5019; aleatorizados: seeds 5100–5119).
- Rendimiento en la tarea: 60,0 % de éxito en `RW1650` (colocación en cesta), `RW1650+retreat` y `Strict1050`; 33/40 en recogida (pickup) y 24/40 en traspaso (handover).
- Latencia de política de 57,78 ms de media (p50 57,74 ms), dentro del presupuesto de 400 ms del chunk.
- No se declaran capacidades de lenguaje natural, tool calling, razonamiento multi-paso, visión general fuera del entorno de la tarea ni capacidades multilingües.

## Casos de uso

- Validación de políticas visomotoras en simulación: usar el checkpoint como referencia reproducible en Isaac Lab para comparar nuevas políticas contra una línea base con métricas de éxito definidas (`RW1650`, `Strict1050`).
- Estudio de técnicas de estabilización de entrenamiento: la ablación con y sin PowerEMA y en 3K/8K/12K/16K permite analizar el efecto de la media móvil y del número de draws en el éxito de tarea.
- Investigación en manipulación bimanual: el modelo cubre recogida, traspaso entre brazos y colocación, un patrón de tarea poco habitual en datasets con SO-101, útil para estudiar coordinación entre dos brazos.
- Benchmarking de latencia en tiempo real: con 57,78 ms de media frente a un presupuesto de 400 ms, sirve para calcular márgenes de cómputo en pipelines de control a 20 Hz antes de portar la política a otro hardware.
- Generación de datos de simulación a robot (sim-to-real): el checkpoint puede utilizarse como punto de partida para experimentos de transferencia, siempre que el autor del experimento asuma las comprobaciones de seguridad que aquí no se cubren.
- Auditoría de límites articulares: el checkpoint está caracterizado frente al URDF (`36` escalares fuera de rango en 6 chunks sobre los seeds `[5016, 5102]`, exceso máximo de 0,011942 rad), lo que permite medir el impacto de salvaguardas frente a una política sin filtros.
- Análisis de dinámica articular: el modelo publica telemetría de aceleración y jerk articulares (aceleración L2 media 5,2882 rad/s², p95 12,5701 rad/s²; jerk medio 185,6803 rad/s³, p95 432,9505 rad/s³), útil para estudios de suavidad y desgaste en simulación.

## Benchmarks y rendimiento

Resultados del cohorte `locked40` (30 seeds nominales + 10 aleatorizados; 40 seeds en total), simulación con las mismas salvaguardas:

| Cohorte | RW1650 (primaria) | RW1650+retreat | Strict1050 | Pickup | Handover |
|---|---:|---:|---:|---:|---:|
| Nominal (5000..5019) | 11/20 (55,0 %) | 11/20 (55,0 %) | 11/20 (55,0 %) | 15/20 | 11/20 |
| Aleatorizado (5100..5119) | 13/20 (65,0 %) | 13/20 (65,0 %) | 13/20 (65,0 %) | 18/20 | 13/20 |
| Total (40 seeds) | 24/40 (60,0 %) | 24/40 (60,0 %) | 24/40 (60,0 %) | 33/40 | 24/40 |

Ablación de X-VLA `Clean100` (`locked40`, `H=8` a 20 Hz):

| Run | Draws vistos | EMA | RW1650+retreat | Strict1050 | Pickups | Handovers | Salvaguardas | Latencia media |
|---|---:|:---:|---:|---:|---:|---:|---:|---:|
| v4 3K (sin EMA) | 48K | No | 16/40 (40,0 %) | 13/40 (32,5 %) | 25/40 | 17/40 | 2 | 57,64 ms |
| v4 8K (sin EMA) | 128K | No | 21/40 (52,5 %) | 19/40 (47,5 %) | 29/40 | 23/40 | 0 | 67,11 ms |
| v5 8K EMA | 128K | PowerEMA | 21/40 (52,5 %) | 21/40 (52,5 %) | 36/40 | 22/40 | 4 | 57,90 ms |
| v5 12K EMA (este modelo) | 192K | PowerEMA | 24/40 (60,0 %) | 24/40 (60,0 %) | 33/40 | 24/40 | 5 | 57,78 ms |
| v5 16K EMA | 256K | PowerEMA | 21/40 (52,5 %) | 20/40 (50,0 %) | 33/40 | 21/40 | 3 | 61,70 ms |

Telemetría con 4 seeds (`5001`, `5002`, `5101`, `5105`; 2 de 4 pasadas y publicadas):

| Métrica | Valor |
|---|---:|
| Latencia de política (media / p50 / p95) | 62,68 / 61,48 / 65,07 ms |
| Aceleración articular L2 (media / p95) | 5,2882 / 12,5701 rad/s² |
| Jerk articular L2 (media / p95) | 185,6803 / 432,9505 rad/s³ |
| Salto en frontera de chunk vs. dentro del chunk | 0,035 vs. 0,0204 rad (ratio 1,716×) |

Auditoría directa de URDF (evaluación passthrough, comparable con ACT/Diffusion/Cosmos/SmolVLA): 36 escalares fuera de rango en 6 chunks sobre los seeds `[5016, 5102]`, con la articulación `left_joint_3`, 4 en `H=8` y 32 en la cola `8..29`, exceso máximo de 0,011942 rad; sin NaN ni infinitos.

No se publican benchmarks de PNL (MMLU, HumanEval, GSM8K); no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM pico de evaluación: 17.247 MiB (`factory_exact`, `N=16`), que corresponde al servidor, el simulador y el renderizado OVRTX combinados, según la model card.
- La latencia de política se midió en una única RTX 5090 (media 57,78 ms; máximo 342,02 ms en 610 llamadas en la sesión de 4 seeds).
- No hay datos de VRAM de inferencia aislada ni de cuantización; no se recomienda asumir un tamaño de pesos en memoria distinto del indicado por el repo (3,5 GB) sin medirlo.
- No se declaran GPU compatibles alternativas ni si cabe en GPU de consumo; el único hardware reportado es la RTX 5090.
- Opciones de despliegue: la librería es LeRobot; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política visomotora.
- Throughput: control a 20 Hz con chunk predicho de 30 y ejecución de 8 acciones; la latencia media de política es 0,14× del presupuesto de 400 ms por chunk.

## Comparativa con modelos similares

La model card referencia una evaluación passthrough "(ACT/Diffusion/Cosmos/SmolVLA)" como comparadores, pero no aporta resultados numéricos de esos modelos sobre este entorno. La única comparativa numérica disponible es la ablación interna entre checkpoints de X-VLA. Comparativa con el mundo del repositorio del autor, donde se menciona un Cosmos3-Edge R32 36K EMA (World-Action Model con LoRA r=32) sin valores en la información proporcionada:

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-VLA v5 12K EMA (este) | ~880 M | No disponible (H=8) | 24/40 (60,0 %) RW1650 | Apache 2.0 | Hugging Face |
| X-VLA v5 8K EMA | No disponible (misma base) | No disponible | 21/40 (52,5 %) | Apache 2.0 | No listado en la información |
| X-VLA v4 8K sin EMA | No disponible (misma base) | No disponible | 21/40 (52,5 %) | Apache 2.0 | No listado en la información |
| ACT / Diffusion Policy / SmolVLA / Cosmos3-Edge | No disponible | No disponible | No disponible (solo se citan como comparadores) | No disponible | No disponible |

## Limitaciones y advertencias

- Solo simulación: la model card declara explícitamente que se trata de un artefacto de investigación y que no se reclama ninguna fiabilidad ni seguridad sobre robot físico. No debe desplegarse en un SO-101 real sin validación independiente y salvaguardas de seguridad.
- El entorno está acotado a Isaac Lab 3.1.0 con Newton 1.9.0 y a un dataset concreto (`so101-newton-clean100-causal12`); el rendimiento fuera de ese entorno no está caracterizado.
- 60,0 % de éxito en la métrica principal implica un 40 % de fallos incluso en simulación; el modelo no es fiable como política autónoma de producción.
- La auditoría de URDF detecta 36 escalares fuera de rango articular en 6 chunks sobre los seeds `[5016, 5102]`, lo que indica que la política puede generar comandos fuera de los límites físicos del SO-101 si no se aplican filtros.
- La auditoría de la model card se interrumpe en la tabla del ecosistema, por lo que los resultados de los modelos comparables no están disponibles en la información proporcionada.
- Sobre el sobreajuste por iteración: el rendimiento empeora de 12K (24/40) a 16K (21/40), lo que sugiere que 12K es un punto local óptimo y no necesariamente el límite del entrenamiento.
- Sesgos y riesgos de alucinación en el sentido de PNL no son aplicables: el modelo no genera lenguaje natural. Los riesgos relevantes son de control y de dominio (generalización fuera de la distribución de entrenamiento no medida).
- Licencia Apache 2.0: no se indican restricciones adicionales de uso comercial en la información disponible, pero el modelo se distribuye como artefacto de investigación y su uso en producción excede lo documentado por el autor.
- El repositorio no declara idiomas ni capacidades de lenguaje; no debe esperarse comprensión de instrucciones en texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rynem8/so101-newton-xvla-clean100-ema
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Dataset de entrenamiento: https://huggingface.co/datasets/rynem8/so101-newton-clean100-causal12
- Modelo del ecosistema (Cosmos3-Edge R32 36K EMA): https://huggingface.co/rynem8/so101-newton-cosmos3-edge-clean100-r32-ema
- Vídeo de la seed nominal 5002: https://huggingface.co/rynem8/so101-newton-xvla-clean100-ema/resolve/main/videos/xvla_seed5002.mp4
- Vídeo de la seed aleatorizada 5105: https://huggingface.co/rynem8/so101-newton-xvla-clean100-ema/resolve/main/videos/xvla_seed5105.mp4

No se han encontrado en la información proporcionada otros enlaces a papers, blogs o repositorios además de los anteriores.
