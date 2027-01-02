# PlantNet/plantdino-cnxt-distilled

## Resumen

Pl@ntDINO ConvNeXt-T (distilled) es un backbone de visión auto-supervisado de 27,8 millones de parámetros desarrollado por Pl@ntNet, destilado a partir del modelo profesor Pl@ntDINO ViT-L/16 y inicializado desde DINOv3 ConvNeXt-T de Meta. Su propósito es extraer representaciones visuales especializadas en imágenes de plantas, sin utilizar etiquetas supervisadas durante el entrenamiento.

El modelo resuelve el problema de obtener un extractor de características compacto y eficiente para tareas de biodiversidad y agricultura (clasificación de especies, detección de enfermedades, segmentación, conteo), manteniendo el rendimiento de un transformer grande a una fracción del coste computacional. Con 27,8M de parámetros y una dimensión de embedding de 768, está pensado para inferencia en hardware modesto.

No es un clasificador: devuelve un embedding global por imagen y características espaciales por parche (grid H/32 × W/32), sobre las que el usuario debe añadir una sonda lineal, k-NN o una cabeza específica de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-T (stride 32), red convolucional pura |
| Parametros totales | 27.820.128 (27,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (visión; resolución de entrada múltiplo de 32, 512×512 por defecto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin text) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors (transformers) |

Propiedades adicionales: dimensión de embedding 768; tamaño del repo 0,1 GB; salida por imagen = 1 token global + parches H/32 × W/32; sin register tokens.

## Arquitectura y entrenamiento

ConvNeXt-T es una red convolucional moderna con stride 32 que produce un vector de embedding global de 768 dimensiones y un mapa de características espaciales. El modelo se inicializa desde facebook/dinov3-convnext-tiny-pretrain-lvd1689m y se destila a partir del profesor congelado Pl@ntDINO ViT-L/16 (290M parámetros), entrenado de forma auto-supervisada sobre 289 millones de imágenes de plantas de Pl@ntNet.

Los datos de destilación son aproximadamente 20 millones de imágenes: 19M de observaciones validadas por la comunidad en Pl@ntNet más 1,3M de ImageNet-1K. No se emplearon etiquetas. El preprocesado normaliza con estadísticas de la colección Pl@ntNet (media 0,442/0,469/0,326; desviación 0,235/0,221/0,232), no con las de ImageNet.

## Capacidades

- Extracción de embeddings globales de imagen (vector de 768 dimensiones) para clasificación, búsqueda por similitud o clustering.
- Extracción de características espaciales por parche con resolución configurable (256, 512, 768, siempre múltiplos de 32).
- Aprendizaje auto-supervisado sin etiquetas; pensado para aprendizaje por transferencia (sonda lineal, k-NN, few-shot).
- Especialización en dominios de plantas: especies, enfermedades, variedades, segmentación, detección y conteo.
- No dispone de cabeza de clasificación ni vocabulario de etiquetas.
- Sin capacidades de texto, tool calling, agentes ni razonamiento multilingüe (es un modelo exclusivamente visual).

## Casos de uso

- Identificación de especies de plantas: usar el embedding global como entrada a una sonda lineal o un clasificador k-NN entrenado con etiquetas propias; el modelo ya incorpora sesgo hacia morfología vegetal.
- Detección de enfermedades en cultivos: extraer características densas y entrenar una cabeza de clasificación por enfermedad, aprovechando el rendimiento reportado en el conjunto de benchmarks de enfermedad.
- Segmentación de vegetación o partes de planta: usar el mapa de características espaciales (1, 768, H/32, W/32) como entrada a una red de segmentación semántica o de instancias.
- Conteo de plantas o hojas en imágenes de campo: combinar las características espaciales con una cabeza de regresión o detección para tareas de fenotipado (el modelo evalúa MAE en TPC-268).
- Búsqueda visual y agrupamiento de observaciones: indexar embeddings de imágenes de herbario o de campo para recuperar imágenes similares o agrupar fenotipos.
- Filtrado y triaje en pipelines de ciencia ciudadana: prefiltrar imágenes de Pl@ntNet o de aplicaciones agrícolas por similitud a prototipos conocidos antes de la validación humana.
- Extracción de características en dispositivos con recursos limitados: al tener solo 27,8M de parámetros, puede ejecutarse en GPU de consumo o incluso en CPU para inferencia por lotes.

## Benchmarks y rendimiento

Resultados de características congeladas, promediados por grupo de tareas sobre un benchmark de 17 datasets de plantas (negrita = mejor de cada par).

| Arquitectura | Modelo | Especies ↑ | Enfermedad ↑ | Variedad ↑ | Segmentación ↑ | Detección ↑ | Conteo MAE ↓ |
|---|---|---:|---:|---:|---:|---:|---:|
| ConvNeXt-T | DINOv3 | 54,6 | 54,9 | 57,2 | 53,7 | 36,6 | 24,60 |
| ConvNeXt-T | Pl@ntDINO (este modelo) | **71,2** | **61,2** | **71,4** | **56,5** | **41,3** | **23,89** |
| ConvNeXt-B | DINOv3 | 58,9 | 56,3 | 63,6 | 55,4 | 38,3 | **23,25** |
| ConvNeXt-B | Pl@ntDINO | **72,5** | **61,2** | **71,3** | **57,4** | **42,1** | 25,26 |
| ViT-S/16 | DINOv3 | 55,9 | 58,8 | 63,5 | 61,7 | **35,7** | 20,02 |
| ViT-S/16 | Pl@ntDINO | **68,9** | **60,6** | **69,8** | 61,7 | 34,3 | **19,61** |
| ViT-B/16 | DINOv3 | 64,3 | 61,2 | 64,9 | **64,2** | **38,5** | 23,70 |
| ViT-B/16 | Pl@ntDINO | **74,3** | **62,6** | **69,4** | 63,0 | 35,5 | **19,77** |
| ViT-L/16 | DINOv3 | 69,8 | 64,4 | 73,9 | **65,1** | 43,9 | 20,62 |
| ViT-L/16 | Pl@ntDINO (profesor) | **75,8** | **64,7** | **75,7** | 64,9 | **45,4** | **17,05** |

Notas metodológicas de la model card: *Especies* agrega 12 métricas (lineal, 20-NN, few-shot, parcelas de vegetación, herbario); *Enfermedad* 4 métricas; *Variedad* precisión lineal en 3 cultivos; *Segmentación* mIoU medio en 4 datasets; *Detección* mAP medio en PhenoBench (plantas y hojas); *Conteo* MAE medio en TPC-268 (menor es mejor).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27,8M de parámetros en fp32 ocupa ~111 MB de pesos, y con cuantización a fp16 o int8 sería menor, aunque no se han publicado cifras.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en cualquier GPU moderna, incluidas RTX 3060/4060/4090, A100, H100, así como en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros (27,8M).
- Opciones de despliegue: transformers (AutoImageProcessor + AutoModel); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Consideración de entrada: la resolución debe ser múltiplo de 32; el procesador usa 512×512 por defecto, lo que implica 256 parches por imagen además del token global.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Especies ↑ | Enfermedad ↑ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Pl@ntDINO ConvNeXt-T (este) | 27,8M | ConvNeXt-T | 71,2 | 61,2 | dinov3-license | Hugging Face (PlantNet) |
| Pl@ntDINO ViT-S/16 (distilled) | no disponible | ViT-S/16 | 68,9 | 60,6 | no disponible | Hugging Face (PlantNet) |
| Pl@ntDINO ViT-B/16 (distilled) | no disponible | ViT-B/16 | 74,3 | 62,6 | no disponible | Hugging Face (PlantNet) |
| DINOv3 ConvNeXt-T | no disponible | ConvNeXt-T | 54,6 | 54,9 | DINOv3 license | Hugging Face (facebook) |
| Pl@ntDINO ViT-L/16 (profesor) | 290M | ViT-L/16 | 75,8 | 64,7 | no disponible | Hugging Face (PlantNet) |

El modelo destilado supera ampliamente a su inicialización DINOv3 ConvNeXt-T en todas las tareas del benchmark (por ejemplo, +16,6 puntos en especies y +6,3 en enfermedad) y se acerca al profesor ViT-L/16 de 290M con una décima parte de los parámetros.

## Limitaciones y advertencias

- Es un extractor de características, no un clasificador: no incluye cabeza de clasificación ni vocabulario de especies; requiere añadir una sonda o cabeza de tarea.
- Sesgos potenciales derivados de los datos de Pl@ntNet (distribución geográfica, calidad de observaciones comunitarias) y de ImageNet-1K; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero las predicciones derivadas dependen de la calidad del clasificador añadido.
- La licencia es dinov3-license (no estándar); es necesario revisar sus términos antes de uso comercial o redistribución.
- Resolución de entrada restringida a múltiplos de 32; no hay register tokens.
- Idiomas y capacidades de texto no disponibles: el modelo es solo de visión.
- No se han publicado latencias, throughput ni requisitos de VRAM detallados.
- Los datos de benchmarks corresponden a características congeladas y a un conjunto específico de 17 datasets de plantas; el rendimiento fuera de ese dominio no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/PlantNet/plantdino-cnxt-distilled
- Modelo base: https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m
- Modelo profesor: https://huggingface.co/PlantNet/plantdino-vitl-290m
- Versión ViT-S/16 destilada: https://huggingface.co/PlantNet/plantdino-vits-distilled
- Versión ViT-B/16 destilada: https://huggingface.co/PlantNet/plantdino-vitb-distilled
- Versión ConvNeXt-B destilada: https://huggingface.co/PlantNet/plantdino-cnxb-distilled
- Paper (arXiv): https://arxiv.org/abs/2612.30777
- Repositorio GitHub: https://github.com/ilyassmoummad/plantdino
- Web del proyecto: https://ilyassmoummad.github.io/plantdino/
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Pl@ntNet: https://plantnet.org
