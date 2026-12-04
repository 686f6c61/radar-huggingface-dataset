# suryatmodulus/BEN3

## Resumen

BEN3 (Background Erase Network 3) es un modelo de segmentación de imagen y vídeo orientado a la eliminación de fondos y a la generación de máscaras de primer plano, desarrollado por BackgroundErase / Prama LLC. Se construye sobre un codificador visual DINOv3 y sobre la investigación en segmentación multi-hipótesis del grupo, presentada en el artículo MHFNet. El modelo resuelve el problema de la segmentación dicotómica de imágenes (DIS), es decir, separar con precisión el sujeto del fondo preservando detalles finos como pelo, bordes semitransparentes o contornos complejos.

El repositorio público contiene el generador multi-hipótesis de BEN3, junto con los pesos, el código de inferencia y soporte para procesamiento por lotes de imágenes y para segmentación de vídeo con salida transparente (WebM VP9) o con fondo sólido (MP4). La red de fusión multi-hipótesis propietaria, que mejora la calidad de segmentación y el refinamiento de bordes, no se incluye en esta release abierta y solo está disponible vía demo web, API o licencia on-device.

La relevancia actual del modelo radica en su enfoque de segmentación de alta calidad con licencia MIT para el generador público, su soporte nativo de vídeo y su encaje en flujos de producción de edición, generación de contenido y pipelines de visión por computador. El tamaño del repositorio es de aproximadamente 0,5 GB y la librería de referencia es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual DINOv3 con generador de segmentación multi-hipótesis (MHFNet en la variante completa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), cargado mediante `pytorch_model_hub_mixin` |

## Arquitectura y entrenamiento

BEN3 se apoya en un codificador visual DINOv3 y en un generador de segmentación multi-hipótesis: el modelo produce varias hipótesis de máscara y, en la versión completa, una red de fusión propietaria (MHFNet) las combina para obtener la máscara final. La release pública incluye el generador y el código de inferencia, pero no la red de fusión. El pipeline declarado es `image-segmentation` y la implementación se distribuye como paquete Python (`ben3`) instalable desde GitHub, con soporte para inferencia en GPU vía CUDA.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). La innovación técnica destacable es el enfoque multi-hipótesis con fusión, evaluado en el benchmark DIS5K, junto con el soporte integrado de segmentación de vídeo con salida transparente y muxing de audio mediante `ffmpeg`.

## Capacidades

- Segmentación de primer plano en imágenes individuales, devolviendo primer plano y máscara.
- Inferencia por lotes sobre listas de imágenes.
- Segmentación de vídeo con salida transparente en WebM VP9 y muxing de audio opcional.
- Segmentación de vídeo con fondo sólido configurable (por ejemplo, blanco) en MP4.
- Generación de máscaras de alta calidad orientadas a detalles finos (pelo, bordes, contornos complejos).
- Reemplazo de fondo en imágenes y vídeo.
- Segmentación dicotómica de imágenes (DIS) como tarea principal.
- No dispone de capacidades de texto, tool calling, agentes ni razonamiento multi-paso; es un modelo puramente visual.

## Casos de uso

- Eliminación de fondos en fotografía de producto: el modelo genera primer plano y máscara con preservación de bordes, adecuado para catálogos de e-commerce donde se requiere consistencia y detalle en contornos.
- Generación de vídeo con transparencia para postproducción: `segment_video` con salida WebM VP9 y audio permite integrar al sujeto en composiciones sin fondo directamente en editores compatibles.
- Reemplazo de fondo en vídeo corporativo o educativo: la salida MP4 con `rgb_value` configurable facilita generar versiones con fondo blanco o de marca sin postproceso manual.
- Procesamiento por lotes en pipelines de visión: la inferencia batched permite procesar grandes volúmenes de imágenes en servidores con GPU, integrándose en flujos automatizados de limpieza o etiquetado.
- Preprocesado para modelos generativos: las máscaras de BEN3 pueden alimentar pipelines de inpainting o generación de imagen condicionada, mejorando la separación sujeto-fondo antes de la generación.
- Herramientas de edición para creadores: integración en aplicaciones de escritorio o web que necesiten recorte automático de sujetos con calidad de detalle, gracias a la licencia MIT del generador público.
- Investigación en segmentación dicotómica: el generador sirve como base reproducible para experimentar con estrategias multi-hipótesis y comparar con MHFNet en DIS5K.

## Benchmarks y rendimiento

Los resultados publicados corresponden al framework de investigación MHFNet (con red de fusión), no al generador BEN3 liberado en este repositorio. Sobre DIS-TE1–4 (2.000 imágenes de test):

| Metodo | Weighted F ↑ | Max F ↑ | MAE ↓ | S-measure ↑ | Mean E-measure ↑ |
|:---|:---:|:---:|:---:|:---:|:---:|
| IS-Net | 0.725 | 0.799 | 0.070 | 0.819 | 0.858 |
| InSPyReNet | 0.838 | 0.891 | 0.039 | 0.900 | 0.922 |
| BiRefNet | 0.858 | 0.900 | 0.035 | 0.901 | 0.934 |
| GenPercept | 0.856 | 0.875 | 0.036 | 0.885 | 0.939 |
| MVANet | 0.861 | 0.908 | 0.035 | 0.904 | 0.938 |
| DiffDIS | 0.892 | 0.911 | 0.027 | 0.905 | 0.951 |
| PDFNet-L | 0.876 | 0.915 | 0.030 | 0.916 | 0.944 |
| S3OD (Original) | 0.890 | 0.919 | 0.029 | 0.912 | 0.949 |
| S3OD (Retrained) | 0.892 | 0.920 | 0.028 | 0.919 | 0.948 |
| MHFNet (Ours) | 0.905 | 0.922 | 0.026 | 0.923 | 0.952 |

Según la model card, la fusión multi-hipótesis eleva el weighted F de 0,8915 a 0,9054 y reduce el MAE de 0,0277 a 0,0255 frente a la selección de una única hipótesis del mismo generador reentrenado. No se han publicado resultados de benchmarks del generador BEN3 público de forma aislada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB, por lo que el modelo cabe holgadamente en GPUs de consumo, aunque la VRAM real depende de la resolución de entrada y del tamaño de lote.
- GPU recomendadas: cualquier GPU CUDA compatible con PyTorch; el código de ejemplo usa `device="cuda"`.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, aunque no se confirma en la documentación.
- Opciones de despliegue: paquete Python `ben3` (instalación vía `pip install git+https://github.com/PramaLLC/BEN3.git`) o carga directa desde el repositorio con `BEN3("ben3.pth", device="cuda")`. Requiere `ffmpeg` y `ffprobe` para salida WebM transparente y muxing de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Weighted F (DIS-TE) | MAE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEN3 (generador público) | Segmentación multi-hipótesis con DINOv3 | no disponible (sin fusión) | no disponible | MIT | Hugging Face + GitHub |
| MHFNet (BEN3 completo) | Segmentación multi-hipótesis con fusión | 0.905 | 0.026 | Propietaria | Demo web, API, licencia on-device |
| BiRefNet | Segmentación dicotómica | 0.858 | 0.035 | no disponible en la información | Público |
| InSPyReNet | Segmentación de saliencia | 0.838 | 0.039 | no disponible en la información | Público |
| S3OD (Retrained) | Segmentación dicotómica | 0.892 | 0.028 | no disponible en la información | Público |

## Limitaciones y advertencias

- La red de fusión multi-hipótesis, responsable de la mejora de calidad reportada, no se incluye en la release pública; los benchmarks de MHFNet no deben atribuirse al generador BEN3 liberado.
- No se especifican sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar posibles sesgos demográficos o de dominio.
- Riesgo de fallos en escenarios con fondos ambiguos, sujetos semitransparentes o imágenes de baja calidad; no hay métricas publicadas del generador aislado.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; su uso está acotado a imagen y vídeo.
- La licencia MIT aplica al generador público, pero el uso de la versión completa requiere licencia comercial o acceso vía API.
- Para salida de vídeo transparente y muxing de audio es obligatorio disponer de `ffmpeg` y `ffprobe` en el entorno.
- No se han publicado requisitos de hardware ni latencias oficiales, por lo que el dimensionamiento en producción debe validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/BEN3
- Repositorio GitHub: https://github.com/PramaLLC/BEN3/
- Artículo MHFNet (arXiv): https://arxiv.org/abs/2611.38399
- Artículo adicional citado (arXiv): https://arxiv.org/abs/2510.21605
- Sitio web: https://backgrounderase.com/
- Documentación de API: https://backgrounderase.com/docs
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/PramaLLC/BEN3
- Vídeo demo: https://www.youtube.com/watch?v=zXS0MacHUfs
