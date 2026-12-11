# Renesas/YOLOv5-S-ONNX

## Resumen
YOLOv5-S-ONNX es una exportación a formato ONNX del detector de objetos YOLOv5 en su variante Small, publicada por Renesas para su despliegue sobre la plataforma R-Car X5H con acelerador NPU NPX6. No se trata de un modelo entrenado desde cero por Renesas, sino de una conversión del checkpoint YOLOv5-S de Ultralytics (receta OpenMMLab `yolov5_s_v61_syncbn_fast_8xb16_300e_coco`, entrenado sobre COCO) orientada a la cadena de herramientas MWMX del fabricante.

El interés del repositorio es fundamentalmente de despliegue: el artefacto distribuido es un ONNX en FP32 que la toolchain MWMX convierte automáticamente a INT8 en tiempo de compilación, sin necesidad de un paso de cuantización separado. Renesas publica latencias medidas sobre silicio real (hardware-in-the-loop) tanto con su runtime MWMX como con ONNX Runtime más el Execution Provider de Renesas, lo que lo convierte en una referencia útil para quien integre detección de objetos en sistemas embebidos automotrices.

Con 7,2 millones de parámetros y salida multi-escala estándar de YOLOv5, el modelo está pensado para inferencia de baja latencia en el borde, no para servidores. La información disponible sobre resolución de entrada, preprocesado y postprocesado está marcada como pendiente (TBD) en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 (variante Small), CNN de detección de una etapa, SyncBN, receta de entrenamiento "fast" |
| Parametros totales | 7,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 en el ONNX distribuido; INT8 en ejecución mediante auto-cast de la toolchain MWMX |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`fp32/yolov5s.onnx`); no se distribuye fichero INT8 separado |

## Arquitectura y entrenamiento
YOLOv5-S es un detector de objetos de una etapa basado en una red convolucional con tres cabezas de detección multi-escala (una por cada stride de salida). El checkpoint de origen corresponde a la configuración OpenMMLab `yolov5_s_v61_syncbn_fast_8xb16_300e_coco`, que emplea SyncBN y la receta de entrenamiento "fast" durante 300 épocas sobre COCO. Renesas no aporta detalles adicionales sobre el dataset ni sobre el proceso de entrenamiento; el conjunto de datos se infiere del nombre del checkpoint.

La innovación relevante no está en el entrenamiento sino en el pipeline de despliegue: el ONNX en FP32 se compila con la toolchain MWMX, que inserta nodos de cuantización/descuantización y realiza el auto-cast a INT8 para ejecutar en la NPU NPX6-48K del R-Car X5H. En el caso de ONNX Runtime con el Renesas EP, el grafo se particiona entre NPU y CPU: de 241 nodos totales, 202 (83,8 %) se ejecutan en NPU y 39 (16,2 %) caen en CPU, de los cuales 7 llevan nodos Q/DQ insertados. La card indica que 3 nodos se despachan a CPU por compilación/latencia y 12 por mejor precisión.

## Capacidades
- Detección de objetos en imágenes RGB con salida de cajas delimitadoras y clases COCO.
- Tres tensores de salida multi-escala que requieren decodificación de anchor boxes y supresión de no máximos (NMS) como postprocesado.
- Ejecución en NPU NPX6 mediante el runtime MWMX o mediante ONNX Runtime con el Renesas Execution Provider.
- Fallback a CPU para los nodos no soportados por la NPU en la ruta de ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la detección visual.

## Casos de uso
- Detección de peatones y vehículos en sistemas de asistencia a la conducción: el modelo cabe en la NPU del R-Car X5H y ofrece latencias de 6,25 ms con 12 núcleos, adecuadas para procesar flujos de cámara en tiempo real dentro de la ECU.
- Inspección visual en líneas de fabricación: con 7,2 M de parámetros y ejecución INT8 en un SoC embebido, se puede integrar en cámaras industriales para detectar defectos o piezas fuera de posición sin depender de un servidor.
- Vigilancia perimetral en dispositivos de borde: la ventana de latencia baja (12,98 ms en un solo núcleo) permite analizar vídeo localmente y enviar solo eventos, reduciendo ancho de banda.
- Robótica móvil y logística interna: detección de obstáculos y palés sobre hardware de bajo consumo, aprovechando el particionado NPU/CPU de ONNX Runtime para integrarse en stacks existentes.
- Prototipado rápido sobre R-Car X5H: al distribuirse como ONNX FP32 estándar, se puede validar el modelo en PC con ONNX Runtime antes de compilar para la NPU, acortando el ciclo de desarrollo.
- Detección genérica de las 80 clases COCO como componente base en pipelines de analítica de vídeo, con la ventaja de una licencia Apache 2.0 sin restricciones de uso comercial.
- Benchmarking de la toolchain MWMX: sirve como carga de referencia para medir el rendimiento de la NPX6 y comparar configuraciones de 1 y 12 núcleos.

## Benchmarks y rendimiento
Datos publicados en la model card, medidos sobre R-Car X5H con batch size 1 y precisión INT8 (auto-cast). La resolución de entrada figura como TBD.

| Runtime | Precision | Configuracion | Latencia (ms) | Throughput (fps) |
|---|---|---|---|---|
| MWMX Runtime | INT8 (auto) | X5H, 1 NPU, 1 nucleo, 850 MHz | 12,984 | no disponible |
| MWMX Runtime | INT8 (auto) | X5H, 1 NPU, 12 nucleos, 850 MHz | 6,250 | no disponible |
| ONNX Runtime + Renesas EP | INT8 (auto) | X5H, 1 NPU, 1 nucleo | 43,067 | 23,2 |
| ONNX Runtime + Renesas EP | INT8 (auto) | X5H, 1 NPU, 12 nucleos | 31,657 | 31,6 |

En la ruta de ONNX Runtime, el tiempo de inferencia puro en NPU es de 25,689 ms (1 núcleo) y 12,363 ms (12 núcleos), con un 59,6 % y un 39,0 % del tiempo total atribuido a la NPU respectivamente; el resto corresponde a CPU y sobrecarga. El paquete portable con solo NPU reporta 20,9285 ms (1 núcleo) y 4,06557 ms (12 núcleos).

| Runtime / precision | Resultado |
|---|---|
| CPU EP, FP32 de referencia | mAP 0,375 |
| Renesas EP + CPU EP, INT8, v2.1.0 | mAP 0,369 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada: no aplica en el destino previsto; el modelo se ejecuta en la NPU del SoC R-Car X5H. Para pruebas en GPU, un modelo de 7,2 M de parámetros en FP32 ocupa del orden de 29 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas para validación en escritorio: cualquier GPU con soporte de ONNX Runtime; no se especifican modelos concretos en la información disponible.
- Hardware objetivo: placa Renesas R-Car X5H con NPU NPX6-48K.
- Cabe en GPU consumer: sí, para pruebas del ONNX en FP32; la ejecución optimizada requiere la NPU.
- Opciones de despliegue: runtime MWMX nativo de Renesas y ONNX Runtime con el Renesas Execution Provider v2.1.0 (MWMX 2.2 ENG4). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ver tabla de benchmarks; la card advierte que con 12 núcleos la latencia no siempre baja respecto a 1 núcleo porque los modelos pequeños están dominados por la sobrecarga del lado CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas YOLOv5-S-ONNX | 7,2 M | resolución TBD | mAP 0,369 INT8 (ORT); 6,25 ms en 12 núcleos (MWMX) | Apache 2.0 | Hugging Face, orientado a R-Car X5H |
| Renesas YOLOv5-M-ONNX | no disponible | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face, mismo autor |
| Renesas YOLOv5-L-ONNX | no disponible | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face, mismo autor |
| Ultralytics YOLOv5 (upstream) | 7,2 M (variante S) | resolución configurable | no disponible en esta ficha | no disponible en esta ficha | Hugging Face, Ultralytics |

La model card remite a las variantes M y L publicadas por el mismo autor, pero no incluye sus especificaciones ni métricas. No se dispone de datos de benchmarks de modelos de terceros para una comparación cuantitativa.

## Limitaciones y advertencias
- La resolución de entrada, el formato del tensor, el rango de píxeles y el preprocesado figuran como TBD en la model card, lo que impide reproducir la inferencia sin consultar la toolchain de Renesas.
- Las salidas requieren decodificación de anchor boxes y NMS; el repositorio no incluye código de postprocesado.
- La precisión del modelo en este repositorio no se ha medido ni publicado de forma independiente; el mAP 0,369 corresponde a la ruta ONNX Runtime con INT8 y puede variar con la compilación MWMX.
- El modelo está entrenado sobre COCO y hereda sus sesgos de clase y de representación; el rendimiento en dominios alejados de COCO (industria, imágenes térmicas, etc.) puede degradarse.
- Riesgo de falsos negativos y positivos inherente a los detectores de una etapa con umbral de confianza ajustable; requiere calibración por caso de uso.
- El destino previsto es hardware Renesas R-Car X5H con NPU NPX6; el rendimiento en otras plataformas no está caracterizado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint de origen de Ultralytics/OpenMMLab, que pueden diferir.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es inaplicable.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su funcionamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Renesas/YOLOv5-S-ONNX
- Modelo base: https://huggingface.co/Ultralytics/YOLOv5
- Configuración OpenMMLab de referencia: https://github.com/open-mmlab/mmyolo/blob/main/configs/yolov5/metafile.yml
- Renesas (sitio corporativo): https://www.renesas.com/en
- Renesas, productos: https://www.renesas.com/en/products
- Renesas, sobre la compañía: https://www.renesas.com/en/about
- Renesas Electronics en Wikipedia: https://en.wikipedia.org/wiki/Renesas_Electronics
