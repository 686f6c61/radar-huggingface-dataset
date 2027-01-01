# timm/naflexvit_huge_patch16_radio_v5.c_radio

## Resumen
C-RADIOv5-H es un codificador de características de imágenes desarrollado por NVIDIA, con parches de 16 × 16 y 651,6 millones de parámetros. Forma parte de la familia de modelos de visión aglomerativa RADIO, en la que un único backbone se destila desde cuatro profesores especializados para cubrir alineamiento imagen-texto, representación visual autosupervisada, segmentación y estimación de profundidad.

Esta ficha corresponde al checkpoint publicado por el proyecto timm (`timm/naflexvit_huge_patch16_radio_v5.c_radio`), que convierte el backbone original `nvidia/C-RADIOv5-H` a pesos nativos de timm en FP32 sin entrenamiento adicional. La implementación NaFlexViT acepta lotes con resoluciones y relaciones de aspecto variables mediante un pipeline de parches flexible, lo que resulta relevante para pipelines de visión que necesitan características densas y un resumen global con un único modelo.

El modelo no incluye los adaptadores de los profesores ni los decodificadores específicos de tarea, por lo que se emplea como extractor de características congelado o como base para sondas lineales y cabezales ligeros. Su relevancia actual radica en que unifica en un solo backbone capacidades que tradicionalmente requerían varios modelos (SigLIP2, DINOv3, SAM y Depth Anything), reduciendo coste de inferencia y mantenimiento en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT NaFlex (parches de 16 × 16, 1 token CLS y 8 tokens de registro) |
| Parametros totales | 651,6 M (651.645.440 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); rejilla posicional aprendida de 128 × 128 posiciones |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32; admite cuantización genérica de timm/PyTorch) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (convertidos a FP32 nativo de timm) |

Datos adicionales de la ficha del modelo: 738,8 GMACs y 970,8 M de activaciones a 512 × 512; entrada por defecto de 512 × 512 RGB; transformación normalizada con media y desviación estándar de OpenAI CLIP; tamaño del repositorio de 2,6 GB; revisión de origen `0f319589a7fffbcb60d8f4c3d91c12989c087028` en `nvidia/C-RADIOv5-H`.

## Arquitectura y entrenamiento
El backbone es un Vision Transformer con tokenización por parches de 16 × 16, un token CLS y ocho tokens de registro que preceden a los tokens de parche. La proyección de parches original, sin sesgo, se almacena como una capa lineal con sesgo inicializado a cero. El modelo conserva la rejilla posicional aprendida completa de 128 × 128 posiciones: una imagen de 512 × 512 emplea las 32 × 32 posiciones superiores izquierdas, y si algún lado supera los 2048 píxeles la rejilla se recorta a la relación de aspecto de la entrada y se redimensiona con interpolación bilineal (`align_corners=True`, sin antialiasing). Con `global_pool='token'` se devuelve el token CLS como resumen del backbone, mientras que `forward_features` devuelve la secuencia completa de tokens (por ejemplo, 1033 tokens de dimensión 1280 para una entrada de 512 × 512).

NVIDIA destiló el modelo Huge a partir de cuatro profesores: SigLIP2 So400m NaFlex (alineamiento imagen-texto), DINOv3-7B (representación visual), SAM ViT-H (segmentación) y Depth Anything 3 Mono-Large (profundidad). Los datos de entrenamiento corresponden al NV-CC-Img-Text-Dataset documentado por NVIDIA. El checkpoint de timm es una conversión directa de pesos sin entrenamiento adicional y omite los adaptadores de los profesores y los decodificadores específicos de tarea; para alineamiento texto-imagen zero-shot, captioning y decodificación de máscaras debe usarse el repositorio original NVlabs/RADIO. No se dispone de información sobre uso de RLHF o DPO en la información proporcionada.

## Capacidades
- Extracción de características de imagen: resumen global mediante token CLS (`forward_head(..., pre_logits=True)`) y características espaciales densas mediante la secuencia de tokens de parche (`tokens[:, num_prefix_tokens:]`).
- Mapas de características intermedios en formato NCHW para distintas profundidades (`forward_intermediates`).
- Procesamiento NaFlex: lotes con resoluciones y relaciones de aspecto variables, con entrada por defecto de 512 × 512 y lados múltiplos de 16.
- Alineamiento imagen-texto aprendido por destilación de SigLIP2, útil como base para clasificación zero-shot si se acompaña del adaptador y el codificador de texto de NVIDIA (no incluidos en este checkpoint).
- Representaciones aptas para segmentación semántica y estimación de profundidad mediante sondas lineales entrenadas.
- Representaciones aptas para recuperación y clasificación kNN sobre resúmenes normalizados.
- Capacidad de tool calling, agentes, razonamiento multi-paso, generación de texto y multilingüismo: no disponibles (modelo exclusivamente de visión, sin cabezal de lenguaje).

## Casos de uso
- Recuperación de imágenes por similitud: extraer el resumen CLS de 1280 dimensiones por imagen y construir un índice vectorial; el modelo sirve como codificador único para búsqueda visual sin necesidad de mantener varios backbones.
- Clasificación con sondas lineales: congelar el backbone y entrenar una regresión logística sobre los resúmenes normalizados para tareas de clasificación con pocas etiquetas, aprovechando la evaluación kNN reportada sobre ImageNet-1k.
- Segmentación semántica: usar los mapas de características intermedios en NCHW (por ejemplo, 1 × 1280 × 32 × 32 a 512 × 512) como entrada de un decodificador ligero, con resultados de referencia de 56,14 mIoU en ADE20K y 89,37 mIoU en Pascal VOC con sondas entrenadas.
- Estimación de profundidad monocular: emplear las características densas como entrada de un cabezal de regresión de profundidad, aprovechando la destilación desde Depth Anything 3 Mono-Large.
- Preprocesado en pipelines multimodales: sustituir varios codificadores (SigLIP2, DINOv3, SAM) por un único backbone de 651,6 M de parámetros para reducir el consumo de VRAM y la complejidad del despliegue.
- Análisis de imágenes de resolución variable: con NaFlex se pueden procesar lotes con distintas relaciones de aspecto sin reescalar todo a un cuadrado fijo, útil en documentos escaneados, imágenes médicas o satelitales con formatos heterogéneos.
- Etiquetado asistido y curación de datasets: generar embeddings para agrupar y deduplicar imágenes antes de entrenar otros modelos, usando el resumen CLS como descriptor compacto.

## Benchmarks y rendimiento
NVIDIA publica resultados para C-RADIOv5-B y C-RADIOv5-H. La clasificación zero-shot requiere el adaptador SigLIP2 y el codificador de texto de NVIDIA, no incluidos en este checkpoint; la evaluación kNN usa resúmenes normalizados del backbone y preserva la relación de aspecto con un lado corto de 512 píxeles; los resultados de segmentación emplean sondas lineales entrenadas.

| Benchmark | C-RADIOv5-B | C-RADIOv5-H |
|---|---:|---:|
| ImageNet-1k zero-shot top-1 (%) | 81,10 | 83,44 |
| ImageNet-1k kNN top-1 (%) | 85,12 | 86,63 |
| ADE20K segmentación semántica (mIoU) | 53,18 | 56,14 |
| Pascal VOC segmentación semántica (mIoU) | 88,20 | 89,37 |

No se han publicado en la información disponible resultados de benchmarks para esta conversión concreta de timm más allá de los datos de NVIDIA para el modelo de origen.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 2,6 GB solo para pesos, más activaciones (970,8 M de activaciones a 512 × 512, es decir, unos 3,9 GB en FP32 por muestra) y memoria del lote; con lotes pequeños se sitúa en torno a 6-8 GB.
- En FP16/BF16 los pesos ocupan unos 1,3 GB y las activaciones alrededor de 1,9 GB por muestra a 512 × 512, por lo que la inferencia cabe con holgura en GPU de consumo de 8-12 GB.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y extracción masiva de características; RTX 4090 o RTX 3090 para desarrollo y lotes moderados; tarjetas de 8 GB (RTX 3060 Ti, RTX 4060) son viables con lotes de 1 a 512 × 512 en precisión reducida.
- Opciones de despliegue: timm con soporte C-RADIOv5 (revisión `db1f9ed8b3e78fa68a341eee92c57b5ec31d39d8` o posterior), integración con Transformers vía `timm.create_model('hf-hub:timm/naflexvit_huge_patch16_radio_v5.c_radio')`; exportación a ONNX o TensorRT no documentada en la información disponible. No hay pesos GGUF publicados para llama.cpp ni soporte declarado en Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el coste computacional de referencia es de 738,8 GMACs por imagen a 512 × 512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C-RADIOv5-H (este checkpoint) | 651,6 M | Rejilla posicional 128 × 128; entrada por defecto 512 × 512 | ImageNet-1k kNN 86,63 %; ADE20K 56,14 mIoU | NVIDIA Open Model License | Hugging Face (timm) |
| C-RADIOv5-B | no disponible | Misma familia NaFlex | ImageNet-1k kNN 85,12 %; ADE20K 53,18 mIoU | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| SigLIP2 So400m NaFlex | no disponible | NaFlex | Profesor de alineamiento imagen-texto | no disponible en la información | Hugging Face (Google) |
| DINOv3-7B | ~7 B | no disponible | Profesor de representación visual | no disponible en la información | Hugging Face (Meta) |
| SAM ViT-H | no disponible | no disponible | Profesor de segmentación | no disponible en la información | Repositorio Meta |

La comparación cuantitativa con los profesores no está disponible en la información proporcionada; C-RADIOv5-H se presenta como un único backbone destilado que agrega las capacidades de los cuatro profesores con 651,6 M de parámetros.

## Limitaciones y advertencias
- El checkpoint omite los adaptadores de los profesores y los decodificadores de tarea: no permite clasificación zero-shot, captioning ni decodificación de máscaras sin el repositorio NVlabs/RADIO y el adaptador SigLIP2 correspondiente.
- No es un modelo generativo ni de lenguaje: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües.
- La rejilla posicional está limitada a 128 × 128 posiciones; para imágenes con lados superiores a 2048 píxeles se recorta y se interpola bilinealmente sin antialiasing, lo que puede degradar características en escenas de alta resolución.
- La resolución de entrada debe usar múltiplos de 16 por lado; el uso de otras resoluciones puede provocar errores o características inconsistentes.
- La destilación desde profesores puede heredar sesgos de los datasets de origen (NV-CC-Img-Text-Dataset y los datos de DINOv3, SAM y Depth Anything); no se detalla la composición del dataset en la información disponible.
- Como extractor de características congelado, cualquier tarea posterior depende de la calidad de las sondas o cabezales entrenados; los resultados de segmentación reportados corresponden a sondas entrenadas, no a predicciones zero-shot.
- La licencia NVIDIA Open Model License impone condiciones específicas para uso comercial y redistribución; es necesario revisar el acuerdo antes de desplegar en producción.
- Requiere una versión de timm que incluya soporte C-RADIOv5; versiones anteriores no cargarán la arquitectura.
- Riesgo de alucinación no aplica en el sentido habitual al no generar texto, pero las representaciones pueden producir similitudes engañosas en dominios muy alejados de los datos de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/timm/naflexvit_huge_patch16_radio_v5.c_radio
- Modelo base: https://huggingface.co/nvidia/C-RADIOv5-H
- Dataset de entrenamiento (referencia): https://huggingface.co/nvidia/C-RADIOv5-H#training-dataset
- Repositorio original RADIO: https://github.com/NVlabs/RADIO
- Soporte C-RADIOv5 en timm (PR): https://github.com/huggingface/pytorch-image-models/pull/2998
- Revisión de timm usada en la conversión: https://github.com/huggingface/pytorch-image-models.git@db1f9ed8b3e78fa68a341eee92c57b5ec31d39d8
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Revisión de origen en el Hub: https://huggingface.co/nvidia/C-RADIOv5-H/tree/0f319589a7fffbcb60d8f4c3d91c12989c087028
- Profesor SigLIP2 So400m NaFlex: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Profesor DINOv3-7B: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Profesor SAM ViT-H: https://github.com/facebookresearch/segment-anything
- Profesor Depth Anything 3 Mono-Large: https://huggingface.co/depth-anything/DA3MONO-LARGE
- C-RADIOv4 technical report: https://arxiv.org/abs/2601.17237
- RADIOv2.5: https://arxiv.org/abs/2412.07679
- FeatSharp: https://arxiv.org/abs/2502.16025
- PHI-S: https://arxiv.org/abs/2410.01680
- AM-RADIO: https://arxiv.org/abs/2312.06709
