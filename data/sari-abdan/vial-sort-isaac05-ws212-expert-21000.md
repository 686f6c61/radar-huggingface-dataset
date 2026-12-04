# sari-abdan/vial-sort-isaac05-ws212-expert-21000

## Resumen

Este repositorio contiene un checkpoint de investigación de Isaac 0.5, un modelo visión-lenguaje-acción (VLA) de tipo mixture-of-experts desarrollado por Perceptron y afinado por un tercero (sari-abdan) para una tarea concreta de manipulación robótica: mover un vial entre ranuras nombradas de dos bandejas, o depositarlo en un contenedor, con un brazo de bajo coste SO-101. El modelo base tiene 35,7 mil millones de parámetros totales y unos 2,5 mil millones activos por token; de ellos, solo el experto de acción (0,58 mil millones) fue entrenado, mientras que el codificador visual y el backbone de lenguaje permanecieron congelados.

La relevancia de esta ficha es acotada y debe entenderse bien: no es un modelo generalista ni un producto, sino un artefacto de investigación que documenta un proceso de fine-tuning sobre 212 demostraciones teleoperadas. El autor lo declara explícitamente como checkpoint de investigación y advierte de que todavía no se ha ejecutado sobre el robot físico; el único resultado disponible es un test offline en bucle abierto.

El repositorio no contiene el checkpoint completo (72 GB), sino únicamente la parte entrenada (el experto de acción en float32, 2,3 GB) junto con los ficheros pequeños del checkpoint, el estado del entrenador y un script que reconstruye el modelo completo a partir del modelo base público. Es, por tanto, un ejemplo útil de cómo se publica un fine-tuning parcial de un VLA grande sin redistribuir los 70 GB de pesos congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con backbone mixture-of-experts y experto de acción basado en transformer de flow matching |
| Parametros totales | 35,7 mil millones (modelo completo); 579.186.496 en el experto de acción entrenado |
| Parametros activos | Aproximadamente 2,5 mil millones por token en el backbone MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32 para el experto, bfloat16 para los tensores congelados) |
| Idiomas soportados | No disponible (las instrucciones de la tarea están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Isaac 0.5 combina un codificador visual, un backbone de lenguaje con arquitectura mixture-of-experts (35,7 mil millones de parámetros totales, unos 2,5 mil millones activos por token) y un experto de acción separado de 0,58 mil millones de parámetros implementado como transformer de flow matching. En este fine-tuning solo se entrenó ese experto de acción, con pesos maestros en float32; el codificador visual y el backbone quedaron congelados en bfloat16. El entrenador de Perceptron solo ofrece la opción de entrenar todos los pesos (unos 572 GB de estado de entrenamiento), por lo que el autor forzó la ruta de experto único mediante un launcher propio, lo que deja el campo `train_expert_only` del config guardado en `false` pese a que el entrenamiento real fue solo del experto.

Los datos de entrenamiento proceden del dataset `sari-abdan/vial-sort-slots-220`: se usaron 212 de las 220 demostraciones (se reservaron las episodios 7, 34, 61, 88, 115, 142, 169 y 196 para test), con inicio y fin inactivos recortados, quedando 108.253 fotogramas. Cada movimiento lleva asociada una frase en lenguaje natural y se aplicó aumento de imagen. Las entradas son la cámara de muñeca (mapeada al slot `top` de Isaac), una cámara cenital `top_down` (mapeada al slot `side`), ambas a 640×480, las 6 posiciones articulares y el prompt; la salida son 6 objetivos articulares absolutos en trozos de 60 pasos a 30 fps. Se entrenaron 21.000 pasos con batch de 12 (unas 2,3 pasadas), AdamW con β 0,9/0,95, sin weight decay, gradient clip 1,0, learning rate de 5e-05 para el experto tras 200 pasos de warm-up con decaimiento coseno hasta 5e-06, en bfloat16. Todo el entrenamiento se hizo en una RTX PRO 6000 Blackwell de 96 GB, a 2,24 s por paso, 88 GiB de uso y 13 horas en total.

Una innovación destacable del proceso es la política de reconstrucción: el repositorio no redistribuye el modelo completo, sino que incluye un script (`expert_export.py`) que reconstruye el checkpoint bit a bit a partir del modelo base público, verificado sobre los 1.616 tensores de los cuatro checkpoints de la ejecución. Además, el autor eliminó la comprobación de que la GPU sea H100 presente en el cargador de Perceptron (manteniendo la comprobación de versión de torch/CUDA), por lo que los resultados obtenidos en su GPU no están validados por Perceptron.

## Capacidades

- Manipulación robótica de precisión: mueve un vial entre ranuras nombradas de dos bandejas o lo deposita en un contenedor, con un brazo SO-101 de bajo coste.
- Comprensión de instrucciones en lenguaje natural con gramática acotada: acepta frases como "Move the vial from position 3 of the right rack to slot 6 of the left rack" o "Move the vial from position 4 of the left rack to the bin".
- Percepción multimodal: procesa simultáneamente una cámara de muñeca y una cámara cenital a 640×480.
- Control articular absoluto: emite 6 objetivos articulares (shoulder pan, shoulder lift, elbow, wrist flex, wrist roll, gripper) en trozos de 60 pasos a 30 fps.
- Predicción de acciones mediante flow matching sobre el experto de acción entrenado.
- No dispone de tool calling, function calling, razonamiento multi-paso genérico ni capacidades de agente fuera del bucle de control robótico.
- Capacidades multilingües: no documentadas; las instrucciones de entrenamiento están en inglés.
- No incluye modo de razonamiento extendido, visión general, audio ni otras capacidades especiales más allá de la percepción visual para control motor.

## Casos de uso

- Clasificación y ordenación de viales en laboratorio: el modelo puede recibir una instrucción como "mueve el vial de la ranura 3 de la bandeja derecha a la ranura 6 de la bandeja izquierda" y generar la secuencia articular para ejecutarla con un SO-101, lo que resulta adecuado para tareas repetitivas de manipulación de muestras en entornos de investigación.
- Automatización de pick-and-place con brazos de bajo coste: al estar afinado sobre SO-101, encaja en montajes de laboratorio con hardware asequible donde no se justifica un brazo industrial, y el prompt en lenguaje natural permite reconfigurar la tarea sin reentrenar.
- Investigación en VLA y fine-tuning parcial: sirve como referencia reproducible de cómo entrenar solo el experto de acción de un VLA grande congelando el backbone, útil para grupos que quieran replicar el proceso con sus propios datasets.
- Generación de datos sintéticos y evaluación offline: el script de reconstrucción y el fichero `offline_check.json` permiten reproducir el test en bucle abierto y comparar variantes de fine-tuning sobre el mismo conjunto reservado.
- Docencia y divulgación en robótica: el repositorio documenta con detalle el pipeline completo (dataset, convención de articulaciones, normalización, hiperparámetros), lo que lo convierte en material didáctico para cursos de aprendizaje por imitación.
- Prototipado de interfaces humano-robot con instrucciones en lenguaje natural: la gramática de prompts acotada permite construir demos donde el operador describe el movimiento en una frase y el sistema lo traduce a trayectoria articular.
- Base para extensiones a otras tareas de clasificación: al estar el backbone congelado y solo el experto entrenado, se puede reutilizar el mismo esquema para nuevas tareas de ordenación con datasets pequeños.

## Benchmarks y rendimiento

El autor publica un test offline en bucle abierto sobre las 8 demostraciones reservadas, evaluando 76 momentos (cada 2 segundos) y comparando el primer segundo de la predicción con lo que hizo el operador. La métrica de pinza cuenta, sobre 21 momentos en los que la pinza del operador se abrió o cerró más de 5°, cuántas veces el modelo se movió en la misma dirección.

| Modelo / estado | Error articular medio | Pinza |
|---|---|---|
| Isaac 0.5 antes del fine-tuning | 8,4° | 3 / 21 |
| Mantener quieto (baseline) | 5,2° | – |
| 5.250 pasos | 2,93° | 16 / 21 |
| 10.500 pasos | 2,81° | 17 / 21 |
| 15.750 pasos | 2,79° | 19 / 21 |
| 21.000 pasos (este checkpoint) | 2,79° | 19 / 21 |

Desglose por articulación de este checkpoint: shoulder pan 2,5°, shoulder lift 3,4°, elbow 2,4°, wrist flex 3,7°, wrist roll 2,5°, gripper 2,1°. El propio autor advierte de que el test es en bucle abierto (el modelo nunca ve el resultado de sus acciones), por lo que dice poco sobre si un agarre tiene éxito. No se han publicado resultados en robot real ni benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo reconstruido ocupa 68 GB, por lo que la inferencia en precisión completa requiere al menos 70-80 GB de VRAM. El repositorio solo contiene el experto (2,3 GB), insuficiente por sí solo para inferir.
- GPU recomendadas: el cargador original de Perceptron acepta únicamente H100; el autor eliminó esa comprobación y ejecutó el entrenamiento en una RTX PRO 6000 Blackwell de 96 GB. Para inferencia del modelo completo se necesita una GPU de 80 GB o superior (H100, A100 80 GB, RTX PRO 6000).
- ¿Cabe en GPU de consumo? No: los 68 GB del checkpoint reconstruido no caben en tarjetas de consumo actuales (RTX 4090 de 24 GB, RTX 5090 de 32 GB). No se documentan cuantizaciones que reduzcan el requisito.
- Opciones de despliegue: el autor indica que `rebuilt/pretrained_model` se carga con el fork de LeRobot de Perceptron (`perceptron-ai-inc/isaac`). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles para inferencia. Solo se conoce el coste de entrenamiento: 2,24 s por paso, 88 GiB de uso y 13 horas para 21.000 pasos en una RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Isaac 0.5 (este fine-tuning) | 35,7B totales / ~2,5B activos / 0,58B experto entrenado | No disponible | VLA MoE con experto de flow matching | Apache 2.0 | Hugging Face (solo experto + script de reconstrucción) |
| Isaac 0.5 base (PerceptronAI/Isaac-0.5-SO100_101) | 35,7B totales / ~2,5B activos | No disponible | VLA MoE para SO-100/101 | No disponible en la información | Hugging Face |
| Checkpoints intermedios de la misma ejecución (5250, 10500, 15750) | Idénticos | No disponible | Mismo pipeline, menos pasos | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría (por ejemplo, otros VLA para brazos de bajo coste) en la información proporcionada, por lo que la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Checkpoint de investigación, no producto: el autor lo declara explícitamente y advierte de que no se ha ejecutado sobre el robot físico; el único resultado es el test offline en bucle abierto.
- El test es en bucle abierto: el modelo nunca ve las consecuencias de sus acciones, por lo que no hay evidencia de que los agarres tengan éxito en el robot real.
- Gramática de prompts muy restringida: las ranuras de origen en entrenamiento son 1, 3, 4 y 6; las de destino, 1, 3 y 6, o el contenedor. Las ranuras 2 y 5 no aparecen en ningún prompt de entrenamiento de forma deliberada, por lo que el modelo no debe usarse con ellas.
- Riesgo de alucinación y generalización limitada: al entrenarse solo el experto sobre 212 demostraciones, la generalización a nuevas posiciones, iluminación o configuraciones de cámara no está validada.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto del backbone; las instrucciones de entrenamiento están en inglés y no se declaran capacidades multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fork de LeRobot de Perceptron pueden tener sus propias condiciones que deben verificarse por separado.
- Dependencia de hardware específico: el cargador original exige H100; el autor eliminó esa comprobación, de modo que los resultados en otras GPU no están validados por Perceptron.
- Reconstrucción manual necesaria: el repositorio no es autónomo; requiere descargar 143 GB del modelo base y ejecutar `expert_export.py` para obtener un checkpoint inferible de 68 GB.
- Inconsistencia en el config: `train_expert_only` figura como `false` aunque el entrenamiento real fue solo del experto, lo que puede confundir a quien reutilice la configuración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-21000
- Modelo base: https://huggingface.co/PerceptronAI/Isaac-0.5-SO100_101
- Dataset de entrenamiento: https://huggingface.co/datasets/sari-abdan/vial-sort-slots-220
- Fork de LeRobot de Perceptron: https://github.com/perceptron-ai-inc/isaac
- Checkpoint de 5.250 pasos: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-5250
- Checkpoint de 10.500 pasos: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-10500
- Checkpoint de 15.750 pasos: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-15750
