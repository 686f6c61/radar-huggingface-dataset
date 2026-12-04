# tinylens/image-orientation-base

## Resumen

tinylens/image-orientation-base es un clasificador de imagen especializado en detectar la orientación de una imagen entre cuatro rotaciones de 90 grados (0, 90, 180 y 270). Lo desarrolla el usuario tinylens y se distribuye bajo licencia Apache-2.0. Resuelve un problema muy concreto y recurrente en pipelines de digitalización: decidir automáticamente hacia dónde está "arriba" una imagen para poder enderezarla antes de procesarla. A diferencia de otros modelos del mismo nicho, que suelen estar entrenados solo para fotos o solo para documentos, este cubre de forma conjunta fotografías, documentos escaneados o renderizados, páginas de manga e ilustraciones generadas por IA.

El modelo es un fine-tuning del backbone DINOv2 ViT-B/14 de timm (`vit_base_patch14_dinov2.lvd142m`), con 85.728.004 parámetros y una entrada de 224x224 píxeles. Se publica en tres formatos: safetensors para PyTorch vía timm, ONNX en fp32 (344 MB) y ONNX cuantizado a int8 (90 MB). La inferencia ONNX incluye la normalización internamente y devuelve directamente las probabilidades de las cuatro clases de rotación.

Su relevancia práctica está en que un único modelo sustituye a la combinación de varios clasificadores especializados por dominio, con una precisión media del 97,07 % en los cuatro conjuntos de evaluación del autor, y con un coste de CPU de 61 ms por imagen en int8 con lotes de 64. Es una pieza de preprocesado, no un modelo generativo: no produce texto ni razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/14) preentrenado con DINOv2, fine-tuneado para clasificación de 4 clases |
| Parametros totales | 85.728.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | fp32 (ONNX) e int8 (ONNX cuantizado); pesos safetensors en el formato original de timm |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase son `['0', '90', '180', '270']`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch/timm), ONNX fp32, ONNX int8 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de visión estándar: ViT-B/14 con parches de 14x14, preentrenado por DINOv2 sobre el conjunto LVD-142M y adaptado aquí a una cabeza de clasificación de cuatro clases. La entrada se redimensiona con letterbox a 224x224 manteniendo la relación de aspecto y rellenando con gris 128/255; el modelo ONNX aplica la normalización internamente, mientras que la versión PyTorch espera la normalización estándar de ImageNet sobre la imagen ya letterboxeada. Las cuatro clases corresponden a la rotación en sentido horario sufrida por la imagen; para corregirla se rota en sentido antihorario el mismo ángulo.

El fine-tuning se realizó durante 30.000 pasos con lotes de 64, AdamW con learning rate 3e-05, 1.000 pasos de warmup y label smoothing de 0,1, sobre una única RTX 5070 Ti. La augmentación es la clave del enfoque: cada imagen de entrenamiento se muestra con una rotación aleatoria tras un recorte aleatorio del 60-100 % del área (manteniendo la relación de aspecto), con conversión ocasional a escala de grises y jitter de brillo y contraste. El sampler asigna el mismo peso a los cuatro dominios. Los datos de entrenamiento son 59.997 imágenes de Open Images V7 con rotación 0 (CC BY 2.0), 9.640 páginas de DocLayNet, 6.987 páginas de Manga109-s de los títulos de entrenamiento y 16.405 imágenes de DiffusionDB (partes 1-20, con puntuación NSFW por debajo de 0,2). Se conservó el checkpoint con mejor media de validación. No se menciona RLHF ni DPO, algo esperable en un clasificador.

## Capacidades

- Clasificación de orientación en cuatro clases (0, 90, 180 y 270 grados) para una única imagen de entrada.
- Cobertura conjunta de cuatro dominios: fotografías, documentos escaneados o renderizados, páginas de manga e ilustraciones generadas por IA.
- Salida de probabilidades por clase, lo que permite aplicar umbrales de confianza y descartar casos ambiguos.
- Inferencia en CPU viable gracias al modelo ONNX int8 de 90 MB.
- Integración con timm mediante `timm.create_model("hf-hub:tinylens/image-orientation-base", pretrained=True)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües en sentido estricto: no procesa lenguaje.
- No dispone de modo thinking, visión generativa, audio ni ninguna otra modalidad.

## Casos de uso

- Digitalización de archivos y bibliotecas: antes del OCR, el modelo clasifica cada página escaneada y la endereza; con un 98,52 % de precisión en documentos, reduce los fallos de reconocimiento de texto provocados por páginas giradas.
- Procesamiento de cómics y manga: con un 99,73 % de precisión en páginas de Manga109-s, permite normalizar lotes completos de escaneos o traducciones antes de segmentar viñetas o aplicar OCR.
- Ingesta de fotos de usuarios en aplicaciones móviles: las imágenes subidas suelen llegar con metadatos EXIF inconsistentes o eliminados; el modelo decide la orientación real a partir del contenido, con un 93,97 % en fotos de Open Images V7.
- Limpieza de datasets de imágenes generadas por IA: con un 96,07 % en imágenes de DiffusionDB, sirve para auditar y corregir automáticamente colecciones de ilustraciones antes de reentrenar o etiquetar.
- Preprocesado en pipelines de visión por computador: enderezar las imágenes antes de la detección de objetos o la segmentación evita que los detectores fallen en imágenes rotadas, y el coste de 61 ms por imagen en CPU int8 lo hace viable en lotes grandes.
- Moderación y catalogación de contenido: combinado con un clasificador de contenido, permite normalizar la orientación de las imágenes antes de aplicar modelos que asumen imágenes en posición vertical.
- Automatización documental en entornos sin GPU: el ONNX int8 de 90 MB se ejecuta en servidores modestos o en el propio dispositivo, sin depender de aceleradores.

## Benchmarks y rendimiento

Precisión (%) sobre conjuntos de test reservados, con cada imagen evaluada en las cuatro rotaciones. Los modelos comparados se ejecutaron con su propio preprocesado y se eligió, para cada uno, la mejor correspondencia entre sus salidas y las cuatro rotaciones según el conjunto de validación.

| Modelo | Params | Licencia | Fotos | Subconjunto tabletop | Documentos | Manga | Ilustraciones | Media de 4 |
|---|---|---|---|---|---|---|---|---|
| tinylens/image-orientation-small | 21,6M | Apache-2.0 | 92,94 | 93,72 | 98,52 | 99,49 | 95,27 | 96,56 |
| tinylens/image-orientation-small, ONNX int8 | no disponible | Apache-2.0 | 92,30 | 92,67 | 98,31 | 99,35 | 94,61 | 96,14 |
| tinylens/image-orientation-base (este modelo) | 85,7M | Apache-2.0 | 93,97 | 94,70 | 98,52 | 99,73 | 96,07 | 97,07 |
| tinylens/image-orientation-base, ONNX int8 | 85,7M | Apache-2.0 | 94,01 | 94,57 | 98,54 | 99,76 | 96,09 | 97,10 |
| amaye15/Beit-Base-Image-Orientation-Fixer (BEiT-base, 384 px) | no disponible | Apache-2.0 | 91,09 | 92,08 | 88,36 | 8,53 | 89,06 | 69,26 |
| maxwoe/image-rotation-angle-estimation (ConvNeXt V2 Base) | no disponible | MIT | 89,31 | 91,23 | 60,24 | 55,89 | 87,10 | 73,13 |
| PaddlePaddle/PP-LCNet_x1_0_doc_ori (PP-LCNet x1.0, ONNX oficial) | no disponible | Apache-2.0 | 63,45 | 54,78 | 98,44 | 20,28 | 61,88 | 61,01 |
| Felix92/onnxtr-mobilenet-v3-small-page-orientation (MobileNetV3-small) | no disponible | Apache-2.0 | 37,86 | 34,82 | 93,10 | 2,96 | 30,07 | 41,00 |
| strakajk/Lynx-Orientation-ResNet10t-176 (ResNet10t, 176 px) | no disponible | no indicada | 26,66 | 27,03 | 28,94 | 25,61 | 23,11 | 26,08 |

Conjuntos de evaluación: 5.000 imágenes de test de Open Images V7 (CC BY 2.0), 2.000 páginas de test de DocLayNet, 1.032 páginas de 10 títulos de Manga109-s no usados en entrenamiento y 1.597 imágenes generadas de DiffusionDB (partes 1991-1992, puntuación NSFW por debajo de 0,2). El subconjunto tabletop son 382 imágenes etiquetadas como comida, plato, menaje, vajilla o papel.

Velocidad en CPU del autor (ONNX Runtime, lotes de 64): fp32 78 ms por imagen, int8 61 ms por imagen.

## Requisitos de hardware

- VRAM para inferencia: el modelo completo en fp32 ocupa unos 344 MB de pesos, por lo que requiere menos de 1 GB de VRAM en GPU; la versión int8 ronda los 90 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre sirve; para lotes grandes conviene una RTX 3060 o superior. El autor entrenó con una RTX 5070 Ti, pero la inferencia no necesita esa gama.
- Cabe en cualquier GPU de consumo e incluso en CPU: es viable en portátiles, servidores sin acelerador e integración en aplicaciones de escritorio.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), timm con PyTorch, y exportación a otros runtimes compatibles con ONNX. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 78 ms por imagen en fp32 y 61 ms por imagen en int8 en CPU con lotes de 64, según las mediciones del autor. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | Media de 4 dominios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/image-orientation-base | 85,7M | 224x224 | 97,07 % | Apache-2.0 | Hugging Face, ONNX y safetensors |
| tinylens/image-orientation-small | 21,6M | 224x224 | 96,56 % | Apache-2.0 | Hugging Face, ONNX y safetensors |
| amaye15/Beit-Base-Image-Orientation-Fixer | no disponible | 384 px | 69,26 % | Apache-2.0 | Hugging Face |
| maxwoe/image-rotation-angle-estimation | no disponible | no disponible | 73,13 % | MIT | Hugging Face |
| PaddlePaddle/PP-LCNet_x1_0_doc_ori | no disponible | no disponible | 61,01 % | Apache-2.0 | Hugging Face, ONNX oficial |

La comparación debe leerse con cautela: la mayoría de los modelos alternativos fueron diseñados solo para fotos o solo para documentos, de modo que sus puntuaciones en los otros dominios no reflejan su rendimiento en su tarea prevista. tinylens/image-orientation-small es la alternativa directa del mismo autor, con una media 0,51 puntos inferior y un cuarto de los parámetros, lo que lo hace preferible cuando el presupuesto de cómputo o de tamaño es crítico.

## Limitaciones y advertencias

- Solo cubre las cuatro rotaciones de ángulo recto; no corrige inclinaciones pequeñas ni rotaciones arbitrarias (la model card se interrumpe en este punto, por lo que no se detallan más matices).
- Es un clasificador de cuatro clases: si la imagen no tiene una orientación canónica clara (por ejemplo, fotos cenitales o abstractas), la predicción puede ser ambigua y conviene aplicar un umbral de confianza.
- No procesa texto ni mantiene conversaciones; no debe presentarse como un modelo de lenguaje.
- Los conjuntos de evaluación son los del propio autor y las comparaciones las ejecutó él mismo, con la mejor correspondencia de salidas para los competidores; no hay validación independiente publicada.
- El rendimiento puede degradarse en dominios no representados en el entrenamiento (imágenes médicas, satelitales, capturas de pantalla con texto en orientaciones inusuales).
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene conservar el aviso de licencia y verificar las licencias de los datos de entrenamiento si se redistribuye el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe aún validación por parte de la comunidad.
- No se han publicado métricas de calibración ni de sesgo; al ser un clasificador de orientación, el riesgo de sesgo por dominio (por ejemplo, peor rendimiento en documentos de ciertos idiomas o maquetaciones) no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/image-orientation-base
- Modelo hermano small: https://huggingface.co/tinylens/image-orientation-small
- Demo en el navegador: https://huggingface.co/spaces/tinylens/image-orientation
- Código de datos, entrenamiento, evaluación y exportación: https://github.com/DenDen047/agent-earning/tree/main/orientation
- Modelo base: https://huggingface.co/timm/vit_base_patch14_dinov2.lvd142m
- Comparado BEiT-base: https://huggingface.co/amaye15/Beit-Base-Image-Orientation-Fixer
- Comparado ConvNeXt V2: https://huggingface.co/maxwoe/image-rotation-angle-estimation
- Comparado PP-LCNet: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori
- Comparado MobileNetV3: https://huggingface.co/Felix92/onnxtr-mobilenet-v3-small-page-orientation
- Comparado ResNet10t: https://huggingface.co/strakajk/Lynx-Orientation-ResNet10t-176
