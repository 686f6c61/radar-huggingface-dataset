# prehj/atq_ckpt_h24_30k

## Resumen

`prehj/atq_ckpt_h24_30k` es un checkpoint de un modelo de visión-lenguaje-acción (VLA) para robótica, obtenido mediante ajuste fino de `nvidia/GR00T-N1.7-3B` sobre datos de manipulación bimanual del dataset ALLEX. El modelo incorpora una rejilla de cuatro decodificadores de acción ("expertos") que difieren en velocidad de reproducción y horizonte temporal, junto con una cabeza de confianza que decide, en inferencia, qué grupo de expertos está habilitado. Lo desarrolla el usuario `prehj` y se publica bajo licencia `other`.

El checkpoint se entrenó durante 30.000 pasos con batch global 256 en 2 GPU H200, con un horizonte de acción de 24 pasos y un router que reparte el tráfico entre los cuatro expertos. La innovación principal es la cuantización de acciones con compuerta de confianza (*conf-gated action quantization*): los expertos comprimidos almacenan el último paso del bloque en lugar de la suma, lo que evita la inflación de objetivos en espacios de acción absolutos o relativos anclados.

Es relevante ahora porque explora una vía práctica para reducir el coste de inferencia en políticas robóticas VLA sin perder precisión fina: en lugar de ejecutar siempre el horizonte completo a velocidad 1x, el modelo puede seleccionar horizontes comprimidos (2x) cuando la confianza predicha lo permite. El repositorio contiene únicamente pesos de inferencia (7,1 GB en dos safetensors), sin estado de optimizador ni shards de DeepSpeed, por lo que no permite reanudar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7 (backbone Cosmos-Reason2-2B) con rejilla de 4 decodificadores de acción y cabeza de confianza |
| Parametros totales | no disponible (el nombre del modelo base indica 3B, dato no verificado en este repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 según configuración de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (dos shards: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, cuyo backbone es Cosmos-Reason2-2B, y le añade la rejilla ATQ de cuatro expertos de acción con `action_horizon = 24`: `main` (span 24, 24 filas, velocidad 1x fina), `mc` (span 24, 12 filas, 2x comprimido), `sc` (span 12, 6 filas, 2x comprimido) y `sf` (span 12, 12 filas, 1x fina). La compresión usa `moe_merge: "last"`, es decir, una fila comprimida representa el último paso fuente del bloque, no la suma de pasos; esto es crítico porque el espacio de acción de GR00T no es incremental por paso (los pasos `ABSOLUTE` son objetivos articulares y los `RELATIVE` se miden desde un ancla fija).

La compuerta de confianza es solo de inferencia: durante el entrenamiento los cuatro expertos reciben supervisión en cada paso y la etiqueta se usa para una cabeza de regresión que predice la confianza del chunk (`action.ratio_label = [conf, valid]`). En inferencia, la confianza predicha se umbraliza (`conf_threshold`, por defecto 0,5) para enmascarar un grupo y el router elige un horizonte dentro del grupo permitido.

Datos y entrenamiento: fuente ALLEX `frontier_demo/merged/allex/v1_v2` con 160 episodios, 447.162 frames a 30 fps; etiquetas de confianza juzgadas por VLM en `prehj/allex-ratio-labels-v1v2` (media 0,486, sd 0,128, rango 0,15–0,90); 443.482 frames válidos (99,2 %). Configuración de datos `allex_rrc_eef_relative_no_waist_egostereo_conf`: muñecas RELATIVE (xyz + rot6d), manos y cuello ABSOLUTE, cámaras estéreo ego, sin cintura. Entrenamiento: 30.000 pasos, batch global 256 (2 GPU × 128), bf16, DeepSpeed ZeRO-2, gradient checkpointing, `moe_speed 2.0`, `moe_merge last`, coef de pérdida de confianza 0,1, warmup del router 5.000 pasos, state dropout 0,3, 11 h 05 min a 0,75 pasos/s. Pérdida final `train_loss 0.0395`; pérdidas por experto `main 0.0104`, `mc 0.0128`, `sc 0.0104`, `sf 0.0103`, `conf 0.0031`; MAE de confianza 0,042 frente a etiquetas con sd 0,128. Sin NaN/Inf ni picos de pérdida.

## Capacidades

- Generación de acciones robóticas para manipulación bimanual a partir de observaciones de cámara estéreo ego y estado del robot.
- Decodificación de acciones en cuatro horizontes/velocidades seleccionables (1x fina, 2x comprimida, con spans de 24 y 12 pasos).
- Predicción de confianza por chunk para habilitar o enmascarar grupos de expertos en inferencia.
- Soporte de espacio de acción mixto: pasos RELATIVE (xyz + rot6d) para muñecas y ABSOLUTE para manos y cuello.
- Enrutamiento por router entrenado con warmup de 5.000 pasos (aunque el propio autor advierte que el router queda casi uniforme, ~0,25 por experto).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni multilingüismo en la información disponible.

## Casos de uso

- Manipulación bimanual en laboratorio con robot real: el modelo consume frames de cámaras estéreo ego y estado articular, y emite chunks de 24 pasos en espacio RELATIVE/ABSOLUTE listos para ejecutar en el controlador, aprovechando el horizonte largo para reducir la frecuencia de replanificación.
- Ejecución acelerada con compuerta de confianza: cuando la cabeza de confianza supera el umbral (0,5 por defecto), el sistema puede seleccionar un experto comprimido 2x (`mc` o `sc`) y ejecutar el chunk en la mitad de pasos, útil en tareas de aproximación o transporte donde la precisión fina no es crítica.
- Evaluación de políticas VLA en simulación: el checkpoint sirve como referencia de ajuste fino sobre ALLEX para comparar estrategias de cuantización de acciones (último paso vs. suma) y el efecto de la compuerta de confianza en la tasa de éxito.
- Investigación en enrutamiento de expertos para robótica: el repositorio incluye `experiment_cfg/` con la configuración de entrenamiento tal como se ejecutó, lo que permite reproducir el análisis del colapso del router (~0,25 por experto) y diseñar variantes con mayor especialización.
- Control de robots con estado parcialmente observable: el state dropout de 0,3 durante el entrenamiento hace al modelo robusto a observaciones faltantes o ruidosas, adecuado para despliegues con sensores intermitentes.
- Benchmarking de latencia en robótica: al disponer de horizontes de 12 y 24 pasos con velocidades 1x y 2x, el checkpoint permite medir el compromiso entre frecuencia de control y precisión en plataformas con presupuesto de cómputo limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de entrenamiento: `train_loss 0.0395`, pérdidas por experto entre 0,0103 y 0,0128, pérdida de confianza 0,0031 y MAE de confianza 0,042 frente a etiquetas con sd 0,128. No hay tasas de éxito en tareas, ni comparativas con otras políticas VLA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 7,1 GB en safetensors bf16, por lo que se necesita al menos ese espacio en memoria más el overhead del backbone y del procesador.
- GPU recomendadas: el entrenamiento se realizó en 2 GPU H200; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible (no se confirma que quepa en RTX 4090 u otras consumer GPU).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo se distribuye como checkpoint de GR00T N1.7 con código en la rama `hj-atq-conf-gated` de un fork de GR00T N1.7.
- Latencia y throughput: no disponible para inferencia; en entrenamiento se registraron 0,75 pasos/s con batch global 256 en 2 H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prehj/atq_ckpt_h24_30k | no disponible (base 3B según nombre) | no disponible | solo métricas de entrenamiento | other | Hugging Face, pesos de inferencia |
| nvidia/GR00T-N1.7-3B | 3B (según nombre) | no disponible | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| Otras políticas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia `other`: no se especifican términos de uso comercial; hay que revisar el texto completo de la licencia antes de desplegar en producción.
- El router queda casi uniforme tras el warmup (~0,25 por experto, max−min ≈ 0,006); el autor advierte que la separación entre fina y comprimida depende de la compuerta de confianza, no del router, y recomienda medirlo antes de confiar en su ranking.
- Las filas comprimidas representan el último paso fuente del bloque, no la suma; consumirlas como deltas a repartir en K pasos infla el objetivo aproximadamente en el tamaño del bloque.
- Solo contiene pesos de inferencia: no hay estado de optimizador, scheduler, RNG ni shards de DeepSpeed, por lo que no se puede reanudar el entrenamiento.
- El modelo está ajustado a una configuración de datos concreta (`allex_rrc_eef_relative_no_waist_egostereo_conf`, sin cintura, cámaras estéreo ego); generalizar a otras morfologías o configuraciones de sensores no está garantizado.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Idiomas y contexto: no disponibles; el modelo es de robótica, no de texto general.
- El alcance del recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/prehj/atq_ckpt_h24_30k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de etiquetas: https://huggingface.co/datasets/prehj/allex-ratio-labels-v1v2
- Código: rama `hj-atq-conf-gated` de un fork de GR00T N1.7 (ATQ portado desde `GR00T-action-quantization`, `jimin-dev-label-gated`); no se proporciona URL directa en la información disponible.
