# TAPTIC/2026-12-04_cardv2_haptic_forcetargets

## Resumen

`TAPTIC/2026-12-04_cardv2_haptic_forcetargets` es un modelo de politica de robotica (policy) entrenado por el grupo TAPTIC para la tarea de insercion de una tarjeta de credito en una cartera, a partir de demostraciones hapticas. No es un modelo de lenguaje generalista: es un modelo vision-lenguaje-accion (VLA) construido sobre `Qwen3-VL-2B-Instruct` como columna vertebral, con un codificador tactil VQ-VAE acoplado y una cabeza de planificacion de acciones que produce planes de 1,6 s (16 slots). La novedad de esta variante frente a la version `base` es que, ademas del movimiento, predice la fuerza en la yema de cada dedo (|F| por dedo, pulgar a menique, en cuentas del SDK).

El modelo se distribuye como checkpoint de 8,4 GB (`model.pt`) acompanado de estadisticas de normalizacion, configuracion, procesador y un codificador tactil especifico (`vq2_v3_k64x2_delta.pt`). Se ejecuta con un commit fijado del repositorio T-Rex (rama `gcaddeo/taptic-force`), que anade el bucle de fuerza (`taptic/force_targets.py`). El interes actual es metodologico: permite evaluar si aprender a predecir fuerza durante el entrenamiento mejora la calidad del movimiento resultante, comparandolo contra el modelo base sobre las mismas colocaciones.

La ficha se elabora exclusivamente a partir de la model card publicada; los datos de arquitectura interna, composicion del dataset y licencia no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA sobre `Qwen3-VL-2B-Instruct` con codificador tactil VQ-VAE y cabeza de acciones/ fuerza; detalles internos no disponibles |
| Parametros totales | no disponible (pesos de 8,4 GB) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye `model.pt` sin indicar cuantizaciones) |
| Idiomas soportados | no disponible (la instruccion de tarea esta en ingles) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) para el checkpoint; `.pt` para el codificador tactil; `.npz` para el self-test |

## Arquitectura y entrenamiento

La politica se construye sobre `Qwen3-VL-2B-Instruct`, un modelo vision-lenguaje de 2B parametros, y le anade un codificador tactil basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`), que convierte senales tactiles en tokens discretos. La salida de la politica es un plan de 1,6 s dividido en 16 slots, mas, en esta variante, un tensor `force_targets` de forma [16, 5] con la fuerza absoluta predicha por dedo (pulgar a menique) en cuentas del SDK. El modelo recibe como entrada la instruccion de tarea en lenguaje natural (`Take the credit card and insert it in the wallet.`), imagenes de camaras y senal tactil.

El entrenamiento usa 130 grabaciones de la tarea (datos v2), con las grabaciones completas incluidas (incluido el tramo de release, con la ultima accion repetida tras el final) y conservando los fotogramas alrededor de las pausas de teleoperacion de los operadores. Se ejecutan 17 epocas, aproximadamente 10.000 pasos de entrenamiento, con la misma receta que los modelos "piggybank". La card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo RLHF/DPO; el entrenamiento es de imitacion supervisada sobre demostraciones hapticas. La innovacion destacable es la prediccion auxiliar de fuerza y el bucle de fuerza opcional (`ForceLoop`) que la utiliza en tiempo de ejecucion.

## Capacidades

- Planificacion visomotora de acciones roboticas: genera planes de 1,6 s (16 slots) condicionados por instruccion en lenguaje natural, imagenes y tacto.
- Prediccion de fuerza por dedo: emite `force_targets` [16, 5] con la fuerza absoluta esperada en cada yema (pulgar, indice, corazon, anular, menique) en cuentas del SDK.
- Percepcion multimodal: vision (camaras) y tacto (codificador VQ-VAE) integrados en la misma politica.
- Ejecucion con o sin bucle de fuerza: sin `ForceLoop` actua como politica de posicion (la salida de fuerza se ignora); con `ForceLoop` cierra el bucle de fuerza sobre la prediccion.
- Modo touch-off para ablaciones: `TapticPolicy(..., touch_off=True)` permite ejecutar con entradas tactiles enmascaradas, util para estudiar la contribucion del tacto.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general ni generacion de codigo; el modelo esta especializado en una unica tarea de manipulacion.

## Casos de uso

- Investigacion en manipulacion haptica: comparar esta variante con `..._cardv2_haptic_base` sobre las mismas colocaciones de tarjeta y cartera para medir si la prediccion de fuerza mejora el movimiento; el protocolo esta descrito en la card.
- Insercion de objetos deformables o flexibles: la tarea de meter una tarjeta en una cartera requiere control fino de fuerza; el modelo predice fuerza por dedo y puede cerrar el bucle con `ForceLoop` para evitar doblar o soltar la tarjeta.
- Estudio de ablacion del tacto: usar `touch_off=True` para cuantificar cuanto depende la politica de la senal tactil frente a la vision, con registro de las banderas `touch_off`/`wrist_off` por decision.
- Despliegue en robot con control en tiempo real: el modelo planifica 1,6 s por delante y consume unos 0,26 s por decision, con replanificacion cada 3-4 slots (2,5-3 decisiones por segundo), lo que encaja en bucles de control a decenas de Hz con replanificacion.
- Validacion de pipelines de politica VLA: el repositorio incluye un self-test reproducible (`selftest/cardv2_haptic_forcetargets_selftest.npz`) con 8 decisiones de una demostracion reservada y comprobacion de checksums (`SHA256SUMS`), util para verificar una instalacion antes de ensayos en robot.
- Evaluacion offline comparativa: la card reporta distancias medias planificacion-operador sobre grabaciones reservadas (24,9 mm en grabaciones con feedback de guante; 28,6 mm sin el), lo que permite clasificar modelos sin tocar el robot.
- Integracion en estudios de teleoperacion: al conservar los fotogramas de las pausas de teleoperacion, el modelo puede reproducir y analizar transiciones humano-robot en tareas de insercion.

## Benchmarks y rendimiento

Resultados reportados en la model card (distancia media entre el plan de 1,6 s y el movimiento del operador; menor es mejor). Las puntuaciones offline solo ordenan modelos; la decision final la toma el robot.

| Grabaciones reservadas | Grabacion completa | Release | Camaras enmascaradas cerca del contacto | Touch off (limpio / camaras enmascaradas) |
|---|---|---|---|---|
| Tarjeta con feedback de guante (TAPTIC) | 24,9 mm | 49,3 mm | +16,4 mm | +0,11 / +0,16 mm |
| Tarjeta sin feedback de guante (NOHAPTIC) | 28,6 mm | 50,5 mm | +12,7 mm | +0,14 / +0,24 mm |

Comprobaciones en el cluster de entrenamiento (job 8157):

| Comprobacion | Resultado |
|---|---|
| Self-test en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas tactiles identicas; 0,26 s por decision; 7,9 GiB de memoria GPU |
| Wrapper frente a evaluacion offline (88 decisiones de 3 demostraciones reservadas) | 1,1 mm de media (una muestra a la vez en lugar de en lote) |

En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue considerandose valida. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU medidos en el self-test sobre NVIDIA L40S con el checkpoint completo.
- GPU recomendadas: NVIDIA L40S (validada en el cluster de entrenamiento); cualquier GPU con al menos ~8 GiB de VRAM libre deberia poder ejecutar la inferencia, aunque el rendimiento exacto en otros modelos no esta documentado.
- GPU de consumo: con 7,9 GiB de uso medido, cabe en tarjetas consumer con 8 GiB o mas (por ejemplo, RTX 3060 Ti/3070/4060 Ti de 8 GiB o superiores), si bien no se han publicado mediciones en estas.
- Opciones de despliegue: script oficial `scripts/taptic/deploy/taptic_policy.py` del repositorio T-Rex (commit `53b9952` de la rama `gcaddeo/taptic-force`), con `TapticPolicy` como interfaz Python. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,26 s por decision; replanificacion recomendada cada 3-4 slots, equivalente a 2,5-3 decisiones por segundo. Nunca debe agotarse el plan antes de replanificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento offline (grabacion completa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `TAPTIC/2026-12-04_cardv2_haptic_forcetargets` (esta ficha) | no disponible (8,4 GB) | no disponible | 24,9 mm (con guante) / 28,6 mm (sin guante) | no disponible | Hugging Face, 0 descargas |
| `TAPTIC/..._cardv2_haptic_base` | misma receta, mismo tamano segun la card | no disponible | referencia de comparacion; valores no incluidos en esta ficha | no disponible | Hugging Face |
| Modelos "piggybank" de TAPTIC | misma receta de entrenamiento (17 epocas, ~10.000 pasos) | no disponible | no disponible | no disponible | Hugging Face |

La model card solo identifica como comparable directo la variante `..._cardv2_haptic_base`; no se dispone de datos de otros modelos VLA de terceros para esta tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: entrenado unicamente para la tarea `Take the credit card and insert it in the wallet.` con 130 grabaciones; no se espera generalizacion a otras tareas sin reentrenamiento.
- Dependencia de codigo fijado: requiere el commit `53b9952` (`53b9952c04a0348c07f1543de879dd4ccedd44fa`) de la rama `gcaddeo/taptic-force`; commits posteriores pueden cambiar el codigo y romper la compatibilidad. La rama "piggybank" no puede leer la salida de fuerza.
- Entradas y normalizacion acopladas: hay que usar el `stats_data.json` y el codificador tactil `vq2_v3_k64x2_delta.pt` incluidos; usar otro codificador invalida el modelo.
- Deriva entre GPUs: el self-test exacto (0,00 mm) solo se garantiza en L40S; en otras GPU se espera una diferencia de ~1 mm.
- Riesgo de fallo en tarea: la card enumera modos de fallo observables (fallo de agarre, tarjeta resbalada o caida, choque con el borde de la cartera, tarjeta doblada, fuerza excesiva, no soltar, vacilacion), lo que indica sensibilidad a la colocacion y a las condiciones.
- Degradacion sin vision del contacto: enmascarar las camaras cerca del contacto empeora la distancia entre +12,7 y +16,4 mm, lo que muestra dependencia critica de la vision en la fase de insercion.
- Dependencia del tacto: desactivar el tacto empeora entre +0,11 y +0,24 mm; el modelo usa tacto, aunque el efecto es pequeno en la metrica offline.
- Limites de fuerza configurables: los topes objetivo por dedo son 115/138/1/1/1 cuentas (pulgar a menique); una mala configuracion del bucle de fuerza puede danar el objeto o el robot.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Idiomas y sesgos: no hay informacion sobre sesgos, cobertura linguistica ni robustez fuera de la distribucion de entrenamiento.
- Sin datos de benchmarks estandar: no es posible comparar con modelos de lenguaje generales; las metricas son especificas de la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TAPTIC/2026-12-04_cardv2_haptic_forcetargets
- Repositorio de codigo T-Rex: https://github.com/hsp-iit/T-Rex
- Commit fijado: `53b9952c04a0348c07f1543de879dd4ccedd44fa` (rama `gcaddeo/taptic-force`)
- Guia de ejecucion paso a paso: `HOW_TO_RUN.md` (en el repositorio del modelo)
- Guia del bucle de fuerza: `docs/TAPTIC_FORCE_LOOP.md` (en el repositorio T-Rex)
- Documentacion de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
- Modelo de comparacion: `TAPTIC/..._cardv2_haptic_base` (referencia de la comparativa)
