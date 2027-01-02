# rynem8/so101-newton-cosmos3-edge-clean100-r32-ema

## Resumen

`rynem8/so101-newton-cosmos3-edge-clean100-r32-ema` es un adaptador LoRA de rango 32 sobre el modelo base `lerobot/Cosmos3-Edge`, orientado a robótica bimanual en simulación. Lo publica el usuario `rynem8` como un world-action model (WAM) afinado sobre el conjunto de datos `rynem8/so101-newton-clean100-causal12`, con el que se especializa en una tarea concreta: recoger, transportar y depositar un cubo en una cesta con dos brazos SO-101 simulados.

El adaptador se distribuye en formato safetensors con la librería `lerobot` y no incluye los pesos base de Cosmos3-Edge, que deben obtenerse por separado. El objetivo declarado es exclusivamente simulación: el autor no reclama fiabilidad en robot físico, generalización zero-shot ni garantías de seguridad. Su interés ahora es doble: documenta un caso realista de entrenamiento LoRA sobre un modelo de acción de última generación, y publica una metodología de evaluación cerrada con métricas de tarea, guardas de seguridad y análisis de sobreajuste por fases.

El checkpoint publicado corresponde a 36 000 actualizaciones acumuladas con EMA de potencia (`sigma_rel=0.1`), 288 000 sorteos sobre 76 027 anclas, y alcanza un 90 % de éxito en la métrica principal `RW1650` sobre 40 semillas de simulación (`locked40`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre el modelo base `lerobot/Cosmos3-Edge` (world-action model de Cosmos) |
| Parametros totales | no disponible (el repositorio contiene solo el adaptador LoRA, 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (el autor no lista cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no aplica: entrada/salida multimodales de robótica) |
| Licencia | OpenMDW 1.1 (`other`) |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) |
| Libreria de inferencia | `lerobot` |
| Tag de pipeline | `robotics` |
| Modelo base | `lerobot/Cosmos3-Edge` (revision `35d07f7f5ebedc020125dd06e87eee47109276ed`) |
| Dataset de entrenamiento | `rynem8/so101-newton-clean100-causal12` |
| Entorno de simulacion | Isaac Lab 3.1.0 + Newton 1.9.0 (fisica `ov_physx`, renderizado `ovrtx_pathtraced`) |
| Tamano del repo | 0,2 GB |
| Checkpoint | 36 000 actualizaciones acumuladas (32 000 base + 4 000 cola coseno a LR bajo, `5e-5 -> 2.5e-6`), EMA `PowerEMA sigma_rel=0.1` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 ajustado mediante PEFT sobre `lerobot/Cosmos3-Edge`, un world-action model orientado a robótica. El autor no detalla la arquitectura interna del backbone (transformer denso, MoE o hibrido), pero el pipeline y la nomenclatura (`world-action-model`) apuntan a un modelo predictivo de mundo accionable, que toma observaciones visuales (camaras de muneca incluidas, segun las guardas de seguridad) y salidas de acciones discretas por tick. El adaptador se inyecta sobre las capas del backbone; no se publican pesos base ni la configuracion LoRA completa.

El entrenamiento se realizo sobre `rynem8/so101-newton-clean100-causal12`, con 76 027 anclas elegibles y 287 997 sorteos acumulados (~3,79 pasadas sobre el ancla). La receta indicada es: 32 000 actualizaciones base mas 4 000 adicionales con una cola coseno de learning rate bajo (`5e-5 -> 2.5e-6`), batch efectivo 8 (`B4×2`), weight decay 0,0 y EMA de potencia con `sigma_rel=0.1`. La progresion de checkpoints descrita en la model card muestra un pico claro en 36 000 actualizaciones y una regresion notable al llegar a 40 000 (de 90 % a 72,5 % en `RW1650`), atribuida a sobreajuste. No se indica el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO (no aplica a un modelo de accion).

## Capacidades

- Control bimanual en simulacion: generacion de acciones para dos brazos SO-101 en tareas de pick-and-place (recogida, elevacion, traspaso y deposito en cesta).
- Acciones por tick a 20 Hz, con chunks de `H=8` (presupuesto de 400 ms por chunk).
- Ejecucion condicionada a observaciones visuales de camaras, incluidas las camaras de muneca sometidas a guardas de seguridad.
- Operacion en cohorte nominal y cohorte aleatorizada (entornos con perturbaciones) dentro del entorno Isaac Lab + Newton.
- Guardas de seguridad integradas en la evaluacion: `torque_guard`, `forbidden_contact`, `distractor_contact` y `stable_grasp_slip`.
- Soporte para inferencia via libreria `lerobot`, cargando el adaptador sobre el backbone Cosmos3-Edge.
- No dispone de soporte de tool calling, agentes, generacion de texto, codigo, matematicas ni capacidades multilingues: es un modelo de accion.

## Casos de uso

- Evaluacion reproducible de world-action models en simulacion: el repositorio incluye una cohorte fija de 40 semillas (`5000..5019` nominales, `5100..5119` aleatorizadas) con metricas definidas (`RW1650`, `RW1650+retreat`, `Strict1050`, `Strict900`) y un SHA-256 de resumen de evaluacion, lo que permite comparar recetas de entrenamiento sin construir un entorno nuevo.
- Benchmark de estrategias LoRA/PEFT en robótica: la model card documenta la progresion 32K -> 36K -> 40K con el mismo entorno y guardas, caso ideal para estudiar sobreajuste en adaptadores de bajo rango para tareas roboticas.
- Generacion de demos de politica para revision humana: los clips MP4 verificados (`seed5001`, `seed5003`, `seed5100`) sirven como material de inspeccion cualitativa de la politica antes de escalarla a simulacion mas larga.
- Estudio de robustez a perturbaciones: la cohorte aleatorizada logra 20/20 en `RW1650` con 0 contactos de distractor, lo que permite usar el modelo como linea base para probar cambios de curriculum o augmentaciones.
- Deteccion de fallos por etapa: los desgloses por fase (`pickup`, `lift`, `handover`, `basket settled`, `retreat`) hacen que este checkpoint funcione como oraculo de diagnostico para pipelines de entrenamiento de otros adaptadores.
- Prototipado rapido de tareas pick-and-place bimanuales antes de invertir en robot fisico: al estar toda la evaluacion en simulacion con guardas de torque y contacto, sirve para filtrar politicas candidatas que despues se transferiran o se descartaran.
- Integracion en estudios de latencia: el autor publica tiempos de politica (`mean 615,94 ms`, `p50 608,91 ms`, `p95 648,50 ms`, `max 877,21 ms`) en RTX 5090 con `n=340`, utiles para dimensionar el presupuesto de control a 20 Hz.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la cohorte `locked40` (simulacion, 40 semillas, mismas guardas de seguridad en todas las metricas):

| Cohorte | RW1650 (principal) | RW1650+retreat | Strict1050 | Strict900 |
|---|---:|---:|---:|---:|
| Nominal (`5000..5019`) | 16/20 (80,0 %) | 16/20 (80,0 %) | 16/20 (80,0 %) | 14/20 (70,0 %) |
| Aleatorizada (`5100..5119`) | 20/20 (100,0 %) | 18/20 (90,0 %) | 16/20 (80,0 %) | 15/20 (75,0 %) |
| Total (40 semillas) | 36/40 (90,0 %) | 34/40 (85,0 %) | 32/40 (80,0 %) | 29/40 (72,5 %) |

Progresion de checkpoints del adaptador R32 EMA:

| Checkpoint | Sorteos (pasadas) | RW1650+retreat | RW1650 | Strict1050 | Strict900 | VRAM pico en eval |
|---|---:|---:|---:|---:|---:|---:|
| 32K aplicado (base) | ~256K (3,37x) | 29/40 (72,5 %) | 29/40 (72,5 %) | 28/40 (70,0 %) | 27/40 (67,5 %) | 24 561 MiB |
| **36K aplicado (este)** | **~288K (3,79x)** | **34/40 (85,0 %)** | **36/40 (90,0 %)** | **32/40 (80,0 %)** | **29/40 (72,5 %)** | 24 275 MiB |
| 40K aplicado | ~320K (4,21x) | 27/40 (67,5 %) | 29/40 (72,5 %) | 24/40 (60,0 %) | 22/40 (55,0 %) | 23 895 MiB |

Desglose por etapa en `locked40`: pickup 36/40, lift 36/40, handover 36/40, basket settled 36/40, retreat 34/40. Fallos en `RW1650` (4/40): 2 por `torque_guard` (semillas 5000 y 5015) y 2 por `forbidden_contact`, con 0 `distractor_contact`. Fallos en `Strict` (8/40): 2 `torque_guard`, 2 `distractor_contact`, 3 `timeout`, 1 `stable_grasp_slip`. Las 20 semillas aleatorizadas registran 0 guardas y 0 contactos de distractor. Resumen SHA-256 de la evaluacion: `d8dbc0f2222b618581139698d3b3abe95c036ef40f8e29cf0f25643e64e69342`.

Metricas de latencia publicadas (politica sola, RTX 5090, `n=340` llamadas en 4 semillas, `H=8` / presupuesto 400 ms): `615,94 / 608,91 / 648,50 ms` para media / p50 / p95, `max=877,21 ms`. Este valor supera el presupuesto de 400 ms por chunk; el autor no publica la ratio completa ni el throughput resultante.

## Requisitos de hardware

- VRAM pico medida durante la evaluacion: 24 275 MiB (~23,7 GiB) en el checkpoint 36K; 23 895–24 561 MiB en los otros checkpoints. Cifra sobre el entorno de simulacion, no solo carga de pesos, y con RTX 5090.
- GPU recomendadas para reproducir el setup del autor: RTX 5090 (usada en las mediciones de latencia). En la practica, el requisito de ~24 GiB lleva a A100 40/80 GB, H100 o L40S como alternativas; el autor no publica resultados en esas tarjetas.
- En consumer GPU: no cabe en tarjetas de 16 GB ni en 24 GB de forma estandar; el uso medido de ~24 GiB en RTX 5090 deja muy poco margen y no se documentan cuantizaciones alternativas.
- Despliegue: las etiquetas y la libreria indican `lerobot`, por lo que el adaptador se carga a traves de ese ecosistema sobre `lerobot/Cosmos3-Edge`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: media 615,94 ms, p50 608,91 ms, p95 648,50 ms, max 877,21 ms por llamada a la politica con `H=8` (400 ms de presupuesto). El autor senala que la media supera el presupuesto de chunk, sin provideir throughput completo.

## Comparativa con modelos similares

| Aspecto | `so101-newton-cosmos3-edge-clean100-r32-ema` | `lerobot/Cosmos3-Edge` (base) | Otros WAM/politicas SO-101 |
|---|---|---|---|
| Tipo | Adaptador LoRA R32 especializado | World-action model base | no disponible |
| Parametros totales | no disponible (adaptador 0,2 GB) | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento en tarea | 90,0 % `RW1650` / 80,0 % `Strict1050` en `locked40` | no disponible en la informacion | no disponible |
| Licencia | OpenMDW 1.1 | no disponible en la informacion | no disponible |
| Disponibilidad | Publico en HF, solo adaptador | Publico en HF, pesos base | no disponible |

No se incluyen aqui comparaciones con otros world-action models conocidos (por ejemplo, familias tipo pi0 / GR00T) porque la informacion proporcionada no contiene datos verificados de evaluacion bajo las mismas metricas ni licencias; cualquier cifra seria inventada.

## Limitaciones y advertencias

- Simulacion exclusivamente: el autor declara explicitamente cero fiabilidad en robot fisico, generalizacion zero-shot ni garantias de seguridad.
- Sobreajuste comprobado: al continuar hasta 40K actualizaciones el rendimiento cae de 90 % a 72,5 % en `RW1650`; usar checkpoints mas alla del 36K sobre este dataset degrada la tarea.
- El repositorio no contiene los pesos base de `lerobot/Cosmos3-Edge`; el usuario debe obtenerlos por separado y respetar sus condiciones de licencia.
- Latencia por encima del presupuesto: la media (615,94 ms) excede los 400 ms por chunk publicados, y el p95 llega a 648,50 ms. No usar estos tiempos como referencia para aplicaciones con requisitos mas estrictos sin volver a medir.
- Rendimiento desigual entre cohortes: nominales 80 % frente a aleatorizadas 100 % en `RW1650`; los fallos se concentran en `torque_guard` y `forbidden_contact`, no en errores de percepcion.
- Datos de hardware y entorno muy especificos: las guardas y metricas dependen de `Isaac Lab 3.1.0 + Newton 1.9.0`, con `ov_physx` y `ovrtx_pathtraced`; resultados no son transferibles sin replicar esa pila.
- Repositorio con 0 descargas y 0 likes; creado el 2026-12-30 y actualizado el 2027-01-01, por lo que no existe aun validacion independiente por parte de terceros.
- Licencia OpenMDW 1.1 con `LICENSE` y `NOTICE` en el repo: revisar esas condiciones antes de uso comercial o redistribucion del adaptador.
- No se documenta riesgo de alucinacion en terminos de texto (modelo de accion), pero si de contactos prohibidos o violaciones de torque no cubiertas por las guardas.
- No se declara soporte multilingue ni de lenguajes de programacion; no es el proposito del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rynem8/so101-newton-cosmos3-edge-clean100-r32-ema
- Licencia (OpenMDW 1.1): https://huggingface.co/rynem8/so101-newton-cosmos3-edge-clean100-r32-ema/blob/main/LICENSE
- Modelo base: https://huggingface.co/lerobot/Cosmos3-Edge (revision `35d07f7f5ebedc020125dd06e87eee47109276ed`)
- Dataset: https://huggingface.co/datasets/rynem8/so101-newton-clean100-causal12
- Video nominal (semilla 5001): https://huggingface.co/rynem8/so101-newton-cosmos3-edge-clean100-r32-ema/resolve/main/videos/cosmos36k_seed5001.mp4
- Video nominal (semilla 5003): https://huggingface.co/rynem8/so101-newton-cosmos3-edge-clean100-r32-ema/resolve/main/videos/cosmos36k_seed5003.mp4
- Video aleatorizado (semilla 5100): https://huggingface.co/rynem8/so101-newton-cosmos3-edge-clean100-r32-ema/resolve/main/videos/cosmos36k_seed5100.mp4
- Bibliotecas usadas: `lerobot`, `peft`
