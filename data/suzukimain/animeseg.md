# suzukimain/AnimeSeg

## Resumen

AnimeSeg es un paquete de segmentación de personajes de anime desarrollado por el usuario suzukimain, distribuido como librería de Python (`anime_seg`) y con pesos alojados en Hugging Face. El modelo resuelve dos tareas concretas: la segmentación semántica de personajes de anime en 12 clases (fondo, piel, cara, pelo, ojos, cejas, nariz, boca, ropa y accesorios) y la eliminación de fondo de imágenes de personajes. La implementación principal combina Mask2Former sobre backbone Swin (L o B) y una variante legacy basada en DINOv2-Large con U-Net++, ambos ajustados con LoRA sobre un conjunto de 12-13 clases.

La relevancia actual del proyecto radica en su uso práctico como pipeline listo para producción en tareas de post-procesado de ilustración anime: generación de máscaras por región facial, aislamiento de personajes para composición y eliminación de fondo. El repositorio ocupa 5,4 GB y acumula 3.858 descargas. La versión por defecto es Mask2Former v4 (Swin-L, 12 clases); existe además una variante experimental AnimeSeg-Next (0.5.0a2) con segmentación en 37 partes y estimación de profundidad, restringida a investigación no comercial.

La licencia del conjunto de pesos no está declarada por el autor; las licencias mostradas corresponden a los proyectos upstream (Mask2Former con modelos CC BY-NC 4.0, DINOv2 y anime-segmentation con Apache-2.0). Un cambio incompatible de API está anunciado para la versión 0.5.0, que reorientará la interfaz hacia `from_pretrained()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask2Former con backbone Swin-L (v4) o Swin-B (v3); DINOv2-Large + U-Net++ con LoRA (v2, legacy) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; pesos en safetensors |
| Idiomas soportados | no disponible (entrada de imagen) |
| Licencia | No declarada por el autor para el conjunto. Upstream: Mask2Former (MIT en codigo, CC BY-NC 4.0 en modelos descargables), DINOv2 (Apache-2.0), anime-segmentation (Apache-2.0) |
| Formato de pesos | safetensors |
| Tarea (pipeline) | image-segmentation |
| Libreria | transformers / anime_seg |
| Tamano del repositorio | 5,4 GB |
| Version recomendada | Mask2Former v4 (`models/anime_seg_mask2former_v4.safetensors`) |
| Clases de salida | 12 en Mask2Former; 13 en DINOv2 (incluye `unknown`) |

## Arquitectura y entrenamiento

El modelo principal (Mask2Former v4) utiliza la arquitectura Mask2Former de segmentación universal con backbone Swin-Large, heredado del checkpoint `facebook/mask2former-swin-large-ade-semantic`. La variante v3 usa Swin-Base. La salida es una máscara semántica de 12 clases con colores RGB prefijados: background (0,0,0), skin (255,220,180), face (100,150,255), hair_main (255,0,0), left_eye (0,255,255), right_eye (255,255,0), left_eyebrow (150,255,0), right_eyebrow (0,255,100), nose (255,140,0), mouth (255,0,150), clothes (180,0,255) y accessory (128,128,0). La variante legacy DINOv2 v2 usa un backbone DINOv2-Large con cabeza U-Net++, ajustada mediante LoRA, y produce 13 clases añadiendo `unknown` como ID 12.

El entrenamiento se realiza mediante fine-tuning con LoRA sobre imágenes de personajes de anime, pero la model card no especifica el número de imágenes, los tokens (no aplica a modelos de visión) ni la composición exacta del dataset. No se menciona RLHF ni DPO, lo cual es coherente con una tarea discriminativa de segmentación. El pipeline de eliminación de fondo (BgRemover) es una copia sin modificar de `skytnt/anime-seg`, bajo licencia Apache-2.0.

La versión experimental AnimeSeg-Next (0.5.0a2) añade segmentación en 37 partes y estimación de profundidad; se distribuye únicamente para investigación no comercial según la documentación del repositorio (`docs/Research.md`).

## Capacidades

- Segmentación semántica de personajes de anime en 12 clases (fondo, piel, cara, pelo principal, ojos, cejas, nariz, boca, ropa, accesorios).
- Variante DINOv2 con 13 clases, incluyendo la clase `unknown` para píxeles fuera de las categorías definidas.
- Eliminación de fondo de imágenes de personajes mediante el pipeline `from_bg_remover()` (basado en `skytnt/anime-seg`).
- Control flexible del tamaño de salida: por defecto conserva la resolución de entrada; permite fijar `width` y `height` de forma independiente.
- Carga selectiva de archivos de pesos concretos desde el repositorio HF mediante `filename` (por ejemplo `models/anime_seg_mask2former_v3.safetensors`).
- Soporte de entrada con `PIL.Image` además de rutas de fichero.
- Integración con el ecosistema `transformers` y ejecución en GPU (`.to("cuda")`).
- No dispone de capacidades generativas, de texto, tool calling ni agentes: es un modelo estrictamente de segmentación de imagen.

## Casos de uso

- Aislamiento de personajes para composición gráfica: usar `from_mask2former()` para obtener una máscara por clase y componer el personaje sobre fondos nuevos o escenas distintas, manteniendo separadas las regiones de ropa, pelo y accesorios.
- Eliminación de fondo en pipeline de merchandising: aplicar `from_bg_remover()` a ilustraciones de personajes para producir PNG con transparencia, adecuado para impresión o catálogo web.
- Edición selectiva por región de la cara: gracias a las clases `left_eye`, `right_eye`, `left_eyebrow`, `right_eyebrow`, `nose` y `mouth`, se puede recolorear o reiluminar cada elemento facial de forma independiente en herramientas de retoque.
- Recoloreado de pelo o ropa: la separación explícita de `hair_main`, `clothes` y `accessory` permite cambiar paletas o aplicar texturas solo en esas regiones sin afectar a la piel o la cara.
- Extracción de máscaras para animación o rigging: las máscaras por clase sirven como entrada para segmentar articulaciones o partes del personaje en pipelines de animación 2D (por ejemplo, separar cabeza, cuerpo y ropa).
- Automatización de verificación en plataformas de contenido: detectar si una imagen contiene figuras de personaje y obtener la delimitación exacta para moderación, indexado o filtrado por cantidad de personaje visible.
- Generación de datasets anotados: usar el modelo para preetiquetar imágenes nuevas y acelerar la anotación humana en la construcción de datasets propios de segmentación de anime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y los recursos asociados no reportan métricas como mIoU, Dice, F1 por clase ni tiempos de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con backbone Swin-L (Mask2Former v4) y pesos en safetensors de 5,4 GB totales de repositorio, es esperable necesitar entre 2 y 4 GB de VRAM para inferencia en precisión mixta en una GPU moderna, aunque no hay cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de backbone, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores; para producción en lote, A100 o H100. No hay validación publicada.
- Cabe en consumer GPU: probablemente sí, dado el tamaño del backbone Swin-L y la naturaleza de segmentación, pero no hay datos oficiales.
- Opciones de despliegue: la librería `anime_seg` (e `AnimeSegPipeline`) es la vía principal. No se mencionan exportaciones a ONNX, TensorRT ni compatibilidad con vLLM/TGI/llama.cpp (no aplican a segmentación de imagen). El tag `endpoints_compatible` sugiere uso a través de Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnimeSeg Mask2Former v4 | Segmentación de personaje anime | Mask2Former Swin-L | 12 | No declarada (upstream CC BY-NC 4.0) | HF `suzukimain/AnimeSeg` + pip `anime_seg` |
| AnimeSeg DINOv2 v2 (legacy) | Segmentación de personaje anime | DINOv2-Large + U-Net++ | 13 | No declarada (upstream Apache-2.0) | HF `suzukimain/AnimeSeg` |
| `skytnt/anime-seg` | Eliminación de fondo de personaje | U-Net / arquitectura propia | 1 (personaje vs fondo) | Apache-2.0 | HF `skytnt/anime-seg` |
| `facebook/mask2former-swin-large-ade-semantic` | Segmentación semántica general (ADE20K) | Mask2Former Swin-L | 150 clases ADE20K | CC BY-NC 4.0 (modelos) | HF `facebook/mask2former-swin-large-ade-semantic` |

AnimeSeg se diferencia de `skytnt/anime-seg` en que este último solo separa personaje y fondo (1 máscara binaria) mientras AnimeSeg produce partición semántica en 12 clases. Frente a los Mask2Former genéricos de ADE20K, AnimeSeg está especializado en ilustración anime y produce una taxonomía diseñada para esa tipología de imagen.

## Limitaciones y advertencias

- Licencia no declarada por el autor para el conjunto de pesos; la reutilización comercial puede ser problemática al heredar upstream CC BY-NC 4.0 en el caso de Mask2Former v4 y v3.
- La variante AnimeSeg-Next (37 partes y profundidad) está restringida explícitamente a investigación no comercial.
- Riesgo de degradación en personajes no anime (fotografía, cartoon occidental, 3D), ya que el modelo está entrenado con ilustraciones de anime.
- Ambigüedad entre clases `skin` y `face`, o `hair_main` y `accessory`, en ilustraciones estilizadas con iluminación no estándar; no hay métricas por clase publicadas.
- La clase `unknown` solo existe en la variante DINOv2; en Mask2Former los píxeles fuera de las 12 categorías se fuerzan a una de ellas.
- No hay cuantizaciones publicadas (GGUF, ONNX), lo que limita el despliegue en CPU o entornos sin PyTorch.
- Cambio incompatible anunciado en la versión 0.5.0 de la librería (API basada en `from_pretrained()`); conviene fijar `anime_seg<0.5` en producción si se depende de la API 0.4.x.
- El constructor por defecto de `AnimeSegPipeline()` está deprecado; usar `from_mask2former()`, `from_dinoV2()` o `from_bg_remover()`.
- No hay datos de sesgo demográfico o cultural más allá de la propia naturaleza del dominio anime.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/suzukimain/AnimeSeg
- Repositorio GitHub: https://github.com/suzukimain/AnimeSeg
- Documentación de investigación (AnimeSeg-Next): https://github.com/suzukimain/AnimeSeg/blob/v0.5.0a2/docs/Research.md
- Avisos de terceros (THIRD_PARTY_NOTICES.md): https://github.com/suzukimain/AnimeSeg/blob/preview/THIRD_PARTY_NOTICES.md
- PyPI del paquete `anime_seg`: https://pepy.tech/project/anime_seg
- Releases: https://github.com/suzukimain/AnimeSeg/releases
- Upstream `skytnt/anime-seg`: https://huggingface.co/skytnt/anime-seg
- Proyecto `anime-segmentation` (SkyTNT): https://github.com/SkyTNT/anime-segmentation
- Upstream Mask2Former: https://github.com/facebookresearch/Mask2Former
- Model Zoo de Mask2Former: https://github.com/facebookresearch/Mask2Former/blob/main/MODEL_ZOO.md
- Upstream DINOv2: https://github.com/facebookresearch/dinov2
- Mask2Former Swin-L ADE20K: https://huggingface.co/facebook/mask2former-swin-large-ade-semantic
- Mask2Former Swin-B ADE20K: https://huggingface.co/facebook/mask2former-swin-base-ade-semantic
- DINOv2-Large: https://huggingface.co/facebook/dinov2-large
