# timm/naflexvit_huge_patch16_radio_v4.c_radio

## Resumen

`naflexvit_huge_patch16_radio_v4.c_radio` es un codificador de características de imagen (image feature extraction) de la familia C-RADIOv4, desarrollado por NVIDIA y redistribuido como checkpoint nativo de `timm` (PyTorch Image Models) sin entrenamiento adicional. Se trata de un Vision Transformer de 651,6 M de parámetros con patch de 16 px, entrenado mediante destilación multi-profesor a partir de SigLIP2-g, DINOv3-7B y SAM3, que condensa en un único backbone las representaciones de tres modelos fundacionales de visión de gran tamaño.

La variante NaFlexViT (NaFlex = native flexible resolution) conserva la rejilla completa de embeddings posicionales de 128x128 (2048 px) de RADIO y reproduce el redimensionado original de embeddings posicionales a cualquier resolución o relación de aspecto. Esto permite alimentar el modelo con imágenes de tamaño y proporción variables mediante el pipeline de datos NaFlex de `timm`, tanto en entrenamiento como en inferencia, frente a la variante de resolución fija `vit_huge_patch16_radio_v4`.

Es relevante porque ofrece características densas (tokens espaciales) y un resumen global (CLS) utilizables como extractor congelado en tareas downstream de segmentación, detección o recuperación, con resultados reportados por NVIDIA de 83,09 % Top-1 en ImageNet zero-shot y 55,20 mIoU en ADE20k. La redistribución en `timm` facilita su uso con `timm.create_model` y la integración con `transformers`, aunque carece de las cabezas adaptadoras de profesor y del codificador de texto necesarios para alineamiento texto-imagen zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (NaFlexViT, variante NaFlex con resolución y relación de aspecto variables) |
| Parametros totales | 651,6 M (651.646.720 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen; 128x128 embeddings posicionales, hasta 2048 px de rejilla; 1024 tokens de parche más 10 tokens de prefijo en una entrada de 512x512) |
| Tipos de cuantizacion | no disponible (checkpoint safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (modelo de visión, sin capacidades de texto) |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors (repositorio de 2,6 GB) |

Datos adicionales de la model card: 739,6 GMACs, 972,2 M activaciones, tamaño de imagen de referencia 512 x 512, licencia en `LICENSE.pdf` y `NOTICE` del repositorio.

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo "huge" con patch de 16 px y una arquitectura NaFlexViT que admite resolución variable y relación de aspecto variable. Mantiene la rejilla completa de embeddings posicionales de 128x128 (equivalente a 2048 px) de RADIO y aplica el redimensionado de embeddings posicionales por interpolación bilineal sin antialiasing, a un cuadrado del lado mayor y posterior recorte superior izquierdo con `align_corners=False`, replicando el código original del Hub de NVIDIA. La proyección lineal de incrustación de parches, originalmente sin sesgo, se remapea a una proyección lineal con sesgo cero.

El entrenamiento es de destilación multi-profesor (Agglomerative Vision Foundation Model): C-RADIOv4 se entrenó destilando SigLIP2-g, DINOv3-7B y SAM3, usando el conjunto NV-CC-Img-Text-Dataset según la model card de NVIDIA, y con las técnicas de equilibrio de distribución para destilación multi-profesor sin etiquetas descritas en PHI-S. Los 10 tokens de prefijo corresponden a un token CLS por profesor seguido de tokens de registro; en `timm` se modelan como `cls_token` más `reg_token`. El resumen tipo RADIO es la concatenación de los CLS [0, 1] (SigLIP2-g y DINOv3-7B). No se incluyen las cabezas adaptadoras de profesor, por lo que no está disponible el alineamiento texto-imagen zero-shot del repositorio original. La normalización de entradas [0, 1] se realiza internamente con media/desviación de OpenAI CLIP, replicada en `pretrained_cfg` para los transforms.

Este checkpoint concreto es un remapeo nativo a `timm` de los pesos originales `nvidia/C-RADIOv4-H` (revisión `0057b339059c0b9e1b4ba996f975410ebbfdfcc8`), sin entrenamiento adicional.

## Capacidades

- Extracción de características de imagen: embeddings globales (CLS) y tokens espaciales de parche.
- Salida de tokens de prefijo (10 tokens: CLS por profesor y registros) más tokens de parche; en entrada 512x512 produce (1, 1034, 1280).
- Resumen tipo RADIO mediante concatenación de los CLS [0, 1] (vector de 2560 dimensiones).
- Características espaciales densas por token, adecuadas para tareas densas de visión.
- Mapas de características intermedios accesibles mediante `forward_intermediates` (por ejemplo, salida `NCHW` de (1, 1280, 32, 32) en `indices=4`).
- Soporte de resolución y relación de aspecto variables mediante el pipeline NaFlex (rejilla posicional de hasta 128x128).
- No soporta generación de texto, razonamiento, código ni matemáticas: es exclusivamente un codificador de visión.
- No dispone de cabezas de alineamiento texto-imagen ni de codificador de texto en este repositorio (zero-shot texto-imagen no disponible con estos pesos).
- No se documenta soporte de tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Segmentación semántica y de instancias: usar los tokens espaciales de parche como entrada a una cabeza ligera de segmentación (por ejemplo, en estilo lineal o decoder). El modelo reporta 55,20 mIoU en ADE20k y 87,24 mIoU en Pascal VOC, lo que lo hace competitivo con backbone congelado.
- Recuperación de imágenes por similitud: extraer el embedding global de 1280 dimensiones (primer CLS) o el resumen de 2560 dimensiones y construir un índice vectorial para búsqueda kNN; el modelo obtiene 86,68 % Top-1 en ImageNet kNN y 83,09 % zero-shot con el adaptador SigLIP2 original.
- Fine-tuning con resolución variable: entrenar clasificadores o detectores con el pipeline NaFlex de `timm`, aprovechando la rejilla posicional de 128x128 para trabajar con imágenes de relación de aspecto diversa sin recortes agresivos.
- Preprocesamiento de imágenes para modelos multimodales: congelar el backbone como encoder visual y conectar sus características espaciales a un LLM o a un modelo de visión-lenguaje que requiera tokens de parche.
- Características intermedias para tareas densas: extraer mapas intermedios con `forward_intermediates` (salida NCHW) para detección, correspondencia o segmentación, explotando las representaciones multinivel destiladas de SAM3 y DINOv3-7B.
- Prototipado en investigación con `timm`: carga directa mediante `timm.create_model('hf-hub:timm/naflexvit_huge_patch16_radio_v4.c_radio', pretrained=True)`, sin necesidad de reimplementar el modelo original de NVlabs/RADIO.

## Benchmarks y rendimiento

Resultados reportados por NVIDIA en las model cards originales de C-RADIOv4. Los resultados zero-shot usan el adaptador SigLIP2 y el codificador de texto originales, que no se incluyen en este repositorio.

| Benchmark | C-RADIOv3-B | C-RADIOv3-L | C-RADIOv4-SO400M | C-RADIOv3-H | C-RADIOv4-H |
|---|---|---|---|---|---|
| ImageNet zero-shot (Top-1) | 71,30 | 79,95 | 82,01 | 82,65 | 83,09 |
| ImageNet kNN (Top-1) | 81,22 | 84,33 | 85,75 | 86,23 | 86,68 |
| ADE20k segmentación semántica (mIoU) | 49,79 | 51,87 | 55,14 | 52,75 | 55,20 |
| Pascal VOC segmentación semántica (mIoU) | 84,68 | 86,12 | 87,22 | 86,41 | 87,24 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de entrenamiento: aproximadamente 2,6 GB para pesos (651,6 M de parámetros) más activaciones; la model card cita 972,2 M de activaciones para una imagen de 512 x 512, por lo que el pico se sitúa habitualmente en el rango de 4-8 GB según tamaño de lote y resolución.
- GPU recomendadas: NVIDIA H100 o A100 para entrenamiento y lotes grandes; GPU de gama alta para servidor, como L40S, con holgura. En consumer GPU, cabe en inferencia con lote reducido en tarjetas de 12 GB o más (por ejemplo, RTX 3060 12GB, RTX 4070 Ti, RTX 4090).
- Cabe en consumer GPU: sí, con lote pequeño y resolución moderada; en resoluciones altas la memoria de activaciones crece en proporción al número de tokens.
- Opciones de despliegue: `timm` (recomendado, vía `timm.create_model` o `hf-hub:`), `transformers` según los tags del repositorio; no se documentan servidores de inferencia específicos ni integración con llama.cpp, Ollama, vLLM o TGI (son orientados a modelos de lenguaje y no a este encoder).
- Latencia y throughput estimados: no disponibles; la model card solo proporciona 739,6 GMACs por imagen de 512 x 512 como referencia de coste computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C-RADIOv4-H (este, NaFlexViT) | 651,6 M | Resolución variable, rejilla posicional 128x128 | ImageNet kNN 86,68; ADE20k 55,20 mIoU | NVIDIA Open Model License | `timm` y `nvidia/C-RADIOv4-H` en Hugging Face |
| C-RADIOv4-SO400M | no disponible en la información suministrada | no disponible | ImageNet kNN 85,75; ADE20k 55,14 mIoU | NVIDIA Open Model License (misma familia) | no disponible |
| C-RADIOv3-H | no disponible en la información suministrada | no disponible | ImageNet kNN 86,23; ADE20k 52,75 mIoU | NVIDIA Open Model License (misma familia) | no disponible |
| `vit_huge_patch16_radio_v4` (variante de resolución fija) | misma familia (huge) | Resolución fija | mismos pesos base, sin pipeline NaFlex | NVIDIA Open Model License | `timm` en Hugging Face |

## Limitaciones y advertencias

- No incluye cabezas adaptadoras de profesor ni codificador de texto: el alineamiento texto-imagen zero-shot del repositorio original de NVIDIA no está disponible con estos pesos.
- Es un modelo exclusivamente visual; no genera texto ni admite instrucciones en lenguaje natural.
- No se documentan sesgos ni evaluaciones de robustez en la información suministrada; el entrenamiento se realizó sobre NV-CC-Img-Text-Dataset, cuyas características y cobertura no están detalladas aquí.
- Riesgo de alucinación no aplicable en sentido estricto (no es generativo), pero sí existe riesgo de degradación en dominios fuera de la distribución de entrenamiento y de errores en tareas densas si el backbone se usa sin ajuste.
- Limitación de idioma: no aplica; no hay capacidades lingüísticas.
- Restricciones de licencia: NVIDIA Open Model License; revisar los términos de `LICENSE.pdf` y `NOTICE` del repositorio antes de uso comercial, ya que la licencia es "other" y no una licencia permisiva estándar.
- En producción, la normalización esperada es [0, 1] con media y desviación de OpenAI CLIP y redimensionado posicional con las reglas específicas documentadas (bilineal sin antialiasing, `align_corners=False`); desviarse altera la calidad de las características.
- Los resultados de benchmarks reportados provienen de NVIDIA y usan componentes (adaptador SigLIP2, codificador de texto) no presentes en este repositorio.
- El tamaño de imagen de referencia es 512 x 512; aunque el modelo admita resolución variable, el coste computacional y de memoria crece con el número de parches (hasta 128x128 tokens de parche en la rejilla máxima).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timm/naflexvit_huge_patch16_radio_v4.c_radio
- Pesos originales: https://huggingface.co/nvidia/C-RADIOv4-H
- Repositorio original: https://github.com/NVlabs/RADIO
- Variante de resolución fija: https://huggingface.co/timm/vit_huge_patch16_radio_v4.c_radio
- PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- C-RADIOv4 (Tech Report): https://arxiv.org/abs/2601.17237
- RADIOv2.5: https://arxiv.org/abs/2412.07679
- FeatSharp: https://arxiv.org/abs/2502.16025
- PHI-S: https://arxiv.org/abs/2410.01680
- AM-RADIO: https://arxiv.org/abs/2312.06709
- Profesor SigLIP2-g: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Profesor DINOv3-7B: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Profesor SAM3: https://huggingface.co/facebook/sam3
