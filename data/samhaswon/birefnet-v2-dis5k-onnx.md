# samhaswon/BiRefNet-V2-DIS5K-ONNX

## Resumen

BiRefNet-V2-DIS5K-ONNX es una exportación cuantizada y optimizada del modelo de segmentación dicotómica BiRefNet-V2 Base DIS5K, desarrollado originalmente por ZhengPeng7 y adaptado a ONNX/TensorRT por el usuario samhaswon. El modelo genera una máscara de primer plano (foreground mask) a partir de una imagen RGB, separando el objeto principal del fondo con alta precisión, una tarea conocida como segmentación dicotómica de imágenes.

La arquitectura combina un encoder DINOv3 ViT-L con el decoder y módulos de atención característicos de BiRefNet-V2. La versión publicada aquí ofrece dos variantes optimizadas para inferencia en producción: Compact FP16 (627,6 MB) y Compact INT8 con cuantización weight-only por canal de salida (326,1 MB), esta última sin necesidad de imágenes de calibración.

Su relevancia ahora radica en que permite desplegar un modelo de segmentación de alta calidad (Mask IoU ≈ 0,886 sobre DIS-TE) en GPUs de consumo como la RTX 3060 con latencias de ~374 ms por imagen a 1024×1024, reduciendo el uso de memoria a 1.896 MiB frente a los 3.276 MiB de la versión FP16 upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con encoder DINOv3 ViT-L y decoder con atención compacta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1024×1024) |
| Tipos de cuantizacion | FP16 (compact-fp16.onnx) e INT8 weight-only por canal de salida (compact-weight-int8.onnx) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | dinov3-and-mit (DINOv3 License + MIT para BiRefNet-V2) |
| Formato de pesos | ONNX (compatible con TensorRT 10.16.1.11 y CUDA 12) |

## Arquitectura y entrenamiento

BiRefNet-V2-DIS5K emplea un backbone DINOv3 ViT-L como encoder visual, combinado con el decoder de segmentación dicotómica de BiRefNet-V2 que introduce módulos de atención multi-escala para refinar los bordes del objeto. La entrada es un único tensor NCHW de 1024×1024 con normalización ImageNet; la salida son logits a los que debe aplicarse una función sigmoide para obtener probabilidades de primer plano.

El entrenamiento se realizó sobre el dataset DIS5K (Dichotomous Image Segmentation 5K), que contiene 5.000 imágenes de alta resolución con anotaciones de alta calidad para segmentación de objetos únicos. No se dispone de información detallada sobre el número de tokens, composición exacta del dataset ni si se aplicó RLHF o DPO, ya que se trata de un modelo de visión. La exportación a ONNX incluye dos rutas optimizadas: una compacta en FP16 con atención y decoder re-exportados y otra en INT8 con cuantización weight-only por canal de salida en las proyecciones lineales del encoder, manteniendo activaciones en punto flotante sin calibración.

## Capacidades

- Segmentación dicotómica de imágenes: genera una máscara de primer plano limpia a partir de una imagen RGB.
- Alta resolución de trabajo: entrada fija de 1024×1024 píxeles.
- Salida en logits para aplicar sigmoide y obtener probabilidades por píxel.
- Inferencia optimizada para TensorRT con dos variantes (FP16 e INT8).
- Integración directa con pipelines ONNX Runtime o TensorRT.
- No soporta texto, tool calling, agentes ni capacidades multilingües (es un modelo puramente de visión).
- Compatible con exportación a distintos backends al estar en formato ONNX estándar.

## Casos de uso

- Eliminación de fondo en e-commerce: el modelo genera máscaras de primer plano precisas para recortar productos y sustituir fondos en catálogos, con una latencia de ~374 ms por imagen en RTX 3060 que permite procesar lotes completos en producción.
- Segmentación para edición de vídeo y foto: integrar el modelo en un pipeline de postproducción para aislar sujetos por fotograma, aprovechando la calidad de bordes que ofrece el decoder de BiRefNet-V2.
- Generación de datasets de entrenamiento: usar las máscaras producidas para pre-etiquetar automáticamente imágenes antes de un reentrenamiento de modelos propios, reduciendo el coste de anotación manual.
- Procesamiento de imágenes médicas o científicas donde se requiera separar un objeto principal del fondo: el modelo sirve como primer paso en pipelines de análisis, siempre que la tarea encaje en segmentación dicotómica.
- Aplicaciones de realidad aumentada y filtros: segmentar al usuario en tiempo real para superponer elementos virtuales, aunque la latencia de ~374 ms obliga a usar la variante INT8 y hardware específico si se busca más fluidez.
- Automatización en pipelines de diseño gráfico: recortar automáticamente logos, productos o personajes en flujos creativos donde se procesan miles de imágenes al día con una GPU de consumo.

## Benchmarks y rendimiento

Resultados medidos en RTX 3060 con batch 1 a 1024×1024, sobre los folds DIS-TE1 a DIS-TE4 (500 imágenes por fold para calidad, 2.000 por variante para latencia). Las métricas de latencia son tiempo de ejecución en TensorRT sin copias host/device ni preprocesado. Menor HCE y MAE son mejores.

| Variante | Mediana media (ms) | Pico GPU (MiB) | Mask IoU | Relaxed HCE | MAE |
|---|---:|---:|---:|---:|---:|
| Upstream FP16 | 739,92 | 3276 | 0,8857 | 678,13 | 0,02083 |
| Compact FP16 | 373,82 | 1896 | 0,8857 | 678,16 | 0,02084 |
| Compact INT8 | 374,06 | 1896 | 0,8859 | 678,53 | 0,02085 |

La variante INT8 reduce el tamaño del fichero ONNX en un ~48% (326,1 MB frente a 627,6 MB de Compact FP16) manteniendo latencia, memoria pico y calidad de máscara prácticamente idénticas. La versión Compact FP16 e INT8 obtienen ~374 ms frente a ~740 ms del upstream FP16 y liberan ~1,4 GiB de GPU pico.

## Requisitos de hardware

- VRAM estimada: ~1.896 MiB pico con las variantes Compact (FP16 o INT8); ~3.276 MiB con el upstream FP16, según las mediciones en RTX 3060.
- GPU probada: NVIDIA RTX 3060 (mediciones oficiales). Compatible con cualquier GPU NVIDIA que soporte TensorRT 10.16.1.11 y CUDA 12.
- Cabe en GPU de consumo: sí, en RTX 3060 o superior con 4 GB o más de VRAM en el caso de las variantes compactas.
- Formatos de despliegue: TensorRT (principal), ONNX Runtime y cualquier runtime compatible con ONNX.
- Construcción de motor: `trtexec --stronglyTyped --onnx=compact-weight-int8.onnx --saveEngine=model.engine`.
- Latencia estimada: ~374 ms por imagen a 1024×1024 en RTX 3060 con las variantes compactas.
- Throughput: no disponible explícitamente, pero con latencia de ~374 ms el throughput sería de ~2,67 imágenes por segundo por proceso en RTX 3060.
- Entrada obligatoria fija de 1024×1024 en NCHW; no hay soporte de resoluciones dinámicas en esta exportación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2-DIS5K-ONNX (este) | no disponible | 1024×1024 fija | dinov3-and-mit | Mask IoU 0,8857 en DIS-TE (RTX 3060) | Hugging Face, ONNX/TensorRT |
| BiRefNet-V2-DIS5K upstream (ZhengPeng7) | no disponible | 1024×1024 | dinov3 + MIT | Mask IoU 0,8857 en DIS-TE (RTX 3060) | Hugging Face, PyTorch |
| BiRefNet original (DIS) | no disponible | 1024×1024 | MIT | no disponible en la informacion | Hugging Face |
| SAM (Segment Anything) | no disponible | variable | Apache 2.0 | no disponible | Meta / Hugging Face |

La diferencia principal frente al modelo upstream es la optimización de despliegue (Compact FP16 e INT8, ~50% menos latencia y ~42% menos memoria pico) manteniendo la calidad de máscara.

## Limitaciones y advertencias

- Es un modelo puramente de visión: no tiene capacidades de texto, razonamiento, tool calling ni multilingües.
- La entrada está fijada a 1024×1024 en NCHW; imágenes de otras resoluciones deben redimensionarse antes, lo que puede afectar a la precisión en detalles finos.
- Los benchmarks se limitaron a DIS-TE1..DIS-TE4 en una RTX 3060; el rendimiento puede variar en otros dominios y hardware.
- La licencia combina DINOv3 License (con términos específicos del backbone de Meta) y MIT (BiRefNet-V2); es necesario revisar ambas antes de uso comercial, especialmente las condiciones de DINOv3.
- La salida son logits: es responsabilidad del integrador aplicar sigmoide y umbralizar correctamente.
- No hay datos publicados sobre sesgos, alucinaciones o comportamiento fuera del dominio DIS5K.
- Al ser un modelo exportado y cuantizado, existe riesgo residual de degradación en dominios distintos al evaluado; la variante INT8 muestra MAE ligeramente superior (0,02085 frente a 0,02083).
- Recomendaciones del autor: usar TensorRT 10.16.1.11 con CUDA 12 para reproducir las mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/samhaswon/BiRefNet-V2-DIS5K-ONNX
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Licencia BiRefNet-V2 (MIT): referenciada en el repo como LICENSE-BiRefNet-V2 (ver archivos del repositorio en Hugging Face)
- Términos DINOv3 (LICENSE-DINOv3.md dentro del repo del modelo)
- Repositorio BiRefNet (ZhengPeng7): no incluido como URL directa en la información disponible
