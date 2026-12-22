# OpenVINO/rtmpose-s-body7-256x192-int8-ov

## Resumen

RTMPose-s body7 256x192 en formato OpenVINO IR con pesos comprimidos a INT8 es una version optimizada del estimador de pose humana 2D top-down RTMPose-s de OpenMMLab (MMPose). El modelo detecta 17 puntos clave del cuerpo (los keypoints COCO) sobre un recorte de persona de 256x192 pixeles y devuelve las coordenadas mediante clasificacion SimCC, un esquema que discretiza las coordenadas en bins y aplica argmax en lugar de regresion directa.

La relevancia de esta ficha radica en que no es un modelo de lenguaje, sino un modelo de vision para deteccion de keypoints, empaquetado especificamente para inferencia en hardware Intel (CPU, GPU integrada y NPU) mediante OpenVINO 2026.5 o superior. Al estar cuantizado a INT8 por canal con NNCF (aproximadamente el 67 % de los pesos en INT8, activaciones en FP16), reduce el coste de memoria y acelera la inferencia en dispositivos de borde sin requerir datos de calibracion.

El modelo se distribuye bajo licencia Apache 2.0, con un repositorio de Hugging Face de tamano practicamente nulo (los pesos se almacenan como `openvino_model.xml` y `openvino_model.bin`), y esta pensado para integrarse en pipelines de vision por computador que ya dispongan de un detector de personas (por ejemplo, RTMDet) que genere las cajas de recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional top-down con cabeza SimCC (clasificacion de coordenadas); modelo base RTMPose-s |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1x3x256x192) |
| Tipos de cuantizacion | INT8 asimetrico por canal (INT8_ASYM, group_size -1) para pesos; activaciones en FP16; capas Conv_3, Conv_6, Conv_51, Conv_110 y Conv_129 mantenidas en FP16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` + `openvino_model.bin`) |

## Arquitectura y entrenamiento

RTMPose-s es un estimador de pose 2D top-down: recibe un recorte de persona y predice 17 keypoints. La cabeza de prediccion utiliza SimCC, que trata cada coordenada como una tarea de clasificacion sobre una rejilla sobremuestreada 2x, produciendo dos salidas: `simcc_x` con forma `[1, 17, 384]` y `simcc_y` con forma `[1, 17, 512]`. La decodificacion consiste en aplicar argmax sobre cada eje y reescalar a coordenadas de imagen.

El modelo original fue entrenado por OpenMMLab sobre siete conjuntos de datos publicos de keypoints corporales (body7), entre ellos COCO y AI Challenger, durante 420 epocas (segun la nomenclatura del paquete ONNX SDK: `420e-256x192`). La conversion a OpenVINO IR se realizo con `ov.convert_model` a partir del `end2end.onnx` oficial, fijando la forma de entrada a `1x3x256x192` y reescribiendo una operacion MatMul (`MatMul_187`) como producto transpuesto equivalente para evitar un error de compilacion del plugin GPU en OpenVINO 2026.5. La compresion de pesos se aplico con `nncf.compress_weights` (NNCF 3.4.0) sobre el IR en FP16, sin datos de calibracion.

## Capacidades

- Deteccion de pose humana 2D top-down con 17 keypoints COCO (nariz, ojos, orejas, hombros, codos, munecas, caderas, rodillas y tobillos).
- Entrada fija de un recorte de persona RGB de 256x192 pixeles, normalizado con media (123.675, 116.28, 103.53) y desviacion estandar (58.395, 57.12, 57.375).
- Salida de coordenadas por keypoint con puntuacion de confianza derivada del maximo de la distribucion SimCC por eje.
- Inferencia sobre CPU, GPU y NPU mediante OpenVINO Runtime 2026.5 o superior.
- No incluye detector de personas: requiere un detector externo (por ejemplo, RTMDet) que proporcione las cajas de recorte.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Analisis de video deportivo: estimar la postura de atletas cuadro a cuadro para calcular angulos articulares, velocidad de movimiento o tecnica de ejecucion, aprovechando la baja latencia del IR cuantizado en CPU o NPU.
- Control de calidad ergonomico en entornos industriales: detectar posturas de riesgo (flexion excesiva de tronco, elevacion de brazos) en operarios mediante camaras fijas y alertar en tiempo real.
- Rehabilitacion y fisioterapia asistida: seguir la ejecucion de ejercicios comparando los keypoints predichos con una plantilla de referencia y contar repeticiones.
- Interaccion hombre-maquina sin marcadores: usar los keypoints de manos y brazos como senales de control en aplicaciones de realidad aumentada o interfaces gestuales.
- Seguridad y prevencion de caidas en residencias: monitorizar la postura de personas mayores y detectar caidas por cambios bruscos en la altura de la cadera y los hombros.
- Animacion y captura de movimiento de bajo coste: extraer esqueletos 2D de video monoculo para prototipado de animacion o generacion de datasets de pose.
- Analisis de aforo y comportamiento en retail: combinar la deteccion de personas con la estimacion de orientacion corporal para medir flujos y atencion frente a expositores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; al tratarse de un modelo convolucional pequeno (RTMPose-s) con entrada 256x192 y pesos mayoritariamente INT8, la huella es del orden de decenas de MB, adecuada para dispositivos de borde.
- GPU recomendadas: no se especifican modelos concretos; el modelo declara compatibilidad con dispositivos CPU, GPU y NPU a traves de OpenVINO Runtime.
- Cabe en GPU de consumo: si, al ser un modelo de vision de pequeno tamano; tambien cabe en CPU y NPU integradas.
- Opciones de despliegue: OpenVINO Runtime (Python, C++ y APIs de OpenVINO), con compilacion para CPU, GPU o NPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Keypoints | Formato | Licencia |
|---|---|---|---|---|---|
| RTMPose-s body7 256x192 INT8 (OpenVINO) | Pose 2D top-down, CNN + SimCC | 1x3x256x192 | 17 COCO | OpenVINO IR | Apache 2.0 |
| RTMPose-s body7 256x192 (ONNX SDK original) | Pose 2D top-down, CNN + SimCC | 1x3x256x192 | 17 COCO | ONNX | Apache 2.0 |
| RTMPose-m / RTMPose-l (OpenMMLab) | Pose 2D top-down, CNN + SimCC | 256x192 / 384x288 | 17 COCO | PyTorch / ONNX | Apache 2.0 |

La diferencia principal frente al ONNX original es el formato y la cuantizacion: el IR de OpenVINO con pesos INT8 esta optimizado para hardware Intel, mientras que el ONNX es agnostico de runtime. Frente a las variantes m y l de RTMPose, la version s es la de menor coste computacional a cambio de menor precision, aunque no se aportan cifras de AP en la informacion disponible.

## Limitaciones y advertencias

- El IR no incluye detector de personas; es obligatorio disponer de un detector externo y de una logica de recorte con padding (el ejemplo usa padding de 1.25 y relacion de aspecto 3:4).
- La entrada esta fijada a 1x3x256x192; no admite lotes ni resoluciones dinamicas sin reconvertir el modelo.
- La cuantizacion INT8 se aplico sin datos de calibracion y con cinco capas convolucionales mantenidas en FP16; puede haber una perdida de precision no cuantificada frente al modelo FP32 original.
- Requiere OpenVINO 2026.5.0 o superior; versiones anteriores no son compatibles con el IR generado.
- El modelo se entrena sobre siete datasets de keypoints corporales; el rendimiento en dominios muy distintos (ropa voluminosa, oclusiones severas, poses extremas) no esta documentado en la informacion disponible.
- No se proporcionan datos de sesgo, alucinacion ni evaluaciones por subgrupo demografico.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia de MMPose y de los datasets de entrenamiento originales para obligaciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/rtmpose-s-body7-256x192-int8-ov
- Proyecto RTMPose (OpenMMLab): https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- Paquete ONNX SDK original: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/rtmpose-s_simcc-body7_pt-body7_420e-256x192-acd4a1ef_20230504.zip
- Licencia MMPose: https://github.com/open-mmlab/mmpose/blob/main/LICENSE
- Documentacion de OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- OpenVINO Runtime: https://docs.openvino.ai/2026/index.html
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF: https://github.com/openvinotoolkit/nncf
