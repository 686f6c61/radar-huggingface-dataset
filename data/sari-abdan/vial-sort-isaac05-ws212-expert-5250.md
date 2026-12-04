# sari-abdan/vial-sort-isaac05-ws212-expert-5250

## Resumen

Este repositorio contiene un checkpoint de ajuste fino del modelo Isaac 0.5 de Perceptron, un modelo vision-language-action (VLA) de tipo mezcla de expertos (MoE) con 35.700 millones de parametros totales y unos 2.500 millones activos por token. En concreto, se ha entrenado unicamente el "experto de accion" (un transformer de flow matching de 579.186.496 parametros, 0,58B), manteniendo congelados el codificador de vision y el backbone de lenguaje. El objetivo es que un brazo robotico de bajo coste SO-101 mueva un vial de una ranura concreta a otra, o a un contenedor de residuos, a partir de instrucciones en lenguaje natural.

El modelo parte del checkpoint publico `PerceptronAI/Isaac-0.5-SO100_101` y se ha ajustado con 212 de las 220 demostraciones del dataset `sari-abdan/vial-sort-slots-220`, tras recortar los tramos inactivos iniciales y finales (108.253 fotogramas utiles). El entrenamiento cubre 5.250 pasos de una programacion de 21.000 pasos, con AdamW, learning rate de 5e-05 con decaimiento coseno y precision bfloat16, sobre una unica GPU RTX PRO 6000 Blackwell.

Es relevante ahora porque demuestra el ajuste eficiente de un VLA grande (35,7B) mediante el entrenamiento exclusivo del experto de accion, reduciendo el estado de entrenamiento de unos 572 GB a una fraccion manejable. No obstante, se trata de un checkpoint de investigacion: el propio autor advierte que no se ha ejecutado aun sobre el robot fisico y que el unico resultado disponible es la evaluacion offline en lazo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) MoE; experto de accion basado en transformer de flow matching |
| Parametros totales | 35.700 millones (modelo completo); el repositorio contiene solo el experto de accion de 579.186.496 parametros |
| Parametros activos | Aproximadamente 2.500 millones por token (modelo completo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del experto en float32; backbone congelado en bfloat16) |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`expert.safetensors`); requiere reconstruccion del checkpoint completo mediante `expert_export.py` |

## Arquitectura y entrenamiento

Isaac 0.5 es un modelo vision-language-action de tipo mezcla de expertos. El repositorio no incluye el modelo completo (72 GB, de los cuales 70 GB son el modelo base sin cambios), sino solo la parte entrenada: el experto de accion, un transformer de flow matching con pesos maestros en float32. El codificador de vision y el backbone de lenguaje permanecen congelados en bfloat16. La reconstruccion del checkpoint completo se realiza con `expert_export.py`, que requiere `torch` y `safetensors`, y se ha verificado que reproduce el checkpoint original bit a bit (1616 tensores en cada uno de los cuatro checkpoints de la ejecucion).

El entrenamiento uso 212 demostraciones del dataset `vial-sort-slots-220`, con los tramos inactivos iniciales y finales recortados (108.253 fotogramas), fotogramas iniciales sin operador en la camara de muneca, una frase por movimiento y aumento de imagenes. Se aplicaron convenciones de articulaciones propias de Isaac (signos [1, -1, 1, 1, 1, 1], offsets [0, 90, 90, 0, 0, 0] grados) y normalizacion con los percentiles agrupados SO-100/101, ampliados solo donde los datos propios iban mas alla (flexion de muneca +15 %, codo +3 %). El entrenamiento cubre 5.250 de 21.000 pasos con tamano de lote 12, AdamW (beta 0,9/0,95, sin weight decay, recorte de gradiente 1,0), learning rate del experto de 5e-05 tras 200 pasos de calentamiento con decaimiento coseno hasta 5e-06, en bfloat16. El cargador de Perceptron solo acepta GPUs H100; el autor elimino unicamente esa comprobacion (manteniendo la de version de torch/CUDA), por lo que los resultados en su GPU no estan verificados por Perceptron.

Las entradas son la camara de muneca (asignada a la ranura `top` de Isaac), la camara cenital `top_down` (asignada a la ranura `side`), ambas a 640x480, las 6 posiciones articulares y el prompt. La salida son 6 objetivos articulares absolutos en fragmentos de 60 pasos a 30 fps.

## Capacidades

- Generacion de acciones roboticas: predice 6 objetivos articulares absolutos (shoulder pan, shoulder lift, elbow, wrist flex, wrist roll, gripper) en fragmentos de 60 pasos a 30 fps.
- Comprension de instrucciones en lenguaje natural con gramatica concreta: "Move the vial from position 3 of the right rack to slot 6 of the left rack" o "Move the vial from position 4 of the left rack to the bin".
- Percepcion visual multimodal: procesa simultaneamente imagen de muneca e imagen cenital a 640x480.
- Control de brazo SO-101 de bajo coste en tareas de pick-and-place.
- Razonamiento de posicionamiento: distingue ranuras de origen (1, 3, 4, 6) y destino (1, 3, 6 o contenedor) segun la convencion izquierda/derecha del brazo seguidor.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues, modo de razonamiento explicito, vision general, audio ni otras capacidades fuera del dominio robotico descrito.

## Casos de uso

- Manipulacion de viales en laboratorio: el modelo traduce una instruccion como "mueve el vial de la posicion 3 de la bandeja derecha a la ranura 6 de la bandeja izquierda" en una secuencia de objetivos articulares para un SO-101, adecuado para tareas repetitivas de clasificacion de muestras.
- Clasificacion y descarte de residuos: con prompts del tipo "mueve el vial de la posicion 4 de la bandeja izquierda al contenedor", el modelo puede integrarse en una celda robotica que separe viales validos de los descartables.
- Investigacion en VLA de bajo coste: sirve como punto de partida para estudiar el ajuste eficiente de un VLA de 35,7B entrenando solo el experto de accion (0,58B), sin necesidad de reentrenar el backbone.
- Reproduccion de experimentos: al incluir `training_state/` con el estado del optimizador, el planificador y el RNG en el paso 5.250, permite continuar el entrenamiento hasta 21.000 pasos y comparar con los checkpoints publicados en 10.500, 15.750 y 21.000 pasos.
- Benchmarking de politicas de imitacion: el conjunto de prueba retenido (8 demostraciones, 76 momentos, muestreo cada 2 segundos) y su registro en `offline_check.json` permiten comparar de forma reproducible el error articular medio de distintas politicas.
- Prototipado de interfaces lenguaje-accion: la gramatica de prompts acotada (ranuras 1, 3, 4, 6 como origen; 1, 3, 6 o contenedor como destino) facilita construir y validar un parser de instrucciones antes de desplegar el modelo en el robot.
- Docencia y demostraciones: al ser un checkpoint pequeno en su parte entrenada (2,3 GB) y con licencia Apache 2.0, es util para ilustrar el flujo completo de reconstruccion, carga con el fork de LeRobot de Perceptron y evaluacion offline.

## Benchmarks y rendimiento

Evaluacion offline en lazo abierto sobre 8 demostraciones retenidas, en 76 momentos (cada 2 segundos). Se compara el primer segundo predicho con la accion siguiente del operador. La columna "gripper" cuenta, sobre 21 momentos en los que la pinza del operador se abrio o cerro mas de 5 grados, cuantas veces el modelo se movio en la misma direccion.

| Modelo | Error articular medio | Gripper |
|---|---|---|
| Isaac 0.5 antes del ajuste fino | 8,4 grados | 3 / 21 |
| Mantener quieto (baseline) | 5,2 grados | no disponible |
| 5.250 pasos (este checkpoint) | 2,93 grados | 16 / 21 |
| 10.500 pasos | 2,81 grados | 17 / 21 |
| 15.750 pasos | 2,79 grados | 19 / 21 |
| 21.000 pasos | 2,79 grados | 19 / 21 |

Error por articulacion de este checkpoint (shoulder pan, shoulder lift, elbow, wrist flex, wrist roll, gripper): 3,0; 3,4; 2,4; 4,2; 2,6; 2,0 grados. La prueba es en lazo abierto: el modelo nunca ve el resultado de sus propias acciones, por lo que dice poco sobre si un agarre tiene exito.

## Requisitos de hardware

- VRAM para reconstruir y cargar el checkpoint completo: el autor reporta 88 GiB en uso durante el entrenamiento sobre una RTX PRO 6000 Blackwell de 96 GB.
- El modelo base completo ocupa 143 GB en disco (descarga de `PerceptronAI/Isaac-0.5-SO100_101` en la revision `4626bb8`); el checkpoint reconstruido ocupa 68 GB.
- Este repositorio pesa 7,0 GB: experto entrenado de 2,3 GB en float32, estado de entrenamiento de 4,6 GB y ficheros de configuracion.
- GPU recomendadas: H100 (unica oficialmente aceptada por el cargador de Perceptron) y RTX PRO 6000 Blackwell (usada por el autor tras eliminar la comprobacion de modelo de GPU).
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) en su forma completa; el experto de accion aislado (2,3 GB) si cabria, pero no es autonomo sin el backbone.
- Despliegue: el fork de LeRobot de Perceptron (`perceptron-ai-inc/isaac`) es la unica via documentada de carga; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,24 segundos por paso de entrenamiento en RTX PRO 6000 Blackwell; 13 horas para 21.000 pasos. No se publica latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Error articular (offline) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (experto, 5.250 pasos) | 0,58B entrenados de 35,7B totales | no disponible | 2,93 grados | Apache 2.0 | Hugging Face |
| Isaac 0.5 base (`PerceptronAI/Isaac-0.5-SO100_101`) | 35,7B totales, ~2,5B activos | no disponible | 8,4 grados (sin ajuste a esta tarea) | no disponible en la informacion | Hugging Face |
| Checkpoints 10.500, 15.750 y 21.000 pasos del mismo run | 0,58B entrenados de 35,7B totales | no disponible | 2,81; 2,79; 2,79 grados | Apache 2.0 | Hugging Face |
| Otros VLA de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos VLA comparables (por ejemplo, de familias como OpenVLA o pi0) en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no es un producto y que no se ha ejecutado aun sobre el robot fisico; el unico resultado es la evaluacion offline en lazo abierto.
- La prueba offline no mide si un agarre tiene exito, ya que el modelo nunca observa las consecuencias de sus acciones.
- Cobertura de ranuras limitada por diseno: las ranuras 2 y 5 no aparecen en ningun prompt de entrenamiento; el modelo no deberia generalizar a ellas.
- Gramatica de prompts restringida a una unica plantilla en ingles; no se documenta soporte multilingue.
- Normalizacion heredada de los percentiles agrupados SO-100/101, con solo dos ajustes (flexion de muneca +15 %, codo +3 %), lo que puede introducir sesgos en articulaciones poco representadas.
- El flag `train_expert_only` guardado en la configuracion dice `false` aunque el entrenamiento fue solo del experto, por la limitacion del entrenador de Perceptron; conviene tenerlo en cuenta al reanudar el entrenamiento.
- Los resultados en GPU no H100 no estan verificados por Perceptron, ya que el autor elimino la comprobacion de modelo de GPU del cargador.
- Riesgo de alucinacion en la interpretacion de instrucciones fuera de la gramatica o del vocabulario de ranuras entrenado; no se han publicado evaluaciones de robustez ante prompts ambiguos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente debe verificarse por separado; no se detalla su licencia en la informacion disponible.
- El repositorio no incluye el modelo completo: sin descargar el base (143 GB) y ejecutar `expert_export.py`, el checkpoint no es utilizable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-5250
- Modelo base: https://huggingface.co/PerceptronAI/Isaac-0.5-SO100_101
- Dataset de entrenamiento: https://huggingface.co/datasets/sari-abdan/vial-sort-slots-220
- Checkpoint de 10.500 pasos: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-10500
- Checkpoint de 15.750 pasos: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-15750
- Fork de LeRobot de Perceptron: https://github.com/perceptron-ai-inc/isaac
