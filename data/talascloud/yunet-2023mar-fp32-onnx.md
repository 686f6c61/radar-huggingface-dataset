# TalasCloud/YuNet-2023mar-FP32-ONNX

## Resumen

YuNet 2023mar FP32 ONNX es un detector de caras ligero, publicado originalmente en OpenCV Zoo y redistribuido en Hugging Face por el usuario TalasCloud como un único fichero ONNX en precisión FP32 sin modificar. No es un modelo de lenguaje ni un transformer generativo: es una red convolucional compacta especializada en detección facial que devuelve cajas delimitadoras y cinco puntos clave (ojos, nariz y comisuras de la boca) por cada rostro detectado.

Su relevancia práctica radica en el tamaño: el fichero pesa 232.589 bytes (unos 233 kB), lo que permite ejecutarlo en CPU sin aceleración dedicada y en GPUs de gama antigua. La model card lo orienta explícitamente a un sistema Windows con AMD Radeon RX 580 2048SP (Polaris, 8 GB) e Intel Xeon E5-2696 v3 (Haswell, AVX2), y a su uso a través de la API `cv2.FaceDetectorYN` de OpenCV.

Este repositorio concreto es una copia byte a byte del ONNX original de OpenCV Zoo, con licencia MIT y un SHA-256 documentado para verificación de integridad. No incluye información sobre el proceso de entrenamiento, los datos utilizados ni métricas de evaluación; para esos detalles hay que remitirse al repositorio upstream de OpenCV Zoo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional ligera para deteccion facial (familia YuNet, OpenCV Zoo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | FP32 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`face_detection_yunet_2023mar.onnx`, 232.589 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Por la denominacion y el origen (OpenCV Zoo, modelo `face_detection_yunet_2023mar`), se trata de YuNet, un detector de caras convolutional de proposito especifico disenado para inferencia en tiempo real en hardware modesto. La salida combina clasificacion de rostro, regresion de cajas y regresion de cinco landmarks faciales, consumida por la API `FaceDetectorYN` de OpenCV.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (no aplica a un detector) ni innovaciones tecnicas especificas mas alla de su caracter ligero. El fichero redistribuido conserva los pesos originales byte a byte en FP32, sin cuantizacion ni reentrenamiento.

## Capacidades

- Deteccion de caras en imagenes y fotogramas de video, devolviendo cajas delimitadoras por rostro.
- Prediccion de cinco puntos clave faciales (ojos, nariz y comisuras de la boca) por cada deteccion.
- Inferencia en CPU sin GPU dedicada, gracias a su tamano de ~233 kB.
- Integracion directa con OpenCV mediante `cv2.FaceDetectorYN`.
- Ejecucion en GPUs de gama antigua (la model card cita AMD Radeon RX 580 2048SP).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Moderacion de contenido en pipelines de medios: detectar y localizar rostros en fotogramas antes de aplicar desenfoque o censura, aprovechando el bajo coste computacional por frame.
- Preprocesado para reconocimiento facial: usar las cajas y los cinco landmarks como entrada de un modelo posterior de embeddings faciales o de alineacion.
- Analitica de audiencia en video: contar rostros por fotograma en grabaciones o streams para estimar aforo o presencia, ejecutandolo en CPU junto al pipeline de decodificacion.
- Automatizacion de recorte y encuadre: generar recortes centrados en el rostro para avatares o miniaturas a partir de los landmarks devueltos.
- Sistemas de videovigilancia de bajo consumo: desplegar en equipos sin GPU (por ejemplo, el Xeon E5-2696 v3 citado) donde un detector mas pesado no seria viable.
- Filtros y efectos en tiempo real: localizar rostros en aplicaciones de camara para aplicar mascaras o seguimiento, con latencia baja en hardware modesto.
- Verificacion de integridad en despliegues: comprobar el SHA-256 del fichero antes de cargarlo en produccion para garantizar que los pesos no han sido alterados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente despreciable; el fichero ONNX ocupa ~233 kB y la red es de baja complejidad, por lo que cabe en cualquier GPU con unos pocos cientos de MB libres.
- GPU recomendadas: la model card cita AMD Radeon RX 580 2048SP (Polaris, 8 GB); cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutara sobradamente, aunque el modelo no aprovecha esa potencia.
- CPU: funciona en CPU sin aceleracion; el sistema de referencia es un Intel Xeon E5-2696 v3 (Haswell, AVX2).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: OpenCV (`cv2.FaceDetectorYN`), ONNX Runtime, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Landmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuNet 2023mar FP32 ONNX (este repo) | Detector facial CNN | ~233 kB | 5 puntos | MIT | Hugging Face / OpenCV Zoo |
| Otros detectores de OpenCV Zoo | Detector facial CNN | no disponible | no disponible | no disponible | OpenCV Zoo |
| Detectores faciales basados en MTCNN | Detector facial CNN | no disponible | 5 puntos | no disponible | Multiples repositorios |
| Detectores faciales basados en RetinaFace | Detector facial CNN | no disponible | 5 puntos | no disponible | Multiples repositorios |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con MTCNN o RetinaFace.

## Limitaciones y advertencias

- Es un detector de caras, no un modelo generativo: no admite prompts, texto, tool calling ni razonamiento.
- No se documentan sesgos demograficos, de iluminacion o de pose; los detectores faciales suelen degradarse en rostros pequenos, ocluidos o con angulos extremos.
- No hay metricas publicadas en este repositorio (precision, recall, mAP) que permitan validar su comportamiento en dominios concretos.
- El repositorio no incluye informacion sobre el dataset de entrenamiento ni sobre posibles sesgos de representacion.
- La licencia MIT permite uso comercial, pero el usuario debe verificar la procedencia y las condiciones del modelo original en OpenCV Zoo.
- El repositorio tiene 0 descargas y 0 likes: es una redistribucion reciente sin validacion comunitaria.
- No se ofrecen versiones cuantizadas (INT8, FP16) en este repo; solo FP32.
- El uso de deteccion facial puede estar sujeto a normativa de proteccion de datos (RGPD) en funcion del contexto de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/TalasCloud/YuNet-2023mar-FP32-ONNX
- Modelo original en OpenCV Zoo: https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- Runtime de medios del autor: https://github.com/aktalascloud/koboldcpp-media-pipeline/releases/tag/v2026.11.17-r5
