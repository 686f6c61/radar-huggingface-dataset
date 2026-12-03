# PramaLLC/BEN3

## Resumen

BEN3 (Background Erase Network 3) es un modelo de segmentación de imagen y vídeo orientado a la eliminación de fondos, desarrollado por BackgroundErase / Prama LLC. Se presenta como la tercera generación de su familia de modelos de *background removal* y está construido sobre un codificador visual DINOv3 combinado con un generador de segmentación multi-hipótesis, lo que le permite producir máscaras de primer plano de alta calidad y preservar detalles finos como pelo, bordes semitransparentes o contornos complejos.

El modelo se distribuye en dos variantes: una versión abierta (este repositorio, con licencia MIT) que incluye los pesos del generador multi-hipótesis y el código de inferencia, y una versión comercial completa que añade una red propietaria de fusión de hipótesis (MHFNet) con mejor refinamiento de bordes y preservación de detalle. La versión pública permite inferencia sobre imágenes individuales, lotes de imágenes y vídeo, con salida en WebM transparente o MP4 con fondo sólido.

La relevancia actual del modelo radica en su enfoque multi-hipótesis: en lugar de una única predicción de máscara, el generador produce varias hipótesis que pueden fusionarse para mejorar la segmentación. Los resultados publicados de MHFNet en el benchmark DIS5K (DIS-TE) lo sitúan por delante de alternativas como BiRefNet, MVANet o DiffDIS en F-measure ponderada y MAE, aunque esos números corresponden al marco de investigación completo y no al generador autónomo liberado en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual DINOv3 con generador de segmentación multi-hipótesis (MHFNet en la variante completa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`ben3.pth`), cargable mediante `pytorch_model_hub_mixin` |

## Arquitectura y entrenamiento

BEN3 se basa en un codificador visual DINOv3 y en un generador de segmentación multi-hipótesis. El enfoque multi-hipótesis consiste en generar varias máscaras candidatas para la misma imagen y seleccionar o fusionar la mejor, lo que mejora la robustez en escenarios difíciles (objetos con bordes finos, transparencias, oclusiones parciales). La variante comercial añade MHFNet, una red de fusión de hipótesis que combina las candidatas para refinar bordes y preservar detalle fino; esta red no está incluida en la liberación pública.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de segmentación). La documentación menciona investigación previa en segmentación multi-hipótesis y remite al paper de MHFNet (arXiv:2611.38399) para los detalles completos de evaluación y arquitectura.

## Capacidades

- Segmentación de primer plano en imágenes individuales, con salida de primer plano recortado y máscara.
- Inferencia por lotes sobre listas de imágenes.
- Segmentación de vídeo con salida en WebM transparente (VP9) o MP4 con fondo sólido configurable.
- Mezcla de audio en la salida de vídeo (requiere `ffmpeg` y `ffprobe`).
- Reemplazo de fondo en imágenes y vídeo.
- Generación de máscaras multi-hipótesis (el generador produce varias hipótesis; la fusión óptima queda en la variante comercial).
- Preservación de detalles finos orientada a *background removal* de calidad profesional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto; es un modelo puramente visual.

## Casos de uso

- Eliminación de fondos en fotografía de producto: el modelo genera máscaras de primer plano con preservación de bordes, adecuado para catálogos de e-commerce donde se requiere recorte limpio sobre fondo blanco o transparente.
- Generación de vídeo con transparencia para postproducción: `segment_video` con `webm=True` produce VP9 con canal alfa, útil para composición en editores de vídeo sin trabajo manual de rotoscopia.
- Reemplazo de fondo en tiempo de producción: la salida MP4 con `rgb_value` configurable permite generar variantes con fondos corporativos o de marca de forma automatizada.
- Procesamiento por lotes de imágenes: la inferencia por lotes (`model.inference([...])`) permite recortar grandes volúmenes de imágenes en pipelines de preprocesado.
- Creación de avatares y contenido para streaming: la segmentación de vídeo con fondo transparente facilita integrar al sujeto sobre escenas virtuales.
- Automatización de flujos de diseño gráfico: integración del paquete `ben3` en scripts para generar máscaras y primeros planos reutilizables en herramientas de diseño.
- Preprocesado para otros modelos de visión: las máscaras generadas pueden alimentar etapas posteriores de reconocimiento o edición de imagen.

## Benchmarks y rendimiento

Los resultados publicados corresponden a MHFNet, el marco de investigación completo, no al generador autónomo liberado en este repositorio. Sobre DIS-TE1–4 (2.000 imágenes de test):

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

La fusión multi-hipótesis mejora la F-measure ponderada de 0.8915 a 0.9054 y reduce el MAE de 0.0277 a 0.0255 frente a la selección de una sola hipótesis del mismo generador reentrenado. No se han publicado resultados de benchmarks del generador BEN3 autónomo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB, lo que sugiere un modelo de tamaño moderado que probablemente cabe en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible; el ejemplo de la model card usa `device="cuda"` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la documentación.
- Opciones de despliegue: paquete Python `ben3` (instalable desde GitHub), carga directa desde el repositorio de Hugging Face con `BEN3.from_pretrained`, o instanciación con `BEN3("ben3.pth")`. Requiere `ffmpeg` y `ffprobe` para salida WebM transparente y mezcla de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Licencia | Weighted F (DIS-TE) | MAE (DIS-TE) | Disponibilidad |
|---|---|---|---|---|---|
| BEN3 / MHFNet | Segmentación de primer plano imagen y vídeo | MIT (versión abierta); comercial para la completa | 0.905 (MHFNet) | 0.026 (MHFNet) | Hugging Face, GitHub, API, demo |
| BiRefNet | Segmentación dicotómica | no disponible en la información | 0.858 | 0.035 | no disponible en la información |
| MVANet | Segmentación dicotómica | no disponible en la información | 0.861 | 0.035 | no disponible en la información |
| DiffDIS | Segmentación dicotómica | no disponible en la información | 0.892 | 0.027 | no disponible en la información |
| S3OD (Retrained) | Segmentación dicotómica | no disponible en la información | 0.892 | 0.028 | no disponible en la información |

Nota: los valores de BEN3 corresponden a MHFNet, la variante completa no incluida en la liberación pública; el generador abierto puede rendir por debajo de esas cifras.

## Limitaciones y advertencias

- La red de fusión multi-hipótesis (MHFNet) es propietaria y no está incluida en este repositorio; la calidad de la versión abierta puede ser inferior a la reportada en los benchmarks.
- Los resultados de DIS-TE corresponden al marco de investigación completo, no al generador autónomo; no deben atribuirse directamente a este repositorio.
- No se dispone de información sobre sesgos del modelo, rendimiento en dominios específicos (medicina, satélite, documentos) ni robustez ante imágenes adversas.
- Riesgo de errores de segmentación en objetos con transparencias complejas, bordes ambiguos o fondos de color similar al sujeto; no se documentan métricas de fallo.
- El modelo es puramente visual: no procesa texto ni soporta instrucciones en lenguaje natural.
- La licencia MIT permite uso comercial de la versión abierta, pero el uso de la variante completa requiere licencia o acceso a la API de pago.
- Para salida de vídeo transparente y mezcla de audio se requiere `ffmpeg` y `ffprobe` instalados en el entorno.
- No se especifican requisitos mínimos de hardware ni límites de resolución de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/PramaLLC/BEN3
- GitHub: https://github.com/PramaLLC/BEN3/
- Paper MHFNet: https://arxiv.org/abs/2611.38399
- Paper adicional referenciado: https://arxiv.org/abs/2510.21605
- Web oficial: https://backgrounderase.com/
- Documentación de API: https://backgrounderase.com/docs
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/PramaLLC/BEN3
- Vídeo demo: https://www.youtube.com/watch?v=zXS0MacHUfs
- Contacto comercial: sales@backgrounderase.com
