# zk0bot/smolvla-qa-20261127

## Resumen

SmolVLA Q-A es un conjunto de checkpoints de robótica basados en SmolVLA, un modelo de visión-lenguaje-acción (VLA) de pequeno tamano desarrollado originalmente por Hugging Face. Esta publicacion concreta, subida por el usuario zk0bot, contiene los resultados de un experimento de aprendizaje federado (federated learning, FL) denominado Q-A, en el que se comparan tres configuraciones de entrenamiento sobre un conjunto certificado de 239 episodios de manipulacion robotica con el brazo SO-101: un modelo federado con 5 clientes, un modelo centralizado con datos agrupados y cinco especialistas por tarea.

El interes de esta ficha es acotado: no se trata de un modelo de proposito general, sino de un artefacto de investigacion reproducible con resultados preliminares y una metrica de evaluacion (JUDGED completion por replay offline) que el propio autor califica de aproximacion, no de completado fisico. El repositorio ocupa 9,0 GB e incluye pesos en formato safetensors empaquetados en forma de evaluacion, junto con el preprocesador agrupado y el tokenizador.

La relevancia actual es metodologica: documenta de forma transparente una desviacion registrada (interrupcion y reanudacion en la ronda 11, con arrastre de estado AdamW), una correccion de metadatos (A5) y la imposibilidad de aislar el efecto del arrastre de AdamW frente al cambio de dataset. Es material util para quienes investigan FL en robotica, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion), base `lerobot/smolvla_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

Datos adicionales del repositorio: tamano de 9,0 GB, pipeline `robotics`, creado el 2026-11-28 y actualizado el 2026-11-30, con 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un VLA que combina un codificador visual con un modelo de lenguaje pequeno para producir acciones motoras a partir de observaciones de camara y estado del robot. La configuracion registrada declara tres camaras de entrada (`camera1/2/3`, con forma [3,256,256]) y un vector de estado de dimension 6. Todos los brazos del experimento comparten el mismo preprocesador agrupado (estadisticas de union, decision D-9).

El entrenamiento se realizo sobre 239 episodios certificados del dataset `zk0bot/certified-study001-five-tasks`, distribuidos por tarea: block 49, eye 50, ring 50, tool 50 y cable 40. Se comparan cinco brazos: federado con 5 clientes (uno por tarea) mediante Flower durante 30 rondas con arrastre de estado AdamW; checkpoints intermedios de las rondas 10 y 20; centralizado con todos los episodios y 15.000 pasos; y cinco especialistas por tarea con ajuste fino completo de 3.000 pasos cada uno. La evaluacion usa los 90 episodios reservados del mismo manifiesto (20 por tarea en cuatro tareas y 10 para cable).

Innovaciones y caveats tecnicos destacables: el arrastre de estado del optimizador AdamW entre rondas federadas, la correccion de metadatos A5 aplicada a `config.json` (el original se conserva como `config.defective-orig.json` con `repair_note_a5.json`) y una desviacion registrada (DECISIONS #11): la ejecucion federada se interrumpio y reanudo desde la ronda 11, lo que otorgo al optimizador una ronda de ventaja en los momentos de AdamW. Ademas, dos variables cambian respecto al brazo FL del Estudio 001 (arrastre de AdamW y dataset de 250 a 239 episodios), por lo que ningun resultado de este repositorio aisla el efecto del arrastre por si solo.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica de cinco tareas concretas (block, eye, ring, tool, cable) sobre el brazo SO-101.
- Percepcion visual multi-camara: tres entradas de imagen a 256x256.
- Fusion de estado propioceptivo (vector de 6 dimensiones) con observaciones visuales.
- Aprendizaje federado: los checkpoints federados se entrenaron con 5 clientes y agregacion Flower durante 30 rondas.
- Evaluacion por replay offline: los checkpoints estan empaquetados en forma de evaluacion con preprocesador, postprocesador y tokenizador incluidos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento; es un modelo de politica robotica, no un asistente conversacional.
- Capacidades multilingues: no disponibles (no aplica a la tarea).

## Casos de uso

- Investigacion en aprendizaje federado para robotica: usar los brazos `fl_r10`, `fl_r20` y `fl_r30` para estudiar curvas de aprendizaje federado y el efecto del arrastre de estado AdamW entre rondas, comparando con `centralized/`.
- Reproduccion de experimentos: el runbook `REPRODUCE-qa.md` de la rama `experiment/qa-adamw-carry-20261125` permite replicar el pipeline completo con el dataset certificado y los manifiestos sha256.
- Comparacion centralizado frente a federado: los brazos `centralized/` y `fl_r30/` permiten medir la brecha entre entrenamiento con datos agrupados y entrenamiento distribuido por tarea en tareas de manipulacion.
- Estudio de especialistas por tarea: los cinco checkpoints de `specialists/<task>/` sirven para analizar el rendimiento de ajuste fino completo por tarea frente a modelos multi-tarea.
- Base para politicas de manipulacion con SO-101: los checkpoints pueden cargarse con la libreria `lerobot` para experimentar con el brazo de bajo coste en entornos controlados de laboratorio.
- Auditoria metodologica: el repositorio documenta correcciones de configuracion (A5) y desviaciones (DECISIONS #11), util como ejemplo de trazabilidad en publicaciones de investigacion.

## Benchmarks y rendimiento

Resultados preliminares de una sola pata de evaluacion (juez Muse, replay offline, 90 episodios salvo indicacion). La metrica JUDGED completion es un proxy, no completado fisico. La segunda pata con juez Gemini esta pendiente.

| Brazo | Completados (juez Muse) |
|---|---|
| Centralizado | 71/90 |
| Federado r30 | 27/90 |
| Especialistas (diagonal agrupada) | 71/90 |
| FL r10 (canario fijo de 40 paquetes) | 6/40 |
| FL r20 (canario fijo de 40 paquetes) | 15/40 |
| FL r30 (canario fijo de 40 paquetes) | 12/40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 9,0 GB e incluye varios brazos (federado, centralizado y cinco especialistas), por lo que el peso por checkpoint individual es inferior.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el modelo base SmolVLA esta disenado para ser pequeno, pero no se confirma en esta publicacion.
- Opciones de despliegue: libreria `lerobot` (formato de pesos safetensors); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zk0bot/smolvla-qa-20261127 | no disponible | no disponible | Politica VLA robotica (SO-101) | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Politica VLA robotica | no disponible | Hugging Face |
| OpenVLA | no disponible | no disponible | Politica VLA robotica | no disponible | no disponible |
| RT-2 | no disponible | no disponible | Politica VLA robotica | no disponible (propietario) | no disponible |

Los datos de parametros, contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- Resultados preliminares de una sola pata de evaluacion (juez Muse); la certificacion con dos jueces no esta completa hasta que llegue la pata Gemini.
- La metrica JUDGED completion es un proxy por replay offline, no completado fisico en el robot.
- Dos variables cambian a la vez respecto al Estudio 001 (arrastre de AdamW y dataset de 250 a 239 episodios): ningun resultado aisla el efecto del arrastre de AdamW.
- Desviacion registrada: interrupcion y reanudacion en la ronda 11 con una ronda de ventaja en los momentos de AdamW; los estados posteriores se conservaron tal cual.
- Configuracion corregida (A5): el `config.json` original estaba defectuoso y se sustituyo por una declaracion de entradas registrada; el original se conserva como `config.defective-orig.json`.
- Ambito muy restringido: cinco tareas de manipulacion sobre un unico tipo de brazo (SO-101); no es un modelo de proposito general.
- Sin datos publicos de sesgos, alucinacion o rendimiento multilingue; no aplican en el sentido habitual, pero tampoco hay evaluacion de robustez fuera del conjunto de prueba.
- Licencia Apache-2.0 permite uso comercial segun los terminos de la licencia, pero el modelo no esta validado para produccion ni para entornos fisicos no controlados.
- Cero descargas y cero likes: sin validacion externa de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/smolvla-qa-20261127
- Dataset de entrenamiento: https://huggingface.co/datasets/zk0bot/certified-study001-five-tasks
- Grabaciones base: https://huggingface.co/datasets/zk0bot/armnetbench_v01_lerobot_so101
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio del experimento: rama `experiment/qa-adamw-carry-20261125` en `ivelin/zk0` (GitHub), con `experiments/qa-adamw-carry-20261125/REPRODUCE-qa.md`, `DECISIONS.md`, `RUN_LOG.md`, `checkpoints_manifest.json`, `eval/completion_table_qa.md` y `eval/judgments_index_qa.json`.
