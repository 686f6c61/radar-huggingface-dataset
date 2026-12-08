# ZhengPeng7/BiRefNet-V2-COD

## Resumen

BiRefNet-V2-COD es un modelo de segmentación de imágenes especializado en detección de objetos camuflados (Camouflaged Object Detection, COD). Lo desarrolla ZhengPeng7 como parte del proyecto BiRefNet-V2, presentado en el artículo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272). El modelo parte de un backbone DINOv3-L (ViT-Large de timm) y añade la arquitectura de referencia bilateral característica de la familia BiRefNet, orientada a generar máscaras de alta resolución con bordes precisos.

El problema que resuelve es la separación de objetos que se confunden visualmente con el fondo (animales camuflados, objetos con bajo contraste, escenas naturales complejas), una tarea más exigente que la eliminación de fondo convencional. Con 312 millones de parámetros y un repositorio de 3,2 GB, es un modelo de tamaño medio pensado para inferencia en producción, con soporte para transformers, ONNX y transformers.js.

Es relevante ahora porque la detección de objetos camuflados tiene aplicaciones directas en visión artificial industrial, búsqueda y rescate, agricultura de precisión y análisis de imágenes médicas, y porque el modelo se distribuye con licencia MIT y pesos en safetensors, lo que facilita su integración en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-Large (DINOv3-L) con módulo de referencia bilateral BiRefNet-V2 |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors y ONNX; cuantizaciones INT8/FP16 no documentadas en la información disponible) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Modelo base | timm/vit_large_patch16_dinov3.lvd1689m |
| Pipeline | image-segmentation |
| Tamano del repositorio | 3,2 GB |

## Arquitectura y entrenamiento

El modelo combina un backbone ViT-Large preentrenado con DINOv3 (variante `vit_large_patch16_dinov3.lvd1689m` de timm) con la arquitectura BiRefNet-V2, que introduce referencias bilaterales para refinar la segmentación de alta resolución. Esta combinación permite generar máscaras dicotómicas (objeto frente a fondo) con bordes finos, algo crítico en escenarios de camuflaje donde el contraste entre objeto y fondo es mínimo.

El entrenamiento se realizó sobre los conjuntos COD10K-TR y CAMO-TR, con un total de 4.040 imágenes, durante 30 épocas según el schedule de `scripts/train.sh` del repositorio oficial. Los pesos publicados corresponden a la época 12 (`cod--epoch_12`). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo puramente de visión. Tampoco se detalla la composición exacta del dataset más allá de las fuentes citadas.

## Capacidades

- Segmentación de imágenes para detección de objetos camuflados (COD), con generación de máscaras binarias objeto/fondo.
- Segmentación de objetos destacados (Salient Object Detection, SOD), según las etiquetas del repositorio.
- Generación de máscaras de alta resolución con bordes precisos, orientada a eliminación de fondo (background removal).
- Soporte de inferencia vía transformers, ONNX y transformers.js (ejecución en navegador).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No dispone de modo thinking, visión multimodal, audio ni otras capacidades generativas.

## Casos de uso

- Eliminación de fondo en fotografía de producto: el modelo genera máscaras precisas incluso cuando el producto tiene bajo contraste con el fondo, lo que lo hace adecuado para catálogos de e-commerce donde otros modelos fallan.
- Búsqueda y rescate en entornos naturales: detección de personas o animales camuflados en imágenes aéreas o de drones, aprovechando su entrenamiento específico en COD10K y CAMO.
- Agricultura de precisión: identificación de plagas o plantas adventicias que se confunden con el cultivo, usando la capacidad de segmentar objetos con camuflaje visual.
- Análisis de imágenes médicas: segmentación de lesiones o estructuras con bajo contraste respecto al tejido circundante, donde la referencia bilateral ayuda a preservar bordes.
- Inspección industrial: detección de defectos o piezas que se mimetizan con la superficie, en líneas de control de calidad automatizadas.
- Edición de imagen y vídeo en el navegador: integración vía transformers.js para herramientas de recorte y separación de sujeto sin backend, gracias a los pesos ONNX incluidos.
- Vigilancia de fauna: monitorización de animales camuflados en su hábitat mediante trampas cámara, con máscaras de alta resolución para análisis posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Mayor es mejor excepto en MAE.

| Test set | S-measure | weighted F | mean F | mean E | max E | MAE |
|---|---|---|---|---|---|---|
| TE-CAMO | 0,925 | 0,909 | 0,916 | 0,963 | 0,971 | 0,024 |
| TE-COD10K | 0,934 | 0,901 | 0,906 | 0,970 | 0,978 | 0,012 |
| NC4K | 0,928 | 0,908 | 0,918 | 0,959 | 0,967 | 0,020 |
| CHAMELEON | 0,938 | 0,913 | 0,918 | 0,970 | 0,980 | 0,016 |

Los conjuntos de test tienen 250 (TE-CAMO), 2.026 (TE-COD10K), 4.121 (NC4K) y 76 imágenes (CHAMELEON). CHAMELEON no se reporta en el artículo. No se han publicado en la información disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP16 (312 M de parámetros) más memoria para activaciones; en la práctica se recomienda al menos 4-6 GB para imágenes de alta resolución.
- GPU recomendadas: NVIDIA A100 o H100 para procesamiento por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual con alta resolución.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 2070 en adelante), especialmente con pesos ONNX o FP16.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js para navegador, y despliegue vía endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea principal | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| BiRefNet-V2-COD | 312 M | COD / SOD / segmentación dicotómica | MIT | safetensors, ONNX | no aplica |
| BiRefNet (v1) | no disponible en la información | Segmentación dicotómica de alta resolución | MIT (según repositorio original) | safetensors | no aplica |
| SAM 2 (Segment Anything 2) | no disponible en la información | Segmentación promptable general | Apache 2.0 (según Meta) | safetensors | no aplica |
| U2-Net / U2-Netp | no disponible en la información | SOD / eliminación de fondo | Apache 2.0 (según repositorio) | PyTorch, ONNX | no aplica |

La comparativa se limita a categorías generales; no se dispone en la información proporcionada de resultados de benchmarks cruzados entre estos modelos. BiRefNet-V2-COD se diferencia por su especialización en camuflaje y por el backbone DINOv3-L, frente a enfoques más generalistas como SAM 2.

## Limitaciones y advertencias

- Modelo especializado en segmentación binaria objeto/fondo; no realiza clasificación semántica ni instancias múltiples.
- Riesgo de alucinación de máscaras en escenas sin objeto claramente definido o con fondos texturizados complejos.
- Entrenado principalmente con imágenes de camuflaje natural (animales, personas, escenas); el rendimiento en dominios muy distintos (médico, satelital, industrial) no está validado en la información disponible.
- Sesgos potenciales derivados de los datasets de entrenamiento (COD10K, CAMO), con posible sobrerrepresentación de ciertas categorías de objetos.
- Aunque la licencia del modelo es MIT, los datasets de evaluación tienen restricciones: TE-COD10K es solo para uso no comercial y TE-CAMO es CC BY-NC-SA 4.0, lo que puede afectar a la validación y a la reproducibilidad en entornos comerciales.
- No soporta texto, por lo que no puede usarse para tareas de lenguaje, agentes o tool calling.
- No se documentan cuantizaciones oficiales ni latencias de referencia; el rendimiento en producción debe medirse en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-COD
- Repositorio del código: https://github.com/ZhengPeng7/BiRefNet-V2
- Artículo BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Artículo CAMO (CVIU 2019): https://arxiv.org/abs/2105.09451
- Artículo COD10K (CVPR 2020): https://openaccess.thecvf.com/content_CVPR_2020/html/Fan_Camouflaged_Object_Detection_CVPR_2020_paper.html
- Artículo NC4K (CVPR 2021): https://arxiv.org/abs/2103.04011
- Dataset COD10K / SINet: https://github.com/DengPingFan/SINet
- Dataset CAMO: https://sites.google.com/view/ltnghia/research/camo
- Dataset NC4K: https://github.com/JingZhang617/COD-Rank-Localize-and-Segment
- Dataset CHAMELEON: https://www.polsl.pl/rau6/chameleon-database-animal-camouflage-analysis/
- DINOv3 (backbone): https://github.com/facebookresearch/dinov3
