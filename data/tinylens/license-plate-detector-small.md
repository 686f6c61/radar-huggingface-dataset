# tinylens/license-plate-detector-small

## Resumen

`tinylens/license-plate-detector-small` es un detector de objetos especializado en localizar matrículas de vehículos en fotografías. Lo desarrolla el equipo tinylens y parte de `ustc-community/dfine-nano-coco`, un modelo D-FINE en su variante nano preentrenado sobre COCO, que se afina sobre anotaciones de Open Images V7. Con solo 3,7 millones de parámetros, es un modelo pensado para integrarse en pipelines de anonimización y procesamiento de imagen a gran escala donde el coste computacional y el tamaño del binario son críticos.

El modelo no lee el contenido de la matrícula: únicamente devuelve las cajas delimitadoras donde se encuentra una placa. Esto lo convierte en la primera etapa de un sistema de anonimización (detección más desenfoque o pixelado) o de un pipeline de OCR de matrículas. Su formato int8 ONNX ocupa 7 MB y procesa una imagen en unos 25 ms en CPU, lo que permite ejecutarlo en entornos sin GPU.

La relevancia actual radica en su combinación de licencia Apache-2.0, tamaño reducido y rendimiento medido sobre un conjunto de test independiente de Open Images V7, donde supera en AP a alternativas YOLO de hasta 56,8 millones de parámetros. Es, por tanto, una opción atractiva para despliegues en producción con requisitos estrictos de licencia y de recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer con decodificación fine-grained), variante nano |
| Parámetros totales | 3.748.117 (3,7 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640x640 píxeles) |
| Tipos de cuantización | fp32 (ONNX, 18 MB) e int8 (ONNX, 7 MB); pesos safetensors en fp32 |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un D-FINE en configuración nano, un detector de objetos basado en transformer que refina las cajas y las puntuaciones de confianza mediante una decodificación iterativa de granularidad fina. Se inicializa desde `ustc-community/dfine-nano-coco` y se afina a resolución 640x640 durante 12.000 pasos con batch de 16, optimizador AdamW con learning rate 0,0002 y 1.000 pasos de warmup. La aumentación de datos incluye recortes aleatorios (70-100 % por lado) en la mitad de las imágenes y volteos horizontales; se conserva el checkpoint con mejor AP de validación.

El conjunto de entrenamiento son 8.144 imágenes del split de entrenamiento de Open Images V7 con verificación humana de presencia o ausencia de matrícula y sin cajas de tipo group-of: 4.595 contienen matrículas, sumando 6.668 cajas. Las anotaciones de Open Images son CC BY 4.0 sobre imágenes CC BY 2.0. La cuantización int8 almacena los pesos de convolución y multiplicación matricial con escala por canal de salida, y según la model card la pérdida de precisión respecto a fp32 es inferior a un punto de AP.

## Capacidades

- Detección de matrículas de vehículos en imágenes RGB: devuelve hasta 300 cajas con puntuación de confianza sigmoide.
- Salida en formato center-x, center-y, ancho y alto relativo a la imagen, compatible con el postprocesado estándar de `DFineForObjectDetection`.
- Inferencia sin código remoto mediante la clase `DFineForObjectDetection` de transformers.
- Ejecución en CPU mediante ONNX Runtime con latencia de decenas de milisegundos por imagen.
- Integración en pipelines de anonimización: las cajas permiten aplicar desenfoque o pixelado sobre las matrículas detectadas.
- No incluye OCR ni lectura de caracteres; no realiza tool calling, razonamiento multi-paso ni procesamiento de lenguaje.
- Capacidades multilingües: no aplica (modelo puramente visual).

## Casos de uso

- Anonimización de imágenes en repositorios públicos: el modelo detecta las matrículas y un paso posterior aplica desenfoque gaussiano o pixelado, cumpliendo requisitos de privacidad en datasets publicados.
- Procesamiento de vídeo de tráfico en el borde: con 7 MB en int8 y ~25 ms por imagen en CPU, puede ejecutarse en dispositivos de bajo consumo para marcar fotogramas con matrículas visibles antes de un análisis posterior.
- Preprocesado para OCR de matrículas: el detector recorta la región de la placa y la envía a un modelo de reconocimiento de caracteres, reduciendo el área de búsqueda y el coste del OCR.
- Moderación de contenido en plataformas de compraventa de vehículos: detección automática de matrículas en fotos subidas por usuarios para aplicar difuminado antes de publicar.
- Análisis de imágenes de Flickr y archivos fotográficos: filtrado de fotografías que contienen vehículos con matrícula visible para su revisión manual o tratamiento automatizado.
- Integración en pipelines de CI/CD de datos: validación automática de que los procesos de anonimización han cubierto todas las matrículas detectadas en un lote de imágenes antes de su distribución.
- Aplicaciones de aparcamiento y control de acceso: localización de la placa como primer paso de un sistema de lectura, con la ventaja de que el modelo es ligero y de licencia permisiva para productos comerciales.

## Benchmarks y rendimiento

Evaluación sobre 2.541 imágenes de test de Open Images V7 (2.491 cajas de matrícula), AP estilo COCO con IoU 0,50:0,95, a 640 px y umbral de puntuación bajo. Tiempos de CPU medidos con ONNX Runtime (modelos propios y morsetechlab) o PyTorch (resto).

| Modelo | Parámetros | Licencia | AP | AP50 | AP small | ms/imagen CPU |
|---|---|---|---|---|---|---|
| **license-plate-detector-small, fp32 ONNX** | 3,7 M | Apache-2.0 | 57,86 | 83,38 | 19,84 | 22 |
| license-plate-detector-small, int8 ONNX | 3,7 M | Apache-2.0 | 57,80 | 83,30 | 19,85 | 25 |
| license-plate-detector-base, fp32 ONNX | 10,2 M | Apache-2.0 | 61,38 | 85,34 | 22,46 | 54 |
| license-plate-detector-base, int8 ONNX | 10,2 M | Apache-2.0 | 61,06 | 85,08 | 22,07 | 49 |
| morsetechlab YOLOv11n (ONNX) | 2,6 M | AGPL-3.0 | 38,11 | 69,18 | 10,42 | 15 |
| morsetechlab YOLOv11s (ONNX) | 9,4 M | AGPL-3.0 | 39,34 | 70,65 | 11,74 | 35 |
| morsetechlab YOLOv11m (ONNX) | 20,0 M | AGPL-3.0 | 39,49 | 71,59 | 12,12 | 57 |
| morsetechlab YOLOv11l (ONNX) | 25,3 M | AGPL-3.0 | 39,05 | 70,80 | 11,86 | 120 |
| morsetechlab YOLOv11x (ONNX) | 56,8 M | AGPL-3.0 | 38,87 | 71,55 | 12,24 | 152 |
| Koushim YOLOv8 (best.pt) | 3,0 M | MIT (según card) | 36,34 | 58,64 | 5,06 | 15 |
| justjuu RT-DETR v2 R50 (transformers) | 42,7 M | Apache-2.0 | 46,75 | 68,19 | 12,11 | 259 |

Según la model card, el modelo int8 supera a todos los modelos comparados en AP, AP50 y AP small. Los criterios de aceptación se fijaron antes del entrenamiento: el modelo base debía alcanzar el mejor AP de los comparados (46,75), el small el mejor AP entre modelos de hasta 5 M de parámetros (38,11) y el int8 debía quedar a menos de un punto de fp32. Ambos se cumplieron en la primera y única ejecución de test. Conviene señalar que los modelos comparados se entrenaron con otros datasets de matrículas y su estilo de cajas difiere del de Open Images, lo que les penaliza más en AP que en AP50; además, este modelo se entrenó con el split de train de Open Images, por lo que tiene ventaja en este conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 y en torno a 0,5 GB en int8, incluyendo buffers de activación para entrada 640x640.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona correctamente en GTX 1650, RTX 3060, RTX 4090, A100 y H100, aunque el modelo está optimizado para CPU.
- Cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos integrados; el formato int8 de 7 MB permite ejecución en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado, con el modelo int8), transformers con `DFineForObjectDetection`, y exportación a otros runtimes ONNX compatibles. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 22 ms por imagen en fp32 y 25 ms en int8 sobre la CPU de la máquina de test del autor; en GPU la latencia sería inferior, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | AP (test Open Images) | AP small | ms/imagen CPU | Disponibilidad |
|---|---|---|---|---|---|---|
| tinylens/license-plate-detector-small | 3,7 M | Apache-2.0 | 57,86 | 19,84 | 22 | Hugging Face, ONNX y safetensors |
| tinylens/license-plate-detector-base | 10,2 M | Apache-2.0 | 61,38 | 22,46 | 54 | Hugging Face, ONNX y safetensors |
| morsetechlab YOLOv11n | 2,6 M | AGPL-3.0 | 38,11 | 10,42 | 15 | Hugging Face, ONNX |
| justjuu RT-DETR v2 R50 | 42,7 M | Apache-2.0 | 46,75 | 12,11 | 259 | Hugging Face, transformers |

Frente a YOLOv11n, el modelo de tinylens ofrece una ventaja de casi 20 puntos de AP con un tamaño similar y una licencia permisiva en lugar de AGPL-3.0. Frente al RT-DETR v2 R50, obtiene mejor AP con una décima parte de los parámetros y una latencia en CPU mucho menor. El modelo base de la misma familia mejora el AP en unos 3,5 puntos a costa de casi triplicar los parámetros y duplicar la latencia en CPU.

## Limitaciones y advertencias

- El modelo solo localiza matrículas; no lee su contenido ni distingue caracteres.
- La evaluación se realizó sobre el split de test de Open Images V7, del mismo origen que los datos de entrenamiento, por lo que el rendimiento en dominios distintos (cámaras de tráfico, imágenes nocturnas, ángulos extremos) puede ser inferior.
- El AP small es de 19,84, lo que indica dificultad con matrículas de menos de 32x32 píxeles; en imágenes de alta resolución conviene recortar o escalar las regiones de interés.
- El preprocesado redimensiona a 640x640 sin mantener la relación de aspecto, lo que distorsiona imágenes no cuadradas; hay que tenerlo en cuenta al mapear las cajas a las coordenadas originales.
- No se documentan sesgos específicos del modelo, pero al entrenarse sobre Open Images hereda la distribución de ese dataset (fotografías de Flickr, mayoritariamente diurnas y en posición vertical).
- Riesgo de falsos positivos en objetos con formas rectangulares similares a matrículas; se recomienda ajustar el umbral de puntuación (0,4 en los ejemplos de la model card) según la aplicación.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las licencias de las imágenes de entrenamiento (CC BY 2.0 y anotaciones CC BY 4.0) si se redistribuyen datos derivados.
- No dispone de descargas ni likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/license-plate-detector-small
- Modelo hermano (base, 10,2 M): https://huggingface.co/tinylens/license-plate-detector-base
- Demo en el navegador: https://huggingface.co/spaces/tinylens/license-plate-detector
- Modelo base: https://huggingface.co/ustc-community/dfine-nano-coco
- YOLOv11 de morsetechlab: https://huggingface.co/morsetechlab/yolov11-license-plate-detection
- YOLOv8 de Koushim: https://huggingface.co/Koushim/yolov8-license-plate-detection
- RT-DETR v2 R50 de justjuu: https://huggingface.co/justjuu/rtdetr-v2-license-plate-detection
