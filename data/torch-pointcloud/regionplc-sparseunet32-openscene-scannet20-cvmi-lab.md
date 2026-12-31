# torch-pointcloud/regionplc-sparseunet32-openscene.scannet20.cvmi-lab

## Resumen

RegionPLC (SparseUNet32, configuración OpenScene sobre ScanNet-20) es un modelo de segmentación de nubes de puntos en 3D con vocabulario abierto, convertido por el proyecto torch-pointcloud a partir de la implementación original de CVMI-Lab (PLA). Su propósito es etiquetar cada punto de una escena 3D con la categoría más afín a una lista de prompts de texto arbitraria, sin estar restringido a un conjunto cerrado de clases.

El modelo emplea una U-Net de convoluciones dispersas (sparse convolutions) de 30,2 millones de parámetros, con 6 canales de entrada (posición, color y normal), 32 canales de características y un embedding de 512 dimensiones alineado con el espacio de texto de `openai/clip-vit-base-patch32`. Se entrenó con aprendizaje contrastivo punto-región-texto sobre ScanNet (17 clases evaluadas), y su checkpoint se distribuye en formato safetensors con licencia Apache-2.0.

Su relevancia actual radica en que permite reutilizar modelos 3D preentrenados para nuevas taxonomías sin reentrenar: basta con codificar los nombres de clase con CLIP y asignar a cada punto el prompt con mayor similitud coseno, lo que facilita aplicaciones de robótica, realidad aumentada y análisis de interiores donde las categorías cambian por cliente o caso de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net de convoluciones dispersas (SparseUNet32) con alineamiento contrastivo a espacio de texto CLIP |
| Parámetros totales | 30.194.112 (30,2 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de nube de puntos, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (checkpoint en precisión nativa; tamaño de repo 0,1 GB) |
| Idiomas soportados | no disponible (la salida semántica depende del codificador de texto CLIP, principalmente inglés en los prompts) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Canales de entrada | 6 (posición xyz, color RGB, normal) |
| Dimensión de embedding | 512, alineada con `openai/clip-vit-base-patch32` |
| Canales de características | 32 |
| Librería | torch-pointcloud (PyTorch) |
| Dependencias | `spconv`, `pyg-lib` (compilación específica por versión de torch y CUDA) |
| Dataset de entrenamiento/evaluación | ScanNet (17 clases) |

## Arquitectura y entrenamiento

El backbone es una SparseUNet de 32 canales de características que procesa nubes de puntos como tensores dispersos sobre rejilla, con kernels optimistic/inverse posteriormente indicados en la model card. Tokens de la propia documentación: "sparse convolutional U-Net aligned with CLIP's text space through region captions". Cada punto recibe un embedding de 512 dimensiones normalizado; la segmentación abierta se realiza por similitud coseno entre los embeddings de puntos y los embeddings de texto generados por `CLIPTextModelWithProjection` a partir de plantillas de prompt (`weights["prompt_template"]`).

El entrenamiento sigue el esquema RegionPLC, aprendizaje contrastivo regional punto-lenguaje para comprensión de escenas 3D en mundo abierto, descrito en el paper arXiv:2304.00962 (CVPR 2024). El checkpoint deriva de la implementación original de CVMI-Lab/PLA (Apache-2.0) y fue convertido al ecosistema torch-pointcloud. No se detallan en la información disponible el número de tokens/iteraciones de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF/DPO; no obstante, por la naturaleza del pipeline (contrastivo con captions regionales), no corresponde hablar de ajuste por preferencias humanas en el sentido de los LLM.

Innovaciones destacables del enfoque: extracción de características con `forward_features` o con `reset_classifier(num_classes=0)`, embeddings de 512 dimensiones reutilizables, y soporte native de prompts de vocabulario abierto sin reentrenamiento. La implementación requiere kernels GPU (`model.cuda().eval()`; kernels de convolución dispersa solo en GPU).

## Capacidades

- Segmentación semántica de nubes de puntos en 3D por punto, con asignación a etiquetas definidas por prompts de texto (vocabulario abierto).
- Extracción de características densas por punto ((N, 512) vía prompts, (N, 32) vía `reset_classifier(num_classes=0)`).
- Clasificación zero-shot / open-vocabulary: no necesita entrenamiento adicional para nuevas categorías, solo codificar los nombres con CLIP.
- Soporte de plantillas de prompt configurables (`weights["prompt_template"]`, `weights["text_model"]`, `weights["text_revision"]`).
- Compatible con la API de `torch-pointcloud` (`tp.create_model`, transformaciones `info["transform"]`, `collate`).
- No dispone de: generación de texto, tool calling, capacidades de agente, visión 2D, audio ni razonamiento conversacional.

## Casos de uso

- Segmentación semántica de escenas interiores en robots domésticos: el modelo etiqueta puntos de nubes RGB-D capturadas por un robot con la taxonomía de objetos del hogar que defina cada despliegue, simplemente introduciendo prompts como "chair", "table" o "wall". Apto porque el pipeline open-vocabulary evita reentrenar para cada casa o cliente.
- Digitalización de interiores en arquitectura y construcción: procesar nubes de puntos escaneadas de edificios para obtener etiquetas por punto de muros, suelo y mobiliario, integrando el modelo como paso de segmentación semántica dentro de un pipeline de reconstrucción. Útil porque acepta nuevas clases de obra mediante prompt sin reentrenamiento.
- Realidad aumentada y gemelos digitales: asignar semántica a mallas o nubes de puntos de una sala para colocar ocluyentes y objetos virtuales con interacción basada en categorías. Apropiado por la salida densa por punto y el embedding de 512 dimensiones alineado con CLIP.
- Búsqueda semántica automatizada en escaneos: usar el embedding por punto como base para recuperación de regiones por texto ("encuentra la mesa en esta cocina"). Adecuado porque la similitud coseno con prompts de CLIP convierte el modelo en un extractor de características alineado con texto.
- Anotación asistida de datasets 3D: generar preetiquetas automáticas sobre muestras de ScanNet o de escenas propias para revisarlas manualmente, reduciendo el coste de etiquetado. Funciona porque el checkpoint alcanza 63,64 de mIoU en 17 clases de ScanNet.
- Investigación en aprendizaje open-world 3D: reproducir y extender el esquema RegionPLC sobre torch-pointcloud, aprovechando la conversión y la API del paquete. Se recomienda para laboratorios que ya usan PyTorch PointCloud.
- Priorizar categorías para inventario o conteo en instalaciones: asignar etiquetas por prompt a una nube de punto de almacén o tienda para inventariar estantes, mesas o sillas. Práctico porque no requiere un clasificador cerrado.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index, no verificados). Evaluados en ScanNet sobre 17 clases, excluyendo wall, floor y anotherfurniture; la propia model card advierte que estas puntuaciones no son comparables con las de 20 clases.

| Dataset | Tarea | mIoU | mAcc | OA |
|---|---|---|---|---|
| ScanNet (17 clases) | Segmentación de nube de puntos | 63,64 | 80,21 | 80,02 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en GPU obligatoria: los kernels de convolución dispersa (`spconv`) usan solo GPU; la model card indica `model.cuda().eval()`.
- VRAM estimada: no disponible en la información proporcionada. Con 30,2 M de parámetros y tamaño de repo de 0,1 GB, las necesidades de pesos son bajas, pero el uso de memoria de los tensores dispersos depende del número de puntos por muestra (el ejemplo usa 8.192 puntos).
- GPU recomendadas: no se especifican modelos concretos en la documentación; cualquier GPU NVIDIA con CUDA compatible con una build de `spconv` y `pyg-lib` es apta. Se sugiere, orientativamente, Turing o superior si el pipeline de `spconv` está compilado para esa arquitectura, dato no confirmado en la model card.
- Cabe en GPU de consumo: no disponible como afirmación del autor; el reducido número de parámetros lo hace plausible, pero no hay confirmación explícita.
- Despliegue: librería `torch-pointcloud` sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo 3D).
- Latencia y throughput: no disponibles.
- Nota de instalación: requiere `spconv` y `pyg-lib` compilados para la versión de torch y CUDA en uso; ver la guía de instalación de pytorch-pointcloud.org.

## Comparativa con modelos similares

No se dispone de datos de comparación con modelos homólogos en la información proporcionada; los resultados oficiales del model-index solo cubren este checkpoint.

| Modelo | Parámetros | Contexto | mIoU (ScanNet 17-clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regionplc-sparseunet32-openscene.scannet20.cvmi-lab | 30,2 M | no aplica | 63,64 | Apache-2.0 | Hugging Face (torch-pointcloud) |
| Alternativas comparables (otros esquemas open-vocabulary 3D, p. ej. PLA original de CVMI-Lab) | no disponible | no aplica | no disponible | Apache-2.0 (según referencia) | GitHub CVMI-Lab/PLA |
| Resto de modelos open-vocabulary 3D | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Puntuaciones no verificadas: el model-index marca las métricas como no verificadas por el Hub.
- Discrepancia de taxonomía: la card dice "ScanNet (17 clases)" sin wall, floor ni anotherfurniture; el ID del checkpoint incluye "scannet20", por lo que el nombre y el conjunto evaluado no coinciden literalmente. No comparar directamente con resultados de 20 clases.
- Dependencias frágiles: `spconv` y `pyg-lib` exigen builds específicas por versión de torch y CUDA; sin ellas el modelo no carga o falla en inferencia CPU/GPU.
- Inferencia solo en GPU: los kernels de convolución dispersa no funcionan en CPU según la documentación.
- Sesgo de datos: entrenado y evaluado en ScanNet, escenas interiores con distribución concreta; su rendimiento en exteriores, nubes LiDAR o dominios industriales no está validado.
- Idiomas y prompts: la alineación es con CLIP ViT-B/32; los prompts en inglés funcionan con la plantilla del autor, y no hay evidencia de calidad equivalente con prompts en castellano u otros idiomas.
- Riesgo de mal etiquetado: la asignación por argmax de similitud coseno puede confundir clases parecidas o introducir falsos positivos en puntos fuera de distribución; se recomienda validación en dominio antes de producción.
- Licencia: Apache-2.0 permite uso comercial y modificación con atribución y aviso de licencia; no se detectan restricciones adicionales declaradas en la card.
- Datos limitados: no hay información sobre cuantización, tamaño de batch, memoria por punto ni tiempos de inferencia; planificar pruebas propias en hardware objetivo.
- Reputación del checkpoint en el Hub: 72 descargas y 0 likes; madurez comunitaria baja en la fecha de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/regionplc-sparseunet32-openscene.scannet20.cvmi-lab
- Paper RegionPLC (arXiv:2304.00962): https://arxiv.org/abs/2304.00962
- Repositorio original CVMI-Lab/PLA: https://github.com/CVMI-Lab/PLA
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación de pytorch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
