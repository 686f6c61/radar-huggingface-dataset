# OpenVINO/rtmpose-s-body7-256x192-fp16-ov

## Resumen

RTMPose-s body7 256x192 es un estimador de pose humana 2D top-down desarrollado originalmente por OpenMMLab dentro del proyecto MMPose. Esta ficha corresponde a la conversión a formato OpenVINO IR (Intermediate Representation) con pesos comprimidos a FP16, publicada por el perfil oficial de OpenVINO. El modelo detecta 17 puntos clave del cuerpo humano (esquema COCO) sobre un recorte de persona de entrada de 256x192 píxeles.

La arquitectura emplea SimCC (Simultaneous Coordinate Classification), que reformula la regresión de coordenadas como una clasificación 1D sobre bins en los ejes X e Y con un factor de subida de 2x, lo que produce salidas `simcc_x` de forma `[1, 17, 384]` y `simcc_y` de forma `[1, 17, 512]`. Es un modelo de tamaño "s" (small) entrenado sobre siete conjuntos de datos de keypoints corporales (body7: COCO, AI Challenger, CrowdPose, MPII, sub-JHMDB, Halpe y PoseTrack18).

Su relevancia práctica radica en que ofrece una versión lista para desplegar en runtime OpenVINO sobre CPU, GPU y NPU de Intel, con latencia baja y sin necesidad de convertir el modelo desde ONNX o PyTorch. La versión requiere OpenVINO 2026.5.0 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RTMPose con cabeza SimCC (estimador de pose 2D top-down) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1x3x256x192) |
| Tipos de cuantización | FP16 (pesos comprimidos); el formato IR permite otras precisiones en tiempo de compilación |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` + `openvino_model.bin`) |

## Arquitectura y entrenamiento

El modelo sigue el diseño RTMPose de MMPose: un backbone ligero con etapas convolucionales y un módulo CSP/SimCC para la predicción de coordenadas. En lugar de predecir mapas de calor 2D (heatmaps) o regresiones directas, SimCC clasifica cada coordenada en bins discretos a lo largo de cada eje con resolución duplicada (384 bins en X, 512 bins en Y), lo que reduce el coste computacional y mejora la precisión en comparación con heatmaps de alta resolución.

El entrenamiento se realizó sobre los siete datasets de "body7" (COCO, AI Challenger, CrowdPose, MPII, sub-JHMDB, Halpe y PoseTrack18). No se han publicado en la información disponible detalles sobre el número exacto de tokens o imágenes vistas, la composición porcentual del dataset ni si se aplicó RLHF o DPO (no aplica a modelos de visión). La conversión a OpenVINO IR se hizo desde el `end2end.onnx` oficial del paquete ONNX SDK con `ov.convert_model`, fijando la forma de entrada a `1x3x256x192` y reescribiendo una operación MatMul (`MatMul_187`) como producto transpuesto equivalente para evitar un error de compilación del plugin GPU de OpenVINO 2026.5.

## Capacidades

- Detección de 17 puntos clave del cuerpo humano (esquema COCO: nariz, ojos, orejas, hombros, codos, muñecas, caderas, rodillas y tobillos).
- Estimación de pose 2D top-down sobre recortes de persona individuales.
- Salida de coordenadas con puntuaciones de confianza por keypoint (máximo de la distribución SimCC).
- Procesamiento de imágenes RGB normalizadas con media (123.675, 116.28, 103.53) y desviación estándar (58.395, 57.12, 57.375).
- Ejecución en CPU, GPU y NPU de Intel mediante OpenVINO Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No incluye detector de personas: el pipeline requiere un detector externo (por ejemplo, RTMDet) que genere las cajas de persona.

## Casos de uso

- Análisis de ejercicio y rehabilitación: el modelo estima la postura de un paciente a partir de un recorte de cámara y permite calcular ángulos articulares (rodilla, codo, hombro) para corregir la técnica en tiempo real, aprovechando su baja latencia en CPU o NPU.
- Control de calidad en líneas de montaje: con una cámara fija y un detector de personas, se monitoriza la postura ergonómica de los operarios y se generan alertas cuando se detectan posturas de riesgo durante turnos largos.
- Animación y motion capture de bajo coste: a partir de vídeo monocámara, se extraen las 17 articulaciones por fotograma para conducir un rig 2D o como entrada a un pipeline de retargeting 3D.
- Interacción persona-ordenador en kioscos y aplicaciones de realidad aumentada: el modelo permite detectar gestos y posturas básicas (manos levantadas, inclinación del torso) en dispositivos con NPU Intel sin depender de la nube.
- Deporte y análisis de rendimiento: seguimiento de la postura de atletas en vídeo para métricas como zancada, inclinación de tronco o altura de rodilla en carrera, con procesamiento en edge.
- Seguridad y prevención de caídas en entornos asistenciales: combinado con un detector de personas y reglas de postura (tronco horizontal, cadera cerca del suelo), se puede detectar una caída y disparar una alerta en residencias o domicilios.
- Investigación en visión por computador: como baseline reproducible y ligero para comparar técnicas de estimación de pose o para preprocesar datasets de keypoints en pipelines de anotación automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo es de tamaño "s" y opera en FP16, por lo que se espera un consumo muy reducido (del orden de decenas de MB), pero no se confirma un valor exacto.
- GPU recomendadas: el modelo está pensado para ejecutarse en CPU, GPU y NPU de Intel mediante OpenVINO Runtime; no se especifican modelos concretos de GPU en la documentación disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU Intel integrada o discreta compatible con OpenVINO, así como en CPU de escritorio; no se dispone de cifras verificadas.
- Opciones de despliegue: OpenVINO Runtime (API de Python con `ov.Core().compile_model`), con selección de dispositivo `CPU`, `GPU` o `NPU`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| RTMPose-s body7 256x192 (FP16 OpenVINO IR) | Estimador de pose 2D top-down | 17 (COCO) | 1x3x256x192 | Apache 2.0 | OpenVINO IR | Hugging Face (OpenVINO) |
| RTMPose-s body7 256x192 (ONNX SDK) | Estimador de pose 2D top-down | 17 (COCO) | 256x192 | Apache 2.0 | ONNX | OpenMMLab (download.openmmlab.com) |
| RTMPose-m / RTMPose-l (MMPose) | Estimador de pose 2D top-down | 17 (COCO) | 256x192 | Apache 2.0 | PyTorch / ONNX | OpenMMLab |

No se dispone en la información proporcionada de datos de rendimiento (AP, latencia) para establecer una comparación cuantitativa con RTMPose-m, RTMPose-l u otros estimadores como HRNet o ViTPose. La ventaja diferencial de esta ficha frente al ONNX original es la disponibilidad en formato IR listo para OpenVINO, con una corrección aplicada para el plugin GPU de OpenVINO 2026.5.

## Limitaciones y advertencias

- El modelo no incluye detector de personas: requiere un detector externo (por ejemplo, RTMDet) que proporcione las cajas de persona antes de la inferencia.
- Es un estimador top-down: el rendimiento depende de la calidad de las cajas de entrada; oclusiones severas o recortes incorrectos degradan la precisión.
- Entrada fija a 1x3x256x192: no admite resolución variable sin reconvertir el modelo.
- Sesgos conocidos: al entrenarse sobre siete datasets públicos de keypoints, puede heredar sesgos de representación (distribución de poses, géneros, condiciones de iluminación) de esos conjuntos; no se detallan en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir keypoints con puntuaciones altas en zonas ocluidas o fuera de la persona si el recorte es deficiente.
- Restricciones de licencia: el modelo original es Apache 2.0, pero los siete datasets de entrenamiento tienen sus propios términos de uso que deben revisarse para aplicaciones comerciales.
- Compatibilidad: requiere OpenVINO 2026.5.0 o superior; versiones anteriores pueden no cargar el IR correctamente.
- La conversión incluye una reescritura manual de `MatMul_187` para evitar un error de compilación del plugin GPU de OpenVINO 2026.5; conviene validar la salida frente al ONNX original en el dispositivo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/rtmpose-s-body7-256x192-fp16-ov
- Proyecto RTMPose (MMPose): https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- Paquete ONNX SDK original: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/rtmpose-s_simcc-body7_pt-body7_420e-256x192-acd4a1ef_20230504.zip
- Licencia MMPose: https://github.com/open-mmlab/mmpose/blob/main/LICENSE
- Documentación de OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Documentación de OpenVINO Runtime: https://docs.openvino.ai/2026/index.html
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Instalación de OpenVINO: https://docs.openvino.ai/install
- Imagen de ejemplo (Breakfast at The Westin, CC BY 2.0): https://www.flickr.com/photos/merajchhaya/9178936197/
