# Project-Daedalus-Open/fursuit-head-seg

## Resumen

`fursuit-head-seg` es una familia de modelos de segmentación de instancias para cabezas de fursuit, desarrollada por Project-Daedalus-Open y publicada bajo licencia Apache-2.0. Está construida sobre la arquitectura RF-DETR-Seg y se distribuye en tres variantes (Nano a 312px, Small a 384px y Medium a 432px), cada una en formato PyTorch (`.pth`) y ONNX verificado (opset 17). Resuelve la detección y segmentación pixel-precisa de cabezas de fursuit en una sola pasada, eliminando la necesidad de una etapa separada de segmentación con SAM 2.1.

El modelo es de clase única (`fursuit_head`) y excluye cuellos, cuerpos, patas, caras humanas, badges e ilustraciones. Se entrenó con 1.826 fotos de fursuit con licencias Creative Commons (CC BY, CC BY-SA, CC0, PDM) y 300 negativos de caras humanas de OpenImages, generando 18.150 máscaras de cabeza destiladas automáticamente, sin anotación manual humana.

Su relevancia práctica radica en que mejora la recuperación de personajes en escenas cruzadas: alimentar recortes de cabeza enmascarados con fondo gris neutro a un DINOv3 ViT-B/16 congelado eleva el Top-1 de recuperación de 79,3% a 94,8% (+15,5 puntos), superando el enfoque de dos etapas BBox + SAM 2.1 (88,2%) en una sola pasada. El modelo es de diciembre de 2026 y tiene 0 descargas en Hugging Face en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR-Seg (transformer detector-segmentador) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | FP32 (PyTorch), FP16 (TensorRT); ONNX opset 17 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidad lingüística) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch) y `.onnx` (ONNX opset 17); exportación TensorRT FP16 |
| Tamaño del repo | 1,0 GB |
| Resoluciones de entrada | Nano 312px, Small 384px, Medium 432px |
| Clase objetivo | `fursuit_head` (clase única) |
| Librería | rfdetr |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR-Seg, una arquitectura de detección y segmentación de instancias basada en transformer (DETR) con cabezal de máscaras, que produce detecciones y máscaras por instancia en una única pasada forward. Se ofrecen tres escalas de resolución de entrada (312px, 384px y 432px) que cubren el equilibrio entre latencia y precisión. Cada variante se distribuye tanto en PyTorch como en ONNX verificado (opset 17), con ruta de exportación a TensorRT FP16.

El entrenamiento utilizó 1.826 fotos de fursuit con licencias Creative Commons (CC BY, CC BY-SA, CC0, PDM) procedentes de convenciones internacionales y asiáticas, más 300 negativos públicos de caras humanas de OpenImages. Las etiquetas de máscara (18.150 máscaras de cabeza destiladas) se generaron de forma automática mediante etiquetado zero-shot, sin anotación manual humana. Las atribuciones completas de las fotos están en `ATTRIBUTIONS.csv`. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplica en un modelo de visión).

## Capacidades

- Segmentación de instancias de cabezas de fursuit con máscaras pixel-precisa en una sola pasada.
- Detección de cabezas en imágenes individuales, grupos pequeños y multitudes densas de convención (hasta 124 cabezas en una imagen con mosaico multiescala).
- Detección multiescala mediante tiling para escenas con muchas cabezas pequeñas.
- Salida de máscaras por instancia que permite recortes con fondo enmascarado (fondo gris neutro `RGB(128,128,128)`) para mejorar la recuperación de personajes.
- Integración como etapa de preprocesado para modelos de recuperación de personajes (por ejemplo, DINOv3 ViT-B/16 congelado).
- Exportación a ONNX y TensorRT FP16 para despliegue en producción.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Recuperación de personajes fursuit en escenas cruzadas: usar las máscaras de cabeza para recortar con fondo gris neutro (`margin=1.0`) tanto la galería como las consultas, y alimentar un DINOv3 ViT-B/16 congelado; se obtiene un Top-1 del 94,8% frente al 79,3% con recortes BBox sin máscara.
- Etiquetado y organización automática de archivos fotográficos de convenciones: procesar lotes de fotos para detectar y extraer cabezas de fursuit, agrupando imágenes por personaje sin intervención manual.
- Moderación y filtrado de contenido visual: detectar cabezas de fursuit en plataformas o repositorios para clasificar imágenes y excluir caras humanas, badges o ilustraciones.
- Análisis de multitudes en eventos: con la variante Medium y tiling multiescala, contar y localizar cabezas en fotos densas de convención (hasta 124 cabezas en una imagen) para estadísticas de asistencia o mapas de calor.
- Preprocesado para pipelines de visión en tiempo real: con TensorRT FP16 en una RTX 3060 Laptop se alcanzan 11,8 ms y 85,1 FPS con la variante Small, adecuado para vídeo o streaming en directo.
- Despliegue en hardware de borde: la exportación ONNX y TensorRT permite integrar el modelo en dispositivos como Jetson Orin NX (aunque los tiempos en ese hardware no se han medido aún) para aplicaciones de cámara en vivo.
- Generación de datasets sintéticos o de aumento de datos: las máscaras de cabeza permiten recortar y recomponer personajes sobre nuevos fondos para entrenar otros modelos de visión.

## Benchmarks y rendimiento

Detección y segmentación sobre conjuntos de evaluación no vistos (0% de solapamiento verificado con SHA-256):

| Modelo | Grupo pequeño (205 imgs) AP50 / F1@0.50 (single) | Multitud CC (8 imgs, 201 cabezas) AP50 / F1@0.35 (single) | Multitud CC AP50 / F1@0.50 (multiescala) | Multitudes densas (31 imgs) AP50 / F1@0.35 (multiescala) | Máscaras pixel |
|---|---:|---:|---:|---:|:---:|
| `nexwayne/fursuit-yolo11m-v2` (640px) | 0,9699 / 0,9720 | 0,1230 (R 6,5%) | 0,3730 / 0,3755 | 0,3390 / 0,3406 | No |
| `aibyou0830/rf-detr-for-fur` (RFDETR-M 576px) | 0,9854 / 0,9578 | 0,1498 / 0,1302 (R 7,0%) | 0,2822 / 0,2489 | 0,2453 / 0,2544 | No |
| `fursuit-head-seg` Nano (312px) | 0,9765 / 0,9630 | 0,4943 / 0,5455 | 0,7417 / 0,7116 | 0,7288 / 0,7182 | Sí |
| `fursuit-head-seg` Small (384px) | 0,9850 / 0,9458 | 0,5356 / 0,5758 | 0,7424 / 0,7346 | 0,7505 / 0,7313 | Sí |
| `fursuit-head-seg` Medium (432px) | 0,9812 / 0,9679 | 0,5863 / 0,5833 | 0,7308 / 0,7127 | 0,7891 / 0,7518 | Sí |

Recuperación de personajes con DINOv3 congelado (benchmark interno privado: 972 fotos, 385 personajes únicos, 809 consultas, pares de misma escena excluidos):

| Preprocesado de entrada (`margin=1.0`) | `dinov3_vitb16` All Top-1 | `dinov3_vitb16` Cross-Scene Top-1 | `dinov3_vits16` Cross-Scene Top-1 |
|---|---:|---:|---:|
| Recorte BBox crudo | 90,2% | 79,3% | 84,0% |
| BBox + máscara SAM 2.1 (mejor `fgpatch`) | 94,1% | 88,2% | 85,5% |
| `fursuit-head-seg` Nano (312px) + `gray@1.0` | 97,9% | 93,0% | 93,5% |
| `fursuit-head-seg` Small (384px) + `gray@1.0` | 98,2% | 94,8% | 93,9% |
| `fursuit-head-seg` Medium (432px) + `gray@1.0` | 98,3% | 93,7% | 92,9% |

Latencia y paridad de exportación (batch 1, RTX 3060 Laptop GPU, TensorRT 11.5, ONNX opset 17):

| Tamaño | Entrada | PyTorch `.pth` | ONNX `.onnx` | TensorRT FP16 media | Throughput | IoU de máscara vs FP32 |
|---|---|---|---|---|---|---|
| Small | 384px | no disponible | no disponible | 11,8 ms | 85,1 FPS | no disponible |

La información proporcionada no incluye las latencias de Nano y Medium ni los valores completos de la tabla de paridad FP32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 1,0 GB e incluye los tres tamaños en PyTorch y ONNX, por lo que cada variante individual ocupa una fracción de ese total.
- GPU recomendadas: RTX 3060 Laptop (medido, 11,8 ms / 85,1 FPS con Small en TensorRT FP16); GPU de datacenter como A100 o H100 no se han documentado en la información disponible.
- Cabe en GPU de consumo: sí, se ha validado en una RTX 3060 Laptop.
- Opciones de despliegue: PyTorch (`.pth`), ONNX Runtime (opset 17), TensorRT FP16; hardware de borde tipo Jetson Orin NX pendiente de medición en dispositivo.
- Latencia y throughput: 11,8 ms y 85,1 FPS para Small a 384px con TensorRT FP16 en RTX 3060 Laptop; el resto de configuraciones no está disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Resolución | Máscaras pixel | AP50 grupo pequeño | AP50 multitud (multiescala) | Licencia |
|---|---|---|---:|---:|---:|---|
| `fursuit-head-seg` Small | Detección + segmentación | 384px | Sí | 0,9850 | 0,7424 | Apache-2.0 |
| `nexwayne/fursuit-yolo11m-v2` | Detección | 640px | No | 0,9699 | 0,3730 | no disponible |
| `aibyou0830/rf-detr-for-fur` | Detección | 576px | No | 0,9854 | 0,2822 | no disponible |

Frente a los detectores puros, `fursuit-head-seg` aporta máscaras por instancia y un rendimiento muy superior en multitudes densas (0,74 frente a 0,28-0,37 en AP50 multiescala). La comparación con SAM 2.1 se limita al pipeline de recuperación (88,2% frente a 94,8% en Top-1 cross-scene).

## Limitaciones y advertencias

- Clase única: solo detecta cabezas de fursuit; no segmenta cuerpos, patas, caras humanas, badges ni ilustraciones.
- Entrenado con un conjunto relativamente pequeño (1.826 fotos) y etiquetas destiladas automáticamente, lo que puede introducir sesgos hacia los estilos y convenciones representadas.
- Riesgo de falsos positivos o negativos en condiciones de oclusión, desenfoque de movimiento o cabezas muy pequeñas en vídeo.
- El enmascarado con fondo gris duro puede reducir el recall al combinarse con codificadores de recuperación afinados y robustos al fondo en fotogramas de vídeo con desenfoque; en ese caso se recomienda usar recortes sin máscara o la máscara como peso suave.
- El enmascarado debe aplicarse de forma simétrica (galería y consulta); aplicarlo solo a la consulta introduce un desajuste de dominio y baja la similitud coseno.
- Los tiempos en hardware de borde (Jetson Orin NX) no se han medido; las cifras de latencia solo están validadas en RTX 3060 Laptop.
- Licencia Apache-2.0 permisiva para uso comercial, pero las fotos de entrenamiento tienen atribuciones CC que deben respetarse según `ATTRIBUTIONS.csv`.
- Sin datos de benchmarks en Nano y Medium para latencia ni paridad FP32 completa.

## Enlaces

- Hugging Face: https://huggingface.co/Project-Daedalus-Open/fursuit-head-seg
- Atribuciones de fotos: https://huggingface.co/Project-Daedalus-Open/fursuit-head-seg/blob/main/ATTRIBUTIONS.csv
- Modelo comparable `nexwayne/fursuit-yolo11m-v2`: https://huggingface.co/nexwayne/fursuit-yolo11m-v2
- Modelo comparable `aibyou0830/rf-detr-for-fur`: https://huggingface.co/aibyou0830/rf-detr-for-fur
- Foto de ejemplo (Khaki, CC BY 2.0): https://www.flickr.com/photos/alexfvance/20693415686
- Foto de ejemplo (Andy Zhang, CC BY 2.0): https://www.flickr.com/photos/themujifox/26886114758
