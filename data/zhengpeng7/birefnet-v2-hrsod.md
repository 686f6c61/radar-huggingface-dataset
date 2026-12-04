# ZhengPeng7/BiRefNet-V2-HRSOD

## Resumen

BiRefNet-V2-HRSOD es un modelo de segmentación de imágenes especializado en detección de objetos salientes de alta resolución (HRSOD, por sus siglas en inglés). Lo desarrolla ZhengPeng7 y forma parte de la familia BiRefNet-V2, presentada en el artículo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272). El modelo resuelve el problema de aislar el objeto o sujeto principal de una imagen con bordes precisos, incluso en resoluciones 4K o superiores, una tarea relevante para eliminación de fondos, generación de máscaras y edición fotográfica automatizada.

Técnicamente se construye sobre el backbone DINOv3-L (ViT-Large con parches de 16x16, preentrenado en el dataset LVD-1689M) y suma 312.370.807 parámetros totales, con pesos en formato safetensors y un tamaño de repositorio de 0,6 GB. La arquitectura combina la referencia bilateral característica de BiRefNet con un codificador de visión de última generación, lo que le permite manejar detalles finos en imágenes de alta resolución.

Su relevancia actual radica en que ofrece resultados de segmentación de primer nivel (S-measure de 0,979 en DAVIS-S y 0,968 en TE-HRSOD) con un coste computacional contenido, lo que lo hace apto tanto para investigación como para pipelines de producción en los que se necesita segmentación de alta calidad sin depender de modelos generativos pesados. La licencia DINOv3 impone restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone DINOv3-L (ViT-Large patch16) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors |
| Tarea | image-segmentation (HRSOD, DIS, COD, SOD) |
| Modelo base | timm/vit_large_patch16_dinov3.lvd1689m |
| Tamano del repositorio | 0,6 GB |
| Libreria | transformers |
| Requiere codigo personalizado | si (custom_code) |

## Arquitectura y entrenamiento

BiRefNet-V2-HRSOD emplea la arquitectura BiRefNet-V2, una evolución del diseño de referencia bilateral de BiRefNet, acoplada a un backbone DINOv3-L. El backbone es un Vision Transformer de tipo ViT-Large con parches de 16x16, preentrenado por Meta con el esquema DINOv3 sobre el dataset LVD-1689M, lo que aporta representaciones visuales densas y robustas. La cabeza de segmentación de BiRefNet-V2 procesa las características multiescala para producir máscaras binarias de alta resolución con bordes finos, apoyándose en el mecanismo de referencia bilateral que refina progresivamente la predicción.

El entrenamiento se realizó sobre las particiones de entrenamiento de DUTS-TR, HRSOD-TR y UHRSD-TR, tres conjuntos orientados a detección de objetos salientes de alta resolución. El checkpoint publicado corresponde a la fila `sota_hrsod_canonical_dhu_1--epoch_16` de los registros de evaluación del autor. No se especifican en la información disponible el número total de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables a un modelo de segmentación). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de objetos salientes de alta resolución (HRSOD): genera máscaras binarias precisas de hasta 4K y superiores.
- Segmentación dicotómica de imágenes (DIS): separa el objeto principal del fondo con detalle fino.
- Detección de objetos camuflados (COD): identifica objetos que se confunden con el fondo.
- Detección de objetos salientes (SOD): localiza la región más prominente de una imagen.
- Eliminación de fondos y generación de máscaras (background-removal, mask-generation).
- Procesamiento de imágenes de alta resolución sin pérdida notable de detalle en los bordes.
- Integración con la librería transformers mediante código personalizado (custom_code).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual.
- No dispone de capacidades multilingües ni de generación de texto.

## Casos de uso

- Eliminación de fondos en fotografía de producto: el modelo aísla el objeto principal con bordes limpios incluso en imágenes de alta resolución, lo que permite generar PNG con transparencia para catálogos de comercio electrónico.
- Edición fotográfica automatizada: en herramientas de retoque, se usa para crear máscaras de sujeto que alimentan operaciones de desenfoque de fondo, sustitución de fondos o ajustes selectivos de color.
- Segmentación en pipelines de vídeo: al aplicar el modelo fotograma a fotograma sobre secuencias de alta definición (como las de DAVIS), se obtienen máscaras de sujeto para efectos de postproducción o seguimiento.
- Detección de objetos camuflados en imágenes aéreas o de vigilancia: su entrenamiento en COD le permite localizar elementos que se mimetizan con el entorno, útil en inspección de infraestructuras o análisis de imágenes satelitales.
- Generación de máscaras para modelos generativos: las máscaras de alta calidad sirven como entrada para inpainting o outpainting en flujos de difusión, delimitando con precisión la región a regenerar.
- Preprocesado en visión por computador industrial: separar la pieza del fondo en imágenes de alta resolución facilita el control de calidad y la medición dimensional en líneas de fabricación.
- Investigación en saliencia visual: sirve como línea base reproducible para experimentos de HRSOD, DIS y SOD gracias a sus resultados publicados y a su disponibilidad en Hugging Face.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente). Mayor es mejor salvo en MAE, donde menor es mejor.

| Test set | S-measure | max F | mean E | MAE |
|---|---|---|---|---|
| DAVIS-S | 0,979 | 0,984 | 0,993 | 0,00396 |
| TE-HRSOD | 0,968 | 0,969 | 0,980 | 0,010 |
| TE-UHRSD | 0,960 | 0,967 | 0,973 | 0,015 |
| TE-DUTS | 0,950 | 0,949 | 0,969 | 0,016 |
| DUT-OMRON | 0,895 | 0,864 | 0,916 | 0,035 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 312 millones de parámetros en fp32, los pesos ocupan aproximadamente 1,25 GB; en fp16, unos 0,62 GB. A ello hay que sumar la memoria de activaciones, que depende de la resolución de entrada y puede ser el factor dominante en imágenes 4K.
- GPU recomendadas: A100 o H100 para procesamiento por lotes de imágenes de muy alta resolución; RTX 4090 o RTX 3090 para inferencia individual en 4K.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM para imágenes de resolución moderada; para 4K conviene disponer de 16 GB o más.
- Opciones de despliegue: transformers con código personalizado (custom_code), o el repositorio oficial de BiRefNet-V2 en GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea principal | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2-HRSOD | 312,4 M | HRSOD, DIS, COD, SOD | Alta resolucion (4K+) | dinov3-license | Hugging Face, GitHub |
| BiRefNet (v1) | no disponible en la informacion | DIS, HRSOD | Alta resolucion | no disponible en la informacion | Hugging Face, GitHub |
| Otros checkpoints BiRefNet-V2 | no disponible en la informacion | DIS, HRSOD | Alta resolucion | dinov3-license | GitHub del autor |

No se dispone en la información proporcionada de datos de rendimiento de los modelos alternativos que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datasets de saliencia (DUTS, HRSOD, UHRSD) puede heredar sesgos de composición y de las anotaciones de esas fuentes.
- Riesgo de alucinación: en segmentación se traduce en máscaras espurias o bordes incorrectos en escenas ambiguas, con múltiples objetos salientes o fondos complejos; el MAE de 0,035 en DUT-OMRON sugiere un rendimiento inferior en escenas con varios objetos.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; su ámbito es exclusivamente visual.
- Restricciones de licencia: la licencia DINOv3 (dinov3-license) es de tipo "other" y puede imponer condiciones al uso comercial; es imprescindible revisar el enlace oficial antes de desplegarlo en producción.
- Licencia de los datos de evaluación: varios conjuntos de test (DAVIS-S, TE-DUTS, DUT-OMRON) no declaran licencia o reservan todos los derechos sobre las anotaciones, lo que limita su redistribución.
- Dependencia de código personalizado: requiere `trust_remote_code` en transformers, con el riesgo de seguridad asociado a ejecutar código del repositorio.
- Caveat para producción: el rendimiento en imágenes 4K depende fuertemente de la memoria de GPU disponible; conviene validar la latencia y el consumo en el hardware objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-HRSOD
- Repositorio oficial BiRefNet-V2: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Dataset DUTS: https://saliencydetection.net/duts/
- Dataset DUT-OMRON: https://saliencydetection.net/dut-omron/
- Dataset HRSOD: https://github.com/yi94code/HRSOD
- Dataset UHRSD (PGNet): https://github.com/iCVTEAM/PGNet
- Paper HRSOD (ICCV 2019): https://arxiv.org/abs/1908.07274
- Paper UHRSD (CVPR 2022): https://arxiv.org/abs/2204.05041
- Paper DUTS (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Wang_Learning_to_Detect_CVPR_2017_paper.html
- Paper DUT-OMRON (CVPR 2013): https://openaccess.thecvf.com/content_cvpr_2013/html/Yang_Saliency_Detection_via_2013_CVPR_paper.html
