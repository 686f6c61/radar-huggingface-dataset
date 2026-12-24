# withevergrow/justedit-models

## Resumen
El repositorio `withevergrow/justedit-models` es una colección de modelos de visión por computador en formato ONNX (~1,5 GB en total) que el estudio de diseño y PDF JustEdit, que se ejecuta íntegramente en el navegador, descarga bajo demanda para ejecutar tareas locales sin subir datos a ningún servidor. No se trata de un modelo único: agrupa redes de segmentación, estimación de profundidad, detección facial, OCR (Tesseract) y segmentación de escenas, cada una con su propia licencia y author original.

El repositorio actúa como espejo redistribuidor de trabajo ya publicado por terceros (U²-Net, BiRefNet, Depth Anything V2 Small, MediaPipe, EfficientViT-Seg, RTMDet-Ins, Tesseract y PaddleOCR), a veces convertido o cuantizado (int8, fp16, q4) para su uso en el navegador. La aplicación verifica el SHA-256 y el tamaño de cada archivo descargado y lo almacena en el dispositivo del usuario.

Es relevante para desarrolladores que necesiten pipelines de edición de imagen o PDF completamente on-device: la colección cubre eliminación de fondo, mapa de profundidad, landmarks faciales, segmentación multiclass y OCR en 119 idiomas, todo con licencias permisivas (Apache-2.0 y MIT) y sin dependencia de backend.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Colección de modelos: U²-Net, BiRefNet, Depth Anything V2 Small, MediaPipe Face/Blendshapes, EfficientViT-Seg B2, RTMDet-Ins small, Tesseract LSTM, PaddleOCR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es el conjunto una arquitectura MoE) |
| Longitud de contexto | no disponible (modelos de visión, no transformers de texto) |
| Tipos de cuantizacion | int8 (U²-Net), fp16 (BiRefNet), q4 (Depth Anything V2 Small), pesos 8-bit (EfficientViT, RTMDet-Ins) |
| Idiomas soportados | OCR en 119 idiomas (Tesseract `tessdata_fast`) y 118 en `tessdata_best`; resto de modelos no aplica idioma |
| Licencia | per-file-open-licences (Apache-2.0 y MIT por archivo; texto en `licenses/`) |
| Formato de pesos | ONNX, `.traineddata` de Tesseract, `.dict.txt` de PaddleOCR |

## Arquitectura y entrenamiento
Cada archivo corresponde a una arquitectura distinta de visión por computador. U²-Net y su variante `human_seg` son redes encoder-decoder de segmentación de saliencia; BiRefNet es una red de segmentación de alta resolución (1024 px) en fp16; Depth Anything V2 Small es un modelo de estimación de profundidad monoocular en formato q4; MediaPipe aporta detector facial, landmarker y blendshapes; EfficientViT-Seg B2 (entrenada sobre ADE20K con 150 clases agregadas en nueve áreas) y RTMDet-Ins small (COCO, instancias de personas, animales y vehículos) construyen los mapas de escena; Tesseract y PaddleOCR cubren el OCR.

Este repositorio no ha entrenado ningún modelo: redistribuye pesos originales, en algunos casos convertidos a ONNX o cuantizados. Los detalles de entrenamiento (tokens, datasets, RLHF) no aplican a modelos de visión de este tipo y no están documentados en la información disponible.

## Capacidades
- Eliminación de fondo con tres niveles de calidad: U²-Net small (Fast), U²-Net / U²-Net human segmentation int8 (More detail y People) y BiRefNet / BiRefNet lite fp16 (Better y Best).
- Estimación de profundidad monoocular con Depth Anything V2 Small.
- Detección de rostro, landmarks faciales y blendshapes mediante MediaPipe.
- Segmentación multiclass de selfies (cabello y piel) con MediaPipe Selfie Multiclass.
- Segmentación de escenas en nueve áreas para iluminación con EfficientViT-Seg B2.
- Segmentación de instancias de personas, animales y vehículos con RTMDet-Ins small.
- OCR en documentos escaneados en 119 idiomas (Tesseract `tessdata_fast`) y 118 (Tesseract `tessdata_best`), con listas de caracteres adicionales de PaddleOCR para árabe, devanagari, coreano y otros.
- Ejecución on-device en navegador con verificación SHA-256 y tamaño del archivo descargado.
- No incluye generación de texto, tool calling, razonamiento, agentes ni capacidades conversacionales: no es un LLM.

## Casos de uso
- Edición de PDF y documentos escaneados: el pipeline de OCR con `tessdata_fast`/`tessdata_best` permite extraer texto seleccionable de PDFs escaneados sin servidor, útil para visores y editores en el navegador.
- Herramientas de recorte para diseñadores: U²-Net y BiRefNet eliminan fondos con distintos compromisos de calidad/velocidad; el app puede elegir dinámicamente el modelo según la GPU del usuario.
- Retoque fotográfico basado en profundidad: Depth Anything V2 Small permite generar mapas de profundidad para efectos de desenfoque de fondo o ajustes de iluminación por plano.
- Maquillaje o filtros faciales: MediaPipe Face Landmarker y Blendshapes habilitan seguimiento facial en vídeo o imagen para superposiciones, stickers o corrección estética.
- Separación de cabello y piel en retratos: MediaPipe Selfie Multiclass aísla regiones para ajustar color o textura en flujos de edición.
- Reiluminación y composición por escena: EfficientViT-Seg (nueve áreas) y RTMDet-Ins small permiten identificar cielo, suelo, personas, vehículos, etc., y aplicar ajustes de luz o color por región.
- Procesado por lotes off-device: los ONNX pueden cargarse en `onnxruntime` fuera del navegador para pipelines de segmentación/OCR en servidores o portátiles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; depende del modelo concreto (U²-Net small ronda decenas de MB, BiRefNet fp16 a 1024 px requiere varios cientos de MB, Depth Anything V2 Small q4 es muy ligero). El repositorio completo suma ~1,5 GB.
- GPU recomendadas: para los modelos fp16 (BiRefNet) se recomienda GPU con al menos 4 GB; el resto (int8/q4) funciona razonablemente en cualquier GPU moderna o incluso en CPU.
- Cabe en consumer GPU: sí; el diseño de la aplicación apunta a ejecución en navegador con WebGPU/WebAssembly, por lo que modelos cuantizados como U²-Net int8 o Depth Anything V2 q4 están pensados para equipos de consumo.
- Opciones de despliegue: `onnxruntime-web` (navegador), `onnxruntime` (Python/C++), cualquier runtime compatible con ONNX (OpenVINO, TensorRT, ONNX Runtime Mobile). Para OCR: Tesseract / `tesseract.js`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Tipo | Contexto equivalente | Licencia | Disponibilidad |
|---|---|---|---|---|
| JustEdit models (este repo) | Colección ONNX: segmentación, depth, face, OCR | N/A (visión) | Apache-2.0 y MIT por archivo | Hugging Face, 1,5 GB |
| rembg | Eliminación de fondo ONNX (U²-Net) | N/A | MIT (código), Apache-2.0 (pesos) | Hugging Face / GitHub |
| BiRefNet oficial (ZhengPeng7) | Segmentación de alta resolución | N/A | MIT | Hugging Face |
| Depth Anything V2 oficial | Estimación de profundidad | N/A | Apache-2.0 / MIT según variante | Hugging Face |

El valor diferencial de este repositorio es la curaduría de modelos ligeros ya cuantizados y verificados por hash, orientados a un navegador; los modelos originales suelen ser más pesados o no incluyen conversiones ONNX.

## Limitaciones y advertencias
- Es una redistribución de pesos de terceros: los derechos y licencias corresponden a los autores originales (U²-Net, BiRefNet, Depth Anything, MediaPipe, EfficientViT, RTMDet, Tesseract, PaddleOCR); consultar cada licencia antes de uso comercial.
- La licencia `per-file-open-licences` implica que un uso deba verificar el archivo concreto que se va a emplear, no una licencia única del repo.
- No hay información sobre idiomas, benchmarks ni métricas de calidad en la model card.
- Algunos modelos (p. ej. BiRefNet en fp16 a 1024 px) pueden ser lentos o inviables en dispositivos sin WebGPU.
- Los checksums SHA-256 son parte del protocolo de carga en JustEdit; si se usa el repositorio fuera de la aplicación, esa verificación hay que implementarla.
- El modelo no es un LLM ni un modelo multimodal generativo; no se debe esperar razonamiento, generación de texto ni tool calling.
- Cualquier problema con un archivo debe reportarse en el issue tracker del repositorio GitHub de JustEdit.

## Enlaces
- Hugging Face: https://huggingface.co/withevergrow/justedit-models
- Repositorio JustEdit: https://github.com/withevergrow/justedit
- Lista de licencias y checksums: https://github.com/withevergrow/justedit/blob/main/assets/vendor/LICENSES.md
- Configuración de modelos: https://github.com/withevergrow/justedit/blob/main/assets/data/models.json
- Issues: https://github.com/withevergrow/justedit/issues
- U²-Net: https://github.com/xuebinqin/U-2-Net
- rembg: https://github.com/danielgatis/rembg
- BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
- Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- MediaPipe Face Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- MediaPipe Image Segmenter: https://ai.google.dev/edge/mediapipe/solutions/vision/image_segmenter
- EfficientViT: https://github.com/mit-han-lab/efficientvit
- EfficientViT-Seg en HF: https://huggingface.co/han-cai/efficientvit-seg
- MMDetection: https://github.com/open-mmlab/mmdetection
- RTMDet-Ins ONNX: https://huggingface.co/tori29umai/rtmdet-ins-onnx-person-masks
- tessdata_fast: https://github.com/tesseract-ocr/tessdata_fast
- tessdata_best: https://github.com/tesseract-ocr/tessdata_best
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
