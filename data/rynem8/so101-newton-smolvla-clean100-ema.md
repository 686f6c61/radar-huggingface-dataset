# rynem8/so101-newton-smolvla-clean100-ema

## Resumen

`rynem8/so101-newton-smolvla-clean100-ema` es un checkpoint de robotica basado en SmolVLA (Vision-Language-Action) afinado para una tarea bimano de manipulacion (pickup, handover y colocacion en cesta de un cubo) sobre un robot SO-101 en simulacion. Lo publica el usuario rynem8 sobre el modelo base `lerobot/smolvla_base` y se distribuye en formato safetensors bajo licencia Apache 2.0, con unos 450 millones de parametros totales.

El checkpoint corresponde a la iteracion de 32.000 pasos (`32K`) de un barrido PowerEMA y fue seleccionado como el mejor de ese barrido. El autor declara explicitamente que se trata de un modelo solo de simulacion (Isaac Lab 3.1.0 + Newton 1.9.0, `ov_physx` + `ovrtx_pathtraced`) y que no se reivindica fiabilidad ni seguridad en robot fisico.

Su relevancia practica es acotada pero concreta: sirve como referencia reproducible de una politica VLA con flow matching frente a alternativas como Diffusion Policy, ACT o X-VLA en el mismo entorno y protocolo de evaluacion de 40 semillas (`locked40`), con metricas publicadas de exito estricto e inclusivo de retirada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) con flow matching, horizonte `H=50`, base SmolVLA |
| Parametros totales | 450.046.176 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de control por pasos a 20 Hz; no se documenta ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es una politica Vision-Language-Action que combina observaciones visuales (una camara de vista general a 480x480 y dos camaras de muneca, sincronizadas a 20 Hz) con el estado del robot para generar acciones mediante flow matching con un horizonte de prediccion `H=50`. El modelo deriva de `lerobot/smolvla_base` (revision `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`) y se ha afinado sobre el dataset `rynem8/so101-newton-clean100-causal12` (100 episodios nominales, 82.527 frames a 20 Hz).

El entrenamiento reportado corresponde a 512.000 "draws" (32.000 actualizaciones con batch de 16) y se selecciono el checkpoint de 32K de un barrido PowerEMA a 16K/32K/48K, por obtener la mejor puntuacion en el cohorte `locked40` (16K: 15/40 en la metrica RW y 11/40 en estricta; 32K: 26/40 y 25/40; 48K: 23/40 y 22/40). El autor indica que el dataset de recuperacion opcional `Corrective80` no se utilizo en este modelo y no se reivindica mejora alguna por su uso.

## Capacidades

- Generacion de acciones bimano en simulacion para una tarea concreta: recogida (pickup), elevacion (lift), traspaso entre brazos (handover), colocacion del cubo en una cesta y retirada a posicion inicial.
- Control cerrado a 20 Hz con observaciones de tres camaras sincronizadas (vista general 480x480 mas dos camaras de muneca) y estado articular.
- Cumplimiento de guardas de seguridad de simulacion: limites de par, velocidad, contactos prohibidos con distractor y con el entorno, y guardas de camara de muneca.
- Politica de flow matching con horizonte de accion de 50 pasos (`H=50`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, dialogo, codigo, vision general fuera del bucle de control ni multilingue.

## Casos de uso

- Evaluacion comparativa de politicas: usar el modelo como linea base VLA de flow matching en el cohorte `locked40` y comparar exito frente a Diffusion Policy, ACT y X-VLA bajo metricas identicas y guardas de seguridad comunes.
- Desarrollo de pipelines de grano fino: el codigo y los protocolos publicados por el autor (`so101-data-factory-release`) permiten reproducir el entrenamiento y la evaluacion en Isaac Lab 3.1.0 con Newton 1.9.0.
- Pruebas de estres en simulacion: analizar los modos de fallo documentados (`torque_guard`, `timeout`, `stable_grasp_slip`) para disenar guardas o politicas de recuperacion antes de pasar a hardware.
- Estudio de transferencia sim-a-real: al ser solo simulacion, sirve como punto de partida para estudiar que metricas de simulacion correlacionan con exito en el SO-101 fisico, sin asumir fiabilidad en hardware.
- Generacion de datos sinteticos de demostracion: publicar rollouts verificados (solo semillas que pasan estricta y RW+retreat) como material audiovisual para analisis de trayectorias y contactos.
- Investigacion en flow matching para robotica: comparar el efecto del numero de draws (512K frente a 1,792M de Diffusion Policy y ACT) y del horizonte `H=50` frente a `H=32` o `H=30` en la misma tarea.

## Benchmarks y rendimiento

Cohorte `locked40` (40 semillas, simulacion, mismas guardas de seguridad, metrica `dual_st900_st1050_rw1650_v2`):

| Cohorte | RW1650 (principal) | RW1650+retreat | Strict1050 |
|---|---:|---:|---:|
| Nominal (`5000..5019`) | 16/20 (80,0 %) | 16/20 (80,0 %) | 16/20 (80,0 %) |
| Aleatorizado (`5100..5119`) | 10/20 (50,0 %) | 10/20 (50,0 %) | 9/20 (45,0 %) |
| Global (40 semillas) | 26/40 (65,0 %) | 26/40 (65,0 %) | 25/40 (62,5 %) |

Desglose por etapas (`locked40`): pickup 32/40, lift 32/40, handover 26/40 en RW (25/40 en estricta), cubo asentado en cesta 26/40, retirada 26/40. Comprobacion adicional: `strict900` 24/40 (60,0 %; 15/20 nominal, 9/20 aleatorizado).

Modos de fallo: en RW (14/40) se reparten en 8 `torque_guard`, 6 `timeout`, 0 `distractor_contact` y 0 `carried_object_env_contact`; en estricta (15/40) se registran 6 `stable_grasp_slip`, 2 `torque_guard`, 7 `timeout`, 0 `distractor_contact` y 0 `carried_object_env_contact`.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada. Con 450 millones de parametros en safetensors, la inferencia en precision nativa cabe en GPUs consumer (por ejemplo, RTX 4090) y con margen en A100/H100; el repo ocupa 0,9 GB, lo que da una cota superior del peso en disco.
- GPU empleadas en la evaluacion: el autor indica evaluacion en bucle cerrado sobre RTX 5090.
- Cabe en GPU consumer: si, dado el tamano de parametros; cuantizaciones GGUF/INT8 no estan documentadas para este modelo.
- Opciones de despliegue: libreria `lerobot` (etiqueta `lerobot` en el Hub, pipeline `robotics`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que ademas no son el entorno tipico para politicas VLA de control en bucle.
- Latencia y throughput: no publicados para este checkpoint. Como referencia cruzada del mismo entorno, el modelo X-VLA de la comparativa reporta 62,7 ms en una medicion de 4 semillas; no hay dato equivalente para este SmolVLA.

## Comparativa con modelos similares

| Modelo / dataset | Rol | RW1650+retreat | Strict1050 | Exposicion de entrenamiento |
|---|---|---:|---:|---|
| Cosmos3-Edge R32 36K EMA | World-Action Model (LoRA `r=32`) | 34/40 (85,0 %), 36/40 en cesta | 32/40 (80,0 %) | ~288K draws (3,79x) |
| Diffusion Policy H32 EMA | Diffusion Policy (`n_obs=2, H=32`) | 28/40 (70,0 %) | 28/40 (70,0 %) | 1,792M draws (28.000 updates, `B64`) |
| SmolVLA 32K EMA (este modelo) | Flow-Matching VLA (`H=50`) | 26/40 (65,0 %) | 25/40 (62,5 %) | 512K draws (32.000 updates, `B16`) |
| X-VLA v5 12K EMA | VLA (`auto`, `H=30`, 62,7 ms en 4 semillas) | 24/40 (60,0 %) | 24/40 (60,0 %) | 192K draws (12K updates, `B16` efectivo) |
| ACT Adaptive v2 EMA | Action-Chunking Transformer (`H=30`) | 20/40 (50,0 %) | 18/40 (45,0 %) | 1,792M draws (18.667 updates, `B96` efectivo) |

Todos comparten licencia Apache 2.0 en el Hub, el mismo protocolo de evaluacion de 40 semillas y el mismo dataset base `clean100` (82.527 frames a 20 Hz). Este SmolVLA queda por debajo de Cosmos3-Edge y Diffusion Policy en exito, pero por encima de X-VLA y ACT con menos exposicion de entrenamiento que Diffusion Policy y ACT.

## Limitaciones y advertencias

- Solo simulacion: el autor declara explicitamente que no se reivindica fiabilidad ni seguridad en robot fisico; no debe desplegarse en hardware sin evaluacion propia.
- Brecha nominal-aleatorizado: 80,0 % en semillas nominales frente a 50,0 % en aleatorizadas en la metrica principal, lo que indica sensibilidad a variaciones de la escena.
- Fallos dominantes: `torque_guard` y `timeout` en la metrica RW; `stable_grasp_slip` y `timeout` en la estricta.
- Alcance reducido a una unica tarea (pickup, handover y colocacion de un cubo en cesta) y a un unico entorno (Isaac Lab 3.1.0 + Newton 1.9.0); no hay datos de generalizacion a otras tareas u objetos.
- Idiomas no disponibles en metadatos: no consta soporte linguistico, dado que es una politica de control y no un modelo de lenguaje conversacional.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion en hardware traslada todo el riesgo de seguridad al integrador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado el 31 de diciembre de 2026: no existe validacion externa por parte de la comunidad.
- El dataset de recuperacion `Corrective80` no se ha usado aqui; no se reivindica mejora por su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rynem8/so101-newton-smolvla-clean100-ema
- Dataset de entrenamiento: https://huggingface.co/datasets/rynem8/so101-newton-clean100-causal12
- Dataset correctivo opcional: https://huggingface.co/datasets/rynem8/so101-newton-corrective80-causal12
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Receta SmolVLA: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/recipes/smolvla.md
- Entornos y camaras: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/ENVIRONMENT.md
- Calibracion de hardware y simulacion: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/SO101_HARDWARE_AND_SIM_CALIBRATION.md
- Protocolo de evaluacion de 40 semillas: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/EVALUATION_AND_RESULTS.md
- Eval Studio: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/EVAL_STUDIO.md
- Paper de referencia: https://arxiv.org/abs/2506.01844
- Comparativas: https://huggingface.co/rynem8/so101-newton-cosmos3-edge-clean100-r32-ema , https://huggingface.co/rynem8/so101-newton-diffusion-clean100-ema , https://huggingface.co/rynem8/so101-newton-xvla-clean100-ema , https://huggingface.co/rynem8/so101-newton-act-clean100-ema
- Videos de evaluacion: https://huggingface.co/rynem8/so101-newton-smolvla-clean100-ema/resolve/main/videos/smolvla_seed5002.mp4
