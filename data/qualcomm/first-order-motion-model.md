# qualcomm/First-Order-Motion-Model

## Resumen

First-Order-Motion-Model (FOMM) es un modelo de generacion de video a partir de una imagen (image-to-video) que anima una fotografia fija replicando los movimientos de un video de referencia. El modelo original fue desarrollado por Aliaksandr Siarohin y colaboradores (paper arXiv:2003.00196), y esta ficha corresponde a la version exportada y optimizada por Qualcomm para ejecutarse en dispositivos con chipsets Snapdragon y Dragonwing.

El repositorio no contiene pesos en formato transformer ni un modelo de lenguaje: incluye dos redes (detector de keypoints y generador) exportadas a ONNX y TFLite en precision float, con una resolucion de entrada de 256x256 y un checkpoint base denominado vox-256. Su relevancia actual radica en que demuestra la ejecucion en tiempo real de generacion de video en el NPU de dispositivos moviles, con latencias de entre 2 y 39 ms segun el chipset.

El modelo esta pensado para despliegue en el borde (edge), no para servidores de GPU. La licencia es MIT y el tamano total del repositorio es de 2,7 GB, aunque los artefactos de inferencia individuales son mucho mas pequenos (54,2 MB el detector y 174 MB el generador en float).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de dos etapas: detector de keypoints (encoder de movimiento) y generador de imagen animada |
| Parametros totales | No disponible (el autor solo reporta tamano en disco: 54,2 MB detector + 174 MB generador en float) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float (ONNX y TFLite); no se publican variantes int8 en la informacion disponible |
| Idiomas soportados | No disponible (modelo de vision sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite y checkpoints PyTorch originales (vox-256) |
| Resolucion de entrada | 256x256 |
| Checkpoint base | vox-256 |
| Libreria | PyTorch (exportacion a ONNX/TFLite) |
| Pipeline | image-to-video |

## Arquitectura y entrenamiento

FOMM sigue un esquema de dos modulos: un detector que estima transformaciones locales (keypoints y jacobianos) a partir de un video de conduccion, y un generador que aplica esas transformaciones a la imagen fuente para sintetizar cada fotograma. La arquitectura original se basa en redes convolucionales con capas de warping diferencial, disenadas para transferir movimiento de un dominio a otro sin requerir pares de imagenes alineadas.

Los datos de entrenamiento del modelo original no se detallan en la informacion proporcionada (no se indica numero de tokens, composicion del dataset ni si hubo tecnicas de refinamiento como RLHF o DPO, que no aplican a este tipo de modelo). La innovacion destacable de esta version es la exportacion optimizada para el NPU de Qualcomm mediante Qualcomm AI Hub Workbench, con artefactos ONNX y TFLite listos para despliegue y la posibilidad de reexportar con pesos o formas de entrada personalizadas usando la libreria `ai-hub-models`.

## Capacidades

- Animacion de imagenes fijas a partir de un video de referencia (image-to-video).
- Transferencia de movimiento facial y de cuerpo completo segun el video conductor.
- Estimacion de keypoints y transformaciones locales (detector) y sintesis de fotogramas (generador).
- Ejecucion en NPU de chipsets Snapdragon y Dragonwing con latencias de milisegundos.
- Exportacion a ONNX y TFLite para despliegue en Android y otros entornos embebidos.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Animacion de retratos en aplicaciones moviles: el modelo toma una selfie y un video de referencia para generar un avatar animado en el dispositivo, con latencias de 8-36 ms por fotograma en NPU segun el chipset.
- Filtros y efectos de video en tiempo real: integrado en la camara de un telefono Android, el generador puede animar una imagen estatica mientras el usuario graba un video conductor.
- Creacion de contenido para redes sociales: generacion de clips cortos animados a partir de una fotografia, ejecutandose localmente sin subir datos a la nube.
- Prototipado de avatares para videollamadas: sustitucion de la imagen del usuario por un avatar animado que replica sus gestos, aprovechando la baja latencia del NPU.
- Demos educativas de transferencia de movimiento: el modelo permite ilustrar conceptos de warping diferencial y keypoints en cursos de vision por computador.
- Evaluacion de rendimiento en edge AI: el repositorio incluye metricas por chipset que sirven para comparar el rendimiento de NPU entre generaciones de Snapdragon.
- Integracion en pipelines de Qualcomm AI Hub: exportacion con formas de entrada y pesos personalizados para adaptar el modelo a resoluciones o dominios concretos.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad (como FID, LPIPS o SSIM) en la informacion disponible. Si se publican metricas de latencia y memoria por chipset para el detector y el generador en runtime ONNX y TFLite con precision float. A continuacion se muestran algunos valores representativos:

| Modelo | Runtime | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| detector | ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | 2,782 | 0-27 | NPU |
| detector | ONNX | Snapdragon X Elite | 4,621 | 27-27 | NPU |
| detector | TFLITE | Snapdragon 8 Elite Extreme Gen 6 | 2,348 | 0-26 | NPU |
| detector | TFLITE | Qualcomm SA7255P | 20,053 | 1-15 | GPU |
| generator | ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | 10,782 | 16-184 | NPU |
| generator | ONNX | Snapdragon X Elite | 22,303 | 90-90 | NPU |
| generator | ONNX | Snapdragon 8 Gen 1 | 36,045 | 17-201 | NPU |
| generator | ONNX | Dragonwing IQ-8275 | 38,677 | 16-21 | NPU |

No se han publicado resultados de benchmarks de calidad (FID, LPIPS, SSIM) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo esta disenado para NPU de dispositivos moviles. El generador consume entre 15 y 201 MB de memoria pico segun chipset y runtime, y el detector entre 0 y 42 MB.
- GPU recomendadas: no se especifican GPU de servidor (A100, H100, RTX 4090). El modelo se evalua en chipsets Snapdragon (8 Gen 1, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite) y Dragonwing (IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450, SA8775P, SA8650P, SA8255P, SA7255P).
- Cabe en consumer GPU: no hay datos de despliegue en GPU de consumo en la informacion disponible; el modelo es de 228 MB en float entre detector y generador, por lo que tecnicamente cabria en cualquier GPU moderna, pero no se reportan metricas.
- Opciones de despliegue: ONNX Runtime (QAIRT 2.51, ONNX Runtime 1.30.0), TFLite, y exportacion personalizada mediante la libreria `ai-hub-models` de Qualcomm.
- Latencia y throughput estimados: detector entre 2,3 y 20 ms; generador entre 8,7 y 38,7 ms por fotograma en NPU, segun chipset. En el chipset SA7255P el detector se ejecuta en GPU con 20 ms.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparativas con otras alternativas de image-to-video (como LivePortrait, SadTalker o similares), ni se aportan metricas de calidad que permitan establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| First-Order-Motion-Model (Qualcomm) | No disponible (228 MB en float) | No aplica | MIT | Hugging Face, Qualcomm AI Hub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de vision sin componente de lenguaje: no soporta texto, codigo, razonamiento ni capacidades multilingues.
- Resolucion de entrada fija de 256x256 en la configuracion por defecto; para otras resoluciones es necesario reexportar con formas personalizadas.
- Los artefactos publicados estan en precision float; no se ofrecen variantes cuantizadas en la informacion disponible, lo que limita la reduccion de memoria en dispositivos con restricciones severas.
- El rendimiento depende fuertemente del chipset: el generador pasa de 8,7 ms en Snapdragon 8 Elite Extreme Gen 6 a 38,7 ms en Dragonwing IQ-8275.
- No se publican metricas de calidad de la animacion (FID, LPIPS, SSIM), por lo que no es posible evaluar la fidelidad del resultado a partir de la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo original y sus pesos derivados pueden estar sujetos a las condiciones del repositorio de origen (AliaksandrSiarohin/first-order-model), que no se detallan aqui.
- Riesgo de artefactos visuales y alucinacion de movimiento en imagenes con poses o dominios alejados de los datos de entrenamiento (no se especifica la composicion del dataset).
- El modelo esta optimizado para el ecosistema Qualcomm AI Hub; el despliegue en otras plataformas requiere exportacion manual.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/First-Order-Motion-Model
- Qualcomm AI Hub (modelo FOMM): https://aihub.qualcomm.com/models/fomm
- Repositorio Qualcomm AI Hub Models (FOMM): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/fomm
- Repositorio original First-Order-Motion-Model: https://github.com/AliaksandrSiarohin/first-order-model/tree/master
- Paper arXiv: https://arxiv.org/abs/2003.00196
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/fomm/releases/v0.70.0/fomm-onnx-float.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/fomm/releases/v0.70.0/fomm-tflite-float.zip
