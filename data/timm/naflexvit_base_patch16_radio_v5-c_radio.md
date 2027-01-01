# timm/naflexvit_base_patch16_radio_v5.c_radio

## Resumen

C-RADIOv5-B es un codificador de características de imagen (backbone de visión) desarrollado por NVIDIA, empaquetado por el proyecto timm como `naflexvit_base_patch16_radio_v5.c_radio`. Se trata de la conversión a pesos nativos FP32 de timm del checkpoint `nvidia/C-RADIOv5-B`, sin entrenamiento adicional, orientada a extracción de embeddings de imagen y mapas de características espaciales. El modelo deriva de C-RADIOv5-H mediante una etapa de entrenamiento adicional que incluye datos de OCR.

La arquitectura es un NaFlexViT (Vision Transformer de resolución flexible y nativa de aspecto, al estilo NaViT) con parches de 16 × 16 y 85,7 millones de parámetros. Su rasgo diferencial es que acepta lotes con resoluciones y relaciones de aspecto variables mediante el pipeline NaFlex de timm, lo que evita el redimensionamiento forzado a una resolución canónica y permite procesar documentos, capturas y escenas con proporciones arbitrarias.

Es relevante ahora porque forma parte de la línea RADIO/C-RADIO de NVIDIA para modelos fundacionales de visión «aglomerativos»: un único backbone destilado de varios profesores (SigLIP2, DINOv3, SAM y Depth Anything) que sirve como codificador congelado para clasificación zero-shot, segmentación y otras tareas downstream con cabezales ligeros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NaFlexViT (Vision Transformer de parches con resolución y relación de aspecto nativas); parche 16 × 16 |
| Parámetros totales | 85.651.968 (~85,7 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de imágenes con lados múltiplos de 16 (entrada por defecto 512 × 512) |
| Tipos de cuantización | no disponible (checkpoint distribuido en FP32; sin variantes GGUF/cuantizadas publicadas en la información disponible) |
| Idiomas soportados | no disponible (modelo de visión; sin datos de idiomas) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (checkpoint timm en FP32) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con 16 × 16 parches y soporte NaFlex: la secuencia de tokens se construye a partir de la imagen real, de modo que lotes con distintas resoluciones y proporciones pueden procesarse sin recortes ni rellenos obligatorios. La secuencia incluye un token CLS y ocho tokens de registro antes de los tokens de parche; con `global_pool='token'` la salida de resumen es el token CLS. Emplea embeddings posicionales rotatorios axiales parciales (RoPE): tres cuartas partes de las bandas de frecuencia rotan y el cuarto restante tiene fase cero. La LayerNorm final no tiene escala ni sesgo aprendidos. La normalización de entrada aplica media 0,5 y desviación típica 0,5 por canal RGB.

El entrenamiento lo realizó NVIDIA sobre el NV-CC-Img-Text-Dataset más datos de OCR, partiendo de C-RADIOv5-H con una etapa adicional que incorpora OCR. C-RADIOv5-H se destiló de cuatro profesores: SigLIP2 So400m NaFlex, DINOv3-7B, SAM ViT-H y Depth Anything 3 Mono-Large. El checkpoint de timm omite los adaptadores de profesor y los decodificadores específicos de tarea; para alineamiento texto-imagen zero-shot, captioning o decodificación de máscaras hay que recurrir al repositorio original RADIO. Una diferencia práctica: la implementación NaViT original convierte queries, keys y values a bfloat16 dentro de la atención, mientras que timm respeta la precisión de inferencia seleccionada, por lo que las características pueden variar ligeramente.

## Capacidades

- Extracción de embeddings globales de imagen (resumen de 768 dimensiones vía token CLS).
- Extracción de características espaciales por parche (por ejemplo, 1024 tokens de 768 dimensiones para una entrada de 512 × 512).
- Mapas de características intermedias por capa (`forward_intermediates`), con salida en formato NCHW.
- Procesamiento de lotes con resoluciones y relaciones de aspecto variables mediante el pipeline NaFlex de timm.
- Clasificación zero-shot (requiere el adaptador SigLIP2 y el codificador de texto de NVIDIA, no incluidos en este checkpoint).
- Segmentación semántica y otras tareas densas mediante sondas lineales entrenadas sobre las características.
- Evaluación kNN sobre resúmenes normalizados del backbone.
- No incluye generación de texto, tool calling, razonamiento multi-paso, agentes ni capacidades de audio.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: los embeddings normalizados del token CLS permiten indexar un catálogo de imágenes y recuperar vecinos cercanos por similitud coseno, con la ventaja de que la resolución flexible evita deformar productos con proporciones muy distintas.
- Procesamiento de documentos y páginas escaneadas: al incluir datos de OCR en el entrenamiento y aceptar relaciones de aspecto arbitrarias, el modelo extrae características útiles de páginas completas o recortes de texto sin redimensionados agresivos.
- Segmentación semántica downstream: las características espaciales por parche alimentan una sonda lineal o un decodificador ligero para segmentación de escenas (referencia reportada: 53,18 mIoU en ADE20K y 88,20 mIoU en Pascal VOC con sondas entrenadas).
- Clasificación de imágenes con pocas etiquetas: la evaluación kNN sobre los resúmenes del backbone (85,12 % top-1 en ImageNet-1k) hace viable un clasificador por vecinos sin entrenamiento adicional.
- Control de calidad industrial con imágenes de tamaño irregular: cámaras con sensores de distinta resolución pueden enviarse al mismo modelo en lotes mixtos gracias al soporte NaFlex.
- Destilación y extracción de características para otros modelos: los mapas intermedios por capa permiten usarlo como extractor multiescala congelado en pipelines de detección o profundidad.
- Alineamiento texto-imagen zero-shot: si se dispone del adaptador SigLIP2 y del codificador de texto de NVIDIA, permite clasificación abierta (81,10 % top-1 zero-shot en ImageNet-1k según NVIDIA).

## Benchmarks y rendimiento

Resultados reportados por NVIDIA para C-RADIOv5-B (el backbone de este checkpoint) y C-RADIOv5-H. La clasificación zero-shot requiere el adaptador SigLIP2 y el codificador de texto de NVIDIA; la evaluación kNN usa resúmenes normalizados del backbone con lado corto de 512 píxeles preservando la relación de aspecto; la segmentación usa sondas lineales entrenadas.

| Benchmark | C-RADIOv5-B | C-RADIOv5-H |
|---|---:|---:|
| ImageNet-1k zero-shot top-1 (%) | 81,10 | 83,44 |
| ImageNet-1k kNN top-1 (%) | 85,12 | 86,63 |
| ADE20K segmentación semántica (mIoU) | 53,18 | 56,14 |
| Pascal VOC segmentación semántica (mIoU) | 88,20 | 89,37 |

Cómputo: 108,1 GMACs a 512 × 512; 249,6 M de activaciones a 512 × 512. No se han publicado en la información disponible resultados específicos de esta conversión a timm.

## Requisitos de hardware

- VRAM estimada: el checkpoint es de 0,3 GB en FP32 (~85,7 M de parámetros), por lo que la inferencia en FP32 requiere del orden de 1 GB de VRAM Una vez cargado, más las activaciones (249,6 M de valores por imagen a 512 × 512).
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; para lotes grandes o resoluciones altas, GPUs de centro de datos como A100, H100 o L40S.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 (12 GB), RTX 4070 o RTX 4090, incluso con lotes moderados a resoluciones por encima de 512 píxeles.
- Opciones de despliegue: timm con soporte C-RADIOv5 (versión fijada en el repositorio de pytorch-image-models), PyTorch (incluida compilación y `torch.inference_mode`); no consta soporte en vLLM, Ollama o TGI, que son orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. El coste de cómputo es de 108,1 GMACs por imagen a 512 × 512, referencia útil para estimar el rendimiento por GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución de entrada | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| naflexvit_base_patch16_radio_v5.c_radio (este) | 85,7 M | Flexible (NaFlex), 512 × 512 por defecto | ImageNet-1k kNN 85,12 %; ADE20K 53,18 mIoU | NVIDIA Open Model License | Hugging Face (timm) |
| nvidia/C-RADIOv5-H | no disponible | Flexible (NaFlex) | ImageNet-1k kNN 86,63 %; ADE20K 56,14 mIoU | NVIDIA Open Model License | Hugging Face |
| nvidia/C-RADIOv5-B | 85,7 M (mismo backbone) | Flexible (NaFlex) | ImageNet-1k zero-shot 81,10 %; kNN 85,12 % | NVIDIA Open Model License | Hugging Face |
| google/siglip2-so400m-patch16-naflex | no disponible | Flexible (NaFlex) | Profesor usado en la destilación de C-RADIOv5-H | no disponible en la información proporcionada | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con otros codificadores de visión de tamaño similar (por ejemplo, DINOv2/ViT-B o CLIP ViT-B) con cifras verificadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre un dataset web a gran escala (NV-CC-Img-Text-Dataset), son previsibles sesgos de representación propios de ese tipo de corpus.
- Riesgo de alucinación: no es un modelo generativo; no produce texto, pero sus características pueden ser poco fiables en dominios muy alejados del entrenamiento y la evaluación zero-shot depende de un adaptador externo.
- Limitaciones de entrada: las imágenes deben tener lados múltiplos de 16; el checkpoint no incluye el adaptador SigLIP2, el codificador de texto ni decodificadores de tarea, necesarios para zero-shot, captioning y máscaras.
- Precisión: la implementación original usa bfloat16 en la atención; timm respeta la precisión seleccionada, lo que introduce pequeñas diferencias numéricas frente a los resultados publicados por NVIDIA.
- Licencia: NVIDIA Open Model License, no es una licencia permisiva tipo MIT o Apache; deben revisarse las condiciones de uso comercial y obligaciones de atribución antes de producción.
- Dependencia de versión: requiere una versión de timm que incluya el soporte de C-RADIOv5 (revisión concreta indicada en la model card), por lo que la reproducibilidad depende de fijar esa dependencia.

## Enlaces

- Hugging Face: https://huggingface.co/timm/naflexvit_base_patch16_radio_v5.c_radio
- Modelo base: https://huggingface.co/nvidia/C-RADIOv5-B
- Versión Huge: https://huggingface.co/nvidia/C-RADIOv5-H
- Repositorio original RADIO: https://github.com/NVlabs/RADIO
- Pull request de soporte C-RADIOv5 en timm: https://github.com/huggingface/pytorch-image-models/pull/2998
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Paper C-RADIOv4: https://arxiv.org/abs/2601.17237
- Paper RADIOv2.5: https://arxiv.org/abs/2412.07679
- Paper FeatSharp: https://arxiv.org/abs/2502.16025
- Paper PHI-S: https://arxiv.org/abs/2410.01680
- Paper AM-RADIO: https://arxiv.org/abs/2312.06709
