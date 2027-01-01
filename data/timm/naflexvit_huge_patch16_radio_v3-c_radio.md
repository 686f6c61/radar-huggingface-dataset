# timm/naflexvit_huge_patch16_radio_v3.c_radio

## Resumen

`naflexvit_huge_patch16_radio_v3.c_radio` es la variante NaFlexViT de C-RADIOv3-H, un codificador de caracteristicas de imagen (image feature encoder) desarrollado por NVIDIA dentro de la familia de modelos fundacionales de vision aglomerativos RADIO. No es un modelo generativo: produce embeddings de imagen y mapas de caracteristicas espaciales de alta calidad que sirven como columna vertebral congelada para tareas descendentes como segmentacion, deteccion, clasificacion o recuperacion multimodal.

El checkpoint publicado por `timm` es un remapeo nativo de los pesos originales de `nvidia/C-RADIOv3-H`, sin entrenamiento adicional, pensado para usarse directamente con la libreria PyTorch Image Models. Cuenta con 651,6 millones de parametros y una arquitectura Vision Transformer de parche 16 con 8 tokens de prefijo (tres tokens CLS de resumen, uno por profesor, mas tokens de registro). La clave de esta variante es su soporte NaFlex: mantiene la rejilla completa de embeddings posicionales de 128x128 (2048 px) de RADIO y permite resolver variable y relaciones de aspecto arbitrarias mediante interpolacion bilineal, algo que la variante de resolucion fija no ofrece.

Su relevancia actual radica en que C-RADIOv3 fue entrenado por destilacion multi-profesor a partir de DFN5B CLIP ViT-H/14-378, SigLIP2-SO400M, DINOv2-g/14 con registros y SAM ViT-H, aglutinando en un unico encoder capacidades semanticas, densas y de segmentacion. Esto lo convierte en un sustituto eficiente de varios encoders especializados en pipelines de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (NaFlexViT, patch 16) con tokens de prefijo y rejilla posicional de 128x128 |
| Parametros totales | 651.644.160 (~651,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen; resolucion de referencia 512x512, soporte NaFlex de resolucion y aspecto variables) |
| Tipos de cuantizacion | no disponible (pesos safetensors en float; no se documentan recetas de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de texto) |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors (repositorio de 2,6 GB) |

Otros datos tecnicos del model card: 738,0 GMACs, 969,3 M de activaciones, imagen de referencia 512 x 512, 1032 tokens de salida en `forward_features` (8 de prefijo + 1024 de parche) con dimension 1280.

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de tipo NaFlexViT con tamano de parche 16. Mantiene la rejilla completa de embeddings posicionales de 128x128 (equivalente a 2048 px) de RADIO y reproduce el redimensionado original de embeddings posicionales a cualquier resolucion o relacion de aspecto: interpolacion bilineal sin antialiasing hasta un cuadrado del mayor lado de la rejilla y recorte superior izquierdo con `align_corners=True`. Esto permite entrenamiento e inferencia con el pipeline NaFlex de `timm` para resolucion y aspecto variables. La proyeccion de parche sin sesgo original se remapea a una proyeccion lineal con sesgo cero, y la normalizacion de entradas `[0, 1]` con media y desviacion tipica de OpenAI CLIP se aplica tanto internamente como en los transforms del `pretrained_cfg`.

El entrenamiento de C-RADIOv3 es por destilacion multi-profesor (con la tecnica PHI-S de balanceo de distribuciones para destilacion sin etiquetas) a partir de cuatro profesores: DFN5B CLIP ViT-H/14-378, SigLIP2-SO400M, DINOv2-g/14 con registros y SAM ViT-H. Los datos de entrenamiento son el NV-CC-Img-Text-Dataset segun el model card de NVIDIA. Los ocho tokens de prefijo corresponden a un token CLS de resumen por profesor mas tokens de registro; la salida de resumen de RADIO es la concatenacion de los CLS [0, 1, 2] (DFN CLIP, SigLIP2, DINOv2), de dimension 3840. Las cabezas adaptadoras de los profesores no se incluyen, por lo que no hay alineamiento texto-imagen zero-shot en este checkpoint.

## Capacidades

- Extraccion de embeddings globales de imagen (salida de resumen de 3840 dimensiones concatenando los tres tokens CLS, o 1280 usando solo el primer CLS).
- Extraccion de caracteristicas espaciales densas: 1024 tokens de parche de dimension 1280 para una imagen de 512x512.
- Mapas de caracteristicas intermedias mediante `forward_intermediates` en formato NCHW (por ejemplo, (1, 1280, 32, 32)).
- Soporte de resolucion y relacion de aspecto variables mediante el pipeline NaFlex de `timm`.
- Capacidad semantica heredada de CLIP y SigLIP2 (clasificacion zero-shot y kNN con el adaptador y encoder de texto originales, no incluidos aqui).
- Capacidad densa heredada de DINOv2 y SAM (segmentacion semantica e instancias tras ajuste fino o con cabezas descendentes).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es exclusivamente un encoder visual.

## Casos de uso

- Recuperacion de imagenes por similitud: usar el embedding de resumen de 3840 dimensiones como vector indexable en un motor de busqueda vectorial; el encoder aglutina senales de CLIP, SigLIP2 y DINOv2 en un unico vector, reduciendo el numero de modelos a servir.
- Segmentacion semantica en produccion: extraer los mapas de caracteristicas de la capa 4 (32x32x1280 en 512x512) y entrenar una cabeza ligera de segmentacion sobre ellos; el modelo reporta 52,75 mIoU en ADE20k y 86,41 mIoU en Pascal VOC, muy cerca de la variante C-RADIOv4-H.
- Clasificacion de imagenes por kNN sin entrenamiento: con 86,23 de top-1 en ImageNet kNN, sirve para sistemas de clasificacion con pocos ejemplos o etiquetado activo, extrayendo embeddings y aplicando un clasificador kNN sobre un banco de referencia etiquetado.
- Extraccion de caracteristicas para modelos multimodales: actuar como vision encoder congelado en un VLM o en un pipeline de captioning, aprovechando la rejilla de 128x128 para documentos de alta resolucion o imagenes medicas con relaciones de aspecto extremas.
- Deteccion de objetos con cabezas ligeras: los tokens de parche densos (1024 x 1280) son adecuados para entrenar cabezas tipo DETR o YOLO con un backbone congelado, reduciendo el coste de entrenamiento.
- Analisis de imagenes remotas y satelitales: la resolucion y relacion de aspecto variables de NaFlex permiten procesar tiles muy anchos o muy altos sin recorte forzado ni perdida de contexto espacial.
- Control de calidad industrial: usar los mapas de caracteristicas intermedias para detectar anomalias o defectos comparando embeddings de parche entre imagenes de referencia y muestras nuevas.

## Benchmarks y rendimiento

Resultados reportados por NVIDIA en las model cards originales de C-RADIOv4. Los resultados zero-shot usan el adaptador SigLIP2 y el encoder de texto originales, que no se incluyen en este checkpoint.

| Benchmark | C-RADIOv3-B | C-RADIOv3-L | C-RADIOv4-SO400M | C-RADIOv3-H | C-RADIOv4-H |
|---|---|---|---|---|---|
| ImageNet Zero-Shot (top-1) | 71,30 | 79,95 | 82,01 | 82,65 | 83,09 |
| ImageNet kNN (top-1) | 81,22 | 84,33 | 85,75 | 86,23 | 86,68 |
| ADE20k segmentacion semantica (mIoU) | 49,79 | 51,87 | 55,14 | 52,75 | 55,20 |
| Pascal VOC segmentacion semantica (mIoU) | 84,68 | 86,12 | 87,22 | 86,41 | 87,24 |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,6 GB para los pesos; en bfloat16/float16, unos 1,3 GB, mas activaciones (969,3 M de activaciones en float32, del orden de varios cientos de MB adicionales para una imagen de 512x512).
- GPU recomendadas: NVIDIA A100, H100 o L40S para lotes grandes en produccion; una RTX 4090 o RTX 3090 en float16 es suficiente para inferencia de una sola imagen con activaciones moderadas.
- Consumidor: cabe con holgura en GPU consumer de 8-12 GB (RTX 3070, RTX 4070, RTX 4090) en precision media, dado que el peso es de 651,6 M de parametros.
- Opciones de despliegue: `timm` (via `timm.create_model` desde el Hub), `transformers` (tag presente), exportacion a ONNX o TensorRT para inferencia acelerada; no se documenta soporte de llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste computacional de referencia es de 738,0 GMACs por imagen de 512 x 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento (ImageNet top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| naflexvit_huge_patch16_radio_v3.c_radio (este) | 651,6 M | NaFlex variable; rejilla 128x128 | 82,65 zero-shot, 86,23 kNN (v3-H) | NVIDIA Open Model License | Hugging Face, timm |
| nvidia/C-RADIOv4-H | no disponible | no disponible | 83,09 zero-shot, 86,68 kNN | NVIDIA Open Model License | Hugging Face |
| C-RADIOv4-SO400M | no disponible | no disponible | 82,01 zero-shot, 85,75 kNN | NVIDIA Open Model License | Hugging Face |
| vit_huge_patch16_radio_v3 (C-RADIOv3-H resolucion fija) | ~651,6 M | Resolucion fija | Equivalente a v3-H | NVIDIA Open Model License | Hugging Face, timm |

El modelo se situa por detras de C-RADIOv4-H en todas las metricas (0,44 puntos en zero-shot, 0,45 en kNN, 2,45 en ADE20k) pero supera a C-RADIOv4-SO400M en clasificacion zero-shot y kNN. Frente a la variante de resolucion fija `vit_huge_patch16_radio_v3`, ofrece el mismo rendimiento base con la ventaja del soporte de resolucion y aspecto variables.

## Limitaciones y advertencias

- No incluye las cabezas adaptadoras de los profesores ni el encoder de texto, por lo que no ofrece alineamiento texto-imagen zero-shot directo; para usar el modelo en tareas de texto-imagen hay que anadir un adaptador y encoder compatibles.
- Es un encoder visual, no un modelo de lenguaje: no tiene capacidades de generacion, razonamiento textual, codigo ni multilingues.
- Los datos de sesgo del modelo no estan publicados; al heredar profesores entrenados con datasets web a gran escala (incluido el NV-CC-Img-Text-Dataset), presenta los sesgos de representacion tipicos de esos corpus.
- Riesgo de alucinacion no aplica en sentido textual, pero las predicciones descendentes pueden degradarse en dominios muy alejados de los datos de entrenamiento.
- La licencia NVIDIA Open Model License impone condiciones adicionales sobre el uso comercial; es necesario revisar el acuerdo completo antes de desplegarlo en productos.
- La validez de los resultados con resolucion distinta a 512x512 no esta documentada con tabla comparativa, aunque la variante NaFlex soporte esas entradas.
- El resultado de C-RADIOv4-H es mejor que el de esta variante en tablas oficiales; si el objetivo es rendimiento maximo conviene evaluar esa alternativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timm/naflexvit_huge_patch16_radio_v3.c_radio
- Pesos originales: https://huggingface.co/nvidia/C-RADIOv3-H
- Repositorio RADIO de NVlabs: https://github.com/NVlabs/RADIO
- Variante de resolucion fija: https://huggingface.co/timm/vit_huge_patch16_radio_v3.c_radio
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Paper RADIOv2.5: https://arxiv.org/abs/2412.07679
- Paper FeatSharp: https://arxiv.org/abs/2502.16025
- Paper PHI-S: https://arxiv.org/abs/2410.01680
- Paper AM-RADIO: https://arxiv.org/abs/2312.06709
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
