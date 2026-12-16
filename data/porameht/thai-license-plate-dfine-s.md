# Porameht/thai-license-plate-dfine-s

## Resumen

Thai License Plate Detector (D-FINE-S) es un detector de matrículas de una sola clase desarrollado por el usuario Porameht, orientado a la redacción (desenfoque) de matrículas en vídeo, con las matrículas tailandesas como caso de primera clase. Se trata de un fine-tune directo de `ustc-community/dfine-small-coco` sobre cajas etiquetadas manualmente, sin destilación ni pseudoetiquetas, entrenado en dos etapas: primero matrículas genéricas y después matrículas tailandesas junto con negativos duros.

El modelo se publica como un checkpoint de detección de objetos compatible con la librería `transformers` (pipeline `object-detection`), con pesos en formato safetensors y un tamaño de repositorio de 0,1 GB. Su relevancia radica en cubrir un nicho poco atendido —la detección de matrículas tailandesas para anonimización de vídeo— con datos de entrenamiento cuya licencia permite uso comercial, algo poco habitual en conjuntos de datos de matrículas.

El propio autor advierte que, a fecha de 2026-11-28, el modelo **no se recomienda todavía para redacción de vídeo en producción**: en una prueba de fuga sobre 7 clips de vídeo deja más matrículas nítidas que el modelo anterior (15,3 % de fotogramas con fuga frente a 9,9 %). Está pensado para investigación mientras se corrige el problema con matrículas pequeñas sintéticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector de objetos basado en transformer, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de detección de imágenes) |
| Tipos de cuantizacion | no disponible (se evaluó en fp16 en los benchmarks) |
| Idiomas soportados | no disponible (modelo visual; orientado a matrículas tailandesas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del detector D-FINE en su variante small (`ustc-community/dfine-small-coco`), un detector de objetos de la familia DETR con refinamiento iterativo de cajas. El entrenamiento se estructuró en dos etapas: la etapa A entrena con matrículas genéricas y la etapa B añade matrículas tailandesas y negativos duros. El checkpoint publicado como principal es `stage_b/best`; también se incluye `stage_a/best` (solo tras la etapa genérica).

Los datos de entrenamiento proceden de fuentes con licencia que permite uso comercial: CCPD (27 326 imágenes, licencia MIT), el split de entrenamiento de `keremberke/license-plate-object-detection` (6 176 imágenes, CC BY 4.0 / Open Images CC BY 2.0), el conjunto "License Plate" de Roboflow Universe training-101 v2 con matrículas tailandesas (5 761 imágenes, CC BY 4.0), 3 000 imágenes sintéticas generadas deformando recortes de matrículas sobre esquinas de CCPD, y 2 000 negativos duros de Open Images V7 (señales, edificios y carteles sin caja de vehículo). No se empleó destilación ni pseudoetiquetado. El repositorio incluye `data/sources.json` y `data/manifest_*.jsonl` con el listado de todas las imágenes de entrenamiento (nombre de fichero, cajas y fuente), pero no las imágenes en sí.

## Capacidades

- Detección de matrículas de una sola clase (caja delimitadora de la matrícula) en imágenes y fotogramas de vídeo.
- Especialización en matrículas tailandesas, incluidas matrículas de papel y matrículas de vehículos de transporte público (taxis, tuk-tuk), aunque estas últimas son un punto débil conocido.
- Detección de matrículas genéricas (entrenamiento con CCPD y Open Images), con buen rendimiento en matrículas europeas y chinas en los conjuntos de prueba.
- Diseñado para integrarse en pipelines de anonimización: el autor recomienda procesar fotogramas a 1080p como fotograma completo más recortes de 640 px con solapamiento de 0,25 y umbral de confianza 0,25.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es exclusivamente un modelo de visión para detección.
- No incluye OCR ni lectura del texto de la matrícula; solo localiza la caja.

## Casos de uso

- Anonimización de vídeo de tráfico en Tailandia: el modelo localiza matrículas en fotogramas de cámaras de tráfico y permite aplicar desenfoque o pixelado antes de publicar el material. Su entrenamiento específico con matrículas tailandesas lo hace adecuado para este nicho, aunque el autor advierte que todavía no está listo para producción por la tasa de fuga en vídeo.
- Investigación en privacidad y protección de datos: sirve como línea base para estudiar la eficacia de pipelines de redacción de matrículas, con conjuntos de prueba anotados incluidos en el repositorio (`data/benches/`).
- Procesamiento por lotes de imágenes fijas: en imágenes de coches cercanos tailandeses alcanza 96,7 AP50, por lo que es útil para redactar matrículas en galerías de fotos o archivos de imágenes estáticas.
- Detección de matrículas en vehículos de transporte público: aunque es un punto débil declarado (tuk-tuk, taxis), el modelo incluye matrículas amarillas en el entrenamiento y puede usarse como punto de partida para mejorar esa clase con datos adicionales.
- Integración en sistemas de control de accesos o aparcamientos: como detector previo a un módulo de OCR, localiza la región de la matrícula para recortarla y pasarla a un lector de texto.
- Evaluación comparativa de detectores: el repositorio incluye anotaciones de varios conjuntos de prueba (Bangkok 4K, coches tailandeses, PP4AV, kbtest, CCPD hard splits) que permiten reproducir la comparativa con RT-DETRv2 y otras variantes de D-FINE.
- Filtrado de negativos en pipelines de visión: los 2 000 negativos duros de señales y carteles entrenan al modelo para no confundir carteles con matrículas, lo que reduce falsos positivos en escenas urbanas.

## Benchmarks y rendimiento

AP50 (%), umbral 0,25, fotograma completo más recortes de 640 px, fp16, RTX 4090 (2026-11-28). Todos los modelos evaluados con el mismo código.

| Conjunto de prueba | Imágenes / matrículas | Este modelo | D-FINE-S Thai anterior | Este modelo, solo etapa A | RT-DETRv2 R50 |
|---|---|---|---|---|---|
| Thai street, Bangkok 4K | 153 / 515 | 48,9 | 49,4 | 20,7 | 25,6 |
| Thai cars, close | 98 / 109 | 96,7 | 96,2 | 88,9 | 87,6 |
| Thai paper plates (webcam) | 46 / 46 | 63,3 | 69,0 | 78,7 | 87,7 |
| Thai plate crops, rf101 valid+test | 2436 / 2584 | 94,7 | 94,1 | 46,7 | 49,1 |
| PP4AV, European driving | 3203 / 7787 | 59,4 | 71,7 | 52,4 | 37,9 |
| kbtest (keremberke test) | 882 / 902 | 98,4 | 88,0 | 98,5 | 98,2 |
| CCPD hard splits | 2100 / 2100 | 98,1 | 97,4 | 99,3 | — |

Los conjuntos marcados con asterisco en la model card (rf101, kbtest, CCPD) comparten fuente con los datos de entrenamiento (imágenes distintas, verificadas por md5), por lo que sus resultados son optimistas. Los conjuntos pequeños (46-153 imágenes) tienen diferencias de pocos puntos dentro del ruido.

Prueba de fuga en vídeo (7 clips públicos, pipeline BLUR v7, detector independiente YOLOv9-s como oráculo; menor es mejor):

| Clip | Fotogramas con matrícula visible | Este modelo | D-FINE-S Thai anterior |
|---|---|---|---|
| Bangkok traffic | 1093 | 277 | 181 |
| Bangkok Sukhumvit | 917 | 64 | 72 |
| Chiang Mai tuk-tuks / motorcycles | 1703 | 270 | 83 |
| Chiang Mai intersection | 876 | 95 | 38 |
| India riders | 1628 | 320 | 234 |
| India metro | 689 | 63 | 81 |
| Guyana dashcam | 1289 | 162 | 121 |
| Total | 8195 | 1251 (15,3 %) | 810 (9,9 %) |

Un seguimiento del 2026-11-28 con una segunda etapa B (50 % de matrículas tailandesas sintéticas y 2000 imágenes tailandesas recoloreadas en amarillo) no mejoró los resultados: 16,2 % de fotogramas con fuga frente a 9,0 % del modelo anterior en una repetición de la prueba en una RTX 5080 Laptop, y unos 12 puntos AP50 menos en PP4AV. Esos pesos no se publicaron.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB y los benchmarks se ejecutaron en fp16, por lo que la huella es pequeña (del orden de cientos de MB en fp16, más memoria para el procesador de imágenes y los recortes de 640 px).
- GPU recomendadas: los benchmarks se ejecutaron en una RTX 4090 y una RTX 5080 Laptop; por el tamaño del modelo, cabe holgadamente en cualquier GPU consumer con al menos unos pocos GB de VRAM.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 30xx/40xx/50xx o superior).
- Opciones de despliegue: `transformers` con `AutoImageProcessor` y `AutoModelForObjectDetection` (cargando el subdirectorio `stage_b/best`); no se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles; el autor recomienda procesar fotogramas a 1080p como fotograma completo más recortes de 640 px con solapamiento de 0,25.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto / entrada | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (D-FINE-S Thai) | Detector D-FINE small | Apache 2.0 | Imágenes; recortes de 640 px recomendados | 96,7 AP50 en coches tailandeses cercanos; 15,3 % de fuga en vídeo | Hugging Face, 0 descargas, 0 likes |
| D-FINE-S Thai anterior (entrenado con NightLPBD) | Detector D-FINE small | no disponible | Imágenes | 71,7 AP50 en PP4AV; 9,9 % de fuga en vídeo | Referenciado en la model card, no enlazado |
| RT-DETRv2 R50 (`justjuu/rtdetr-v2-license-plate-detection`) | Detector RT-DETRv2 | no disponible | Imágenes | 87,7 AP50 en matrículas de papel; 37,9 en PP4AV | Hugging Face |
| `ustc-community/dfine-small-coco` | Detector D-FINE small (COCO) | no disponible | Imágenes | Modelo base genérico de 80 clases COCO | Hugging Face |

El modelo supera al RT-DETRv2 R50 en casi todos los conjuntos tailandeses y en PP4AV, pero queda por debajo del D-FINE-S Thai anterior en PP4AV (59,4 frente a 71,7) y en la prueba de fuga en vídeo. Frente a su modelo base COCO, la especialización en matrículas es evidente, aunque no se dispone de métricas del base en estos conjuntos.

## Limitaciones y advertencias

- No recomendado para redacción de vídeo en producción a fecha de 2026-11-28: deja un 15,3 % de fotogramas con matrícula nítida en la prueba de fuga, frente al 9,9 % del modelo anterior.
- Puntos débiles conocidos: matrículas pequeñas y lejanas (PP4AV está 12 puntos por debajo del modelo anterior, que se entrenó con 3000 matrículas pequeñas sintéticas) y matrículas de papel grandes sostenidas cerca de la cámara.
- Las matrículas de vehículos de transporte público (tuk-tuk, taxis) están infrarrepresentadas en los datos limpios; las matrículas montadas bajo el parabrisas se detectan mal.
- Riesgo de alucinación de cajas: como todo detector, puede producir falsos positivos en carteles o señales; los negativos duros reducen este riesgo pero no lo eliminan.
- Los resultados en rf101, kbtest y CCPD son optimistas porque comparten fuente con los datos de entrenamiento.
- Los conjuntos de prueba pequeños (46-153 imágenes) no permiten extraer conclusiones firmes sobre diferencias de pocos puntos.
- Licencia Apache 2.0: permite uso comercial, pero las imágenes de entrenamiento tienen licencias propias (MIT, CC BY 4.0, CC BY 2.0) que conviene revisar si se redistribuyen datos derivados.
- El repositorio no incluye las imágenes de entrenamiento, solo los manifiestos; la reproducibilidad del entrenamiento depende de descargar las fuentes originales.
- No incluye OCR: no lee el texto de la matrícula, solo localiza la caja.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Porameht/thai-license-plate-dfine-s
- Modelo base: https://huggingface.co/ustc-community/dfine-small-coco
- Dataset keremberke: https://huggingface.co/datasets/keremberke/license-plate-object-detection
- Dataset Roboflow training-101 "License Plate": https://universe.roboflow.com/training-101/license-plate-eql7j-nskv2
- Dataset TH Support Cytron: https://universe.roboflow.com/th-support-cytron-yvkeg/thai-license-plate-detector
- Dataset TH Support Cytron -2: https://universe.roboflow.com/th-support-cytron-yvkeg/thai-license-plate-detector-2
- Dataset ga / THAI_LICENSE_PLATE: https://universe.roboflow.com/ga/thai_lic (URL truncada en la información disponible)
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- Modelo comparable RT-DETRv2 R50: `justjuu/rtdetr-v2-license-plate-detection` (referenciado en la model card, sin URL completa en la información disponible)
