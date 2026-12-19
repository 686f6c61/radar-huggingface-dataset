# ZhengPeng7/BiRefNet_dynamic

## Resumen
BiRefNet_dynamic es una variante del modelo BiRefNet (Bilateral Reference Network) para segmentación dicotómica de imágenes de alta resolución, desarrollado por Peng Zheng y colaboradores de la Universidad de Nankai, la Universidad Politécnica del Noroeste, la Universidad Nacional de Defensa de China, la Universidad de Aalto, el Laboratorio de IA de Shanghái y la Universidad de Trento. El modelo resuelve el problema de la segmentación de objetos con formas arbitrarias (recorte de fondo, generación de máscaras, detección de objetos camuflados y objetos salientes) en un rango amplio de resoluciones de entrada.

A diferencia de BiRefNet-general, que trabaja a una resolución fija de 1024x1024, esta variante "dynamic" fue entrenada con formas arbitrarias de entre 256x256 y 2304x2304 píxeles, lo que le permite adaptarse a entradas de cualquier tamaño con mayor robustez. Según la model card, supera a BiRefNet-general y BiRefNet_HR-general en los conjuntos de validación reservados DIS-VD y TE-P3M-500-NP.

El modelo cuenta con 220,7 millones de parámetros, se distribuye en formato safetensors con licencia MIT y está integrado en el ecosistema Hugging Face mediante `transformers` con código personalizado (`trust_remote_code=True`). Es relevante ahora porque ofrece una alternativa de código abierto, ligera y de alto rendimiento para pipelines de recorte de fondo y segmentación fina en producción, con más de 14.000 descargas en el Hub.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (Bilateral Reference Network), red de segmentación basada en transformers con referencias bilaterales |
| Parametros totales | 220.700.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-segmentation |
| Libreria | birefnet (custom_code, requiere `trust_remote_code=True`) |
| Tamano del repo | 1.3 GB |
| Resoluciones de entrenamiento | 256x256 a 2304x2304 (formas arbitrarias) |

## Arquitectura y entrenamiento
BiRefNet es una red de segmentación de imágenes diseñada para segmentación dicotómica de alta resolución (DIS, Dichotomous Image Segmentation). Su innovación principal es el mecanismo de "referencia bilateral", que combina referencias de alto nivel (semánticas, provenientes de las capas profundas) y de bajo nivel (detalles finos, de las capas superficiales) para refinar los mapas de segmentación y producir máscaras de alta calidad con bordes precisos. La arquitectura se apoya en un backbone tipo transformer con decodificadores multi-escala y módulos de fusión de características.

Esta variante "dynamic" fue entrenada específicamente con formas de entrada arbitrarias en el rango 256x256 a 2304x2304, en lugar de la resolución fija de 1024x1024 de BiRefNet-general. Según la model card, el modelo muestra "gran robustez en entradas de cualquier forma" y supera a BiRefNet-general y BiRefNet_HR-general en los conjuntos de validación reservados DIS-VD y TE-P3M-500-NP. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset, aunque el modelo está asociado a las tareas DIS, COD (Camouflaged Object Detection) y SOD (Salient Object Detection). No se menciona el uso de RLHF/DPO, algo esperable en un modelo de visión.

## Capacidades
- Segmentación dicotómica de imágenes de alta resolución (DIS): separa primer plano y fondo con máscaras de alta precisión.
- Recorte de fondo (background removal): genera máscaras alfa para eliminar el fondo de imágenes.
- Generación de máscaras (mask generation): produce máscaras binarias de objetos.
- Detección de objetos camuflados (COD): identifica objetos integrados en el fondo.
- Detección de objetos salientes (SOD): localiza el objeto principal de una escena.
- Robustez ante formas arbitrarias: entrenado con resoluciones de 256x256 a 2304x2304.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de visión puro).
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la segmentación de imagen.

## Casos de uso
- Recorte de fondo en e-commerce: el modelo genera máscaras alfa de alta precisión para fotos de producto, lo que permite sustituir fondos de forma automatizada gracias a su entrenamiento en formas arbitrarias y su robustez en resoluciones variables.
- Edición de imagen y diseño gráfico: integrado en herramientas de edición (por ejemplo, GIMP, Photoshop o web apps) para extraer sujetos de forma automática antes de aplicar composiciones o efectos.
- Segmentación en pipelines de visión por computador: como etapa de preprocesado en sistemas de análisis de imagen (detección de objetos, seguimiento, clasificación) donde se necesita una máscara fina del objeto principal.
- Detección de objetos camuflados en imágenes aéreas o naturales: útil en aplicaciones de búsqueda y rescate, vigilancia o análisis medioambiental donde los objetos se confunden con el fondo.
- Generación de máscaras para modelos de difusión: el modelo puede producir máscaras de segmentación usadas como condicionamiento en pipelines de inpainting o edición generativa.
- Procesado de imágenes médicas o científicas: segmentación de estructuras de interés en imágenes de alta resolución, aprovechando la capacidad del modelo para trabajar con entradas de hasta 2304x2304 píxeles.
- Automatización de flujos de trabajo con imágenes: integrado vía `transformers` en servicios de procesamiento por lotes para recortar y preparar imágenes de catálogo o datasets de entrenamiento.

## Benchmarks y rendimiento
La model card indica que BiRefNet_dynamic supera a BiRefNet-general y BiRefNet_HR-general en los conjuntos de validación reservados DIS-VD y TE-P3M-500-NP, y muestra gráficas comparativas (no tabuladas en el texto disponible). No se han publicado resultados numéricos de benchmarks (por ejemplo, métricas como mIoU, F-measure o MAE) en la información proporcionada, por lo que no se incluyen cifras concretas.

| Benchmark | BiRefNet_dynamic | BiRefNet-general | BiRefNet_HR-general |
|---|---|---|---|
| DIS-VD | Superior según la model card (sin cifras) | Inferior | Inferior |
| TE-P3M-500-NP | Superior según la model card (sin cifras) | Inferior | Inferior |

No se han publicado resultados numéricos detallados en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; con 220,7 millones de parámetros y pesos en safetensors (repo de 1,3 GB), se estima un consumo en torno a 2-4 GB en fp32 y menos en fp16, aunque no hay cifra oficial.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: `transformers` con `AutoModelForImageSegmentation` y `trust_remote_code=True`; también disponible vía el repositorio GitHub de BiRefNet y una demo en Hugging Face Spaces.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet_dynamic | 220,7 M | 256x256 a 2304x2304 (formas arbitrarias) | Superior a BiRefNet-general y BiRefNet_HR-general en DIS-VD y TE-P3M-500-NP (sin cifras) | MIT | Hugging Face, GitHub, HF Spaces |
| BiRefNet-general | no disponible | 1024x1024 fijo | Inferior a BiRefNet_dynamic según la model card | MIT | Hugging Face |
| BiRefNet_HR-general | no disponible | alta resolucion fija | Inferior a BiRefNet_dynamic según la model card | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables (por ejemplo, SAM, U2-Net o IS-Net) en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al ser un modelo de segmentación, su rendimiento puede degradarse en dominios de imagen alejados de los datos de entrenamiento (DIS, COD, SOD).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir máscaras incorrectas en escenas complejas o con múltiples objetos.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la resolución de entrada está acotada al rango de entrenamiento (256x256 a 2304x2304).
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; no obstante, conviene revisar los términos del código personalizado (`custom_code`) y de las dependencias.
- Caveats para producción: requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar código del autor; el código en Hugging Face puede no estar siempre sincronizado con el repositorio GitHub; el modelo no incluye cuantizaciones oficiales ni versiones GGUF/ONNX en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet_dynamic
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet
- Paper arXiv: https://arxiv.org/pdf/2401.03407
- Paper en revista (CAAI AIR 2024): https://www.sciopen.com/article/pdf/10.26599/AIR.2024.9150038.pdf
- Página del proyecto: https://www.birefnet.top
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Modelo BiRefNet-general en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet
- Carpeta de resultados de evaluación (Google Drive): https://drive.google.com/drive/u/0/folders/1J79uL4xBaT3uct-tYtWZHKS2SoVE2cqu
- Notebook de inferencia de imagen única (Colab): https://colab.research.google.com/drive/14Dqg7oeBkFEtchaHLNpig2BcdkZEogba?usp=drive_link
- Notebook de inferencia y evaluación (Colab): https://colab.research.google.com/drive/1MaEiBfJ4xIaZZn0DqKrhydHB8X97hNXl#scrollTo=DJ4meUYjia6S
