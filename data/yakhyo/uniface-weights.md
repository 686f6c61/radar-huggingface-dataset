# yakhyo/uniface-weights

## Resumen

UniFace weights es un repositorio espejo de pesos preentrenados en formato ONNX para la librería UniFace, un conjunto de herramientas de visión por computador centrado en el análisis facial. Lo mantiene el desarrollador yakhyo y agrupa 70 ficheros de modelos que cubren tareas como detección de rostros, reconocimiento facial, landmarks faciales, segmentación de piel y rasgos, estimación de mirada, estimación de pose de cabeza y detección de ataques de presentación (anti-spoofing).

No es un modelo generativo ni un LLM: es una colección de redes convolucionales y arquitecturas ligeras especializadas, cada una procedente de un proyecto upstream distinto (RetinaFace, SCRFD, ArcFace, AdaFace, EdgeFace, PIPNet, MODNet, MiniFASNet, MobileGaze, entre otros). El repositorio actúa como respaldo de descarga para la librería UniFace, que primero intenta bajar los pesos desde GitHub Releases y recurre a Hugging Face cuando GitHub no está accesible, verificando la integridad con SHA256.

Su relevancia radica en que centraliza en un único lugar un ecosistema fragmentado de modelos faciales en ONNX, con trazabilidad de licencias por fichero. Esa trazabilidad es crítica porque las licencias son heterogéneas: algunas permiten uso comercial (MIT, Apache-2.0, BSD-3-Clause) y otras están restringidas a investigación no comercial (InsightFace, SCRFD, SegFormer sobre CelebAMask-HQ). El repositorio ocupa 4,2 GB y no requiere token de Hugging Face para su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de CNN y arquitecturas ligeras especializadas por tarea (RetinaFace, SCRFD, ArcFace, AdaFace, EdgeFace, HyperFace, AuraFace, PIPNet, BiSeNet, SegFormer, MODNet, MiniFASNet, eDifFIQA, MobileGaze, 6DRepNet-style) |
| Parametros totales | No disponible (70 ficheros independientes; el tamaño varía por modelo, desde variantes MobileNet/EdgeFace XXS hasta ResNet-101) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (procesamiento de imagen) |
| Licencia | Mixta por modelo (`mixed-per-model`); incluye MIT, Apache-2.0, BSD-3-Clause y licencias solo para investigación no comercial |
| Formato de pesos | ONNX (70 ficheros, principalmente ONNX) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura única, sino que reúne pesos de múltiples familias de modelos de visión. Para detección de rostros incluye RetinaFace (variantes MobileNet 0.25/0.5, MobileNet v1/v2, ResNet-18/34/50), CenterFace, BlazeFace y SCRFD (500M, 2.5G y 10G con keypoints). Para reconocimiento facial incluye ArcFace (MobileNet y ResNet), AdaFace (IR-18, IR-50, IR-101), HyperFace IR-50, AuraFace R100 y EdgeFace (XXS, XS, S, Base). Para landmarks faciales incorpora PIPNet (ResNet-18 sobre WFLW-98 y 300W/CelebA-68), Face Mesh y Face Landmarker de MediaPipe, y landmarks de 106 puntos de InsightFace.

El resto de tareas se cubre con FaceAttribNet (atributos faciales, de Qualcomm AI Hub Models), segmentación facial con BiSeNet (ResNet-18/34) y SegFormer sobre CelebAMask-HQ, matting con MODNet (variantes photographic y webcam), anti-spoofing con MiniFASNet (v1se y v2), evaluación de calidad de imagen facial con eDifFIQA (T/S/M/L), estimación de mirada con MobileGaze (ResNet-18/34/50, MobileNetV2, MobileOne-S0) y estimación de pose de cabeza con modelos estilo 6DRepNet (ResNet-18/34/50, MobileNetV2, MobileNetV3 small/large).

No se dispone de información sobre los datasets de entrenamiento concretos, el número de tokens o muestras, ni sobre procesos de ajuste fino o alineación. La model card solo menciona que SCRFD se entrenó sobre WIDER FACE y que la segmentación SegFormer se entrenó sobre CelebAMask-HQ, ambos datasets restringidos a investigación no comercial. Los ficheros se nombran según la clave interna de UniFace y no según el nombre original del asset, porque cinco basenames (`mobilenetv2.onnx`, `mobilenetv3_small.onnx`, `mobilenetv3_large.onnx`, `resnet18.onnx`, `resnet34.onnx`) aparecen en dos repositorios fuente distintos con pesos diferentes.

## Capacidades

- Detección de rostros en imagen, con variantes que incluyen keypoints faciales (SCRFD con `kps`, RetinaFace, CenterFace, BlazeFace).
- Reconocimiento e identificación facial mediante embeddings (ArcFace, AdaFace, EdgeFace, HyperFace, AuraFace).
- Extracción de landmarks faciales: 68 puntos (PIPNet sobre 300W/CelebA), 98 puntos (PIPNet sobre WFLW) y 106 puntos (InsightFace), además de Face Mesh y Face Landmarker de MediaPipe.
- Segmentación facial: parsing de regiones (piel, ojos, cejas, labios, pelo, etc.) con BiSeNet y SegFormer; matting de primer plano con MODNet.
- Estimación de mirada (gaze estimation) con MobileGaze.
- Estimación de pose de cabeza (pitch, yaw, roll) con modelos estilo 6DRepNet.
- Anti-spoofing / detección de ataques de presentación con MiniFASNet.
- Evaluación de calidad de imagen facial (FIQA) con eDifFIQA.
- Clasificación de atributos faciales (edad, género) con FaceAttribNet y el modelo `age_gender` de InsightFace.
- Distribución en ONNX, lo que permite inferencia en CPU, GPU y aceleradores compatibles con ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje; no es un modelo conversacional.

## Casos de uso

- Control de acceso y verificación de identidad: combinando un detector (SCRFD o RetinaFace) con un modelo de reconocimiento (ArcFace, AdaFace o EdgeFace) se obtiene un pipeline de verificación 1:1 o identificación 1:N. La disponibilidad de variantes ligeras (EdgeFace XXS, MobileNet) permite despliegue en dispositivos de borde.
- Análisis de atención y comportamiento en aplicaciones de conducción o UX: los modelos MobileGaze y 6DRepNet permiten estimar hacia dónde mira el usuario y la orientación de su cabeza en tiempo real, útil para sistemas de monitorización de fatiga o estudios de atención.
- Detección de fraude en procesos de onboarding KYC: MiniFASNet permite detectar ataques de presentación (fotos impresas, pantallas, máscaras) antes de ejecutar el reconocimiento facial, reduciendo el riesgo de suplantación.
- Edición y retoque de imagen o vídeo: MODNet (matting) y BiSeNet (parsing) permiten separar el rostro del fondo y segmentar regiones faciales para aplicar efectos, filtros o reemplazos de fondo en aplicaciones de fotografía.
- Anonimización y privacidad en vídeo: el detector de rostros y el parsing permiten localizar y desenfocar o pixelar caras y regiones identificativas en grabaciones, cumpliendo requisitos de privacidad.
- Evaluación de calidad de imagen en pipelines de captura: eDifFIQA permite puntuar la calidad de una imagen facial antes de aceptarla en un sistema de registro o verificación, descartando capturas borrosas o mal iluminadas.
- Investigación en visión por computador: el repositorio sirve como banco de pesos ONNX listos para usar en experimentos de detección, reconocimiento, landmarks y análisis facial, con la ventaja de estar verificado por SHA256 y disponible como respaldo de GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, latencia ni comparativas numéricas para ninguno de los 70 modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Al tratarse de modelos ONNX independientes, el consumo depende del modelo concreto: las variantes MobileNet/EdgeFace XXS pueden ejecutarse en CPU con poca memoria, mientras que las variantes ResNet-101 (AdaFace, ArcFace, AuraFace R100) requieren más recursos.
- GPU recomendadas: no se especifican. Los modelos ONNX son compatibles con ONNX Runtime en CPU y GPU; las variantes ligeras están pensadas para dispositivos de borde y las variantes ResNet-50/101 para GPU de escritorio o servidor.
- Cabe en GPU de consumo: sí, las variantes ligeras (MobileNet, EdgeFace XXS/XS, MiniFASNet, MODNet) caben sin problema en GPU de consumo e incluso en CPU; las variantes ResNet-50/101 requieren más memoria pero siguen siendo manejables en GPU de consumo modernas.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), integración directa a través de la librería UniFace, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo / colección | Tipo | Tareas cubiertas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniFace weights (este repo) | Colección de 70 modelos ONNX | Detección, reconocimiento, landmarks, parsing, matting, gaze, head pose, anti-spoofing, FIQA, atributos | ONNX | Mixta por modelo (MIT, Apache-2.0, BSD-3-Clause, solo investigación) | Hugging Face (espejo) y GitHub Releases |
| InsightFace model zoo | Colección de modelos | Detección, reconocimiento, landmarks, atributos | ONNX y otros | Código MIT, pesos solo investigación no comercial | GitHub y descarga automática |
| MediaPipe Face (Google) | Colección de soluciones | Detección, Face Mesh, Face Landmarker | TFLite / ONNX (vía conversión) | Apache-2.0 | Google AI Edge |
| DeepFace (librería) | Framework que envuelve múltiples modelos | Detección, reconocimiento, atributos, emoción | Varios backends | MIT (librería); licencias variables por modelo | GitHub / PyPI |

La ventaja diferencial de UniFace weights frente a InsightFace es la trazabilidad explícita de licencias por fichero y la mezcla de familias bajo una misma interfaz. Frente a MediaPipe, cubre más tareas (anti-spoofing, gaze, FIQA) pero no ofrece la misma integración móvil de primera parte. Frente a DeepFace, no es un framework de alto nivel sino un repositorio de pesos para una librería concreta.

## Limitaciones y advertencias

- Licencias heterogéneas: la librería UniFace es MIT, pero los pesos no. Cuatro modelos de InsightFace (`arcface_mnet`, `arcface_resnet`, `age_gender`, `2d_106`) y tres de SCRFD (`scrfd_500m_kps`, `scrfd_2.5g_kps`, `scrfd_10g_kps`) están restringidos a investigación no comercial. La segmentación SegFormer sobre CelebAMask-HQ también está restringida a investigación no comercial. Revisar la tabla de licencias antes de usar cualquier peso en un producto.
- No es un modelo generativo ni de lenguaje: no tiene capacidades de razonamiento, tool calling ni conversación. No debe evaluarse con benchmarks de LLM.
- Riesgo de sesgo: los modelos de reconocimiento y atributos faciales pueden presentar sesgos demográficos según los datasets de entrenamiento (no documentados en la model card). Especial precaución con `age_gender` y modelos de reconocimiento en aplicaciones de decisión automatizada.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de falsos positivos y falsos negativos en detección, reconocimiento y anti-spoofing, especialmente con condiciones de iluminación, oclusión o baja resolución.
- Dependencia de la librería UniFace: los ficheros se nombran por la clave interna de UniFace, no por el nombre original del asset. Usarlos fuera de la librería requiere mapear manualmente los nombres.
- Repositorio espejo: la fuente primaria es GitHub Releases; este repositorio es un respaldo. La versión de los pesos puede quedar desincronizada si el upstream se actualiza sin actualizar el espejo.
- Sin datos de rendimiento: no hay benchmarks publicados, por lo que la selección entre variantes debe hacerse por pruebas propias.
- Restricciones de uso comercial: además de las licencias no comerciales, el uso de reconocimiento facial en espacios públicos o en decisiones automatizadas está sujeto a regulación (RGPD, AI Act) que debe evaluarse independientemente de la licencia del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yakhyo/uniface-weights
- Librería UniFace: https://github.com/yakhyo/uniface
- RetinaFace PyTorch: https://github.com/yakhyo/retinaface-pytorch
- CenterFace: https://github.com/Star-Clouds/CenterFace
- MediaPipe Face Mesh ONNX: https://github.com/yakhyo/mediapipe-face-mesh-onnx
- AdaFace: https://github.com/mk-minchul/AdaFace
- HyperFace ONNX: https://github.com/yakhyo/hyperface-onnx
- AuraFace ONNX: https://github.com/yakhyo/auraface-onnx
- EdgeFace: https://github.com/otroshi/edgeface
- PIPNet: https://github.com/jhb86253817/PIPNet
- Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Face Parsing: https://github.com/yakhyo/face-parsing
- MODNet: https://github.com/ZHKKKe/MODNet
- Silent-Face-Anti-Spoofing: https://github.com/minivision-ai/Silent-Face-Anti-Spoofing
- eDifFIQA: https://github.com/LSIbabnikz/eDifFIQA
- Gaze Estimation: https://github.com/yakhyo/gaze-estimation
- Head Pose Estimation: https://github.com/yakhyo/head-pose-estimation
- InsightFace: https://github.com/deepinsight/insightface
- SCRFD PyTorch: https://github.com/yakhyo/scrfd-pytorch
- WIDER FACE: http://shuoyang1213.me/WIDERFACE/
- CelebAMask-HQ: https://github.com/switchablenorms/CelebAMask-HQ
