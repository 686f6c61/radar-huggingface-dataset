# RaulFaces/modelos-onnx-espejo

## Resumen

`RaulFaces/modelos-onnx-espejo` es un repositorio de modelos ONNX empaquetados para tareas de visión por computador y procesamiento de cara/voz, no un modelo de lenguaje. Lo publica el usuario RaulFaces y consiste en copias sin modificar (salvo una exportación propia) de pesos de terceros procedentes de OpenCV Zoo, LivePortrait, FaceFusion, Real-ESRGAN, RIFE, EDTalk, OpenVoice V2 y DeepFaceLab, todos en formato ONNX listos para inferencia en runtime ONNX.

El repositorio ocupa aproximadamente 1,1 GB y agrupa 13 ficheros que cubren detección de caras (YuNet), extracción de características y movimiento facial, generación de vídeo de retrato (LivePortrait), segmentación de oclusores (XSeg), superresolución facial (DAT), lip-sync (EDTalk), upscaling general (Real-ESRGAN), interpolación de fotogramas (RIFE) y conversión de voz (OpenVoice V2).

Su relevancia es práctica: actúa como espejo con hashes SHA-256 verificados y licencias documentadas de pesos que normalmente están dispersos en varios repositorios. No es un modelo entrenado por el autor ni un modelo de lenguaje, por lo que las métricas de benchmarks de NLP no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea de redes ONNX: CNN de detección (YuNet), extractores/generadores de LivePortrait, DAT para superresolución, Real-ESRGAN, RIFE, EDTalk, OpenVoice V2 |
| Parametros totales | No disponible (no se publican recuentos por fichero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión/voz, no LLM) |
| Tipos de cuantizacion | No disponible; los ficheros se distribuyen en ONNX float (según los orígenes enlazados) |
| Idiomas soportados | No disponible (OpenVoice V2 soporta conversión de voz multilingüe según su proyecto, no detallado en la model card) |
| Licencia | `other` a nivel de repo; licencias por fichero: MIT, GPL-3.0, CC BY 4.0, Apache-2.0, BSD-3-Clause |
| Formato de pesos | ONNX (`.onnx`), más dos ZIP de Real-ESRGAN y dos 7z de RIFE |

## Arquitectura y entrenamiento

No hay entrenamiento propio por parte del autor: el repositorio es un espejo de pesos de terceros. Cada fichero corresponde a una arquitectura distinta según su origen:

- `face_detector.onnx`: YuNet (OpenCV Zoo), detector de caras CNN ligero (0,2 MB).
- `face_liveportrait_feature.onnx`, `face_liveportrait_motion.onnx`, `face_liveportrait_generator.onnx`: componentes del pipeline LivePortrait de Kuaishou (extracción de apariencia, extracción de movimiento y generador de retrato animado).
- `face_occluder.onnx` y `face_occluder_xseg3.onnx`: segmentadores XSeg de DeepFaceLab exportados por FaceFusion.
- `face_sr_dat_x4.onnx`: red DAT (Dual Aggregation Transformer) para superresolución facial 4x.
- `lip_sync_edtalk_256.onnx`: modelo EDTalk de sincronización labial a 256 px.
- `upscaler_realesrgan.zip` y `upscaler_realesrgan_fast.zip`: Real-ESRGAN x4plus y general x4v3 exportados a ONNX por Qualcomm AI Hub.
- `interpolator_rife.7z` y `interpolator_rife_lite.7z`: RIFE v4.26 y v4.25 lite para interpolación de fotogramas.
- `voice_converter_openvoice_v2.onnx`: exportación a ONNX realizada localmente de los pesos de OpenVoice V2 (MyShell).

La model card indica que todos los ficheros son copias sin modificar de los orígenes enlazados, salvo `voice_converter_openvoice_v2.onnx`, que es una exportación propia. Se incluyen hashes SHA-256 por fichero y los textos de licencia en el directorio `licencias/`.

## Capacidades

- Detección de caras en imágenes mediante YuNet.
- Extracción de características de apariencia y de movimiento facial (LivePortrait).
- Generación de retratos animados a partir de una imagen y una señal de movimiento (LivePortrait).
- Segmentación de oclusores faciales (XSeg / DeepFaceLab).
- Superresolución facial 4x (DAT) y superresolución general 4x (Real-ESRGAN).
- Interpolación de fotogramas de vídeo (RIFE, versiones completa y lite).
- Sincronización labial en vídeo a 256 px (EDTalk).
- Conversión de voz (OpenVoice V2) mediante exportación ONNX.
- No soporta generación de texto, razonamiento, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Pipeline de deepfake/face swap en producción: combinando `face_detector.onnx`, los tres modelos de LivePortrait y los occluders XSeg se puede construir un pipeline completo de reenactment facial con ONNX Runtime, sin dependencias de PyTorch.
- Restauración y mejora de vídeo antiguo: usar `upscaler_realesrgan.zip` para escalar fotogramas 4x y `interpolator_rife.7z` para duplicar la tasa de fotogramas, encadenados en un pipeline de postproducción.
- Retoque facial en fotografía: aplicar `face_sr_dat_x4.onnx` sobre la región facial detectada por YuNet para obtener un rostro 4x más nítido sin reescalar toda la imagen.
- Doblaje y lip-sync en vídeo corporativo: `lip_sync_edtalk_256.onnx` permite sincronizar los labios de un presentador con una pista de audio nueva, útil para localización de vídeos formativos.
- Clonación de voz para accesibilidad: `voice_converter_openvoice_v2.onnx` convierte una locución a la voz de un hablante de referencia, aplicable a lectores de texto o asistencia a personas con discapacidad del habla.
- Aplicaciones de creación de contenido en tiempo real en el navegador: al ser ONNX, los modelos pueden ejecutarse con onnxruntime-web o con WebGPU, lo que permite filtros faciales y avatares animados en cliente sin servidor.
- Automatización de edición de vídeo en lote: combinar Real-ESRGAN, RIFE y YuNet en un script que procese carpetas enteras de material de archivo para reescalado, interpolación y detección de caras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, latencia ni throughput para ninguno de los ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros (el mayor es `lip_sync_edtalk_256.onnx` con 270,7 MB y `face_liveportrait_generator.onnx` con 222,3 MB), la inferencia cabe holgadamente en GPUs consumer, aunque el consumo real depende del runtime y de la resolución de entrada.
- GPU recomendadas: no especificadas en la model card; cualquier GPU con soporte ONNX Runtime (CUDA, DirectML, CoreML, WebGPU) es candidata.
- Cabe en GPU consumer: sí, por tamaño de pesos; los modelos más pesados (generador LivePortrait, EDTalk) rondan los 200-270 MB.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/DirectML/CoreML), onnxruntime-web, TensorRT tras conversión, OpenCV DNN para YuNet. Los ZIP de Real-ESRGAN y los 7z de RIFE requieren descompresión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo único sino un espejo de pesos de terceros; sus alternativas naturales son los propios repositorios de origen (OpenCV Zoo, LivePortrait, FaceFusion, Real-ESRGAN, RIFE, EDTalk, OpenVoice V2), que se enlazan en la sección de enlaces. No se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso ni de validación por terceros.
- La licencia declarada a nivel de repo es `other`, pero cada fichero tiene su propia licencia: conviene revisar `licencias/` antes de cualquier uso comercial.
- `face_occluder.onnx` y `face_occluder_xseg3.onnx` derivan de XSeg de DeepFaceLab bajo GPL-3.0, con implicaciones de copyleft que la propia model card califica de "dudosas en una app cerrada".
- `interpolator_rife*.7z` incluye componentes de vs-mlrt bajo GPL-3.0 además de RIFE bajo MIT; hay que verificar la licencia efectiva del paquete.
- `face_sr_dat_x4.onnx` usa pesos CC BY 4.0, que exigen atribución.
- `voice_converter_openvoice_v2.onnx` es una exportación propia no verificada por el proyecto original de OpenVoice; puede haber diferencias numéricas respecto a los pesos de referencia.
- Los modelos de manipulación facial (LivePortrait, EDTalk, XSeg) pueden utilizarse para deepfakes; su uso debe cumplir la normativa aplicable y las políticas de las plataformas.
- No se documentan versiones de ONNX Runtime compatibles ni requisitos de opset, lo que puede provocar errores de carga en runtimes antiguos.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni utilizarse para tareas de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RaulFaces/modelos-onnx-espejo
- YuNet (OpenCV Zoo): https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- LivePortrait (Kuaishou): https://github.com/KwaiVGI/LivePortrait
- FaceFusion models 3.0.0: https://huggingface.co/facefusion/models-3.0.0
- FaceFusion models 3.2.0: https://huggingface.co/facefusion/models-3.2.0
- FaceFusion models 3.3.0: https://huggingface.co/facefusion/models-3.3.0
- FaceFusion models 3.5.0: https://huggingface.co/facefusion/models-3.5.0
- 4xFaceUpDAT (OpenModelDB): https://openmodeldb.info/models/4x-FaceUpDAT
- EDTalk: https://github.com/tanshuai0219/EDTalk
- OpenVoice V2 (MyShell): https://github.com/myshell-ai/OpenVoice
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Practical-RIFE: https://github.com/hzwer/Practical-RIFE
- vs-mlrt: https://github.com/AmusementClub/vs-mlrt
- DeepFaceLab (XSeg): https://github.com/iperov/DeepFaceLab
