# SugerWu/OFIQ_Pytorch

## Resumen

OFIQ Pytorch es una portabilidad no oficial a TorchScript en FP32 de OFIQ 1.2.1, la libreria de evaluacion de calidad de imagenes de rostro impulsada por el BSI (Bundesanstalt fur Sicherheit in der Informationstechnik, Oficina Federal de Seguridad de la Informacion de Alemania). No es un modelo generativo ni un LLM: es un conjunto de nueve redes neuronales independientes que cubren las etapas de deteccion de rostro, localizacion de puntos clave, segmentacion de oclusion, parsing semantico facial, estimacion de pose, extraccion de caracteristicas de expresion, calidad global por norma de caracteristica y medicion de artefactos de compresion.

El repositorio incluye ademas una capa de alto nivel en Python (`FaceScreen`) que encadena deteccion SSD, puntos clave ADNet y segmentacion de oclusion para calcular dos metricas concretas: la proporcion de oclusion facial (`occlusion_ratio`, entre 0 y 1) y la nitidez (`sharpness`, entre 0 y 100). La logica de imagen, alineacion y conteo de areas se apoya en OpenCV y NumPy, y la metrica de nitidez reutiliza el bosque aleatorio original de OFIQ sobre OpenCV.

Su relevancia es practica: permite ejecutar en PyTorch puro, con soporte de CPU, CUDA y Ascend NPU, un pipeline de control de calidad de fotografias de rostro que de otro modo requeriria el binario o las dependencias nativas de OFIQ. Es util en entornos de verificacion de identidad, enrolamiento biometrico y validacion documental donde se necesita descartar imagenes borrosas, ocluidas o degradadas antes de procesarlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 9 redes independientes: SSD (deteccion), ADNet (98 puntos clave), segmentacion de oclusion, BiSeNet (parsing facial), MobileNet (pose), ENet B0/B2 (expresion), MagFace iResNet50 (calidad), red SSIM (artefactos de compresion) |
| Parametros totales | no disponible (no se desglosa por modelo en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en FP32 TorchScript |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | other (ver LICENSE.md y el directorio de licencias por modelo) |
| Formato de pesos | TorchScript (`.pt`), cargables con `torch.jit.load` |

Resoluciones de entrada por modelo:

| Fichero | Proposito | Entrada alto x ancho |
|---|---|---|
| ssd_facedetect.pt | Deteccion de rostro SSD, cajas normalizadas y confianza | 300 x 300 |
| ADNet.pt | 98 puntos clave (ultima salida del grupo) | 256 x 256 |
| face_occlusion_segmentation_ort.pt | Segmentacion de region facial visible | 224 x 224 |
| bisenet_400.pt | Parsing semantico facial | 400 x 400 |
| mb1_120x120.pt | Parametros de pose de cabeza | 120 x 120 |
| enet_b0_8_best_vgaf_embed_zeroed.pt | Caracteristica de expresion B0 | 224 x 224 |
| enet_b2_8_embed_zeroed.pt | Caracteristica de expresion B2 | 260 x 260 |
| magface_iresnet50_norm.pt | Norma de caracteristica del modelo de calidad global | 112 x 112 |
| ssim_248_model.pt | Red para la metrica de artefactos de compresion | 248 x 248 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es una conversion de pesos. Ocho de las nueve redes se convirtieron desde ONNX mediante `onnx2torch` (con onnx 1.19.0 y onnxruntime 1.22.0 en el entorno de exportacion), y el detector SSD se convirtio directamente desde la red y pesos originales en Caffe. Los scripts `ofiq_torch/export.py` y `ofiq_torch/export_ssd.py` permiten reproducir la conversion. Todas las entradas son FP32, en formato NCHW, con una unica imagen de tamano fijo por modelo.

La capa de alto nivel `FaceScreen` orquesta el pipeline: deteccion SSD, puntos clave ADNet y segmentacion de oclusion, con OpenCV y NumPy encargandose del procesamiento de imagen, la alineacion y el conteo de areas. La metrica de nitidez no usa una red neuronal convertida, sino el bosque aleatorio original de OFIQ implementado sobre OpenCV. En caso de multiples rostros, el pipeline selecciona el de mayor tamano que cumpla las condiciones de deteccion. Los detalles de datos de entrenamiento de cada red subyacente no se recogen en la informacion disponible y corresponden al proyecto original OFIQ.

## Capacidades

- Deteccion de rostro con cajas normalizadas y puntuacion de confianza (SSD a 300 x 300).
- Localizacion de 98 puntos clave faciales (ADNet a 256 x 256).
- Segmentacion de la region facial visible para calcular la proporcion de oclusion (`occlusion_ratio`, 0 a 1, con denominador el area facial delimitada por los puntos clave).
- Estimacion de nitidez en escala 0 a 100 mediante bosque aleatorio de OFIQ sobre OpenCV.
- Parsing semantico facial (BiSeNet a 400 x 400).
- Estimacion de parametros de pose de cabeza (MobileNet a 120 x 120).
- Extraccion de caracteristicas de expresion en dos variantes, B0 (224 x 224) y B2 (260 x 260).
- Calculo de norma de caracteristica del modelo de calidad global (MagFace iResNet50 a 112 x 112).
- Medicion de artefactos de compresion mediante red SSIM (248 x 248).
- Salida JSON por imagen en linea de comandos; registro con campo `error` cuando no se detecta rostro.
- Ejecucion en CPU, CUDA y Ascend NPU (esta ultima con interfaz integrada pero pendiente de validacion en hardware real).

## Casos de uso

- Validacion de fotografias en enrolamiento biometrico: el pipeline descarta imagenes con `occlusion_ratio` alto o `sharpness` baja antes de almacenar la plantilla facial, reduciendo falsos rechazos posteriores en el sistema de reconocimiento.
- Control de calidad en verificacion de identidad remota (KYC): integrado como paso previo al match facial, filtra capturas borrosas o parcialmente tapadas y devuelve un JSON por imagen apto para registro de auditoria.
- Preprocesado en pipelines de vision por computador: los nueve modelos pueden cargarse por separado con `torch.jit.load` y usarse como etapas independientes (pose, parsing, artefactos de compresion) dentro de un pipeline mayor de analisis facial.
- Evaluacion de calidad de datasets faciales: procesamiento por lotes sobre directorios de imagenes para puntuar nitidez y oclusion y priorizar o descartar muestras antes del entrenamiento de otros modelos.
- Despliegue en infraestructura Ascend: al soportar `--device npu:0` mediante torch_npu, encaja en entornos con aceleradores Ascend donde no se dispone de GPU NVIDIA.
- Verificacion de integridad de artefactos descargados: el repositorio incluye `SHA256SUMS`, lo que permite validar los pesos antes de incorporarlos a un entorno de produccion regulado.
- Servicio ligero en CPU: al requerir solo PyTorch, OpenCV y NumPy en inferencia, puede desplegarse en contenedores sin GPU para validacion de imagenes en tiempo de subida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repo ocupa 0,4 GB e incluye nueve modelos FP32, por lo que la huella en memoria es moderada, pero no se detalla por modelo.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo oficial usa `--device cuda:0`.
- CPU: soportado explicitamente con `--device cpu`.
- Ascend NPU: soportado via `--device npu:0` con torch_npu compatible con chip, driver, CANN y version de PyTorch; la interfaz esta integrada pero pendiente de validacion en hardware real.
- Despliegue: inferencia directa con PyTorch (`torch.jit.load`), linea de comandos `python -m ofiq_torch` o API Python `FaceScreen`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| OFIQ Pytorch (este) | Conjunto de 9 redes de calidad facial | Port TorchScript de OFIQ 1.2.1, metricas de oclusion y nitidez | other | Hugging Face, 0 descargas |
| OFIQ original (BSI) | Implementacion de referencia | Proyecto upstream con logica nativa y conjunto completo de metricas | ver proyecto upstream | GitHub BSI-OFIQ |
| SER-FIQ / MagFace | Modelos de calidad facial | Calidad basada en norma de caracteristica de reconocimiento | varian por modelo | publicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una portabilidad de terceros, no oficial; el autor no es el BSI y la fidelidad respecto a OFIQ 1.2.1 no esta validada numericamente en la informacion disponible.
- La licencia es `other`: es imprescindible revisar `LICENSE.md` y el directorio `licenses/` por modelo antes de cualquier uso comercial, ya que cada red puede tener condiciones distintas heredadas del proyecto original.
- Solo se implementan de alto nivel dos metricas (oclusion y nitidez); los otros seis modelos exponen tensores crudos y requieren logica adicional por parte del usuario.
- Entradas de tamano fijo y FP32; no hay versiones cuantizadas ni soporte de lotes documentado.
- El soporte Ascend esta integrado pero pendiente de validacion en hardware real, por lo que no es apto para produccion en esa plataforma sin pruebas previas.
- Si no se detecta rostro, la CLI emite un registro con `error`; el pipeline no esta disenado para imagenes sin cara ni para escenas con muchas caras pequenas.
- No se documentan sesgos demograficos ni tasas de error por grupo en la informacion disponible; en aplicaciones de identificacion conviene evaluar el sesgo por cuenta propia.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/SugerWu/OFIQ_Pytorch
- Directorio de licencias por modelo: https://huggingface.co/SugerWu/OFIQ_Pytorch/tree/main/licenses
- Proyecto upstream OFIQ (BSI): https://github.com/BSI-OFIQ/OFIQ-Project
- Instalacion y compatibilidad de torch_npu (Ascend): https://github.com/Ascend/pytorch
