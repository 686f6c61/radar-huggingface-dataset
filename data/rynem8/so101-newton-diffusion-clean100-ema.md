# rynem8/so101-newton-diffusion-clean100-ema

## Resumen
`rynem8/so101-newton-diffusion-clean100-ema` es un checkpoint de politica de difusion (Diffusion Policy) para control robotico bimanual, entrenado dentro del ecosistema LeRobot y publicado por el autor rynem8. Resuelve una tarea concreta de manipulacion en simulacion: recoger un cubo, transferirlo entre brazos y depositarlo en una cesta con el robot bimanual SO-101. El entrenamiento se ha realizado exclusivamente sobre simulacion (`Isaac Lab 3.1.0` con `Newton 1.9.0`, fisica `ov_physx`) a partir del dataset `rynem8/so101-newton-clean100-causal12` (100 episodios nominales, 82.527 frames a 20 Hz).

El checkpoint dispone de 293.081.708 parametros en formato safetensors (1,2 GB de repositorio) y predice horizontes de accion de `H=32` con `n_obs=2` observaciones. En la cohorte de evaluacion simulada `locked40` (40 semillas) obtiene un 70,0 % de exito en la metrica primaria de colocacion en cesta (`28/40`), frente al 65,0 % de SmolVLA 32K EMA, el 60,0 % de X-VLA v5 12K EMA y el 50,0 % de ACT Adaptive v2 EMA, y por debajo del 90,0 % del modelo Cosmos3-Edge R32 en el mismo banco de pruebas.

Su relevancia ahora radica en que permite comparar directamente, con protocolo y semillas identicas, familias de politicas distintas (difusion, flow-matching, action-chunking, world-action) sobre el mismo hardware simulado, y en que el autor libera recetas de entrenamiento y guias de calibracion reproducibles. No es un modelo de lenguaje: es un controlador de acciones para robotica.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion para control; `n_obs=2`, horizonte de accion `H=32`) |
| Parametros totales | 293.081.708 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de texto; ventana de observacion de 2 frames y horizonte de prediccion de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robotico, sin salida textual) |
| Licencia | `apache-2.0-with-imagenet-resnet18-notice` (licencia `other` en el Hub, heredera de Apache 2.0 con aviso de ImageNet/ResNet-18) |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 1,2 GB |
| Entorno de simulacion | Isaac Lab 3.1.0 + Newton 1.9.0 (`ov_physx`, `ovrtx_pathtraced`) |
| Frecuencia de captura y control | 20 Hz (camaras sincronizadas 480x480) |
| Checksum/EMA | checkpoint EMA tras 28.000 actualizaciones a `B64` (1,792M de draws) |

## Arquitectura y entrenamiento
La arquitectura es una Diffusion Policy: una red que genera una trayectoria de acciones denoising iterativo a partir de condicionamiento visual y de estado libre de la observacion. En este checkpoint se emplean `n_obs=2` (dos observaciones previas) y un horizonte de accion `H=32`, lo que reduce el coste frente a horizontes mas largos como `H=50` (SmolVLA) o `H=30` (X-VLA). Los 293,1 M de parametros incluyen el encoder visual; la licencia especifica un aviso derivado de ImageNet/ResNet-18, coherente con el uso de un backbone ResNet-18 preentrenado. El checkpoint corresponde a una media exponencial de pesos (EMA) que suaviza el ruido estocastico del entrenamiento y estabiliza el rendimiento en evaluacion cerrada.

El entrenamiento se realizo sobre el dataset `rynem8/so101-newton-clean100-causal12`, formado por 100 episodios nominales con 82.527 frames a 20 Hz, procedentes de una configuracion de tres camaras sincronizadas (vista general y dos camaras de muneca) a 480x480. El modelo ha consumido 1,792M de draws (28.000 actualizaciones con batch 64). No se informa de RLHF ni de DPO; es entrenamiento supervisado de imitacion por difusion. El autor declara que el checkpoint fue seleccionado sobre la cohorte `locked40` reutilizada (comparando 12.5K/16K/28K/32K), en lugar de sobre un holdout limpio: la cohorte `final_unseen_holdout` (9000..9099 y 9100..9199) permanece bloqueada.

## Capacidades
- Control robotico bimanual en simulacion: generacion de trayectorias de acciones a 20 Hz para un robot SO-101 con dos brazos.
- Prediccion de acciones con horizonte `H=32` y condicionamiento sobre dos observaciones consecutivas (`n_obs=2`).
- Manipulacion visual: usa tres camaras (vista general y dos camaras de muneca) como entrada.
- Ejecucion de una tarea compuesta: agarre, transferencia entre brazos, colocacion en cesta y retorno de ambos brazos a posicion inicial (variante `+retreat`).
- Operacion bajo restricciones de seguridad: el protocolo de evaluacion impone limites de par, velocidad, contacto prohibido, distractores y camara de muneca.
- No dispone de: generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, function calling, agentes multi-paso, vision generalista ni multilingue.

## Casos de uso
- Comparativa de familias de politicas en simulacion: ejecutar este checkpoint en la misma cohorte `locked40` que SmolVLA, X-VLA, ACT y Cosmos3-Edge para aislar el efecto de la familia de modelo (difusion frente a flow-matching) con el mismo dataset y las mismas restricciones de seguridad.
- Punto de partida para transferencia sim-a-real en robotica bimanual: el modelo cubre agarre, transferencia y deposito, siendo un candidato inicial para fine-tuning con datos reales del SO-101, aunque el autor no garantiza fiabilidad en hardware fisico.
- Banco de pruebas en Isaac Lab: uso como policy en un bucle de evaluacion automatizada con 40 semillas, calculando tasas de exito y modos de fallo (aqui `stable_grasp_slip` 7/40, `torque_guard` 2/40, `carried_object_env_contact` 1/40 y `timeout` 2/40).
- Estudio de robustez a perturbaciones: la cohorte aleatoria (`5100..5119`) reduce el exito del 85,0 % nominal al 55,0 %, por lo que el checkpoint sirve para medir degradacion bajo variabilidad de entorno.
- Referencia de bajo coste frente a VLA: con `293 M` de parametros y `H=32`, es una alternativa mas ligera que un VLA completo (`89,9 ms` y `5,98 GiB` en SmolVLA) cuando solo se necesita la tarea concreta.
- Generacion de videos de validacion: los clips H.264 960x960 a 20 Hz de las semillas 5001 y 5100 permiten revisar cualitativamente el comportamiento y documentar resultados en informes.
- Aprendizaje y docencia de imitacion por difusion: sirve como ejemplo practico de Diffusion Policy sobre LeRobot con recetas de entrenamiento y protocolo de evaluacion publicados.

## Benchmarks y rendimiento
Protocolo `dual_st900_st1050_rw1650_v2`, simulacion exclusivamente, cohorte `locked40` (40 semillas; 20 nominales `5000..5019` y 20 aleatorias `5100..5119`).

| Metrica | Nominal (20) | Aleatoria (20) | Total (40) |
|---|---|---|---|
| `RW1650` (primaria, 82,5 s / 1650 ticks) | 17/20 (85,0 %) | 11/20 (55,0 %) | 28/40 (70,0 %) |
| `RW1650+retreat` | 17/20 (85,0 %) | 11/20 (55,0 %) | 28/40 (70,0 %) |
| `Strict1050` (52,5 s / 1050 ticks) | 17/20 (85,0 %) | 11/20 (55,0 %) | 28/40 (70,0 %) |
| `strict900` (crosscheck) | no disponible | no disponible | 25/40 (62,5 %) |

Comparativa de modelos en el mismo banco de pruebas:

| Modelo | Tipo | `RW1650` | `RW1650+retreat` | `Strict1050` | Exposicion de entrenamiento |
|---|---|---|---|---|---|
| Cosmos3-Edge R32 36K EMA | World-Action Model (LoRA `r=32`) | 36/40 (90,0 %) | 34/40 (85,0 %) | 32/40 (80,0 %) | ~288K draws (3,79x) |
| Diffusion Policy H32 EMA (este) | Diffusion Policy (`n_obs=2, H=32`) | 28/40 (70,0 %) | 28/40 (70,0 %) | 28/40 (70,0 %) | 1,792M draws (28.000 updates @ B64) |
| SmolVLA 32K EMA | Flow-Matching VLA (`H=50`, 89,9 ms / 5,98 GiB) | 26/40 (65,0 %) | 26/40 (65,0 %) | 25/40 (62,5 %) | 512K draws (32.000 updates @ B16) |
| X-VLA v5 12K EMA | VLA (`auto`, `H=30`, 62,7 ms en 4 semillas) | 24/40 (60,0 %) | 24/40 (60,0 %) | 24/40 (60,0 %) | 192K draws (12K updates @ B16) |
| ACT Adaptive v2 EMA | Action-Chunking Transformer (`H=30`) | 20/40 (50,0 %) | 20/40 (50,0 %) | 18/40 (45,0 %) | 1,792M draws (18.667 updates @ B96) |

Modos de fallo estrictos (12/40): `stable_grasp_slip` 7, `torque_guard` 2 (semillas 5102 y 5117), `carried_object_env_contact` 1 (5111), `timeout` 2 (5104 y 5113); cero contactos con distractores.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Como referencia de escala, el checkpoint ocupa 1,2 GB en el repositorio y contiene 293.081.708 parametros; la VRAM efectiva dependera de la precision de carga y del uso de las tres camaras a 480x480.
- GPU recomendadas: el autor reporta evaluacion en bucle cerrado sobre una RTX 5090; no se especifican GPU de entrenamiento ni de inferencia alternativas.
- Cabe en GPU de consumo: el modelo tiene 293 M de parametros, por lo que es razonablemente ejecutable en GPU de consumo con VRAM suficiente para el pipeline de vision a 20 Hz, pero no se aporta una cifra verificada de VRAM ni de latencia.
- Opciones de despliegue: libreria `lerobot` (etiqueta `library_name: lerobot`), con formato safetensors. No se citan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de roboticas de este tipo).
- Latencia y throughput: no se proporcionan datos de latencia ni de throughput especificos de este checkpoint; en la comparativa se mencionan 89,9 ms / 5,98 GiB para SmolVLA y 62,7 ms (4 semillas) para X-VLA, no para este modelo.
- Entorno de ejecucion de referencia: Isaac Lab 3.1.0 + Newton 1.9.0 con `ov_physx` y `ovrtx_pathtraced`.

## Comparativa con modelos similares
| Modelo | Parametros | Horizonte / contexto | `RW1650` (primaria) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diffusion Policy H32 EMA (este) | 293.081.708 | `H=32`, `n_obs=2` | 28/40 (70,0 %) | Apache 2.0 con aviso ImageNet/ResNet-18 | Hugging Face, libreria `lerobot` |
| SmolVLA 32K EMA | no disponible | `H=50` | 26/40 (65,0 %) | no disponible | Hugging Face (`rynem8/so101-newton-smolvla-clean100-ema`) |
| X-VLA v5 12K EMA | no disponible | `H=30` | 24/40 (60,0 %) | no disponible | Hugging Face (`rynem8/so101-newton-xvla-clean100-ema`) |
| ACT Adaptive v2 EMA | no disponible | `H=30` | 20/40 (50,0 %) | no disponible | Hugging Face (`rynem8/so101-newton-act-clean100-ema`) |
| Cosmos3-Edge R32 36K EMA | LoRA `r=32` | no disponible | 36/40 (90,0 %) | no disponible | Hugging Face (`rynem8/so101-newton-cosmos3-edge-clean100-r32-ema`) |

## Limitaciones y advertencias
- El autor declara explicitamente que el checkpoint es solo de simulacion y que no se afirma fiabilidad ni seguridad sobre robot fisico.
- Seleccion sobre cohorte reutilizada: el checkpoint se eligio sobre `locked40` (comparando 12.5K/16K/28K/32K), no sobre un holdout intacto; existe una cohorte `final_unseen_holdout` (9000..9099, 9100..9199) aun bloqueada, lo que introduce un sesgo potencial de seleccion.
- Caida de rendimiento bajo aleatorizacion: el exito baja del 85,0 % (nominal) al 55,0 % (aleatorio) en la metrica primaria, lo que evidencia sensibilidad a la variabilidad del entorno.
- Modos de fallo en evaluacion estricta: `stable_grasp_slip` en 7 de 40 semillas, `torque_guard` en 2, contacto con entorno en 1 y `timeout` en 2.
- Licencia con aviso adicional: `apache-2.0-with-imagenet-resnet18-notice`; el uso comercial debe revisar el aviso de ImageNet/ResNet-18 en el fichero LICENSE del repositorio.
- Sin capacidades de lenguaje: no maneja texto, idiomas, tool calling ni agentes; cualquier uso fuera de control robotico bimanual no esta cubierto.
- Dataset de partida limitado a 100 episodios nominales; el dataset opcional de recuperacion (`Corrective80 causal12`, 80 episodios disjuntos) no se ha usado aqui y no se alega mejora derivada de el.
- No se publican cifras de sesgos (concepto no aplicable a un controlador de acciones) ni de latencia/VRAM por configuracion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rynem8/so101-newton-diffusion-clean100-ema
- Licencia: https://huggingface.co/rynem8/so101-newton-diffusion-clean100-ema/blob/main/LICENSE
- Dataset de entrenamiento (`Clean100 causal12`): https://huggingface.co/datasets/rynem8/so101-newton-clean100-causal12
- Dataset de recuperacion opcional (`Corrective80 causal12`): https://huggingface.co/datasets/rynem8/so101-newton-corrective80-causal12
- Cosmos3-Edge R32 36K EMA: https://huggingface.co/rynem8/so101-newton-cosmos3-edge-clean100-r32-ema
- SmolVLA 32K EMA: https://huggingface.co/rynem8/so101-newton-smolvla-clean100-ema
- X-VLA v5 12K EMA: https://huggingface.co/rynem8/so101-newton-xvla-clean100-ema
- ACT Adaptive v2 EMA: https://huggingface.co/rynem8/so101-newton-act-clean100-ema
- Video de ejemplo, semilla nominal 5001: https://huggingface.co/rynem8/so101-newton-diffusion-clean100-ema/resolve/main/videos/diffusion_seed5001.mp4
- Video de ejemplo, semilla aleatoria 5100: https://huggingface.co/rynem8/so101-newton-diffusion-clean100-ema/resolve/main/videos/diffusion_seed5100.mp4
- Repositorio de recetas y guias (`so101-data-factory-release`): https://github.com/rynem89/so101-data-factory-release
- Guia de entornos y camaras: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/ENVIRONMENT.md#calibrated-3-camera-rig-480--480--20-hz-synchronized
- Guia de controles de motor y calibracion: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/SO101_HARDWARE_AND_SIM_CALIBRATION.md#joint-and-command-contract
- Recetas de entrenamiento: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/TRAINING_RECIPES.md
- Protocolo de evaluacion de 40 semillas: https://github.com/rynem89/so101-data-factory-release/blob/main/docs/EVALUATION_AND_RESULTS.md#exact-metric-definitions-dual_st900_st1050_rw1650_v2
- Referencia citada en las etiquetas (arXiv:2303.04137): https://arxiv.org/abs/2303.04137
