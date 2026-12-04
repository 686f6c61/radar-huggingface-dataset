# ZhengPeng7/BiRefNet-V2_lite-DIS5K

## Resumen

BiRefNet-V2_lite-DIS5K es un modelo de segmentación de imágenes de tipo "dichotomous image segmentation" (DIS), es decir, la separación binaria de un objeto de primer plano respecto a su fondo con alta precisión en los contornos. Lo desarrolla ZhengPeng7 como uno de los checkpoints de la familia BiRefNet-V2, presentada en el artículo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272). Se trata de la variante "lite", construida sobre el backbone DINOv3-S+ (ViT small plus patch16) y entrenada específicamente sobre el conjunto DIS5K-TR.

El modelo resuelve tareas de recorte de fondo (background removal), generación de máscaras y segmentación de objetos camuflados o salientes, con un tamaño muy reducido: 35.393.527 parámetros totales y un repositorio de 0,1 GB. Esa combinación de bajo coste computacional y resultados competitivos en los conjuntos de test de DIS5K lo hace relevante para despliegues en producción donde el coste por imagen importa, o incluso para inferencia en hardware modesto.

La ficha se centra en lo declarado por el autor en la model card y en los resultados del model-index; cualquier dato no publicado se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (segmentación con referencias bilaterales) sobre backbone DINOv3-S+ (ViT small plus patch16) |
| Parametros totales | 35.393.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-segmentation |
| Modelo base | timm/vit_small_plus_patch16_dinov3.lvd1689m |
| Conjunto de entrenamiento | DIS5K-TR |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

BiRefNet-V2 es una evolución de la arquitectura BiRefNet, que emplea referencias bilaterales para guiar la segmentación de alta resolución: una rama de localización de bajo coste y una rama de refinamiento que recupera detalle fino en los contornos. En esta variante "lite" el backbone es DINOv3-S+, un ViT small plus con parches de 16 píxeles preentrenado por Meta (DINOv3), lo que reduce drásticamente el número de parámetros (unos 35,4 millones) frente a las variantes con backbones mayores.

El entrenamiento se realiza sobre DIS5K-TR, el split de entrenamiento del dataset DIS5K (ECCV 2022), orientado a segmentación dicotómica de alta precisión. La model card no detalla el número de tokens de imagen, la composición exacta del dataset, ni si se aplicaron etapas de refinamiento tipo RLHF/DPO (no aplicable en este dominio). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El checkpoint corresponde a la fila `scale_dinov3_splus_fulltest_3--epoch_36` de los registros de evaluación publicados por el autor.

## Capacidades

- Segmentación dicotómica de imágenes (DIS): separación precisa de objeto y fondo con contornos finos.
- Recorte de fondo (background removal) para imágenes de producto, retratos o ilustraciones.
- Generación de máscaras (mask generation) a partir de una imagen de entrada.
- Detección de objetos camuflados (Camouflaged Object Detection, COD), según las etiquetas declaradas.
- Detección de objetos salientes (Salient Object Detection, SOD).
- Salida de máscara binaria de alta resolución orientada a tareas de edición y composición.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual.
- Capacidades multilingües: no aplica.
- No dispone de modo "thinking", visión general (VQA) ni audio; su única salida es la máscara de segmentación.

## Casos de uso

- Recorte automático de producto en e-commerce: el modelo genera máscaras de alta calidad sobre fondos variables, lo que permite sustituir el fondo por plantillas de catálogo sin intervención manual y a bajo coste por imagen gracias a sus 35,4 M de parámetros.
- Edición fotográfica y herramientas de diseño: integración como paso de matting previo a la composición, aprovechando la precisión de contorno que reflejan los valores de S-measure (0,899-0,922) y MAE (0,028-0,035) en los conjuntos DIS.
- Segmentación de imágenes médicas o científicas de estructuras con formas complejas: el enfoque DIS está pensado para objetos de forma intrincada, adecuado para aislar regiones de interés en imágenes de microscopía o radiología (previa validación).
- Detección de objetos camuflados en imágenes aéreas o de vigilancia: la etiqueta COD sugiere uso en escenarios donde el objeto se confunde con el fondo, como inspección de infraestructuras o análisis de imágenes satelitales.
- Preprocesado en pipelines de visión por computador: generar máscaras para entrenar o aumentar datasets de segmentación semántica o de instancias, reduciendo la anotación manual.
- Automatización de flujos de postproducción de vídeo o imagen fija: aplicar el modelo fotograma a fotograma para separar sujetos y aplicar efectos, con la ventaja de un peso reducido que permite procesar lotes grandes en GPU de gama media.
- Extracción de recortes para sistemas de búsqueda visual o aumentación de datos: generar pares imagen-máscara de forma masiva para indexar productos o alimentar modelos de recuperación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (conjuntos de test de DIS5K). Mayor es mejor salvo en MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,877 | 0,842 | 0,032 | 0,899 | 0,923 | 107 |
| DIS-TE2 | 0,919 | 0,889 | 0,028 | 0,919 | 0,950 | 253 |
| DIS-TE3 | 0,929 | 0,898 | 0,028 | 0,922 | 0,955 | 516 |
| DIS-TE4 | 0,918 | 0,881 | 0,035 | 0,911 | 0,946 | 2.290 |
| DIS-VD | 0,907 | 0,875 | 0,031 | 0,913 | 0,942 | 818 |

Los cinco conjuntos de test contienen 500 imágenes cada uno (DIS-TE1 a DIS-TE4 y DIS-VD). No se han publicado en la información disponible resultados comparativos frente a otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: con 35,4 M de parámetros en fp32 el peso ocupa unos 142 MB; en fp16 unos 71 MB; en int8 unos 35 MB. El pico de memoria depende de la resolución de entrada, pero en cualquier caso es muy inferior a 1 GB para resoluciones habituales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema. En A100/H100 el cuello de botella será el preprocesado de imagen, no el modelo.
- Cabe holgadamente en GPU de consumo, incluidas integradas con suficiente memoria compartida; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: transformers (pipeline image-segmentation), con posibilidad de exportación a ONNX o TorchScript para servir con Triton u otros runtimes; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU modernas, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento DIS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2_lite-DIS5K | 35,4 M | no disponible | max F 0,877-0,929 en DIS-TE1..TE4; S-measure 0,899-0,922 | dinov3-license | Hugging Face (ZhengPeng7) |
| BiRefNet original (DIS5K) | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible | Hugging Face / GitHub |
| Segment Anything (SAM) | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible | Meta |
| DINOv3-S+ (backbone) | no disponible en esta ficha | no disponible | no aplica (es backbone) | dinov3-license | Meta / timm |

No se dispone de datos comparativos verificados de otros modelos en la información proporcionada; la comparativa se limita a señalar la existencia de alternativas de la misma categoría sin cifras contrastadas.

## Limitaciones y advertencias

- Licencia dinov3-license: conviene revisar los términos de Meta antes de cualquier uso comercial, ya que la licencia del backbone puede imponer restricciones adicionales a las del propio BiRefNet-V2.
- Los datos de entrenamiento (DIS5K) tienen términos de uso que restringen su utilización a investigación y educación, sin redistribución; esto puede condicionar el uso comercial del modelo derivado.
- Riesgo de alucinación de máscaras: en imágenes ambiguas o con fondos complejos puede generar contornos espurios o incluir regiones no deseadas; los valores de HCE elevados en DIS-TE4 (2.290) y DIS-VD (818) indican mayor tasa de error en escenarios difíciles.
- Rendimiento dependiente del dominio: entrenado sobre DIS5K, puede degradarse en dominios muy distintos (imágenes médicas, satelitales) sin ajuste fino.
- Sin capacidades de lenguaje ni de razonamiento: no debe emplearse para tareas de VQA, captioning ni interacción multimodal.
- No se documentan sesgos específicos ni evaluación de robustez frente a distintos grupos demográficos o condiciones de iluminación.
- El checkpoint está pensado para investigación y evaluación; el autor no garantiza su idoneidad para producción sin validación previa.
- No se han publicado resultados de benchmarks frente a modelos competidores en la información disponible, por lo que la comparación cuantitativa con alternativas no es posible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Repositorio GitHub de BiRefNet-V2: https://github.com/ZhengPeng7/BiRefNet-V2
- Artículo BiRefNet-V2 (arXiv:2611.11272): https://arxiv.org/pdf/2611.11272
- Artículo DIS (ECCV 2022, arXiv:2203.03041): https://arxiv.org/abs/2203.03041
- Página del dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Términos de uso de DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- Repositorio DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Backbone en timm: https://huggingface.co/timm/vit_small_plus_patch16_dinov3.lvd1689m
