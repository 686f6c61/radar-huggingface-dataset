# Raufaser/Inkling-2-Mini-hipfire-MQ4

## Resumen

Inkling-2-Mini-hipfire-MQ4 es una cuantización del modelo base thinkingmachines/Inkling-2-Mini realizada por el usuario Raufaser, publicada bajo licencia Apache-2.0. El modelo base es un modelo de generación de texto de Thinking Machines, del que esta ficha solo puede describir lo que la model card del cuantizador documenta explícitamente. La relevancia de esta publicación no reside en el modelo base, sino en el formato de cuantización: emplea el motor de inferencia hipfire, diseñado específicamente para GPUs AMD con arquitectura RDNA, y formatos propietarios MQ (MagnumQuant) con rotación FWHT que no son compatibles con llama.cpp.

La model card publicada describe en detalle los distintos niveles de cuantización (MQ3, MQ5 y MQ6) en dos variantes de forma: -xts, que mantiene la atención densa en qt44 mediante la ruta rápida A8, y -bases, que mantiene el cuerpo completo a una sola anchura con atención densa en F16. Curiosamente, el repositorio se denomina MQ4 pero la model card indica que los ficheros MQ4, MQ4L y MQ3-base fueron eliminados tras la llegada de los niveles MQ3 a MQ6, y que el nivel MQ4 vive en el repositorio upstream hipfire-models/inkling2-mini. Esta discrepancia entre el nombre del repositorio y su contenido es un dato relevante para cualquier evaluador.

El tamaño del repositorio es de 202,5 GB, lo que refleja que contiene múltiples ficheros de pesos completos en distintos niveles de cuantización. Todos los ficheros requieren una compilación específica de hipfire desde una rama no fusionada (PR warpfront/hipfire#1258) y no funcionan con compilaciones estándar del motor, que los rechazan en la carga o los sirven mediante un fallback lento en F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la benchmark se midió con max-seq 8192) |
| Tipos de cuantizacion | MQ3 (3 bits), MQ5 (5 bits), MQ6 (6 bits); formatos simétricos FWHT-rotated de 256 grupos con código medio cero y sidecars AWQ |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .hfq (formato propietario de hipfire, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card del cuantizador no describe la arquitectura del modelo base Inkling-2-Mini: no se especifica si es un transformer denso, un MoE, un modelo híbrido o un SSM, ni se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Toda la documentación técnica disponible se centra en el proceso de cuantización y en el motor de inferencia, no en el modelo original.

La innovación técnica documentada es el propio esquema de cuantización: formatos MQ simétricos con rotación FWHT (Fast Walsh-Hadamard Transform) agrupada en bloques de 256, código medio cero y sidecars AWQ. Se ofrecen dos variantes de forma por anchura: -xts, que mantiene la atención densa en qt44 a través de la ruta rápida A8 y coloca los expertos enrutados a la anchura del cuerpo, ofreciendo el prefill más rápido; y -bases, que mantiene el cuerpo completo a una sola anchura con atención densa en F16 y expertos rápidos, ofreciendo la mejor calidad a costa de un prefill más lento. La mención a "expertos enrutados" sugiere una arquitectura de mezcla de expertos (MoE) en el modelo base, aunque la model card no lo confirma explícitamente ni proporciona el número de parámetros totales o activos.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation.
- No se documentan en la información disponible capacidades de razonamiento, código, matemáticas, visión, audio ni modo de pensamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible; el campo de idiomas no está poblado en la ficha de Hugging Face.
- Capacidad especial documentada: inferencia acelerada en GPUs AMD RDNA mediante el motor hipfire, con rutas rápidas específicas por anchura de cuantización.

## Casos de uso

- Despliegue de inferencia en GPUs AMD RDNA: el caso de uso principal y mejor documentado es servir el modelo en hardware AMD (gfx1100, RX 7900 XTX) usando hipfire con la ruta rápida habilitada mediante la variable de entorno correspondiente a la anchura del fichero. Es adecuado porque los formatos MQ están diseñados específicamente para este motor y esta familia de GPUs.
- Evaluación comparativa de calidad de cuantización: los ficheros permiten medir el impacto de distintas anchuras (MQ3, MQ5, MQ6) sobre la fidelidad respecto al modelo original mediante la métrica KLD WT2 documentada. Útil para investigadores que estudien el compromiso calidad/velocidad en cuantización de 3 a 6 bits.
- Servicio de generación de texto con prefill rápido: la variante -xts ofrece el prefill más rápido de la familia (3588-3686 tok/s en la benchmark documentada), adecuada para cargas con prompts largos donde el tiempo hasta el primer token es crítico.
- Servicio con prioridad de calidad: la variante mq6-bases ofrece el mejor KLD del conjunto (0,004981) con un decode de 60,2 tok/s, adecuada para aplicaciones donde la fidelidad al modelo original importa más que la velocidad.
- Investigación en formatos de cuantización: los ficheros y el PR asociado sirven como material de referencia para estudiar formatos FWHT-rotated, sidecars AWQ y rutas de atención densa en F16 frente a A8.
- Pruebas de integración en pipelines de inferencia AMD: útil para equipos que evalúen hipfire como alternativa a llama.cpp en hardware AMD, aunque con la advertencia de que requiere una compilación desde una rama no fusionada.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad (KLD WT2, 24 chunks de 2048, ruta de prefill, evaluador inkling_kld) y de velocidad (tok/s de prefill y decode en una RX 7900 XTX gfx1100 con prompt de 5302 tokens, especulación desactivada, max-seq 8192). No se aportan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

Calidad:

| Fichero | KLD WT2 | Nota |
|---|---:|---|
| inkling2-mini-mq6-bases.hfq | 0,004981 | mejor calidad del conjunto |
| inkling2-mini-mq5-bases.hfq | 0,011171 | MQ5 uniforme |
| inkling2-mini-mq6-xts.hfq | 0,017627 | frente a mq5-xts: delta -0,00308, IC [-0,00360, -0,00256], 24/24 chunks a favor |
| inkling2-mini-mq5-xts.hfq | 0,020707 | prefill más rápido con calidad MQ5 |
| mq4 D1 (referencia upstream) | 0,029148 | en hipfire-models/inkling2-mini, 14.442.113.024 B |
| inkling2-mini-mq3-xts.hfq | 0,073698 | frente a mq3-base: delta -0,0450, IC [-0,0483, -0,0416], 24/24 chunks a favor |
| mq3-base | 0,118663 | nivel superado, no publicado aquí |

Velocidad:

| Fichero | Prefill tok/s | Decode tok/s |
|---|---:|---:|
| mq4-base | 4269 | 67,1 (referencia) |
| inkling2-mini-mq3-xts.hfq | 3686 | 68,9 |
| inkling2-mini-mq5-xts.hfq | 3588 | 65,0 |
| inkling2-mini-mq6-xts.hfq | 3610 | 60,4 |
| inkling2-mini-mq5-bases.hfq | 3311 | 63,0 (prefill Δ -271, IC [-289,-259] frente a xts; decode Δ -1,4, IC [-1,95,-0,5]) |
| inkling2-mini-mq6-bases.hfq | 3463 | 60,2 (prefill Δ -145, IC [-158,-113] frente a xts; decode Δ -0,1, IC [-3,6,+0,65], empate) |

La model card advierte de que el lado mq5-xts tiene n=2, por lo que su intervalo de confianza es estrecho en cuanto a muestra. También indica que los ficheros code24 presentan bloques de logits no inicializados, por lo que no hay regla utilizable para code24 y todas las fijaciones KLD son WT2 hasta que se repita el profesor desde el código fuente con un corpus regenerado. La coherencia se comprobó con una batería de pruebas y cadenas de ejecución que se detienen 10/10, salida limpia, cero U+FFFD y renderizado nativo de × y ’.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los tamaños de fichero en disco son 11,16 GB (MQ3-xts), 17,73 GB (MQ5-xts), 17,81 GB (MQ5-bases), 21,02 GB (MQ6-xts) y 21,18 GB (MQ6-bases), lo que da una orientación del orden de magnitud de memoria necesaria para los pesos.
- GPU recomendadas: AMD RDNA; las mediciones se realizaron en una gfx1100 (RX 7900 XTX). La cobertura en gfx1201 y gfx1151 está condicionada a pruebas y no se reclama en la model card.
- GPU de consumo: sí, al menos en la RX 7900 XTX según las mediciones documentadas.
- Opciones de despliegue: exclusivamente hipfire, mediante una compilación desde la rama feat/inkling2-D1-mq4base del PR warpfront/hipfire#1258 (no fusionada). Las compilaciones estándar rechazan los ficheros en la carga o los sirven mediante el fallback lento en F16. llama.cpp no puede leerlos.
- Variables de entorno necesarias para la ruta rápida: HIPFIRE_INKLING2_QT47_GROUPED=1 para MQ6, HIPFIRE_INKLING2_QT48_GROUPED=1 para MQ5 y HIPFIRE_INKLING2_QT49_GROUPED=1 para MQ3, en gfx1100 exacta y con ficheros simétricos. El decode requiere además la admisión atestiguada M1, que es la opción por defecto del producto en gfx1100 en esa rama.
- Latencia y throughput: prefill entre 3311 y 4269 tok/s y decode entre 60,2 y 68,9 tok/s según fichero, medidos en gfx1100 con un prompt de 5302 tokens y especulación desactivada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card solo compara los distintos niveles de cuantización entre sí (MQ3, MQ5, MQ6 en variantes -xts y -bases) y con el nivel MQ4 de referencia alojado en el repositorio upstream hipfire-models/inkling2-mini.

| Modelo | Parametros | Contexto | Calidad (KLD WT2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini MQ6-bases | no disponible | no disponible | 0,004981 | Apache-2.0 | este repositorio |
| Inkling-2-Mini MQ5-bases | no disponible | no disponible | 0,011171 | Apache-2.0 | este repositorio |
| Inkling-2-Mini MQ4 (upstream) | no disponible | no disponible | 0,029148 | Apache-2.0 | hipfire-models/inkling2-mini |
| Inkling-2-Mini MQ3-xts | no disponible | no disponible | 0,073698 | Apache-2.0 | este repositorio |

## Limitaciones y advertencias

- El repositorio se llama MQ4 pero no contiene ficheros MQ4: los ficheros MQ4, MQ4L y MQ3-base fueron eliminados y el nivel MQ4 vive en el repositorio upstream. Verificar el contenido real antes de descargar los 202,5 GB del repositorio.
- Los ficheros no funcionan con llama.cpp ni con compilaciones estándar de hipfire; requieren una rama no fusionada (PR warpfront/hipfire#1258, feat/inkling2-D1-mq4base). Esto implica un riesgo de mantenimiento y de reproducibilidad a medio plazo.
- La ruta rápida está limitada a gfx1100 exacta con ficheros simétricos; la cobertura en gfx1201 y gfx1151 no está reclamada.
- El intervalo de confianza de mq5-xts se basa en n=2 y es poco fiable.
- Los ficheros code24 presentan bloques de logits no inicializados, por lo que no hay regla de calidad utilizable para code24 y todas las fijaciones KLD son WT2.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- Licencia Apache-2.0 en los pesos derivados; el autor no reclama derechos sobre los pesos originales. MagnumQuant y los formatos MQ son trabajo original de hipfire, catalogado en PRIOR-ART.md.
- El modelo base es de Thinking Machines; esta ficha no puede verificar sus capacidades, sesgos ni limitaciones porque la model card del cuantizador no las describe.
- El tamaño del repositorio (202,5 GB) y la multiplicidad de ficheros hacen que la descarga completa sea costosa; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Raufaser/Inkling-2-Mini-hipfire-MQ4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio upstream de cuantizaciones MQ4: https://huggingface.co/hipfire-models/inkling2-mini
- PR de hipfire con cuantizador, runtime y recibos: https://github.com/warpfront/hipfire/pull/1258 (rama feat/inkling2-D1-mq4base)
- Catálogo de trabajo previo de hipfire: https://github.com/warpfront/hipfire/blob/master/PRIOR-ART.md
