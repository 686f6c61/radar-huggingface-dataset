# tinylens/license-plate-detector-base

## Resumen

tinylens/license-plate-detector-base es un modelo de deteccion de objetos especializado en localizar matriculas de vehiculos en fotografias. Lo desarrolla tinylens y parte del modelo D-FINE small preentrenado en COCO (ustc-community/dfine-small-coco), afinado posteriormente sobre anotaciones de Open Images V7. Con 10,2 millones de parametros, su proposito es acotado y bien definido: indicar donde hay una matricula, no leer su contenido. Esto lo hace util como primer eslabon en pipelines de anonimizacion (difuminado o pixelado de matriculas) o de analitica de trafico.

La relevancia del modelo reside en su relacion entre precision y coste computacional. Alcanza un AP de 61,38 en un conjunto de test propio de 2.541 imagenes de Open Images, por delante de alternativas YOLO de hasta 56,8 millones de parametros y de un RT-DETR de 42,7 millones, con un tiempo de inferencia en CPU de 54 ms por imagen en fp32. Ademas se distribuye en formatos ligeros (ONNX int8 de 30 MB) y con licencia Apache-2.0, lo que facilita su integracion comercial.

El modelo se apoya en la arquitectura D-FINE, un detector transformer con mecanismo de refinamiento de cajas, y se ofrece tanto en formato ONNX como en safetensors compatible con la clase `DFineForObjectDetection` de transformers. Su enfoque en imagenes cotidianas de Flickr (CC BY 2.0) lo orienta a escenarios reales de fotografia amateur mas que a imagenes de vigilancia controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer con refinamiento de cajas), derivado de dfine-small-coco |
| Parametros totales | 10.248.621 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640) |
| Tipos de cuantizacion | fp32 ONNX (45 MB), int8 ONNX dinamica (30 MB), safetensors fp32 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un D-FINE small, una familia de detectores transformer que refina iterativamente las cajas delimitadoras mediante un mecanismo de distribucion de probabilidad sobre los bordes, en lugar de regresion directa. Parte de los pesos de `ustc-community/dfine-small-coco` (preentrenado en COCO) y se afina a 640x640 durante 12.000 pasos con batches de 16, optimizador AdamW con learning rate 0,0002 y 1.000 pasos de warmup. La aumentacion incluye recortes aleatorios del 70-100% por lado en la mitad de las imagenes y volteos horizontales. Se conserva el checkpoint con mejor AP de validacion.

El conjunto de entrenamiento lo forman 8.144 imagenes del split de train de Open Images V7 en las que se verifico manualmente la presencia o ausencia de matricula y ninguna contiene cajas de tipo group-of. De ellas, 4.595 contienen matriculas, sumando 6.668 cajas. La cuantizacion int8 es dinamica y afecta solo a las multiplicaciones de matrices (las activaciones se cuantizan en tiempo de ejecucion), lo que explica la minima perdida de precision: 61,06 frente a 61,38 de AP en fp32.

## Capacidades

- Deteccion de matriculas de vehiculos en imagenes RGB, devolviendo hasta 300 cajas con puntuaciones sigmoideas.
- Salida en coordenadas normalizadas (centro x, centro y, ancho, alto) relativas al tamano de la imagen.
- Inferencia via ONNX Runtime (fp32 o int8) o via transformers con `DFineForObjectDetection`, sin codigo remoto.
- Funciona con imagenes redimensionadas a 640x640 sin mantener la relacion de aspecto.
- Umbral de puntuacion configurable (el ejemplo de la model card usa 0,4).
- No incluye OCR ni lectura de caracteres: solo localiza la matricula.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision adicional ni audio.

## Casos de uso

- Anonimizacion de matriculas en fotografias: el modelo detecta las cajas y un paso posterior aplica desenfoque o pixelado. Es el caso principal y el propio autor lo demuestra en un Space que difumina todas las matriculas detectadas en el navegador.
- Publicacion de imagenes en medios o redes sociales: permite filtrar automaticamente matriculas visibles antes de subir contenido generado por usuarios, cumpliendo requisitos de privacidad.
- Analitica de trafico y aparcamiento: contar vehiculos con matricula visible en imagenes de camaras fijas o moviles, como paso previo a un OCR especializado.
- Preprocesado para pipelines de OCR: recortar la region de la matricula detectada y enviarla a un lector de caracteres (por ejemplo, un modelo OCR dedicado), reduciendo el area de busqueda y el coste del OCR.
- Moderacion y cumplimiento en plataformas de compraventa de vehiculos: detectar si una imagen publicada expone una matricula y requerir su difuminado.
- Investigacion en vision por computador: servir como baseline ligero (10,2 M de parametros, 30 MB int8) para experimentos de deteccion en dispositivos de borde o en CPU sin GPU.
- Procesamiento por lotes en servidores sin GPU: con 49-54 ms por imagen en CPU, es viable procesar miles de imagenes en un servidor convencional.

## Benchmarks y rendimiento

Evaluacion sobre 2.541 imagenes del test de Open Images V7 (2.491 cajas de matricula), AP estilo COCO (IoU 0,50:0,95), AP50 y AP en matriculas pequenas (menos de 32x32 px). Tiempos en CPU con ONNX Runtime o PyTorch segun el modelo.

| Modelo | Parametros | Licencia | AP | AP50 | AP small | ms/imagen CPU |
|---|---|---|---|---|---|---|
| tinylens/license-plate-detector-small, fp32 ONNX | 3,7 M | apache-2.0 | 57,86 | 83,38 | 19,84 | 22 |
| tinylens/license-plate-detector-small, int8 ONNX | 3,7 M | apache-2.0 | 57,80 | 83,30 | 19,85 | 25 |
| **tinylens/license-plate-detector-base, fp32 ONNX** | 10,2 M | apache-2.0 | 61,38 | 85,34 | 22,46 | 54 |
| tinylens/license-plate-detector-base, int8 ONNX | 10,2 M | apache-2.0 | 61,06 | 85,08 | 22,07 | 49 |
| morsetechlab YOLOv11n | 2,6 M | agpl-3.0 | 38,11 | 69,18 | 10,42 | 15 |
| morsetechlab YOLOv11s | 9,4 M | agpl-3.0 | 39,34 | 70,65 | 11,74 | 35 |
| morsetechlab YOLOv11m | 20,0 M | agpl-3.0 | 39,49 | 71,59 | 12,12 | 57 |
| morsetechlab YOLOv11l | 25,3 M | agpl-3.0 | 39,05 | 70,80 | 11,86 | 120 |
| morsetechlab YOLOv11x | 56,8 M | agpl-3.0 | 38,87 | 71,55 | 12,24 | 152 |
| Koushim YOLOv8 | 3,0 M | mit (card) | 36,34 | 58,64 | 5,06 | 15 |
| justjuu RT-DETR v2 R50 | 42,7 M | apache-2.0 | 46,75 | 68,19 | 12,11 | 259 |

El autor advierte de que este modelo se entreno con el split de train de Open Images, por lo que tiene ventaja en este test set; los modelos comparados se entrenaron con otros datasets y su estilo de cajas difiere del de Open Images, lo que penaliza mas el AP que el AP50. Los tiempos en CPU son orientativos y dependen de la maquina de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; el modelo int8 ocupa 30 MB y el fp32 45 MB, por lo que cabe en cualquier GPU consumer, incluso en iGPU o en CPU sola.
- GPU recomendadas: no requiere GPU. Funciona correctamente en CPU (49-54 ms por imagen) y se acelera en cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) sin problemas de memoria.
- Cabe en GPU consumer: si, en todas (GTX 1650 en adelante), aunque el cuello de botella sera el preprocesado de imagen, no el modelo.
- Opciones de despliegue: ONNX Runtime (fp32 o int8), transformers con `DFineForObjectDetection`, y exportacion a otros runtimes compatibles con ONNX. No se mencionan integraciones especificas con vLLM, llama.cpp ni Ollama (no aplican a un detector de vision).
- Latencia y throughput estimados: 54 ms/imagen en fp32 y 49 ms/imagen en int8 sobre CPU de la maquina de prueba; en GPU el throughput sera muy superior y dependera del batch y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/license-plate-detector-base | 10,2 M | imagen 640x640 | 61,38 | Apache-2.0 | HF + ONNX int8/fp32 |
| tinylens/license-plate-detector-small | 3,7 M | imagen 640x640 | 57,86 | Apache-2.0 | HF + ONNX int8/fp32 |
| morsetechlab YOLOv11s | 9,4 M | imagen (YOLO) | 39,34 | AGPL-3.0 | HF (ONNX) |
| justjuu RT-DETR v2 R50 | 42,7 M | imagen (transformers) | 46,75 | Apache-2.0 | HF (transformers) |

Frente a YOLOv11s de morsetechlab, el modelo de tinylens obtiene mas del doble de AP con un tamano similar y una licencia permisiva (Apache-2.0 frente a AGPL-3.0). Frente al RT-DETR v2 R50, consigue mejor AP con una cuarta parte de parametros y una latencia en CPU cinco veces menor. La comparacion debe matizarse por la ventaja de dominio del modelo de tinylens en el test set de Open Images.

## Limitaciones y advertencias

- Solo detecta la posicion de la matricula; no lee los caracteres. Para OCR se necesita un modelo adicional.
- El test set de evaluacion procede del mismo dataset de entrenamiento (Open Images), por lo que las cifras de AP pueden sobreestimar el rendimiento en dominios distintos (camaras de vigilancia, baja iluminacion, angulos extremos).
- La evaluacion se limita a fotografias cotidianas de Flickr, en orientacion vertical y con licencias CC BY; no se han publicado resultados en otros dominios.
- El rendimiento en matriculas muy pequenas es bajo en terminos absolutos (AP small de 22,46), aunque superior al de los modelos comparados.
- No hay informacion sobre sesgos por region geografica, tipo de matricula o condiciones de iluminacion.
- Riesgo de falsos positivos en objetos con forma rectangular similar a una matricula; el umbral de puntuacion debe ajustarse segun la aplicacion.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar las condiciones de las anotaciones de Open Images (CC BY 4.0) y de las imagenes originales (CC BY 2.0) si se redistribuyen datos.
- No es un modelo de lenguaje: no soporta instrucciones en lenguaje natural, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/license-plate-detector-base
- Modelo hermano (small, 3,7 M): https://huggingface.co/tinylens/license-plate-detector-small
- Demo en el navegador (difumina matriculas): https://huggingface.co/spaces/tinylens/license-plate-detector
- Modelo base: https://huggingface.co/ustc-community/dfine-small-coco
- Alternativa comparada (YOLOv11 de morsetechlab): https://huggingface.co/morsetechlab/yolov11-license-plate-detection
- Alternativa comparada (YOLOv8 de Koushim): https://huggingface.co/Koushim/yolov8-license-plate-detection
- Alternativa comparada (RT-DETR v2 R50 de justjuu): https://huggingface.co/justjuu/rtdetr-v2-license-plate-detection
