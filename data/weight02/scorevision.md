# weight02/ScoreVision

## Resumen

ScoreVision es un detector de objetos especializado en el reconocimiento de envases de bebida (`cup`, `can`, `bottle`), publicado por el usuario weight02 en Hugging Face bajo el identificador `weight02/ScoreVision`. Se trata de un modelo YOLOX-Nano exportado a formato ONNX, pensado para inferencia en CPU mediante onnxruntime con dos hilos de ejecución, y forma parte del ecosistema de la subred 44 (SN44) de Bittensor, concretamente como elemento del componente Score/TurboVision `manak0/Detect-beverage-detect`.

El modelo no es un LLM ni un modelo generativo: es un detector de objetos de una sola etapa con tres clases cerradas, orientado a un caso de uso muy concreto dentro de un pipeline de validación de tareas en la red Bittensor. Su relevancia es por tanto de nicho: sirve como pieza de referencia o de comparación en un mecanismo de scoring de mineros, no como modelo de propósito general. El repositorio tiene un tamaño declarado de 0.0 GB y cero descargas en el momento de la consulta, lo que sugiere un artefacto auxiliar más que un modelo distribuido de forma masiva.

La información pública disponible es muy limitada: la model card se reduce a cinco líneas técnicas y no se publican datos de entrenamiento, benchmarks ni composición del dataset. Todo lo que sigue se basa exclusivamente en esos datos y en las convenciones conocidas de la familia YOLOX, marcando explícitamente como "no disponible" cualquier dato que no aparezca en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-Nano (detector de objetos de una etapa, anchor-free con cabecera decoupled) exportado a ONNX |
| Parametros totales | no disponible (YOLOX-Nano tiene ~0.9 M de parametros en su configuracion canonica, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision); etiquetas de clase en ingles: `cup`, `can`, `bottle` |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada | imagen con letterbox a 832 px |
| Clases detectadas | 3 (`cup`, `can`, `bottle`) |
| Runtime de inferencia | onnxruntime en CPU con 2 hilos |
| Postprocesado | decodificacion de salidas YOLOX + NMS por clase |

## Arquitectura y entrenamiento

La arquitectura es YOLOX-Nano, la variante más pequeña de la familia YOLOX, un detector de una etapa que abandona los anchors en favor de un esquema anchor-free con asignación dinámica de objetivos y una cabecera desacoplada (decoupled head) que separa la predicción de clasificación de la de regresión de caja. La model card confirma el uso de salidas YOLOX decodificadas y NMS por clase, coherente con el postprocesado estándar de esta familia. El modelo se distribuye en formato ONNX y se ejecuta con onnxruntime sobre CPU usando dos hilos, con una entrada redimensionada mediante letterbox a 832 píxeles.

No se dispone de información sobre el dataset de entrenamiento: la model card no indica número de imágenes, composición, procedencia de las anotaciones, resolución original ni si se aplicaron aumentos de datos o técnicas de destilación. Tampoco se documenta si el modelo parte de pesos preentrenados en COCO o si se entrenó desde cero para las tres clases de bebida. El autor remite a `PROVENANCE.json` para la trazabilidad y a `LICENSE`/`NOTICE` para atribuciones, pero el contenido de esos ficheros no forma parte de la información proporcionada.

## Capacidades

- Detección de objetos en imágenes para tres clases cerradas: vaso (`cup`), lata (`can`) y botella (`bottle`).
- Inferencia en CPU sin GPU, gracias a la exportación ONNX y a onnxruntime configurado con dos hilos.
- Entrada de imagen con letterbox a 832 px, lo que permite procesar imágenes de resoluciones variadas manteniendo la relación de aspecto.
- Postprocesado integrado en el grafo o en el pipeline: decodificación de las salidas YOLOX y supresión de no máximos por clase.
- Integración como elemento de scoring dentro del pipeline TurboVision de la subred 44 de Bittensor (entrypoint `miner.py`).
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión general más allá de las tres clases, ni capacidades multilingües.

## Casos de uso

- Validación de mineros en la subred 44 de Bittensor: el modelo actúa como detector de referencia para puntuar las detecciones de bebidas enviadas por los mineros, comparando la salida del minero contra las cajas y clases producidas por ScoreVision.
- Conteo de envases en imágenes de escenas: dado que detecta vasos, latas y botellas, puede emplearse para contar recipientes en una fotografía de barra, mesa o estantería, siempre que las tres clases cubran el inventario relevante.
- Automatización de inventario en hostelería: integrado en un pipeline de captura de imágenes, permite estimar cuántos vasos, latas y botellas hay en una zona sin necesidad de GPU, lo que abarata el despliegue en dispositivos de borde.
- Filtrado previo en datasets de imágenes: como detector rápido en CPU, sirve para descartar imágenes sin envases antes de pasarlas a un modelo mayor o a un anotador humano.
- Pruebas de integración de pipelines ONNX: al ser un modelo pequeño y con postprocesado documentado (decodificación YOLOX + NMS por clase), es útil como caso de test para validar runtimes, versiones de onnxruntime y cadenas de pre/postprocesado.
- Referencia comparativa en investigación sobre scoring descentralizado: permite reproducir el comportamiento de un elemento concreto del ecosistema TurboVision y medir la sensibilidad del scoring a cambios en el detector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (mAP), recall, latencia ni throughput, y tampoco se aportan comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU con onnxruntime.
- GPU recomendadas: no se documentan; al ser un modelo ONNX de tamaño reducido, podría ejecutarse en GPU mediante onnxruntime-gpu o TensorRT, pero no hay datos publicados al respecto.
- ¿Cabe en GPU de consumo? Sí, con total seguridad por tamaño (YOLOX-Nano es del orden de un millón de parámetros), aunque la model card no lo confirma ni aporta cifras.
- Opciones de despliegue: onnxruntime en CPU (configuración documentada, 2 hilos); otras opciones como TensorRT, OpenVINO o llama.cpp no aplican o no están documentadas.
- Latencia y throughput estimados: no disponibles. La única referencia es la configuración de dos hilos y entrada a 832 px, que sugiere un diseño orientado a latencia moderada en CPU más que a alto throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScoreVision (weight02) | YOLOX-Nano | 3 (cup, can, bottle) | ONNX | Apache 2.0 | Hugging Face |
| YOLOX-Nano oficial (Megvii) | YOLOX-Nano | 80 (COCO) | PyTorch / ONNX | Apache 2.0 | GitHub oficial |
| YOLOv8n (Ultralytics) | CNN de una etapa | 80 (COCO) | PyTorch / ONNX | AGPL-3.0 | GitHub / Hugging Face |
| YOLOv5n (Ultralytics) | CNN de una etapa | 80 (COCO) | PyTorch / ONNX | GPL-3.0 | GitHub |

La comparación es aproximada: ScoreVision es un modelo de tres clases específicas, mientras que las alternativas citadas son detectores genéricos de 80 clases COCO. No se dispone de métricas de ScoreVision que permitan una comparación cuantitativa de precisión o latencia frente a estos modelos.

## Limitaciones y advertencias

- Dominio muy restringido: solo detecta tres clases (`cup`, `can`, `bottle`); cualquier otro objeto se ignorará o se clasificará erróneamente entre esas tres categorías.
- Sin datos de entrenamiento publicados: se desconoce la distribución del dataset, el equilibrio entre clases y los posibles sesgos de dominio (tipo de envases, iluminación, fondos, resolución).
- Riesgo de falsos positivos y negativos no cuantificado: al no haber métricas publicadas, no es posible estimar la fiabilidad en producción.
- Dependencia de la configuración de inferencia: el comportamiento está calibrado para entrada letterbox a 832 px, onnxruntime en CPU y dos hilos; cambios en resolución, runtime o hilos pueden alterar las detecciones.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe emplearse para tareas generativas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar avisos de copyright y atribución; conviene revisar `NOTICE` y `PROVENANCE.json` para cumplir con las atribuciones de terceros.
- Repositorio con cero descargas y tamaño declarado de 0.0 GB: la disponibilidad y el contenido real de los pesos deben verificarse antes de integrarlo en un pipeline.
- Sin garantías de mantenimiento: la última actualización es de noviembre de 2026 y no hay documentación sobre versionado o compatibilidad futura con versiones de onnxruntime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weight02/ScoreVision
- Referencia al elemento TurboVision citado en la model card: `manak0/Detect-beverage-detect` (no se proporciona URL directa en la información disponible)
- Repositorio oficial de YOLOX (arquitectura base): https://github.com/Megvii-BaseDetection/YOLOX
- Documentación de onnxruntime: https://onnxruntime.ai/
- Bittensor (red en la que se integra el modelo): https://bittensor.com/
- Ficheros de trazabilidad y licencias del repo: `PROVENANCE.json`, `LICENSE`, `NOTICE` (incluidos en el repositorio de Hugging Face)
