# tinylens/image-orientation-small

## Resumen

tinylens/image-orientation-small es un clasificador de imagen disenado para detectar la orientacion de una imagen entre cuatro posibles rotaciones (0, 90, 180 y 270 grados), de modo que pueda enderezarse automaticamente. Lo desarrolla tinylens y cubre con un unico modelo cuatro dominios distintos: fotografias, documentos escaneados o renderizados, paginas de manga e ilustraciones generadas por IA. El modelo parte del backbone DINOv2 ViT-S/14 de timm y se afina para esta tarea concreta de clasificacion de cuatro clases.

La relevancia practica del modelo esta en su tamano y su formato: 21,6 millones de parametros y apenas 22 MB en ONNX int8, lo que permite ejecutarlo en CPU con latencias de 16 ms por imagen (int8) o 24 ms (fp32) en lotes de 64. Esto lo hace apto para pipelines de preprocesado a gran escala donde no hay GPU disponible, como la normalizacion de escaneos en un sistema de digitalizacion documental o la correccion de fotos subidas por usuarios.

Frente a alternativas especializadas (solo fotos o solo documentos), el modelo mantiene un rendimiento alto y equilibrado en los cuatro dominios, con una media del 96,56 % en precision y una licencia Apache-2.0 que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14, DINOv2), fine-tuned para clasificacion de 4 clases |
| Parametros totales | 21.630.340 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | fp32 (ONNX, 88 MB), int8 (ONNX, 22 MB); pesos PyTorch en safetensors |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch/timm) y ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un ViT-S/14 con backbone `timm/vit_small_patch14_dinov2.lvd142m`, afinado a 224x224 durante 30.000 pasos con lotes de 64, AdamW con learning rate 3e-05, warmup de 1.000 pasos y label smoothing de 0,1. Cada imagen de entrenamiento se presenta con una rotacion aleatoria tras un recorte aleatorio (60-100 % del area, manteniendo el ratio de aspecto), con gris ocasional y jitter de brillo y contraste. El sampler da el mismo peso a los cuatro dominios (fotos, documentos, manga e ilustraciones), y se conserva el checkpoint con mejor media de validacion. El entrenamiento se realizo en una sola RTX 5070 Ti.

Los datos de entrenamiento suman aproximadamente 93.000 imagenes: 59.997 imagenes de Open Images V7 (CC BY 2.0, rotacion 0), 9.640 paginas de DocLayNet, 6.987 paginas de Manga109-s de los titulos de entrenamiento y 16.405 imagenes de DiffusionDB (partes 1-20, con score NSFW inferior a 0,2). La normalizacion ImageNet esta integrada dentro del modelo ONNX; en la version PyTorch hay que aplicarla externamente sobre la imagen letterboxed a 224x224 con relleno gris 128/255.

## Capacidades

- Clasificacion de orientacion en cuatro clases: 0, 90, 180 y 270 grados (rotacion en sentido horario; para corregir, rotar en sentido antihorario el mismo angulo).
- Deteccion de orientacion en fotografias, documentos escaneados o renderizados, paginas de manga e ilustraciones generadas por IA con un unico modelo.
- Inferencia en CPU eficiente: 16 ms por imagen en int8 y 24 ms en fp32 (ONNX Runtime, lotes de 64).
- Entrada RGB en [0, 1] letterboxed a 224x224 con relleno gris; preprocesado integrado en el modelo ONNX.
- Exportacion a ONNX fp32 e int8 para despliegue sin dependencias de PyTorch.
- Carga directa con timm mediante `timm.create_model("hf-hub:tinylens/image-orientation-small", pretrained=True)`.
- No soporta tool calling, agentes, texto ni capacidades multimodales mas alla de la clasificacion de imagen.

## Casos de uso

- Digitalizacion documental a gran escala: en un pipeline de escaneo, el modelo detecta paginas giradas 90, 180 o 270 grados (98,52 % de precision en documentos) y permite enderezarlas antes del OCR, reduciendo errores de reconocimiento sin necesidad de GPU.
- Correccion de fotos subidas por usuarios: en una aplicacion web o movil, el modelo clasifica la orientacion de fotos (92,94 % de precision) y aplica la rotacion adecuada antes de almacenarlas o mostrarlas, con inferencia en CPU a 16 ms por imagen.
- Procesamiento de mangas y comics digitalizados: con un 99,49 % de precision en paginas de manga, resulta adecuado para normalizar lotes de escaneos de editoriales o archivos personales donde las paginas pueden estar en cualquier orientacion.
- Curado de datasets de imagenes generadas por IA: al clasificar ilustraciones sinteticas (95,27 % de precision en DiffusionDB), puede usarse para filtrar y normalizar la orientacion de imagenes en un pipeline de entrenamiento o de evaluacion de modelos generativos.
- Preprocesado en sistemas de vision por computador: como paso previo a detectores de objetos o modelos de OCR, normaliza la orientacion de las imagenes de entrada y mejora la robustez del pipeline completo.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en ONNX Runtime con 22 MB en int8, puede desplegarse en contenedores ligeros o funciones serverless para normalizar grandes volumenes de imagenes con bajo coste de infraestructura.
- Demo interactiva en navegador: el modelo se puede ejecutar en el navegador del usuario (Space de tinylens) sin subir imagenes a un servidor, util para aplicaciones con requisitos de privacidad.

## Benchmarks y rendimiento

Precision (%) en conjuntos de test reservados, con cada imagen evaluada en las cuatro rotaciones. Todos los modelos se ejecutaron con su propio preprocesado sobre las mismas imagenes.

| Modelo | Parametros | Licencia | Fotos | Subconjunto tabletop | Documentos | Manga | Ilustraciones | Media de 4 |
|---|---|---|---|---|---|---|---|---|
| tinylens/image-orientation-small (este modelo) | 21,6M | apache-2.0 | 92,94 | 93,72 | 98,52 | 99,49 | 95,27 | 96,56 |
| tinylens/image-orientation-small, ONNX int8 | — | — | 92,30 | 92,67 | 98,31 | 99,35 | 94,61 | 96,14 |
| tinylens/image-orientation-base | 85,7M | apache-2.0 | 93,97 | 94,70 | 98,52 | 99,73 | 96,07 | 97,07 |
| tinylens/image-orientation-base, ONNX int8 | — | — | 94,01 | 94,57 | 98,54 | 99,76 | 96,09 | 97,10 |
| amaye15/Beit-Base-Image-Orientation-Fixer (BEiT-base, 384 px) | — | apache-2.0 | 91,09 | 92,08 | 88,36 | 8,53 | 89,06 | 69,26 |
| maxwoe/image-rotation-angle-estimation (ConvNeXt V2 Base) | — | mit | 89,31 | 91,23 | 60,24 | 55,89 | 87,10 | 73,13 |
| PaddlePaddle/PP-LCNet_x1_0_doc_ori (PP-LCNet x1.0) | — | apache-2.0 | 63,45 | 54,78 | 98,44 | 20,28 | 61,88 | 61,01 |
| Felix92/onnxtr-mobilenet-v3-small-page-orientation (MobileNetV3-small) | — | apache-2.0 | 37,86 | 34,82 | 93,10 | 2,96 | 30,07 | 41,00 |
| strakajk/Lynx-Orientation-ResNet10t-176 (ResNet10t, 176 px) | — | no indicada | 26,66 | 27,03 | 28,94 | 25,61 | 23,11 | 26,08 |

El modelo solo queda por detras de un competidor en documentos (int8 ONNX 98,31 frente a 98,44 de PP-LCNet_x1_0_doc_ori). Los conjuntos de test fueron: 5.000 imagenes de Open Images V7 (fotos), 2.000 paginas de DocLayNet, 1.032 paginas de Manga109-s y 1.597 imagenes de DiffusionDB.

Velocidad en CPU (ONNX Runtime, lotes de 64): fp32 24 ms por imagen, int8 16 ms por imagen.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo fp32 ocupa aproximadamente 88 MB de pesos y el int8 unos 22 MB, por lo que cabe en cualquier GPU con mas de 1 GB de memoria.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizo en una RTX 5070 Ti. Para inferencia no se requiere GPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, etc.), aunque el modelo esta optimizado para CPU.
- Opciones de despliegue: ONNX Runtime (recomendado, con modelo int8 para CPU), timm/PyTorch con safetensors, y cualquier runtime compatible con ONNX.
- Latencia y throughput: 16 ms por imagen en int8 y 24 ms en fp32 en CPU (ONNX Runtime, lotes de 64), lo que equivale a aproximadamente 62 imagenes por segundo en int8 y 42 en fp32 por nucleo de CPU en las condiciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precision media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/image-orientation-small | 21,6M | 224x224 px | 96,56 % | apache-2.0 | Hugging Face, ONNX y safetensors |
| tinylens/image-orientation-base | 85,7M | 224x224 px | 97,07 % | apache-2.0 | Hugging Face, ONNX y safetensors |
| amaye15/Beit-Base-Image-Orientation-Fixer | BEiT-base | 384 px | 69,26 % | apache-2.0 | Hugging Face |
| PaddlePaddle/PP-LCNet_x1_0_doc_ori | PP-LCNet x1.0 | no disponible | 61,01 % | apache-2.0 | Hugging Face, ONNX oficial |

La alternativa mas directa es el hermano mayor tinylens/image-orientation-base, con 85,7M de parametros y una mejora de aproximadamente 0,5 puntos en la media, a costa de cuadruplicar el tamano. Los modelos especializados en documentos (PP-LCNet) o en fotos (BEiT-base) rinden bien en su dominio pero caen drasticamente en los demas.

## Limitaciones y advertencias

- Solo detecta rotaciones multiplo de 90 grados; no corrige inclinaciones arbitrarias ni angulos intermedios.
- El rendimiento en documentos con el modelo int8 (98,31 %) queda ligeramente por debajo de PP-LCNet_x1_0_doc_ori (98,44 %), aunque la diferencia es marginal.
- Los resultados en el subconjunto tabletop se basan en solo 382 imagenes etiquetadas como comida, plato, vajilla, plato o papel, por lo que la estimacion tiene mayor incertidumbre.
- El modelo se entreno con datos de cuatro dominios concretos; su comportamiento en otros tipos de imagen (radiografias, satelite, capturas de pantalla) no esta documentado.
- Riesgo de confusion en imagenes con simetria o contenido ambiguo (por ejemplo, fotos cenitales o texturas uniformes), donde la orientacion correcta puede no ser evidente ni para el modelo ni para un humano.
- La model card original esta truncada en la seccion de limitaciones, por lo que pueden existir advertencias adicionales no recogidas aqui.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- El modelo base DINOv2 ViT-S/14 tambien es Apache-2.0, lo que facilita su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/image-orientation-small
- Modelo hermano (base): https://huggingface.co/tinylens/image-orientation-base
- Demo en navegador: https://huggingface.co/spaces/tinylens/image-orientation
- Codigo de datos, entrenamiento, evaluacion y exportacion: https://github.com/DenDen047/agent-earning/tree/main/orientation
- Modelo base en timm: https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m
- Alternativa BEiT-base: https://huggingface.co/amaye15/Beit-Base-Image-Orientation-Fixer
- Alternativa ConvNeXt V2: https://huggingface.co/maxwoe/image-rotation-angle-estimation
- Alternativa PP-LCNet: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori
- Alternativa MobileNetV3: https://huggingface.co/Felix92/onnxtr-mobilenet-v3-small-page-orientation
- Alternativa ResNet10t: https://huggingface.co/strakajk/Lynx-Orientation-ResNet10t-176
