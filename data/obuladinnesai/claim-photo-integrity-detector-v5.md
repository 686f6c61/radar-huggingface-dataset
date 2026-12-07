# obuladinnesai/claim-photo-integrity-detector-v5

## Resumen

Claim Photo Integrity Detector v5 es un modelo de clasificación de imágenes basado en Vision Transformer (ViT) desarrollado por el usuario obuladinnesai. Su propósito es determinar si una fotografía de daños en un vehículo es una imagen real tomada con cámara o si ha sido generada o editada mediante inteligencia artificial, incluyendo inpainting localizado que añade, elimina o exagera daños automovilísticos. El modelo se distribuye bajo licencia Apache 2.0 y cuenta con 85,8 millones de parámetros.

El modelo forma parte de una familia de detectores de integridad fotográfica del mismo autor, que ha evolucionado hasta la versión v9 (centrada en localización de manipulación). La v5 que documenta esta ficha es la versión original de clasificación de imágenes, publicada en el repositorio raíz, mientras que las versiones v6, v7 y v8 no se han liberado. El repositorio también contiene los pesos de v9 en un subdirectorio, pero esta ficha se centra en los pesos raíz de v5.

La relevancia del modelo radica en su aplicación al sector asegurador y de gestión de siniestros: permite un primer filtro automatizado para detectar posibles fotos manipuladas en reclamaciones de daños de automóvil. Con 50 descargas y 1 like en Hugging Face, es un modelo de investigación con adopción todavía limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) para clasificación de imágenes |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), config.json, preprocessor_config.json |

## Arquitectura y entrenamiento

La versión v5 emplea una arquitectura Vision Transformer (ViT) para clasificación de imágenes, con 85,8 millones de parámetros totales. El modelo procesa la imagen completa y emite una puntuación de clasificación binaria (real frente a generada o editada), sin localización espacial de la manipulación. Esta capacidad de localización se introdujo en versiones posteriores (v9), que usan un encoder ConvNeXt-Tiny con un flujo de residuos de ruido para predecir un mapa de píxeles de regiones editadas.

Los datos de entrenamiento declarados en la model card incluyen los conjuntos Defactify_Image_Dataset, 140k-Real-and-Fake-Faces, DeepFakeFace y CarDD. La model card no detalla el número exacto de tokens ni la composición precisa del dataset para v5, aunque el foco público del repositorio es la detección en fotos de daños de automóvil. No se especifica si hubo RLHF, DPO ni otras técnicas de alineación. El informe comparativo v5 frente a v6 está disponible en el repositorio.

## Capacidades

- Clasificación de imágenes: distingue fotos reales de cámara frente a imágenes generadas o editadas por IA.
- Detección de deepfakes y contenido generado por IA en el dominio de daños de automóvil.
- Detección de inpainting localizado que añade, elimina o exagera daños en vehículos (capacidad limitada en v5 comparada con v9).
- Procesamiento de imágenes mediante pipeline de image-classification de Hugging Face.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión multimodal ni audio.

## Casos de uso

- Triaje de siniestros en aseguradoras: el modelo actúa como primer filtro para marcar fotos de daños sospechosas de manipulación antes de la revisión humana, reduciendo el volumen de casos que llegan a los peritos.
- Detección de fraude en reclamaciones: permite identificar imágenes generadas por IA que simulan daños inexistentes o exageran el alcance de los mismos en partes de accidente.
- Validación de documentación fotográfica en talleres: verifica que las fotos aportadas por clientes o proveedores corresponden a capturas reales y no a imágenes sintéticas.
- Auditoría de peritajes: sirve como señal complementaria para revisar expedientes donde la autenticidad de las fotos es cuestionable.
- Investigación en detección de deepfakes: útil como línea base para comparar con detectores más avanzados como v9, TruFor o RADAR en el dominio de daños de vehículos.
- Filtrado previo en pipelines de gestión documental: integrable como clasificador de imagen en flujos automatizados que procesan lotes de fotos de siniestros.

## Benchmarks y rendimiento

Los datos de benchmarks publicados en la model card corresponden principalmente a v9 y a comparativas v5 frente a v6. Para v5 no se detallan métricas propias en la información disponible, salvo su inclusión en el informe comparativo v5 frente a v6. La tabla siguiente recoge los resultados de v9 (no de v5) como referencia del estado del arte de la familia:

| Modelo | Condicion de foto | Tasa de deteccion @ 2% falsos positivos | AUROC |
|---|---|---|---|
| v9 | JPEG calidad 90 | 85,3% | 0,948 |
| v9 | Subida (lado max 1600 px + JPEG 85) | 81,6% | 0,933 |
| v7 | Archivos originales | 56,0% | 0,888 |
| v6 | Archivos originales | 43,5% | 0,862 |

No se han publicado resultados de benchmarks específicos de v5 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en FP32 (85,8 M de parámetros × 4 bytes), más memoria para activaciones y procesamiento de imagen; en la práctica, menos de 1 GB para inferencia en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante).
- Opciones de despliegue: transformers con pipeline de image-classification, TorchServe, ONNX Runtime, o integración en servicios Python personalizados; no se documenta soporte para vLLM, llama.cpp ni Ollama (no aplicables a modelos de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claim-photo-integrity-detector-v5 | 85,8 M | no aplica | no disponible para v5 | Apache 2.0 | Hugging Face |
| car-damage-photo-integrity-v9 | no disponible | no aplica | 85,3% @ 2% FP (AUROC 0,948) | Apache 2.0 | Hugging Face |
| TruFor (pretrained, public) | no disponible | no aplica | 4,2% de deteccion en el conjunto de 545 fotos editadas | no disponible | publico |
| RADAR (pretrained, public) | no disponible | no aplica | 3,5% de deteccion en el conjunto de 545 fotos editadas | no disponible | publico |

## Limitaciones y advertencias

- v5 no alcanza el rendimiento de v9: en el conjunto de evaluación, v9 detecta el 85,3% de fotos editadas con un 2% de falsos positivos, mientras que versiones anteriores como v6 se quedan en el 43,5%.
- Las ediciones pequeñas (0,5-3% de la foto) son el punto débil de la familia; en v9 la tasa baja al 61,3%, y en v5 previsiblemente es aún menor.
- Las escenas completamente generadas por IA (text-to-image) son un punto débil para v9 (41% en configuración de subida), y v5 está orientado a clasificación binaria sin localización.
- Entrenado y evaluado solo con un conjunto limitado de herramientas de inpainting (Stable Diffusion 1.5, SDXL, Kandinsky y LaMa); generadores más recientes pueden comportarse de forma distinta.
- Es una señal de triaje para revisión humana, no una prueba de edición, fraude o autenticidad.
- Riesgo de alucinación y sesgos: no documentados explícitamente en la información disponible, pero al ser un clasificador binario puede producir falsos positivos y negativos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Sin soporte de idiomas ni texto: limitado exclusivamente a imágenes.
- Advertencia de la model card: el archivo raíz model.safetensors corresponde a v5, no a v9; confundirlos puede llevar a usar el modelo equivocado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuladinnesai/claim-photo-integrity-detector-v5
- Modelo v9: https://huggingface.co/obuladinnesai/car-damage-photo-integrity-v9
- Repositorio del toolkit: https://github.com/saiobuladinne/claim-photo-toolkit
- Informe comparativo v7 vs v9: https://huggingface.co/obuladinnesai/claim-photo-integrity-detector-v5/blob/main/reports/report_v7_vs_v9.html
- Informe comparativo v5 vs v6: https://huggingface.co/obuladinnesai/claim-photo-integrity-detector-v5/blob/main/reports/report_v5_vs_v6.html
- Dataset Defactify_Image_Dataset: https://huggingface.co/datasets/Rajarshi-Roy-research/Defactify_Image_Dataset
- Dataset 140k-Real-and-Fake-Faces: https://huggingface.co/datasets/TheKernel01/140k-Real-and-Fake-Faces
- Dataset DeepFakeFace: https://huggingface.co/datasets/OpenRL/DeepFakeFace
- Dataset CarDD: https://huggingface.co/datasets/shawnmichael/CarDD
