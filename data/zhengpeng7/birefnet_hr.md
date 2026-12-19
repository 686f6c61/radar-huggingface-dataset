# ZhengPeng7/BiRefNet_HR

## Resumen

BiRefNet_HR es un modelo de segmentación de imágenes de alta resolución desarrollado por Peng Zheng y colaboradores de la Universidad de Nankai, la Universidad Politécnica del Noroeste, la Universidad Nacional de Defensa de China, la Universidad de Aalto, el Shanghai AI Laboratory y la Universidad de Trento. Implementa la arquitectura BiRefNet (Bilateral Reference Network), presentada en el artículo "Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (CAAI AIR 2024), y está especializado en segmentación dicotómica de imágenes (DIS), detección de objetos camuflados (COD) y detección de objetos salientes (SOD).

La variante HR se entrenó específicamente con imágenes de 2048x2048 píxeles para inferencia a mayor resolución, lo que mejora la precisión en los contornos y detalles finos de la máscara generada. Con 220,7 millones de parámetros y un repositorio de 0,9 GB, el modelo se distribuye bajo licencia MIT y se integra en el ecosistema Hugging Face mediante `trust_remote_code=True` y la clase `AutoModelForImageSegmentation`.

Su relevancia actual radica en que ofrece un rendimiento de vanguardia en eliminación de fondos y generación de máscaras de alta calidad, con más de 50.000 descargas en Hugging Face, lo que lo convierte en una opción práctica para pipelines de producción que requieren recortes precisos de sujetos sin infraestructura de entrenamiento propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiRefNet (Bilateral Reference Network), red de segmentación con referencias bilaterales |
| Parámetros totales | 220.700.242 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantización | FP16 (modo de evaluación reportado); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (con código personalizado vía `custom_code`) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación de imágenes que emplea un mecanismo de "referencia bilateral": combina referencias de alto nivel (semánticas, provenientes de las características profundas del codificador) y de bajo nivel (detalles finos, de las características superficiales) para refinar progresivamente la máscara de segmentación. Esta doble referencia permite preservar bordes nítidos y estructuras finas, algo crítico en tareas de segmentación dicotómica de alta resolución.

La variante HR se entrenó con imágenes de 2048x2048 píxeles, lo que le permite operar a resoluciones superiores a la versión estándar BiRefNet. El modelo se evaluó en modo FP16. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). El artículo de referencia (arXiv:2401.03407) y la publicación en CAAI AIR 2024 contienen la descripción completa del entrenamiento.

## Capacidades

- Segmentación dicotómica de imágenes (DIS): separación precisa de sujeto y fondo en imágenes de alta resolución.
- Detección de objetos camuflados (COD): identificación de objetos que se confunden con el fondo.
- Detección de objetos salientes (SOD): extracción del sujeto principal de una escena.
- Generación de máscaras de alta calidad a 2048x2048 píxeles, con métricas de contorno (maxFm, wFmeasure, MAE, Smeasure, meanEm, HCE, maxEm, meanFm, adpEm, adpFm, mBA, maxBIoU, meanBIoU).
- Eliminación de fondo (background removal) como aplicación directa del pipeline `image-segmentation`.
- Integración con Hugging Face Transformers mediante `AutoModelForImageSegmentation` y `trust_remote_code=True`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.

## Casos de uso

- Eliminación de fondos en comercio electrónico: el modelo genera máscaras precisas de productos a 2048x2048, lo que permite sustituir fondos de catálogo manteniendo bordes nítidos en productos con detalles finos (joyería, textiles, calzado).
- Edición fotográfica profesional: extracción de sujetos en retratos y fotografías de alta resolución para composición, cambio de fondo o retoque selectivo, aprovechando la preservación de contornos que ofrece la referencia bilateral.
- Segmentación en imágenes médicas o científicas: aislamiento de estructuras de interés en imágenes de alta resolución donde los bordes son críticos, aunque requiere validación específica del dominio.
- Detección de objetos camuflados en aplicaciones de vigilancia o análisis de imagen: el modelo está entrenado para COD, lo que facilita localizar objetos que se mimetizan con el entorno.
- Automatización de pipelines de visión por computador: integración como etapa de preprocesado en flujos que necesitan máscaras de sujeto antes de tareas posteriores (reconocimiento, clasificación, composición).
- Generación de datasets de segmentación: uso del modelo para anotar automáticamente imágenes y acelerar la creación de conjuntos de datos de entrenamiento para otros modelos de segmentación.
- Aplicaciones de realidad aumentada y filtros: extracción en tiempo casi real de sujetos para superponer elementos virtuales, siempre que la latencia del despliegue lo permita.

## Benchmarks y rendimiento

Resultados reportados en la model card, todos en modo FP16, sobre el conjunto DIS-VD:

| Dataset | Método | Resolución | maxFm | wFmeasure | MAE | Smeasure | meanEm | HCE | maxEm | meanFm | adpEm | adpFm | mBA | maxBIoU | meanBIoU |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIS-VD | BiRefNet_HR-general-epoch_130 | 2048x2048 | 0.925 | 0.894 | 0.026 | 0.927 | 0.952 | 811 | 0.960 | 0.909 | 0.944 | 0.888 | 0.828 | 0.837 | 0.817 |
| DIS-VD | BiRefNet_HR-general-epoch_130 | 1024x1024 | 0.876 | 0.840 | 0.041 | 0.893 | 0.913 | 1348 | 0.926 | 0.860 | 0.930 | 0.857 | 0.765 | 0.769 | 0.742 |
| DIS-VD | BiRefNet-general-epoch_244 | 2048x2048 | 0.888 | 0.858 | 0.037 | 0.898 | 0.934 | 811 | 0.941 | 0.878 | 0.927 | 0.862 | 0.802 | 0.790 | 0.776 |
| DIS-VD | BiRefNet-general-epoch_244 | 1024x1024 | 0.908 | 0.877 | 0.034 | 0.912 | 0.943 | 1128 | 0.953 | 0.894 | 0.944 | 0.881 | 0.796 | 0.812 | 0.789 |

La variante HR a 2048x2048 obtiene las mejores métricas globales (maxFm 0.925, Smeasure 0.927, MAE 0.026), superando a la versión estándar BiRefNet en la misma resolución. A 1024x1024, la versión estándar obtiene mejores resultados que la HR, lo que sugiere que la HR está optimizada para operar a resolución completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 220,7 millones de parámetros en FP16, el peso del modelo ocupa aproximadamente 0,44 GB; la VRAM total dependerá de la resolución de entrada (2048x2048 requiere más memoria para activaciones).
- GPU recomendadas: no disponible. Por el tamaño del modelo, es probable que funcione en GPU consumer de gama media-alta, pero no se confirma en la información.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: Hugging Face Transformers con `AutoModelForImageSegmentation` y `trust_remote_code=True`; el repositorio de GitHub ofrece código y zoo de modelos; existen notebooks de Colab para inferencia de una sola imagen y para inferencia y evaluación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución de entrenamiento | Licencia | Disponibilidad | Rendimiento en DIS-VD (maxFm, 2048x2048) |
|---|---|---|---|---|---|
| BiRefNet_HR | 220,7 M | 2048x2048 | MIT | Hugging Face, GitHub | 0.925 |
| BiRefNet (general-epoch_244) | No disponible | No disponible | MIT | Hugging Face, GitHub | 0.888 |
| Otros modelos de segmentación (p. ej. U2-Net, IS-Net) | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La información proporcionada solo permite comparar BiRefNet_HR con la versión estándar BiRefNet. No se dispone de datos de benchmarks de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos de texto, pero la máscara generada puede incluir regiones incorrectas en escenas complejas o con objetos ambiguos; se recomienda validación cualitativa.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); la resolución de entrenamiento es 2048x2048 y el rendimiento a 1024x1024 es inferior al de la versión estándar, por lo que se recomienda usar la resolución completa.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución y sin garantías; revisar los términos completos en el archivo LICENSE del repositorio.
- Caveats para producción: requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; el repositorio de Hugging Face puede no contener la versión más reciente del código (el autor recomienda el repositorio de GitHub para la versión más actual); el modelo se evaluó en FP16, por lo que el despliegue en otras precisiones puede alterar el rendimiento; no se proporcionan datos de latencia ni throughput para planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet_HR
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet
- Artículo arXiv: https://arxiv.org/pdf/2401.03407
- Artículo en revista (CAAI AIR 2024): https://www.sciopen.com/article/pdf/10.26599/AIR.2024.9150038.pdf
- Página del proyecto: https://www.birefnet.top
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Modelo BiRefNet estándar: https://huggingface.co/ZhengPeng7/BiRefNet
- Notebook de inferencia de una sola imagen (Colab): https://colab.research.google.com/drive/14Dqg7oeBkFEtchaHLNpig2BcdkZEogba?usp=drive_link
- Notebook de inferencia y evaluación (Colab): https://colab.research.google.com/drive/1MaEiBfJ4xIaZZn0DqKrhydHB8X97hNXl#scrollTo=DJ4meUYjia6S
- Carpeta de recursos en Google Drive: https://drive.google.com/drive/folders/1s2Xe0cjq-2ctnJBR24563yMSCOu4CcxM
- Versión en chino del artículo: https://drive.google.com/file/d/1aBnJ_R9lbnC2dm8dqD0-pzP2Cu-U1Xpt/view?usp=drive_link
