# PlantNet/plantdino-vits-distilled

## Resumen

Pl@ntDINO ViT-S/16 (distilled) es un backbone de visión por computador de tipo Vision Transformer pequeño (ViT-S/16, 21,6 millones de parámetros) desarrollado por PlantNet para la extracción de características en imágenes de plantas. Se obtiene mediante destilación del modelo profesor Pl@ntDINO ViT-L/16 (290M de parámetros), entrenado de forma auto-supervisada sobre 289 millones de imágenes de plantas de Pl@ntNet, partiendo de la inicialización de DINOv3 ViT-S/16.

El modelo resuelve el problema de disponer de un extractor de características compacto y específico del dominio vegetal: en lugar de entrenar desde cero, aprende a reproducir las características del profesor ViT-L congelado sobre aproximadamente 20 millones de imágenes (19 millones de observaciones validadas por la comunidad de Pl@ntNet e ImageNet-1K con 1,3 millones). No utiliza etiquetas en ningún momento del entrenamiento.

Es relevante ahora porque ofrece, con un modelo de 22M de parámetros y un repositorio de 0,1 GB, mejoras sustanciales frente a DINOv3 ViT-S/16 en tareas de biodiversidad y agricultura (por ejemplo, 68,9 frente a 55,9 en la categoría Species de un benchmark de 17 conjuntos de datos de plantas) y un tamaño manejable para despliegues en GPU de consumo. Devuelve tanto un embedding global de imagen como características espaciales por parche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16 con 4 tokens de registro (tabla: 21.596.544 pesos completos segun metadatos del Hub) |
| Parametros totales | 21,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; admite entradas de alto y ancho multiples de 16, con 256x256 por defecto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | dinov3-license (licencia "other"; enlace a https://ai.meta.com/resources/models-and-libraries/dinov3-license/) |
| Formato de pesos | safetensors |

Datos adicionales de configuración: dimensión de embedding de 384; 4 tokens de registro; pipeline `image-feature-extraction`; librería `transformers`; modelo base `facebook/dinov3-vits16-pretrain-lvd1689m` (finetune); repo de 0,1 GB.

## Arquitectura y entrenamiento

Se trata de un Vision Transformer ViT-S/16 con parches de 16x16 y 4 tokens de registro, con codificación posicional RoPE que permite entradas de cualquier resolución múltiplo de 16. La secuencia de salida tiene el formato `[CLS] + 4 x [REG] + H/16 x W/16 parches`; el token CLS se usa como embedding global (384 dimensiones) y los tokens de parches como características densas para segmentación y detección. Para una entrada de 256x256 se obtienen 256 parches (rejilla 16x16); para 768x768, 2.304 parches (48x48).

El entrenamiento es de destilación auto-supervisada sin etiquetas: el modelo parte de DINOv3 ViT-S/16 y aprende a reproducir las características del profesor Pl@ntDINO ViT-L/16 congelado sobre unos 20 millones de imágenes, 19 millones de ellas procedentes de observaciones de Pl@ntNet validadas por la comunidad y 1,3 millones de ImageNet-1K. El preprocesado usa RGB, redimensionado bicúbico, reescalado a [0, 1] y normalización con estadísticas de la colección Pl@ntNet (media (0,442, 0,469, 0,326), desviación típica (0,235, 0,221, 0,232)), en lugar de las de ImageNet. No se ha publicado información sobre RLHF, DPO u otras técnicas de ajuste con preferencias.

## Capacidades

- Extracción de características de imagen: devuelve un embedding global de 384 dimensiones (`pooler_output`) y características espaciales por parche (`last_hidden_state`).
- Características densas para tareas de segmentación y detección a resoluciones variables (multiplos de 16; por ejemplo, mapas de 48x48 a partir de 768x768).
- Entrenamiento auto-supervisado sin etiquetas, lo que permite ajuste posterior con linear probe, k-NN o cabezales de tarea.
- Especialización en el dominio vegetal: especies, enfermedades, variedades, segmentación, detección y conteo de plantas u hojas.
- No es un clasificador de especies: no incluye cabezal de clasificación ni vocabulario de etiquetas.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo de visión).
- Capacidades multilingües: no disponibles.
- Capacidades especiales: tokens de registro; codificación posicional RoPE que permite resoluciones arbitrarias múltiplos de 16; normalización específica del dominio Pl@ntNet.

## Casos de uso

- Identificación de especies a partir de imágenes: usar el embedding global como entrada de un clasificador ligero (linear probe o k-NN) entrenado con las etiquetas de una colección botánica; el modelo aporta características específicas de plantas que superan a DINOv3 ViT-S/16 en el benchmark de 12 scores de especies (68,9 frente a 55,9).
- Diagnóstico de enfermedades en cultivos: congelar el backbone y entrenar un cabezal sobre las características de parches o del embedding global; el modelo obtiene 60,6 frente a 58,8 de DINOv3 ViT-S/16 en la categoría Disease (4 scores).
- Clasificación de variedades agrícolas: para tareas de reconocimiento de variedades en tres cultivos, la precisión lineal con este modelo es 69,8 frente a 63,5 de DINOv3 ViT-S/16.
- Segmentación de vegetación y hojas: reshape de los tokens de parche a un mapa de características (por ejemplo, 384x48x48 con entrada de 768x768) y uso como backbone de segmentación; el modelo obtiene un IoU medio de 61,7 en 4 conjuntos de datos.
- Detección de plantas y hojas en campo: características densas por parche como entrada de un detector; mAP media de 34,3 en PhenoBench (plantas y hojas), frente a 35,7 de DINOv3 ViT-S/16.
- Conteo de plantas en imágenes de parcela: las características espaciales se combinan con un cabezal de conteo; error absoluto medio de 19,61 en TPC-268, mejor que DINOv3 ViT-S/16 (20,02).
- Indexación y búsqueda por similitud de imágenes de herbario o biodiversidad: usar el embedding global de 384 dimensiones para búsqueda vectorial en aplicaciones de archivo y catalogación, dado que el modelo fue entrenado con 19 millones de observaciones validadas de Pl@ntNet.

## Benchmarks y rendimiento

Resultados sobre características congeladas, promediados por grupo de tarea en un benchmark de 17 conjuntos de datos de plantas. En negrita, el mejor de cada par.

| Arquitectura | Modelo | Species ↑ | Disease ↑ | Variety ↑ | Segmentation ↑ | Detection ↑ | Counting MAE ↓ |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ViT-S/16 | DINOv3 | 55,9 | 58,8 | 63,5 | 61,7 | **35,7** | 20,02 |
| | **Pl@ntDINO (este modelo)** | **68,9** | **60,6** | **69,8** | 61,7 | 34,3 | **19,61** |
| ViT-B/16 | DINOv3 | 64,3 | 61,2 | 64,9 | **64,2** | **38,5** | 23,70 |
| | Pl@ntDINO ViT-B/16 | **74,3** | **62,6** | **69,4** | 63,0 | 35,5 | **19,77** |
| ConvNeXt-T | DINOv3 | 54,6 | 54,9 | 57,2 | 53,7 | 36,6 | 24,60 |
| | Pl@ntDINO ConvNeXt-T | **71,2** | **61,2** | **71,4** | **56,5** | **41,3** | **23,89** |
| ConvNeXt-B | DINOv3 | 58,9 | 56,3 | 63,6 | 55,4 | 38,3 | **23,25** |
| | Pl@ntDINO ConvNeXt-B | **72,5** | **61,2** | **71,3** | **57,4** | **42,1** | 25,26 |
| ViT-L/16 | DINOv3 | 69,8 | 64,4 | 73,9 | **65,1** | 43,9 | 20,62 |
| | Pl@ntDINO (profesor) | **75,8** | **64,7** | **75,7** | 64,9 | **45,4** | **17,05** |

Desglose de las métricas: Species corresponde a 12 scores (lineal, 20-NN, few-shot, parcelas de vegetación, herbario); Disease, a 4 scores; Variety, a precisión lineal en 3 cultivos; Segmentation, a IoU medio en 4 conjuntos de datos; Detection, a mAP medio en PhenoBench (plantas y hojas); Counting es el error absoluto medio en TPC-268 (menor es mejor). Los scores por conjunto de datos están en la sección Evaluation de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 21,6 M de parámetros (safetensors de 0,1 GB en el repo). En precisión completa (fp32) el peso ocupa aproximadamente 86 MB; en fp16/bf16, unos 43 MB. Con activaciones a 256x256 la huella es pequeña; a 768x768 los tokens de parche (2.304 tokens de 384 dimensiones) aumentan la memoria de activaciones, pero el modelo sigue siendo apto para GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida RTX 4090, RTX 3090, RTX 4070 y anteriores; para lotes grandes o entrenamiento de cabezales, A100 o H100 ofrecen mayor margen. No se dispone de cifras de latencia y throughput publicadas.
- Cabida en GPU de consumo: cabe con holgura en GPU de consumo con ≥4 GB de VRAM para inferencia con tamaño de entrada 256x256; a resoluciones mayores el consumo de activaciones crece de forma cuadrática con el número de parches.
- Opciones de despliegue: la model card muestra uso con la librería `transformers` (AutoImageProcessor y AutoModel). Otros servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) no están documentados para este modelo; llama.cpp está pensado para modelos de lenguaje y no consta soporte para este ViT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / resolución | Rendimiento (Species / Disease / Variety) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pl@ntDINO ViT-S/16 (este modelo) | ViT-S/16 + 4 registros | 21,6 M | 256x256 por defecto; entradas múltiplos de 16 | 68,9 / 60,6 / 69,8 | dinov3-license | Hugging Face (PlantNet) |
| DINOv3 ViT-S/16 | ViT-S/16 | no disponible (misma arquitectura base) | 256x256 por defecto; múltiplos de 16 | 55,9 / 58,8 / 63,5 | dinov3-license | Hugging Face (facebook) |
| Pl@ntDINO ViT-B/16 | ViT-B/16 | no disponible | no disponible | 74,3 / 62,6 / 69,4 | dinov3-license | Hugging Face (PlantNet) |
| Pl@ntDINO ViT-L/16 (profesor) | ViT-L/16 | 290 M | no disponible | 75,8 / 64,7 / 75,7 | dinov3-license | Hugging Face (PlantNet) |

Frente a DINOv3 ViT-S/16, la misma arquitectura pero entrenada específicamente para imágenes de plantas, este modelo mejora en Species (+13,0 puntos), Disease (+1,8), Variety (+6,3) y Counting MAE (-0,41), empata en Segmentation (61,7) y empeora ligeramente en Detection (-1,4). Frente a modelos más grandes de la familia Pl@ntDINO, el ViT-S mantiene un buen compromiso rendimiento/tamaño: queda por debajo del ViT-B/16 y del ViT-L/16 (profesor) en Species (68,9 frente a 74,3 y 75,8).

## Limitaciones y advertencias

- Es un extractor de características, no un clasificador de especies: no tiene cabezal de clasificación ni vocabulario de etiquetas; es necesario añadir un linear probe, k-NN o un cabezal de tarea.
- Licencia dinov3-license (categoría "other"): es necesario revisar los términos del enlace de licencia de Meta antes de usarlo comercialmente; en particular, conviene comprobar si hay restricciones de escala o de redistribución.
- Sesgos conocidos: no se detallan en la información proporcionada; el entrenamiento se basa en observaciones de Pl@ntNet validadas por la comunidad e ImageNet-1K, lo que puede sesgar la distribución hacia las regiones y especies mejor representadas en Pl@ntNet.
- Riesgo de alucinación: no aplica de forma directa al ser un extractor de características, pero las predicciones de cabezales posteriores pueden ser incorrectas fuera de la distribución de entrenamiento; el modelo no genera texto.
- Rendimiento: la detección (mAP 34,3) es algo inferior a la de DINOv3 ViT-S/16 (35,7) en PhenoBench; la segmentación empata (61,7 en ambos).
- Resolución y formalidades de entrada: el procesador normaliza con estadísticas de Pl@ntNet; usar las estadísticas de ImageNet degrada el rendimiento. Las dimensiones de entrada deben ser múltiplos de 16.
- Idiomas: no disponibles (entrada exclusivamente de imagen).
- Caveat de producción: el modelo no está documentado para cuantización ni para despliegue con servidores de inferencia distintos de `transformers`; no se han publicado cifras de latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlantNet/plantdino-vits-distilled
- Artículo en arXiv: https://arxiv.org/abs/2612.30777
- Sitio del proyecto: https://ilyassmoummad.github.io/plantdino/
- Repositorio en GitHub: https://github.com/ilyassmoummad/plantdino
- Modelo base (DINOv3 ViT-S/16): https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Modelo profesor (Pl@ntDINO ViT-L/16): https://huggingface.co/PlantNet/plantdino-vitl-290m
- Version ViT-B/16: https://huggingface.co/PlantNet/plantdino-vitb-distilled
- Version ConvNeXt-T: https://huggingface.co/PlantNet/plantdino-cnxt-distilled
- Version ConvNeXt-B: https://huggingface.co/PlantNet/plantdino-cnxb-distilled
- Licencia dinov3-license: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Pl@ntNet: https://plantnet.org
