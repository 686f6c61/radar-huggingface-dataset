# ZhengPeng7/BiRefNet-V2-COD

## Resumen

BiRefNet-V2-COD es un modelo de segmentación de imágenes especializado en detección de objetos camuflados (Camouflaged Object Detection, COD). Lo desarrolla ZhengPeng7 como parte del proyecto BiRefNet-V2, que revisa la arquitectura de referencia bilateral presentada previamente para segmentación dicotómica de alta resolución (DIS). Este checkpoint concreto emplea un backbone DINOv3-L (ViT-Large, parche 16, destilado) y se ha afinado sobre los conjuntos de entrenamiento COD10K-TR y CAMO-TR.

El modelo resuelve el problema de aislar objetos que se confunden visualmente con su entorno (animales mimetizados, objetos artificialmente camuflados), una tarea más difícil que la segmentación de primer plano convencional porque las fronteras y la textura del objeto son casi idénticas a las del fondo. Con 312 millones de parámetros y pesos en safetensors, se integra en la librería transformers mediante código personalizado.

Es relevante ahora porque la familia BiRefNet-V2 se presenta como una revisión de la arquitectura bilateral original, y este checkpoint aporta resultados de referencia en cuatro conjuntos de prueba estándar de COD con métricas S-measure por encima de 0,92. La licencia es la de DINOv3, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-Large (DINOv3-L, patch 16) como backbone, con cabecera de segmentación BiRefNet-V2 (referencia bilateral) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BiRefNet-V2-COD parte de un backbone DINOv3-L (ViT-Large con parches de 16 píxeles, variante lvd1689m de timm) y lo combina con la cabecera de segmentación BiRefNet-V2, que reformula la referencia bilateral del BiRefNet original para segmentación dicotómica de alta resolución. El modelo se ha afinado específicamente para detección de objetos camuflados, tarea en la que la separación figura-fondo es especialmente ambigua.

El entrenamiento se realizó sobre COD10K-TR y CAMO-TR durante 30 épocas, siguiendo el calendario de entrenamiento del repositorio oficial. No se detalla en la información disponible el número total de tokens ni la composición exacta del dataset más allá de estos dos conjuntos, ni si se aplicaron etapas de RLHF o DPO (no aplicables a un modelo de segmentación). La innovación técnica principal es el uso del backbone DINOv3 dentro del esquema de referencia bilateral de BiRefNet-V2, descrito en el artículo arXiv:2611.11272.

## Capacidades

- Segmentación de imágenes con pipeline `image-segmentation` en transformers.
- Detección de objetos camuflados (COD) en escenas naturales y artificiales.
- Generación de máscaras de primer plano y eliminación de fondo (background removal).
- Segmentación dicotómica de alta resolución (DIS), según la familia BiRefNet-V2.
- Detección de objetos salientes (SOD), por la tags del modelo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Eliminación de fondo en fotografía de producto: el modelo genera una máscara precisa del objeto incluso cuando el fondo comparte tonos y texturas, lo que resulta útil para catálogos de e-commerce con fondos complejos.
- Segmentación en imágenes de fauna y vida salvaje: gracias a su entrenamiento en COD10K y CAMO, aísla animales mimetizados en su hábitat, una tarea en la que los segmentadores genéricos fallan.
- Análisis de imágenes médicas o biológicas donde el tejido de interés se confunde con el entorno: la sensibilidad a bordes de la referencia bilateral ayuda a delimitar estructuras de bajo contraste.
- Automatización de flujos de recorte en diseño gráfico: integrado en un pipeline de preprocesado, permite generar máscaras alfa de forma masiva antes de la composición.
- Visión por computador para robótica o inspección: detección de objetos parcialmente ocultos o camuflados en escenas industriales o naturales.
- Investigación en percepción visual: sirve como referencia para comparar métodos de COD y DIS en los conjuntos TE-CAMO, TE-COD10K, NC4K y CHAMELEON.

## Benchmarks y rendimiento

Resultados declarados por el autor (fila `cod--epoch_12`), no verificados de forma independiente. Mayor es mejor salvo en MAE.

| Conjunto de prueba | S-measure | weighted F | mean F | mean E | max E | MAE |
|---|---|---|---|---|---|---|
| TE-CAMO | 0,925 | 0,909 | 0,916 | 0,963 | 0,971 | 0,024 |
| TE-COD10K | 0,934 | 0,901 | 0,906 | 0,970 | 0,978 | 0,012 |
| NC4K | 0,928 | 0,908 | 0,918 | 0,959 | 0,967 | 0,020 |
| CHAMELEON | 0,938 | 0,913 | 0,918 | 0,970 | 0,980 | 0,016 |

CHAMELEON no se reporta en el artículo. No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 312 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,25 GB, y en fp16 unos 0,62 GB, a lo que hay que sumar activaciones y memoria de la imagen de entrada.
- GPU recomendadas: no especificadas; por tamaño, una GPU consumer de gama media-alta (RTX 3060 12 GB o superior) debería ser suficiente para inferencia en fp16.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM, aunque el dato no está confirmado en la información.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere código personalizado), y potencialmente exportación a ONNX u otros runtimes, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos sobre los mismos conjuntos de prueba, por lo que la comparación cuantitativa no está disponible. Como referencias cualitativas de la misma categoría:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet-V2-COD | 312 M | no disponible | dinov3-license | Hugging Face |
| BiRefNet (original) | no disponible | no disponible | no disponible | Hugging Face |
| Segment Anything (SAM) | no disponible | no disponible | no disponible | Hugging Face |

No se han publicado en la información disponible métricas comparables de estos modelos frente a BiRefNet-V2-COD.

## Limitaciones y advertencias

- Licencia dinov3-license: restringe el uso comercial; es imprescindible revisar los términos de la licencia de DINOv3 antes de desplegar en producción.
- Los conjuntos de prueba tienen licencias restrictivas: TE-CAMO es CC BY-NC-SA 4.0, TE-COD10K es solo para fines no comerciales, y NC4K y CHAMELEON no declaran licencia.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinación en el sentido de máscaras incorrectas en escenas con objetos muy similares al fondo o con iluminación adversa; el modelo está especializado en COD y puede degradarse en otros dominios visuales.
- No procesa lenguaje ni texto: no admite prompts textuales ni instrucciones en lenguaje natural.
- Requiere código personalizado (`custom_code`) en transformers, lo que puede complicar el despliegue y la compatibilidad entre versiones.
- No se documentan sesgos demográficos ni de otro tipo, pero al entrenarse en datasets de animales y escenas naturales, su generalización a otros dominios no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-COD
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Artículo BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Dataset COD10K / SINet: https://github.com/DengPingFan/SINet
- Dataset CAMO: https://sites.google.com/view/ltnghia/research/camo
- Dataset NC4K: https://github.com/JingZhang617/COD-Rank-Localize-and-Segment
- Dataset CHAMELEON: https://www.polsl.pl/rau6/chameleon-database-animal-camouflage-analysis/
- Artículo CAMO (CVIU 2019): https://arxiv.org/abs/2105.09451
- Artículo COD10K (CVPR 2020): https://openaccess.thecvf.com/content_CVPR_2020/html/Fan_Camouflaged_Object_Detection_CVPR_2020_paper.html
- Artículo NC4K (CVPR 2021): https://arxiv.org/abs/2103.04011
