# olmeange/pixelity-models

## Resumen
`olmeange/pixelity-models` es un repositorio de modelos ONNX que da soporte al editor de imágenes Pixelity, una aplicación web que ejecuta toda la inferencia en el navegador del usuario mediante ONNX Runtime Web (WebGPU o WebAssembly). No es un modelo único generativo, sino un conjunto de modelos de visión por computador empaquetados para tareas concretas de edición: eliminación de fondo, selección de objetos, detección de objetos y texto, inpainting, desenfoque de fondo tipo retrato, eliminación de desenfoque y reescalado.

El repositorio redistribuye archivos de terceros sin modificar (salvo conversiones de formato documentadas) y cada archivo conserva su licencia original. El tamaño total del repositorio es de 0,6 GB y la librería declarada es `onnx`. La relevancia práctica radica en que ofrece un conjunto coherente de modelos ligeros (desde 1,78 MB hasta 224 MB) pensados para inferencia local en navegador, lo que permite procesar imágenes sin enviar datos a servidores.

No se dispone de información sobre idiomas soportados ni sobre parámetros totales de los modelos individuales, ya que el repositorio agrupa múltiples arquitecturas distintas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo de modelos de visión: U²-Net, BiRefNet, SlimSAM (basado en Segment Anything), Real-ESRGAN, MI-GAN, RF-DETR Nano, PP-OCRv6 tiny, Depth Anything V2 Small y NAFNet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión) |
| Tipos de cuantizacion | FP16, FP32, INT8 y cuantización uniforme (archivos `_q8` y `_quantized`) |
| Idiomas soportados | no disponible |
| Licencia | multiple-permissive (Apache-2.0, MIT, BSD-3-Clause según archivo) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El repositorio no entrena modelos propios: redistribuye pesos de terceros en formato ONNX. Las arquitecturas incluidas son diversas y específicas por tarea:

- **U²-Net** (`u2netp.onnx`, 4,57 MB): red de segmentación saliente para eliminación de fondo, licencia Apache-2.0 (pesos) y MIT (rembg).
- **BiRefNet Lite** (`birefnet_lite_fp16.onnx`, 114,5 MB; `birefnet_lite_fp32.onnx`, 224,0 MB): segmentación de alta calidad, licencia MIT.
- **SlimSAM 77** (encoder y decoder, versiones cuantizada y no cuantizada, entre 4,90 MB y 23,28 MB): segmentación interactiva basada en Segment Anything de Meta, licencia Apache-2.0.
- **Real-ESRGAN general x4v3** (`realesr_general_x4v3.onnx`, 4,87 MB): superresolución ×2/×4, BSD-3-Clause. Convertido a ONNX por el proyecto Pixelity, con verificación frente a PyTorch (error máximo 4,2·10⁻⁶).
- **MI-GAN** (`migan_pipeline_v2.onnx`, 28,08 MB): inpainting sobre Places2 512, licencia MIT.
- **RF-DETR Nano** (`rfdetr_nano_q8.onnx`, 28,83 MB): detección de objetos COCO cuantizada a 8 bits, Apache-2.0.
- **PP-OCRv6 tiny det** (`ppocrv6_tiny_det.onnx`, 1,78 MB): detección de texto, Apache-2.0.
- **Depth Anything V2 Small** (`depth_anything_v2_small_q8.onnx`, 27,26 MB): estimación de profundidad cuantizada a 8 bits, Apache-2.0. Solo la variante Small es Apache-2.0; Base, Large y Giant son CC-BY-NC-4.0 y no se incluyen.
- **NAFNet REDS width-64** (`nafnet_reds64_int8.onnx`): eliminación de desenfoque de movimiento y artefactos JPEG, pesos INT8.

No se documentan datos de entrenamiento, número de tokens, composición de datasets ni procesos de RLHF/DPO, al tratarse de modelos de visión preentrenados por terceros.

## Capacidades
- Eliminación de fondo en dos calidades (rápida con U²-Net y alta con BiRefNet).
- Selección interactiva de objetos mediante SlimSAM (encoder de imagen y decoder de máscara).
- Detección automática de objetos con RF-DETR Nano (contornos automáticos).
- Detección de texto en imágenes con PP-OCRv6 tiny.
- Eliminación de objetos mediante inpainting con MI-GAN.
- Estimación de profundidad para desenfoque de fondo tipo retrato con Depth Anything V2 Small.
- Eliminación de desenfoque de movimiento y artefactos JPEG con NAFNet.
- Superresolución ×2 y ×4 con Real-ESRGAN.
- Ejecución en navegador mediante ONNX Runtime Web con backend WebGPU o WebAssembly.
- Descarga bajo demanda de cada archivo al usar la función por primera vez; las imágenes no salen del dispositivo.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso
- **Editor de imágenes en navegador**: integración directa de los modelos ONNX en una aplicación web que procesa imágenes localmente, sin subir datos a servidores, usando WebGPU para aceleración o WebAssembly como respaldo.
- **Eliminación de fondo para comercio electrónico**: usar BiRefNet Lite en FP16 (114,5 MB) para recortes de alta calidad en GPU, o U²-Net (4,57 MB) para recortes rápidos en CPU, generando imágenes de producto con fondo transparente.
- **Selección interactiva de objetos en herramientas de diseño**: SlimSAM permite al usuario hacer clic o marcar una región y obtener una máscara precisa, con versiones cuantizadas para CPU (8,88 MB + 4,90 MB) y no cuantizadas para GPU (23,28 MB + 16,56 MB).
- **Retoque fotográfico con eliminación de objetos**: MI-GAN (28,08 MB) rellena regiones marcadas por el usuario, adecuado para eliminar elementos no deseados en fotos de paisajes o retratos.
- **Desenfoque de fondo tipo retrato**: Depth Anything V2 Small cuantizado (27,26 MB) estima profundidad y permite aplicar desenfoque selectivo en el navegador sin hardware dedicado.
- **Restauración de fotos borrosas**: NAFNet REDS width-64 con pesos INT8 corrige desenfoque de movimiento y artefactos JPEG en imágenes de usuario.
- **Reescalado de imágenes**: Real-ESRGAN general x4v3 (4,87 MB) permite ampliar imágenes ×2 o ×4 con calidad mejorada respecto a interpolación tradicional.
- **Detección automática de texto y objetos**: PP-OCRv6 tiny (1,78 MB) y RF-DETR Nano (28,83 MB) permiten seleccionar automáticamente texto u objetos en una foto para aplicar ediciones en lote.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: no disponible de forma agregada; cada archivo tiene un tamaño distinto. Los modelos más ligeros (PP-OCRv6 tiny, 1,78 MB; U²-Net, 4,57 MB; Real-ESRGAN, 4,87 MB) caben en cualquier equipo. Los más pesados (BiRefNet Lite FP32, 224 MB) requieren más memoria, aunque siguen siendo manejables en GPUs integradas.
- **GPU recomendadas**: no se especifican modelos concretos. El repositorio está orientado a ejecución en navegador con WebGPU, por lo que funciona en GPUs integradas y dedicadas compatibles con WebGPU, así como en CPU mediante WebAssembly.
- **Cabe en GPU de consumo**: sí, todos los archivos individuales son inferiores a 225 MB, por lo que caben en GPUs de consumo e incluso en equipos sin GPU dedicada usando WebAssembly.
- **Opciones de despliegue**: ONNX Runtime Web (WebGPU y WebAssembly), según la librería declarada (`onnx`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de visión en navegador.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares
No disponible. El repositorio agrupa modelos de tareas muy diversas y no se proporcionan datos comparativos con alternativas.

## Limitaciones y advertencias
- El repositorio redistribuye archivos de terceros; cada archivo mantiene su licencia original (Apache-2.0, MIT, BSD-3-Clause), por lo que el uso comercial debe verificarse archivo por archivo en `licenses/`.
- Depth Anything V2 solo incluye la variante Small (Apache-2.0); las variantes Base, Large y Giant (CC-BY-NC-4.0) no están incluidas y no deben asumirse disponibles.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de idioma, al no tratarse de modelos de lenguaje.
- Al ejecutarse en navegador, el rendimiento depende del soporte de WebGPU del dispositivo; en equipos sin WebGPU se recurre a WebAssembly, con mayor latencia.
- La descarga bajo demanda de cada archivo implica que la primera ejecución de cada función requiere conectividad y tiempo de descarga.
- No se proporcionan métricas de calidad objetivas (PSNR, SSIM, IoU) para las tareas de segmentación, inpainting o superresolución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/olmeange/pixelity-models
- U²-Net: https://github.com/xuebinqin/U-2-Net
- rembg: https://github.com/danielgatis/rembg/releases/tag/v0.0.0
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- BiRefNet Lite ONNX: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- SlimSAM: https://github.com/czg1225/SlimSAM
- Segment Anything: https://github.com/facebookresearch/segment-anything
- SlimSAM 77 uniform: https://huggingface.co/Xenova/slimsam-77-uniform
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Real-ESRGAN release v0.2.5.0: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- MI-GAN: https://github.com/Picsart-AI-Research/MI-GAN
- MI-GAN ONNX: https://huggingface.co/andraniksargsyan/migan
- RF-DETR: https://github.com/roboflow/rf-detr
- RF-DETR Nano ONNX: https://huggingface.co/onnx-community/rfdetr_nano-ONNX
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- PP-OCRv6 tiny det ONNX: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx
- Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
- Depth Anything V2 Small ONNX: https://huggingface.co/onnx-community/depth-anything-v2-small
- NAFNet: https://github.com/megvii-research/NAFNet
- NAFNet deblurring ONNX: https://huggingface.co/opencv/deblurring_nafnet
- Artículo arXiv referenciado en los tags: https://arxiv.org/abs/2507.05595
