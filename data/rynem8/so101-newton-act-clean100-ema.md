# rynem8/so101-newton-act-clean100-ema

## Resumen

`rynem8/so101-newton-act-clean100-ema` es un checkpoint de política robótica basado en ACT (Action-Chunking Transformer), entrenado sobre el conjunto de datos sintético `rynem8/so101-newton-clean100-causal12` y publicado en el Hub bajo la librería LeRobot. El modelo resuelve una tarea bimanual de manipulación en simulación (recoger un cubo y depositarlo en una cesta, con una pinza por brazo) sobre el entorno Isaac Lab 3.1.0 con el motor físico Newton 1.9.0, usando un rig de tres cámaras sincronizadas a 20 Hz (vista general y dos cámaras de muñeca) a resolución 480×480.

Se trata de un modelo de acción (policy) pequeño: los metadatos del Hub indican 51.609.228 parámetros de pesos completos y un repositorio de 0,2 GB en formato safetensors, con un total de 1.792M de "draws" de entrenamiento (18.667 actualizaciones con batch efectivo 96). Su relevancia es metodológica más que de producto: sirve como línea base de ACT dentro de una comparativa controlada con modelos de la misma familia (Diffusion Policy, SmolVLA, X-VLA, Cosmos3-Edge) evaluados con los mismos 40 semillas y las mismas condiciones de seguridad. El autor declara de forma explícita que el checkpoint es solo de simulación y que no se reivindica ninguna fiabilidad ni seguridad sobre robots físicos.

En la evaluación principal (`locked40`, cohorte de 40 semillas) el modelo obtiene 20/40 (50,0 %) de éxito en la métrica `RW1650` de colocación en la cesta, y 18/40 (45,0 %) en la métrica estricta `Strict1050`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action-Chunking Transformer), transformer de chunking de acciones con horizonte H=30 |
| Parametros totales | 51.609.228 (metadatos del Hub, pesos completos); el autor cita 1,792M de draws de entrenamiento |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte de acción H=8 en la medición de latencia; H=30 en la configuración de entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | No disponible (no aplica: modelo de robótica) |
| Licencia | `apache-2.0-with-imagenet-resnet18-notice` (etiquetada como `other` en el Hub, con aviso adicional de ResNet-18/ImageNet) |
| Formato de pesos | safetensors (librería LeRobot); tamaño del repositorio 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un Action-Chunking Transformer (ACT), la arquitectura presentada en el artículo arXiv:2304.13705. Combina un codificador visual de tipo ResNet-18 (de ahí el aviso de licencia asociado a ImageNet) con un transformer que predice un bloque o "chunk" de acciones futuras a partir de las observaciones, lo que reduce el error de exposición acumulado en políticas de imitación. La configuración de entrenamiento indicada en la tarjeta usa un horizonte H=30; la medición de latencia publicada se corresponde con H=8 y un régimen de control de 20 Hz.

El entrenamiento se realizó sobre el dataset `rynem8/so101-newton-clean100-causal12` (100 episodios normales, 82.527 fotogramas a 20 Hz), registrado en simulación con Isaac Lab 3.1.0 y Newton 1.9.0 (`ov_physx` + `ovrtx_pathtraced`). No consta uso de RLHF/DPO (no aplica), ni de datos reales. El checkpoint seleccionado es el de EMA (media móvil de pesos), elegido sobre un conjunto de desarrollo disjunto `dev8` (semillas 961100..961103 nominales y 961000..961003 aleatorizadas) sin tocar las 40 semillas de la cohorte `locked40`. El autor menciona un dataset opcional `Corrective80 causal12` con 80 episodios de recuperación, no utilizado en este modelo y sin mejora reivindicada.

## Capacidades

- Generación de comandos de acción para manipulación bimanual (pickup, handover de un cubo entre brazos y colocación en una cesta) en simulación.
- Control cercano al bucle a 20 Hz con salida en chunks de acciones.
- Percepción visual a partir de tres cámaras sincronizadas (vista general más muñeca izquierda y derecha), a 480×480 y 20 Hz.
- Cumplimiento de restricciones de seguridad explícitas durante la evaluación: límites de par, velocidad, contactos prohibidos y protección frente a contactos con distractores.
- Soporte de modo de "retirada" (`RW1650+retreat`): tras colocar el cubo, esperar 3 s con el cubo en reposo y devolver ambos brazos a casa con una tolerancia de 3°.
- No dispone de tool calling, function calling, capacidades de agente, multilingüismo, visión generalista ni modo de razonamiento.

## Casos de uso

- Línea base de política de imitación en simulación: usar este checkpoint como referencia (50,0 % en `RW1650`) para medir la ganancia de arquitecturas VLA o de modelos de mundo sobre el mismo dataset y la misma cohorte de evaluación.
- Validación de protocolos de evaluación reproducible: el autor publica definiciones exactas de las métricas `Strict1050`, `Strict900`, `RW1650` y `RW1650+retreat` sobre 40 semillas; el modelo sirve para verificar que un pipeline de evaluación replique esos números.
- Generación de vídeos de auditoría: los episodios de las semillas 5100 y 5101 que aprueban se distribuyen en MP4 a 20 Hz, útiles para revisar cualitativamente el comportamiento (agarre, transferencia entre brazos, retirada).
- Estudio de fallos en robótica de manipulación: los modos de fallo declarados (12 `timeout`, 6 `torque_guard`, 1 `distractor_contact` y 1 `forbidden_contact` en la pinza izquierda) permiten diseñar análisis detallados de causas raíz sobre un conjunto etiquetado.
- Entrenamiento y depuración de recetas: el repositorio `so101-data-factory-release` documenta el contrato de articulaciones y comandos, la calibración del rig de cámaras y las recetas de entrenamiento; el checkpoint permite reproducir el punto de partida y comparar cambios de hiperparámetros.
- Integración en LeRobot para pipelines de investigación: al seguir el formato de la librería LeRobot con safetensors, se puede cargar directamente en scripts de entrenamiento y evaluación sin conversiones adicionales.
- Referencia para ingeniería de seguridad en simulación: los límites de par, velocidad y contacto se comprueban durante la evaluación, lo que permite probar monitores de seguridad software antes de llevarlos a un robot físico (aunque el autor no reclama validez en hardware).

## Benchmarks y rendimiento

Evaluación en la cohorte `locked40` de simulación (métrica `dual_st900_st1050_rw1650_v2`, 40 semillas, mismas salvaguardas de seguridad):

| Cohorte | RW1650 (principal) | RW1650+retreat | Strict1050 |
|---|---:|---:|---:|
| Nominal (5000..5019) | 8/20 (40,0 %) | 8/20 (40,0 %) | 7/20 (35,0 %) |
| Aleatorizada (5100..5119) | 12/20 (60,0 %) | 12/20 (60,0 %) | 11/20 (55,0 %) |
| Global (40 semillas) | 20/40 (50,0 %) | 20/40 (50,0 %) | 18/40 (45,0 %) |

Comprobaciones adicionales: `strict900` 17/40 (42,5 %) y `RW Basket` 20/40 (50,0 %). La métrica `RW1650` implica una ventana de 82,5 s (1650 ticks) y la `Strict1050` de 52,5 s (1050 ticks). Los vídeos de las semillas 5100 y 5101 pasan tanto `Strict` como `RW+retreat`.

No se han publicado resultados de benchmarks en la información disponible para métricas estándar de IA (MMLU, HumanEval, GSM8K u otras); todos los datos son de éxito en tarea de simulación robótica.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la tarjeta. El repositorio ocupa 0,2 GB en pesos safetensors (51,6M de parámetros); con activaciones y el rig de tres cámaras a 480×480 la inferencia cabe holgadamente en GPUs de consumo.
- GPU de referencia: el autor ha realizado la evaluación en bucle cerrado con una RTX 5090. No consta una matriz comparativa con A100, H100 ni otras GPUs.
- GPU de consumo: sí cabe en GPUs de consumo; solo se cita la RTX 5090 como plataforma usada, sin datos de rendimiento en modelos inferiores.
- Opciones de despliegue: librería LeRobot (formato safetensors). No se documenta despliegue con vLLM, TGI, llama.cpp ni Ollama (son servidores de LLM y no aplican a este tipo de política).
- Latencia y throughput: la tarjeta publica una sección de latencia y suavidad a 20 Hz con H=8, pero los valores concretos no están disponibles en la información proporcionada. En la comparativa del ecosistema se ofrecen cifras de latencia de otros modelos (SmolVLA 89,9 ms y 5,98 GiB; X-VLA 62,7 ms), no del ACT.

## Comparativa con modelos similares

| Modelo / dataset | Rol | RW1650 | RW1650+retreat | Strict1050 | Exposición de entrenamiento | Licencia |
|---|---|---:|---:|---:|---|---|
| Cosmos3-Edge R32 36K EMA | World-Action Model (LoRA r=32) | 36/40 (90,0 %) | 34/40 (85,0 %) | 32/40 (80,0 %) | ~288K draws (3,79×) | no disponible en la información |
| Diffusion Policy H32 EMA | Diffusion Policy (n_obs=2, H=32) | 28/40 (70,0 %) | 28/40 (70,0 %) | 28/40 (70,0 %) | 1,792M draws (28.000 updates @ B64) | no disponible en la información |
| SmolVLA 32K EMA | Flow-Matching VLA (H=50, 89,9 ms / 5,98 GiB) | 26/40 (65,0 %) | 26/40 (65,0 %) | 25/40 (62,5 %) | 512K draws (32.000 updates @ B16) | no disponible en la información |
| X-VLA v5 12K EMA | VLA (auto, H=30, 62,7 ms) | 24/40 (60,0 %) | 24/40 (60,0 %) | 24/40 (60,0 %) | 192K draws (12K updates @ B16 efectivo) | no disponible en la información |
| ACT Adaptive v2 EMA (este modelo) | Action-Chunking Transformer (H=30) | 20/40 (50,0 %) | 20/40 (50,0 %) | 18/40 (45,0 %) | 1,792M draws (18.667 updates @ B96) | apache-2.0-with-imagenet-resnet18-notice |
| Dataset Clean100 causal12 | Datos de entrenamiento (100 episodios normales) | — | — | — | 82.527 fotogramas @ 20 Hz | no disponible en la información |
| Dataset Corrective80 causal12 | Extensión de recuperación opcional (no usada) | — | — | — | 80 episodios disjuntos (sin mejora reivindicada) | no disponible en la información |

En la comparativa, ACT queda por detrás de Diffusion Policy, SmolVLA, X-VLA y de forma muy marcada del modelo de mundo-acción Cosmos3-Edge; en `Strict1050` es el peor de los cinco con datos. A igualdad de draws (1,792M) Diffusion Policy lo supera en 20 puntos porcentuales en `RW1650` y en 25 en `Strict1050`. El autor no publica modelos comparables alternativos fuera de su propio ecosistema.

## Limitaciones y advertencias

- Solo simulación: el checkpoints está entrenado y evaluado exclusivamente en Isaac Lab 3.1.0 + Newton 1.9.0; el autor declara explícitamente que no se reivindica fiabilidad ni seguridad en robots físicos.
- Tasa de éxito moderada: 50,0 % en la métrica principal y 45,0 % en `Strict1050`, con 12/40 fallos por timeout y 6/40 por `torque_guard`.
- Sesgos no documentados: la información no incluye análisis de sesgos. La variabilidad de éxito entre cohortes nominal (40 %) y aleatorizada (60 %) sugiere sensibilidad a la aleatorización de condiciones, pero no se caracteriza su causa.
- Riesgo de alucinación: no aplica en sentido lingüístico; el equivalente es la generación de comandos erróneos o inseguros, mitigada en simulación con guardas de par, velocidad y contacto, que no se han validado en hardware.
- Idiomas: los metadatos del Hub declaran "no disponibles" porque es un modelo de robótica sin capacidad de lenguaje. No gestiona instrucciones en lenguaje natural.
- Licencia: `apache-2.0-with-imagenet-resnet18-notice`, etiquetada como `other` en el Hub. Requiere respetar el aviso adicional de ResNet-18/ImageNet al redistribuir; no es una Apache-2.0 pura. Revisar el fichero LICENSE antes de uso comercial.
- Datos de entrenamiento sintéticos: 100 episodios, 82.527 fotogramas, 18.667 actualizaciones; el dataset de recuperación `Corrective80` no se usó y no se reivindica mejora con él.
- Selección del checkpoint: elegido sobre `dev8`, no sobre `locked40`; no hay garantía de generalización más allá del régimen de la comprobación de 40 semillas.
- Métricas de dominio: los resultados no son comparables con benchmarks estándar de IA; la comparación solo es válida dentro de la misma cohorte y protocolo de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rynem8/so101-newton-act-clean100-ema
- Licencia: https://huggingface.co/rynem8/so101-newton-act-clean100-ema/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/rynem8/so101-newton-clean100-causal12
- Dataset de recuperación opcional: https://huggingface.co/datasets/rynem8/so101-newton-corrective80-causal12
- Modelo comparado Cosmos3-Edge R32 EMA: https://huggingface.co/rynem8/so101-newton-cosmos3-edge-clean100-r32-ema
- Modelo comparado Diffusion Policy H32 EMA: https://huggingface.co/rynem8/so101-newton-diffusion-clean100-ema
- Modelo comparado SmolVLA 32K EMA: https://huggingface.co/rynem8/so101-newton-smolvla-clean100-ema
- Modelo comparado X-VLA v5 12K EMA: https://huggingface.co/rynem8/so101-newton-xvla-clean100-ema
- Repositorio de documentación y recetas: https://github.com/rynem89/so101-data-factory-release
- Entorno y cámaras: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/ENVIRONMENT.md#calibrated-3-camera-rig-480--480--20-hz-synchronized
- Controles de motor y calibración: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/SO101_HARDWARE_AND_SIM_CALIBRATION.md#joint-and-command-contract
- Recetas de entrenamiento: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/TRAINING_RECIPES.md
- Protocolo de evaluación de 40 semillas: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/EVALUATION_AND_RESULTS.md#exact-metric-definitions-dual_st900_st1050_rw1650_v2
- Vídeo de la semilla 5100: https://huggingface.co/rynem8/so101-newton-act-clean100-ema/resolve/main/videos/act_seed5100.mp4
- Vídeo de la semilla 5101: https://huggingface.co/rynem8/so101-newton-act-clean100-ema/resolve/main/videos/act_seed5101.mp4
- Artículo ACT: https://arxiv.org/abs/2304.13705
