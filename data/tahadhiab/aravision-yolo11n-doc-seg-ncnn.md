# tahadhiab/aravision-yolo11n-doc-seg-ncnn

## Resumen

AraVision YOLO11n Document Segmentation (NCNN FP16) v1.1.0 es un modelo de segmentacion de instancias de un solo clase (`0: document`) derivado de Ultralytics YOLO11n-seg y exportado al formato ncnn en precision FP16 para ejecucion en dispositivos. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab dentro del proyecto AraVision AI, orientado a escaneo de documentos en tiempo real en Android y dispositivos de borde.

El modelo recibe una imagen RGB normalizada con letterbox a 320x320 y devuelve cajas de deteccion, puntuaciones de confianza, coeficientes de mascara y prototipos de mascara de segmentacion, resolviendo el problema de localizar y recortar la pagina del documento en capturas de camara. La version v1.1.0 corrige el problema de cajas delimitadoras holgadas en la transicion simulacion-real que presentaba la v1.0.0, mediante un ajuste de 60 epocas sobre un split de imagenes reales (1.800 de entrenamiento, 360 de validacion y 240 de test).

Su relevancia practica reside en la huella: el binario de pesos ocupa 5.741.616 bytes, lo que permite inferencia en movil con backend Vulkan sin depender de la nube, con metricas reportadas de mAP50-M de 0,9901 y Mean Quad IoU de 0,9654 en el conjunto de test real. El repositorio ocupa 0,6 GB en total y el modelo se publica bajo licencia AGPL-3.0, en linea con el upstream de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (segmentacion de instancias, familia YOLO11 nano) |
| Parametros totales | no disponible (pesos exportados de 5.741.616 bytes en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 320x320 RGB) |
| Tipos de cuantizacion | FP16 (ncnn); exportacion ONNX tambien mencionada en los tags |
| Idiomas soportados | ar, en |
| Licencia | AGPL-3.0 |
| Formato de pesos | ncnn (`yolo11n_doc_seg.bin`, `yolo11n_doc_seg.param`); ONNX referenciado en tags |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO11n-seg, una red de deteccion y segmentacion de instancias de un solo estadio con cabeza de segmentacion basada en prototipos. La exportacion a ncnn define un contrato de tensores fijo: `in0` con forma 320x320 RGB normalizada y letterbox; `out0` con forma [37, 2100] que agrupa cajas, confianza y coeficientes de mascara; y `out1` con forma [32, 80, 80] que contiene los prototipos de mascara. El modelo es de una unica clase, `document`.

El entrenamiento utiliza tres fuentes de datos: `aginjoseph/document-segmentation-dataset`, `shregar/doc-midv500-id` (documentos de identidad MIDV-500) y `tahadhiab/aravision-harddoc-synth-2.4k`, un conjunto sintetico de documentos dificiles. La v1.1.0 se ajusto durante 60 epocas sobre un split de imagenes reales de 1.800 imagenes de entrenamiento, 360 de validacion y 240 de test, con el objetivo de reducir el desajuste entre simulacion y realidad. No se indica en la informacion disponible si se emplearon tecnicas de RLHF, DPO ni aumentos de datos especificos, ni el numero de tokens o imagenes totales vistas durante el preentrenamiento de la base.

## Capacidades

- Segmentacion de instancias de documentos: devuelve mascara, cajas y confianza para la clase `document`.
- Deteccion de contorno de pagina orientada a escaneo movil, con metrica de calidad geometrica Mean Quad IoU de 0,9654 en test real.
- Inferencia en dispositivo mediante ncnn, con soporte de backend Vulkan en Android.
- Flujo de entrada preparado para capturas de camara: normalizacion y letterbox a 320x320 RGB.
- Exportacion y ejecucion en entornos de borde con pesos de ~5,7 MB en FP16.
- Capacidades multilingues limitadas a los idiomas declarados (ar, en) en el contexto del conjunto de datos; no es un modelo de lenguaje.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Escaneo de documentos en Android: la app captura un fotograma, ejecuta el modelo con ncnn y Vulkan, obtiene la mascara del documento y aplica una transformacion de perspectiva para generar un PDF o imagen recortada; la huella de 5,7 MB y la entrada de 320x320 permiten tiempo real en movil.
- Digitalizacion de documentos de identidad: el entrenamiento incluye MIDV-500, por lo que el modelo es adecuado para localizar tarjetas de identidad y pasaportes antes de un OCR posterior.
- Preprocesado en pipelines de OCR: usar la mascara para eliminar fondo, enderezar la pagina y recortar la region de interes antes de pasar la imagen a un motor OCR, reduciendo errores de reconocimiento por perspectiva.
- Escaneo de documentos en entornos con iluminacion adversa o fondos complejos: el ajuste sobre `aravision-harddoc-synth-2.4k` y sobre imagenes reales apunta a robustez en condiciones dificiles de captura.
- Aplicaciones de realidad aumentada: superponer guias o resaltados sobre el documento detectado en tiempo real, aprovechando la salida de mascara y la inferencia en el dispositivo sin latencia de red.
- Procesamiento offline y privacidad por diseno: la inferencia local evita enviar imagenes de documentos sensibles a servidores, relevante en entornos con requisitos de confidencialidad.
- Integracion en flotas de dispositivos de borde: el formato ncnn y los checksums publicados permiten distribuir y verificar los artefactos mediante un registro de ModelOps OTA.

## Benchmarks y rendimiento

Los resultados provienen del archivo `metrics.json` publicado en la model card.

| Split | mAP50-M | mAP50-95-M | mAP50-B | mAP50-95-B | Mean Quad IoU |
|---|---:|---:|---:|---:|---:|
| Mixed Val (n=360) | 0,9999 | 0,9788 | 0,9999 | 0,9841 | no disponible |
| Real Test (n=240) | 0,9901 | 0,9793 | no disponible | no disponible | 0,9654 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos en tablas independientes.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16 para los pesos (5,7 MB); la memoria real dependera del tamaño del buffer de entrada (320x320 RGB) y de los tensores intermedios de la red nano.
- GPU recomendadas: no disponibles de forma especifica en la documentacion; el modelo esta orientado a GPU integradas y moviles con Vulkan en Android.
- Cabe en GPU de consumo: si, con margen amplio, al tratarse de una red YOLO11 nano con pesos de 5,7 MB; no se detallan modelos concretos de RTX.
- Opciones de despliegue: ncnn con backend Vulkan (Android); exportacion a ONNX mencionada en los tags; no se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraVision YOLO11n doc-seg (este) | no disponible (pesos 5,7 MB FP16) | 320x320 RGB | mAP50-M 0,9901; Mean Quad IoU 0,9654 en test real | AGPL-3.0 | Hugging Face, ncnn |
| Ultralytics YOLO11n-seg (base) | ~2,6 M (familia nano, dato de referencia no incluido en la ficha) | dinamica, configurable | no disponible en la informacion | AGPL-3.0 | GitHub Ultralytics |
| Otros modelos de segmentacion documental | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de informacion detallada del modelo base (YOLO11n-seg) y del propio modelo; no hay datos publicados de alternativas directas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de una unica clase (`document`): no segmenta otras categorias ni distingue tipos de documento.
- Sesgos potenciales derivados de los conjuntos de entrenamiento (MIDV-500, dataset de segmentacion y sintetico), sin analisis de sesgo publicado.
- Riesgo de alucinacion entendido como falsos positivos de segmentacion en imagenes sin documento o con documentos parcialmente ocluidos; no se reportan metricas de falsos positivos.
- Resolucion fija de entrada 320x320, lo que limita el detalle en documentos con texto muy pequeño; el reconocimiento de texto no es parte del modelo.
- Licencia AGPL-3.0: uso comercial posible pero con obligaciones de copyleft, incluida la publicacion del codigo fuente de la aplicacion que lo integre si se distribuye; revisar compatibilidad con el producto.
- El modelo depende del ecosistema Ultralytics y de ncnn; cambios de version en los runtimes pueden afectar la compatibilidad de los tensores `in0`, `out0`, `out1`.
- Idiomas declarados (ar, en) corresponden al contexto de los datos; el modelo no procesa lenguaje.
- Repositorio con 0 descargas y 2 likes en la fecha de consulta: ecosistema y soporte comunitario muy limitados, con riesgo de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/aravision-yolo11n-doc-seg-ncnn
- Repositorio del proyecto: https://github.com/tahadeab-ai/aravision-ai
- Registro OTA ModelOps: https://github.com/tahadeab-ai/edge-modelops-registry
- Perfil del autor: https://www.linkedin.com/in/taha-dhiab
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Dataset: https://huggingface.co/datasets/aginjoseph/document-segmentation-dataset
- Dataset: https://huggingface.co/datasets/shregar/doc-midv500-id
- Dataset: https://huggingface.co/datasets/tahadhiab/aravision-harddoc-synth-2.4k
