# xnorpx/keeppeek-models

## Resumen

KeepPeek Models es un repositorio de artefactos de deteccion de objetos y vision por computador ya convertidos a multiples formatos de despliegue en dispositivo (Core ML, LiteRT/TFLite, ONNX, OpenVINO y NCNN), mantenido por el usuario xnorpx bajo licencia Apache-2.0. No es un modelo unico ni un modelo de lenguaje: agrupa decenas de detectores y modelos auxiliares derivados de checkpoints upstream permisivos (Apache-2.0, BSD-3-Clause y MIT) y los empaqueta con compresion gzip para que el SDK cliente KeepPeek verifique su digest SHA-256 contra un `manifest.json` y los descomprima en tiempo de ejecucion.

El catalogo cubre dos familias principales: detectores COCO-80 (SSDLite MobileNetV3, NanoDet-Plus, RTMDet-Tiny/S, YOLOX-Tiny/S, RT-DETRv4-S, D-FINE-S, RF-DETR-Nano/Small) y detectores de vigilancia Scrypted basados en YOLOv9 (variantes T/S/M/C, segmentacion, rostro y versiones cuantizadas INT8/FP16), ademas de encoders CLIP, detector de texto CRAFT, embeddings faciales Inception-ResNet-v1 y OCR VGG.

Su relevancia actual radica en que resuelve el problema de llevar deteccion de objetos a produccion multiplataforma sin recompilar modelos: un mismo ID logico esta disponible como `.mlmodelc.tar.gz` para Apple, `.tflite.gz` para Android, `.onnx.gz` para Windows/ONNX Runtime, `.openvino.tar.gz` para Intel y `.ncnn.tar.gz` para NCNN, con tamanos que van de 1,6 MB a 198 MB segun modelo y formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia heterogenea de detectores de objetos (SSDLite, NanoDet-Plus, RTMDet, YOLOX, RT-DETR, D-FINE, RF-DETR, YOLOv9) y modelos auxiliares (CLIP, CRAFT, Inception-ResNet-v1, VGG OCR) |
| Parametros totales | no disponible (no se publican recuentos de parametros; solo tamanos de artefacto) |
| Parametros activos | no disponible (no aplica, no son modelos MoE) |
| Longitud de contexto | no disponible (modelos de vision; resolucion de entrada de 320px, 384px, 512px o 640px segun modelo) |
| Tipos de cuantizacion | FP32, FP16 e INT8 (variantes OpenVINO INT8 y LiteRT FP32/FP16/INT8/integer-quant) |
| Idiomas soportados | no disponible (modelos de vision; el OCR VGG es especifico para ingles, "vgg-english-g2") |
| Licencia | Apache-2.0 (repositorio); modelos individuales bajo Apache-2.0, BSD-3-Clause o MIT segun upstream |
| Formato de pesos | `.mlmodelc.tar.gz` (Core ML), `.tflite.gz` (LiteRT), `.onnx.gz` (ONNX), `.openvino.tar.gz` (OpenVINO IR), `.ncnn.tar.gz` (NCNN) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: actua como capa de conversion y empaquetado de checkpoints upstream de codigo abierto. Cada artefacto se comprime con gzip y se acompania de un digest SHA-256 en `manifest.json` que el SDK KeepPeek valida antes de descomprimir en runtime. Los detectores COCO-80 provienen de arquitecturas conocidas: SSDLite con backbone MobileNetV3-Large (320px), NanoDet-Plus-M (320px), RTMDet-Tiny y RTMDet-S (640px), YOLOX-Tiny y YOLOX-S (640px), RT-DETRv4-S y D-FINE-S (640px), y RF-DETR-Nano (384px) y RF-DETR-Small (512px).

Los detectores de vigilancia Scrypted se importaron desde `scrypted/plugin-models` en el commit fijado `f31402b7d1dfdee370d92989b8c6d170b80a92f7` bajo licencia MIT. Incluyen variantes YOLOv9-T/S/M/C con activacion ReLU a 320px, versiones "cropped", "face" y de segmentacion ("seg"), ademas de variantes cuantizadas INT8 para OpenVINO y LiteRT (FP32, FP16, INT8 e integer-quant). Los modelos auxiliares incluyen encoder de texto CLIP (dinamico, 111,5 MB en Core ML), encoder de vision CLIP (155,1 MB), detector de texto CRAFT (36,5 MB), embeddings faciales Inception-ResNet-v1 (41,4 MB) y OCR VGG English G2 (10,4 MB).

No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de ajuste (RLHF/DPO no aplican a modelos de vision de este tipo). La innovacion tecnica destacable es la estandarizacion multiplataforma con verificacion de integridad criptografica y compresion uniforme.

## Capacidades

- Deteccion de objetos en las 80 clases de COCO con modelos de 320px a 640px de resolucion de entrada.
- Deteccion especializada para vigilancia: variantes YOLOv9 con activacion ReLU optimizadas para escenarios de camaras.
- Segmentacion de instancias (variantes `yolov9t-seg-relu` y `yolov9c-seg`).
- Deteccion de rostros (variante `scrypted-yolov9t-relu-face`) y embeddings faciales con Inception-ResNet-v1.
- Deteccion de texto en imagen con CRAFT y reconocimiento OCR en ingles con VGG English G2.
- Codificacion de texto e imagen con CLIP (encoder de texto y encoder de vision, entrada dinamica).
- Ejecucion en dispositivo en Apple (Core ML), Android (LiteRT/TFLite), Windows (ONNX Runtime), Intel (OpenVINO) y NCNN.
- Cuantizacion INT8 disponible para despliegue con menor huella de memoria y aceleracion en hardware compatible.
- Verificacion de integridad SHA-256 mediante `manifest.json` en el SDK cliente.
- No soporta generacion de texto, razonamiento, tool calling ni agentes: son modelos discriminativos de vision.

## Casos de uso

- Deteccion de objetos en aplicaciones moviles iOS: usar los bundles `.mlmodelc.tar.gz` con Core ML para inferencia local en iPhone/iPad sin conexion, con modelos desde 2,1 MB (NanoDet-Plus) hasta 101 MB (RF-DETR-Small).
- Deteccion en Android con LiteRT: desplegar `.tflite.gz` en dispositivos Android, incluyendo variantes FP16 e INT8 que reducen el tamano a la mitad o menos (por ejemplo, `scrypted-yolov9s-relu-sep-320` pasa de 24,0 MB en FP32 a 4,8 MB en INT8).
- Vigilancia y videovigilancia en camaras IP: los detectores Scrypted YOLOv9 a 320px estan optimizados para flujos de video de camaras, con variantes de rostro y segmentacion para analitica de escenas.
- Procesamiento en servidor Windows con ONNX Runtime: usar los grafos `.onnx.gz` para pipelines de vision en produccion con ONNX Runtime, aprovechando la compatibilidad con GPU y CPU.
- Despliegue en Intel con OpenVINO: las variantes INT8 (por ejemplo, `scrypted-yolov9c-relu-int8` de 19,8 MB) permiten inferencia acelerada en CPU Intel y dispositivos edge con OpenVINO.
- OCR de documentos y carteles en ingles: combinar CRAFT para localizar texto y VGG English G2 para reconocerlo, con artefactos de 36,5 MB y 10,4 MB respectivamente.
- Busqueda multimodal y clasificacion cero-shot: usar los encoders CLIP (texto y vision) para generar embeddings y comparar imagenes con descripciones textuales.
- Reconocimiento facial en edge: Inception-ResNet-v1 (41,4 MB) genera embeddings faciales para verificacion de identidad en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima segun el modelo: los detectores COCO-80 indican requisitos de 2 GB+ (SSDLite MobileNetV3 320), 4 GB+ (NanoDet-Plus, RTMDet-Tiny, YOLOX-Tiny, RT-DETRv4-S), 6 GB+ (RTMDet-S, YOLOX-S, D-FINE-S, RF-DETR-Nano) y 8 GB+ (RF-DETR-Small).
- GPU recomendadas: no se especifican GPU concretas; al ser modelos pequenos (1,6 MB a 198 MB), caben en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU.
- Cabe en GPU consumer: si, todos los artefactos son lo suficientemente pequenos para GPUs consumer e incluso para ejecucion en CPU.
- Opciones de despliegue: Core ML (Apple), LiteRT/TFLite (Android), ONNX Runtime (Windows), OpenVINO (Intel), NCNN (multiplataforma), con el SDK cliente KeepPeek para verificacion y descompresion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Tamano tipico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeepPeek Models (este repo) | Coleccion de detectores convertidos | 320-640px | 1,6-198 MB | Apache-2.0 / BSD-3-Clause / MIT | Hugging Face, 5 formatos |
| Ultralytics YOLOv8/v11 | Detector unico | 320-640px | 3-50 MB | AGPL-3.0 (o comercial) | PyTorch, ONNX, TFLite |
| YOLOv9 (original) | Detector | 320-640px | 3-80 MB | GPL-3.0 | PyTorch |
| RF-DETR (original) | Detector transformer | 384-512px | 95-104 MB | Apache-2.0 | PyTorch |

La ventaja diferencial de KeepPeek es la disponibilidad simultanea en cinco formatos de despliegue con verificacion de integridad, frente a los repositorios upstream que suelen ofrecer solo PyTorch o un formato de exportacion. La desventaja es que no incluye pesos PyTorch originales ni scripts de entrenamiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni agentes.
- Las clases detectadas se limitan a las 80 de COCO en los detectores COCO-80; no hay clases personalizadas.
- El OCR VGG English G2 solo reconoce texto en ingles.
- Los detectores a 320px tienen menor precision que los de 640px; la eleccion de resolucion implica un compromiso entre velocidad y exactitud.
- La licencia Apache-2.0 del repositorio no anula las licencias upstream de cada modelo individual (Apache-2.0, BSD-3-Clause o MIT); es necesario verificar la licencia de cada artefacto antes de uso comercial.
- Los modelos de vigilancia Scrypted provienen de un commit fijado de `scrypted/plugin-models`; actualizaciones upstream no se reflejan automaticamente.
- Riesgo de sesgo y alucinacion en deteccion: como cualquier detector, puede producir falsos positivos y falsos negativos, especialmente en condiciones de baja iluminacion u oclusion.
- No se publican metricas de precision (mAP) ni benchmarks en la informacion disponible, lo que dificulta evaluar el rendimiento real frente a alternativas.
- El repo ocupa 4,5 GB por la multiplicidad de formatos; el despliegue debe seleccionar solo los artefactos necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xnorpx/keeppeek-models
- Repositorio Scrypted plugin-models (upstream): https://huggingface.co/scrypted/plugin-models
