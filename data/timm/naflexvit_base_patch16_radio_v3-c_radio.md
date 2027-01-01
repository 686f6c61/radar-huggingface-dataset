# timm/naflexvit_base_patch16_radio_v3.c_radio

## Resumen

`timm/naflexvit_base_patch16_radio_v3.c_radio` es un codificador de características visuales (image feature encoder) de la familia C-RADIOv3 de NVIDIA, un modelo fundacional de visión de tipo Agglomerative Vision Foundation Model. Se distribuye como variante NaFlexViT, que admite resolución y relación de aspecto variables mediante el pipeline NaFlex de timm. La arquitectura es un Vision Transformer base (patch 16) con 98,3 millones de parámetros, entrenado por destilación multi-profesor a partir de DFN5B CLIP ViT-H/14-378, SigLIP2-SO400M, DINOv2-g/14 con registers y SAM ViT-H.

El checkpoint es un remapeo nativo a timm de los pesos originales `nvidia/C-RADIOv3-B`, sin entrenamiento adicional. Conserva la malla de embeddings posicionales de 128x128 (2048 px) de RADIO y reproduce el redimensionado de posiciones a cualquier resolución o relación de aspecto. Es relevante porque permite extraer embeddings globales y mapas espaciales de forma variable en resolución, útil como backbone congelado para segmentación, detección, recuperación multimodal o destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer base con patch 16 (NaFlexViT, integrado en timm) |
| Parametros totales | 98.252.544 (~98,3 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible para texto; malla posicional de 128x128 (2048 px), imagen por defecto 512x512 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización compatible con timm/PyTorch) |
| Idiomas soportados | no disponible (modelo de visión; sin capacidades lingüísticas) |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License) |
| Formato de pesos | safetensors; repositorio de 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con proyección de patches lineales de tamaño 16 y 768 dimensiones de embedding, con 12 bloques de atención. La variante NaFlex permite procesar imágenes de resolución y relación de aspecto variables: el pipeline de timm reemplaza la secuencia fija de tokens de patch por una secuencia variable y reescala los embeddings posicionales con interpolación bilineal, cuadrando al lado mayor y recortando desde la esquina superior izquierda con `align_corners=True`, igual que el código original del Hub. Los 8 tokens prefijo incluyen un token CLS por profesor (DFN CLIP, SigLIP2, DINOv2) seguidos de tokens register; timm los modela como `cls_token` más `reg_token`.

El entrenamiento se basa en destilación multi-profesor (agglomerative) sobre el conjunto NV-CC-Img-Text-Dataset segun la model card de NVIDIA, combinando las representaciones de DFN5B CLIP ViT-H/14-378, SigLIP2-SO400M, DINOv2-g/14 (con registers) y SAM ViT-H. No se incluyen las cabezas adaptadoras de los profesores, por lo que no hay alineación texto-imagen zero-shot en este repositorio. Los metadatos indican 108,0 GMACs y 249,3 M de activaciones para una imagen de 512x512. Las referencias técnicas incluyen los papers RADIOv2.5, FeatSharp, PHI-S y AM-RADIO.

## Capacidades

- Extracción de embeddings globales de imagen (token CLS; en RADIO es la concatenación de los tokens CLS [0, 1, 2]).
- Extracción de features espaciales: `forward_features` devuelve (1, 1032, 768) para 512x512 (8 tokens prefijo + 1024 tokens de patch).
- Mapas de características intermedios mediante `forward_intermediates`, con salida NCHW (por ejemplo, (1, 768, 32, 32) en el índice 4).
- Resolución y relación de aspecto variables mediante el pipeline NaFlex de timm.
- Normalización interna de entradas `[0, 1]` con media y desviación típica de OpenAI CLIP.
- Integración directa con `timm.create_model('hf-hub:timm/naflexvit_base_patch16_radio_v3.c_radio', pretrained=True)`.
- Sin capacidades de generación de texto, razonamiento lingüístico, código, tool calling ni agentes.
- Sin alineación texto-imagen zero-shot (no se incluyen cabezas adaptadoras de profesores).

## Casos de uso

- Backbone congelado para segmentación semántica: los features espaciales de `forward_features` y `forward_intermediates` alimentan cabezas de segmentación estilo UPerNet/decode head; el modelo reporta 49,79 mIoU en ADE20k y 84,68 mIoU en Pascal VOC.
- Recuperación visual (image retrieval): el embedding global (concatenación de los tres tokens CLS, 2304 dimensiones) sirve para indexar catálogos de imágenes y búsqueda por similitud coseno.
- Detección de objetos y tareas densas: los mapas intermedios NCHW (1, 768, 32, 32) actúan como piramide de features congelada para Faster R-CNN o DETR.
- Clasificación con kNN / lineal probing: el benchmark kNN top-1 de 81,22 en ImageNet indica representaciones suficientemente separables para exploración rápida sin fine-tuning completo.
- Análisis multimodal como extractor de imagen: acoplado a un adaptador de proyección entrenado por separado, se usa como torre visual en modelos VLM o en pipelines de alineación texto-imagen.
- Procesamiento de imágenes a resolución nativa: gracias a NaFlex, se pueden procesar capturas de documentos o escenas con relaciones de aspecto extremas sin recortes agresivos, reduciendo artefactos de distorsión.
- Destilación de modelos más pequeños: el modelo actúa como profesor para destilar features visuales en backbones ligeros de despliegue en dispositivos.

## Benchmarks y rendimiento

Resultados reportados por NVIDIA en las model cards originales de C-RADIOv4. Los resultados zero-shot usan el adaptador SigLIP2 y el codificador de texto originales, que no están incluidos en este repositorio.

| Benchmark | C-RADIOv3-B | C-RADIOv3-L | C-RADIOv4-SO400M | C-RADIOv3-H | C-RADIOv4-H |
|---|---|---|---|---|---|
| ImageNet Zero-Shot (Top-1) | 71,30 | 79,95 | 82,01 | 82,65 | 83,09 |
| ImageNet kNN (Top-1) | 81,22 | 84,33 | 85,75 | 86,23 | 86,68 |
| ADE20k Semantic Segmentation (mIoU) | 49,79 | 51,87 | 55,14 | 52,75 | 55,20 |
| Pascal VOC Semantic Segmentation (mIoU) | 84,68 | 86,12 | 87,22 | 86,41 | 87,24 |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 0,4 GB en FP32/BF16; con activaciones de 249,3 M y lotes pequeños cabe en menos de 2 GB de VRAM; a 512x512 con lote de 16-32 se recomienda 4-8 GB.
- GPU recomendadas: cualquier GPU moderna; en producción, A100, H100, L40S o RTX 4090 para lotes grandes; en inferencia puntual es viable en RTX 3060/RTX 4070 y GPUs de consumo.
- Cabe en GPU de consumo: sí, incluso en GPUs con 4-6 GB de VRAM para lotes pequeños.
- Opciones de despliegue: PyTorch con timm; exportación a ONNX/TorchScript; no hay formatos GGUF ni despliegue nativo en Ollama o vLLM (pipeline image-feature-extraction).
- Latencia y throughput: no disponibles en la información proporcionada; los metadatos indican 108,0 GMACs por imagen de 512x512, lo que da una referencia de coste computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (imagen) | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| timm/naflexvit_base_patch16_radio_v3.c_radio | ~98,3 M | Resolución variable (malla 2048 px, 512x512 por defecto) | ImageNet kNN 81,22; ADE20k 49,79 mIoU | NVIDIA Open Model License | Hugging Face (timm) |
| nvidia/C-RADIOv3-B | ~98,3 M | Resolución variable | Iguales (mismo checkpoint base) | NVIDIA Open Model License | Hugging Face |
| timm/vit_base_patch16_radio_v3.c_radio | ~98,3 M | Fija (512x512) | Iguales, sin resolución variable NaFlex | NVIDIA Open Model License | Hugging Face (timm) |
| DINOv2 ViT-B/14 | ~86 M | Fija 518 px | Referencia fundacional de visión | Apache 2.0 / DINOv2 License | Hugging Face / Facebook |

## Limitaciones y advertencias

- No incluye cabezas adaptadoras de profesores: no hay alineación texto-imagen zero-shot disponible en este repositorio.
- Es un remapeo de pesos sin entrenamiento adicional; cualquier diferencia con el modelo original se limita al código de timm.
- Modelo exclusivamente de visión: no procesa texto, audio ni código; no sirve para tareas generativas lingüísticas.
- El uso comercial está sujeto a la NVIDIA Open Model License, que incluye condiciones específicas (consultar el acuerdo de junio de 2024); no es una licencia Apache o MIT.
- Sesgos y riesgos de alucinación: no aplican como tales, pero las features heredan sesgos de los datasets de entrenamiento (NV-CC-Img-Text-Dataset) y de los profesores, por lo que conviene auditar en dominios sensibles.
- La normalización de entrada debe ser la de OpenAI CLIP; usar otra normalización degrada las features.
- El tamaño de la malla posicional (128x128, 2048 px) marca un límite práctico para resoluciones superiores si no se reinterpola.
- En el repositorio no se publican datos de latencia, throughput ni resultados en castellano o multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/timm/naflexvit_base_patch16_radio_v3.c_radio
- Modelo original: https://huggingface.co/nvidia/C-RADIOv3-B
- Repositorio original NVlabs/RADIO: https://github.com/NVlabs/RADIO
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- RADIOv2.5: https://arxiv.org/abs/2412.07679
- FeatSharp: https://arxiv.org/abs/2502.16025
- PHI-S: https://arxiv.org/abs/2410.01680
- AM-RADIO: https://arxiv.org/abs/2312.06709
- Variante de resolución fija: https://huggingface.co/timm/vit_base_patch16_radio_v3.c_radio
