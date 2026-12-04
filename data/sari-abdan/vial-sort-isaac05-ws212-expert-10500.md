# sari-abdan/vial-sort-isaac05-ws212-expert-10500

## Resumen

Este repositorio contiene un checkpoint de investigación derivado de PerceptronAI/Isaac-0.5-SO100_101, un modelo vision-language-action (VLA) de tipo mixtura de expertos con 35.700 millones de parámetros totales y unos 2.500 millones activos por token. El autor, sari-abdan, ha ajustado únicamente el experto de acción (588 millones de parámetros, transformer de flow matching) sobre 212 demostraciones de una tarea concreta: mover un vial de una ranura con nombre a otra, o a una papelera, con un brazo robótico de bajo coste SO-101.

El backbone de visión y lenguaje permanece congelado; solo se entrena la cabeza que produce las acciones. El resultado es un modelo especializado en manipulación robótica que acepta dos cámaras (muñeca y cenital), las seis posiciones articulares y una instrucción en lenguaje natural, y devuelve trozos de 60 objetivos articulares absolutos a 30 fps.

Es relevante como ejemplo reproducible de ajuste eficiente de un VLA grande: entrenar 0,58B de parámetros en lugar de los 35,7B completos reduce el estado de entrenamiento de unos 572 GB a un conjunto manejable, y el repositorio incluye el script de reconstrucción del checkpoint completo (72 GB) a partir del modelo base público. El checkpoint es un artefacto de investigación: no se ha probado sobre el robot físico y solo cuenta con una evaluación offline en bucle abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con mixtura de expertos; experto de acción de tipo flow-matching transformer |
| Parámetros totales | 35,7B (modelo completo); 579.186.496 en el experto de acción entrenado |
| Parámetros activos | ~2,5B por token (modelo completo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en float32 para el experto; backbone en bfloat16) |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento están en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`expert.safetensors`, float32, 2,3 GB) más `pretrained_model/` y `training_state/` |
| Modelo base | PerceptronAI/Isaac-0.5-SO100_101 (revisión 4626bb8) |
| Entrada | Cámara de muñeca (slot `top`), cámara cenital `top_down` (slot `side`), ambas 640×480; 6 posiciones articulares; prompt de texto |
| Salida | 6 objetivos articulares absolutos, chunks de 60 pasos a 30 fps |
| Pasos de entrenamiento | 10.500 de una ejecución de 21.000 (batch 12) |
| Tamaño del repositorio | 7,0 GB |

## Arquitectura y entrenamiento

El modelo base Isaac 0.5 combina un codificador de visión, un backbone de lenguaje y un experto de acción separado, todo ello bajo un esquema de mixtura de expertos con unos 2,5B parámetros activos por token sobre 35,7B totales. En este ajuste solo se entrena el experto de acción, un transformer de flow matching con pesos maestros en float32; el codificador de visión y el backbone de lenguaje se mantienen congelados en bfloat16. El entrenamiento usa AdamW (β 0,9/0,95, sin weight decay, recorte de gradiente 1,0), tasa de aprendizaje 5e-05 para el experto tras 200 pasos de calentamiento, decaimiento coseno hasta 5e-06 y precisión bfloat16.

Los datos son 212 de las 220 demostraciones del dataset `sari-abdan/vial-sort-slots-220`, con los episodios 7, 34, 61, 88, 115, 142, 169 y 196 reservados para test. Se recortan el inicio y el final inactivos (108.253 fotogramas), se eliminan los fotogramas iniciales con operador en la cámara de muñeca, se usa una frase por movimiento y se aplica aumento de imagen. Las articulaciones se almacenan en la convención de Isaac (signos [1, −1, 1, 1, 1, 1], offsets [0, 90, 90, 0, 0, 0] grados) y se convierten de vuelta en inferencia; la normalización conserva los percentiles agrupados de SO-100/101 de Isaac, ampliados solo donde los datos propios van más lejos (flexión de muñeca +15 %, codo +3 %). El entrenamiento se ejecutó en una RTX PRO 6000 Blackwell (96 GB), con 2,24 s por paso y 88 GiB de memoria, 13 horas para los 21.000 pasos.

Una innovación práctica del repositorio es la reconstrucción determinista: el script `expert_export.py` recompone el checkpoint completo (68 GB) a partir del modelo base y del experto entrenado, y se verificó que reproduce bit a bit los cuatro checkpoints de la ejecución (1.616 tensores cada uno).

## Capacidades

- Generación de acciones robóticas de manipulación: mueve un vial entre ranuras nombradas o a una papelera con un brazo SO-101.
- Comprensión de instrucciones en lenguaje natural con gramática concreta ("Move the vial from position 3 of the right rack to slot 6 of the left rack").
- Percepción multimodal: procesa simultáneamente imagen de muñeca e imagen cenital a 640×480.
- Control articular de 6 grados de libertad con salidas absolutas en chunks de 60 pasos a 30 fps.
- Condicionamiento por posiciones articulares actuales, lo que permite predicciones coherentes con el estado del robot.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni audio en la información disponible; el uso previsto es exclusivamente robótico.

## Casos de uso

- Clasificación de viales en laboratorio: el modelo traslada un vial de una ranura a otra según una instrucción textual, adecuado para tareas repetitivas de ordenación en entornos controlados con iluminación y disposición fijas.
- Automatización de pick-and-place con brazo de bajo coste: sirve como referencia para integrar un VLA grande en hardware SO-101, demostrando que basta ajustar el experto de acción para una tarea nueva.
- Investigación en ajuste eficiente de VLA: el repositorio permite reproducir el entrenamiento de solo 0,58B parámetros y comparar checkpoints intermedios (5.250, 10.500, 15.750 pasos) para estudiar curvas de aprendizaje.
- Base para transferencia a tareas de ordenación similares: la gramática de prompts y el esquema de cámaras pueden reutilizarse para entrenar variantes con otros objetos o destinos.
- Evaluación offline de políticas robóticas: el conjunto de test retenido y `offline_check.json` permiten medir error articular medio y acierto de pinza sin necesidad de robot físico.
- Docencia y prototipado en robótica de manipulación: al ser apache-2.0 y con script de reconstrucción incluido, es viable en laboratorios académicos con una GPU de 96 GB para entrenamiento y hardware modesto para inferencia del experto.

## Benchmarks y rendimiento

Evaluación offline en bucle abierto sobre 76 momentos de las 8 demostraciones retenidas (cada 2 segundos); se compara el primer segundo del chunk predicho con la acción del operador. La columna "gripper" cuenta, sobre 21 momentos con cambio de pinza superior a 5°, cuántas veces el modelo movió la pinza en el mismo sentido.

| Modelo / estado | Error articular medio | Gripper |
|---|---|---|
| Isaac 0.5 antes del ajuste | 8,4° | 3 / 21 |
| Mantener quieto | 5,2° | – |
| 5.250 pasos | 2,93° | 16 / 21 |
| 10.500 pasos (este checkpoint) | 2,81° | 17 / 21 |
| 15.750 pasos | 2,79° | 19 / 21 |
| 21.000 pasos | 2,79° | 19 / 21 |

Error por articulación en este checkpoint (hombro pan, hombro lift, codo, flexión de muñeca, roll de muñeca, pinza): 2,8°, 3,3°, 2,6°, 3,6°, 2,6°, 2,0°. No se han publicado resultados en robot físico ni comparaciones con otros modelos VLA en la información disponible.

## Requisitos de hardware

- Entrenamiento: una RTX PRO 6000 Blackwell (96 GB) fue suficiente, con 88 GiB de memoria y 2,24 s por paso; Perceptron solo admite H100 en su cargador oficial, restricción que el autor eliminó.
- Reconstrucción del checkpoint: requiere descargar el modelo base (143 GB) y generar 68 GB adicionales; se necesita espacio en disco de al menos 220 GB y `torch` más `safetensors`.
- Inferencia del experto: el experto entrenado ocupa 2,3 GB en float32; el checkpoint completo reconstruido ronda los 68 GB, por lo que la inferencia completa exige una GPU de clase A100/H100 o superior con suficiente VRAM para el backbone de 35,7B.
- No cabe en GPU de consumo para el modelo completo; solo el experto aislado podría ejecutarse en tarjetas de 8-16 GB, aunque necesita el backbone para producir las representaciones.
- Despliegue: el repositorio usa LeRobot y el fork de Perceptron (`perceptron-ai-inc/isaac`); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput de inferencia: no disponibles; solo se conoce el tiempo de entrenamiento (2,24 s por paso).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Isaac 0.5 ajustado) | 35,7B totales / 0,58B experto entrenado | no disponible | 2,81° error articular offline; 17/21 pinza | apache-2.0 | Hugging Face |
| PerceptronAI/Isaac-0.5-SO100_101 (base) | 35,7B / ~2,5B activos | no disponible | 8,4° error articular offline; 3/21 pinza | no disponible en la información | Hugging Face |
| Checkpoints intermedios del mismo run (5.250 y 15.750 pasos) | mismos | no disponible | 2,93° y 2,79° respectivamente | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos VLA comparables (por ejemplo, RT-2, OpenVLA o π0) en la información proporcionada; la comparación se limita a las variantes del mismo modelo base y de la misma ejecución.

## Limitaciones y advertencias

- Checkpoint de investigación: no se ha ejecutado sobre el robot físico; la única evidencia es una evaluación offline en bucle abierto que no mide si el agarre tiene éxito.
- El test es en bucle abierto: el modelo nunca ve el resultado de sus propias acciones, por lo que el error articular bajo no garantiza éxito en la tarea real.
- Gramática de prompts restringida: solo se entrenaron las ranuras de origen 1, 3, 4 y 6 y de destino 1, 3 y 6 (o la papelera); las ranuras 2 y 5 no aparecen en ningún prompt de entrenamiento, de forma deliberada.
- Dependencia de la disposición física: las cámaras deben colocarse en las posiciones esperadas (muñeca en el slot `top`, cenital en `side`) y la convención de articulaciones debe respetarse para que las predicciones sean válidas.
- El cargador oficial de Perceptron solo acepta H100; el autor eliminó esa comprobación, por lo que los resultados en su GPU no están verificados por Perceptron.
- Riesgo de sobreajuste a las 212 demostraciones y al entorno concreto del dataset; no se documenta robustez ante cambios de iluminación, objetos o disposición.
- Idiomas: las instrucciones de entrenamiento están en inglés; no se documenta soporte multilingüe.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y el fork de LeRobot pueden tener sus propias condiciones que conviene revisar antes de producción.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; al ser un modelo de acción, el riesgo principal es ejecutar movimientos incorrectos o inseguros en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-10500
- Modelo base: https://huggingface.co/PerceptronAI/Isaac-0.5-SO100_101
- Dataset de entrenamiento: https://huggingface.co/datasets/sari-abdan/vial-sort-slots-220
- Checkpoint de 5.250 pasos: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-5250
- Checkpoint de 15.750 pasos: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-15750
- Fork de LeRobot de Perceptron: https://github.com/perceptron-ai-inc/isaac
