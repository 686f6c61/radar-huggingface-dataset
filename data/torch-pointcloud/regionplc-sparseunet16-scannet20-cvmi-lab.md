# torch-pointcloud/regionplc-sparseunet16.scannet20.cvmi-lab

## Resumen

RegionPLC SparseUNet16 es un modelo de segmentación de nubes de puntos 3D con vocabulario abierto (open-vocabulary), publicado por torch-pointcloud a partir del trabajo de investigación RegionPLC (CVPR 2024) de CVMI-Lab. Combina una U-Net convolucional dispersa (SparseUNet16) con un espacio de embeddings de 512 dimensiones alineado con el codificador de texto de `openai/clip-vit-base-patch16`, de modo que cada punto de la nube se etiqueta por similitud coseno contra las representaciones de texto de un vocabulario elegido por el usuario, sin necesidad de reentrenar el modelo cabeza de clasificación.

El checkpoint tiene 7.585.840 parámetros, acepta 6 canales de entrada (posición XYZ, color y normal) y fue entrenado sobre ScanNet con 17 clases. Su relevancia práctica reside en que permite segmentar escenas interiores con categorías definidas en tiempo de inferencia, algo útil cuando la taxonomía de clases cambia entre proyectos o cuando hay que detectar objetos no vistos durante el entrenamiento.

La model card advierte explícitamente de que las métricas publicadas se calculan sobre 17 clases y no son comparables con resultados sobre 20 clases. La librería de inferencia es `torch-pointcloud` y el modelo requiere kernels de GPU (`spconv` y `pyg-lib`).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SparseUNet16 (U-Net convolucional dispersa) con embeddings alineados con CLIP ViT-B/16 |
| Parametros totales | 7.585.840 (7,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un modelo de nube de puntos; la model card muestra ejemplos con 8192 puntos) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible (el texto se procesa via tokenizador y codificador de CLIP; prompts en inglés en los ejemplos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card: canales de entrada igual a 6, dimensión de embedding 512, 16 características base (features) y código de texto de referencia `openai/clip-vit-base-patch16`. Tamaño del repositorio en el Hub: 0.0 GB.

## Arquitectura y entrenamiento

El modelo es una U-Net de convoluciones dispersas con 16 canales base (SparseUNet16) que consume nubes de puntos con 6 canales por punto (posición, color y normal). Produce un embedding de 512 dimensiones por punto, normalizado, que cae en el mismo espacio que las representaciones de texto de `openai/clip-vit-base-patch16`. La segmentación se realiza en inferencia proyectando los prompts de texto con el codificador CLIP, normalizando ambos vectores y asignando a cada punto la clase del argmax de la similitud coseno.

El entrenamiento sigue el esquema RegionPLC (Regional Point-Language Contrastive Learning) descrito en el artículo arXiv:2304.00962: alineación contrastiva entre regiones de la nube de puntos y leyendas de región generadas automáticamente, con soporte de aprendizaje tipo Prompt Learning Assisted (PLA), del que procede el código original `CVMI-Lab/PLA`. El checkpoint se entrenó sobre ScanNet con 17 clases. La model card no detalla el número de puntos ni el número de épocas de entrenamiento, ni menciona RLHF/DPO (no aplica a un modelo de visión 3D de este tipo). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación semántica de nubes de puntos 3D con cálculo de etiquetas por similitud coseno contra un vocabulario de texto arbitrario.
- Etiquetado con vocabulario abierto: basta cambiar la lista de nombres de clase (`chair`, `table`, `wall` en el ejemplo) sin reentrenar.
- Extracción de características por punto mediante `forward_features` y salida de 16 dimensiones tras `reset_classifier(num_classes=0)`.
- Procesamiento de muestras con posición, color, normal, segmento e instancia (formato esperado por el dataset de `torch-pointcloud`).
- No incluye generación de texto, razonamiento, matemáticas, tool calling ni capacidades de agente: es un modelo puramente discriminativo de visión 3D.
- Idiomas: no disponible; los prompts de ejemplo están en inglés.

## Casos de uso

- Etiquetado semántico de escenas interiores reconstruidas con RGB-D: tomar una nube de puntos de una habitación a partir de un escaneo y asignar a cada punto una de las 17 clases de ScanNet usando los prompts textuales correspondientes, útil en pipelines de reconstrucción doméstica o inmobiliaria.
- Segmentación con taxonomía personalizada en robótica: definir el vocabulario en tiempo de ejecución (por ejemplo, `sofa`, `cable`, `monitor`) sin reentrenar el modelo, para que un robot móvil identifique objetos concretos a partir de su cámara de profundidad.
- Prototipado de búsqueda semántica sobre escenas 3D: extraer embeddings de 512 dimensiones por punto o por región y almacenarlos para búsquedas tipo "encontrar mesa de tertulia" por similitud coseno con una consulta de texto.
- Anotación asistida de datasets: usar las etiquetas automáticas como preanotación en herramientas de etiquetado 3D para reducir el trabajo manual, con los prompts que mejor cubran las categorías del proyecto.
- Investigación en comprobación de rendimiento de modelos de segmentación 3D: punto de referencia reproducible con solo 7,6 M de parámetros y métricas declaradas para comparar frente a variantes de `torch-pointcloud`.
- Integración en sistemas de inspección de escenas para teleoperación o gemelos digitales: alimentar la nube de puntos desde un sensor y obtener etiquetas por punto que se pueden proyectar sobre el mapa para consultas de ocupación semántica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados) sobre el conjunto ScanNet con 17 clases:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| point-cloud-segmentation | ScanNet (17 classes) | mIoU | 57.03 |
| point-cloud-segmentation | ScanNet (17 classes) | mAcc | 75.66 |
| point-cloud-segmentation | ScanNet (17 classes) | OA | 76.26 |

La model card especifica que la evaluación se hace sobre 17 clases de ScanNet, excluyendo pared, suelo y otros mobiliario, y que estos resultados no son comparables con los publicados sobre 20 clases. No hay benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 7,6 M de parámetros, la huella de los pesos es mínima, pero las operaciones dispersas y los puntos de entrada (ejemplo con 8192 puntos) determinan el consumo real.
- GPU recomendadas: no disponible; la model card indica que los kernels son "GPU-only" y que `model.cuda()` es obligatorio.
- Cabe en GPU consumer: no disponible como dato explícito; las dependencias (`spconv` y `pyg-lib`) requieren compilación compatible con tu versión de torch y CUDA.
- Opciones de despliegue: librería `torch-pointcloud` con `pip install torch-pointcloud transformers`, más `spconv` y `pyg-lib` compilados (ver guía de instalación de pytorch-pointcloud.org). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Nota operativa: el modelo es de GPU-only, por lo que no hay ruta de ejecución en CPU documentada.

## Comparativa con modelos similares

No se han publicado comparativas oficiales en la información disponible. La categoría (segmentación de nubes de puntos 3D con vocabulario abierto sobre ScanNet) dificulta las comparaciones directas porque las métricas dependen del número de clases evaluadas (17 en este caso frente a 20 en otros trabajos). El propio autor advierte que los valores de este checkpoint no son comparables con los de 20 clases.

| Modelo | Parametros | Contexto | Metrica clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regionplc-sparseunet16.scannet20.cvmi-lab | 7,6 M | no disponible | mIoU 57,03 (ScanNet 17 clases) | Apache-2.0 | Hub, `torch-pointcloud` |
| Modelos PLA / RegionPLC de CVMI-Lab | no disponible | no disponible | no disponible | Apache-2.0 | GitHub `CVMI-Lab/PLA` |
| Otros modelos de segmentación ScanNet 20 clases | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas se calculan sobre 17 clases de ScanNet y excluyen pared, suelo y otros muebles; no son comparables con los resultados de 20 clases.
- Modelo discriminativo: no genera texto ni razona; cualquier apariencia de "comprensión" proviene de la similitud CLIP en el espacio de embeddings.
- El vocabulario abierto depende del codificador de texto de CLIP ViT-B/16 y de la plantilla de prompt (`prompt_template`); los resultados cambian con la redacción del prompt y con el idioma (los ejemplos están en inglés).
- Riesgo de confusión entre clases visualmente cercanas o con vocabulario fuera de la distribución del entrenamiento (los tuneados son sobre 17 clases de ScanNet).
- Dependencia dura de kernels GPU (`spconv`, `pyg-lib`) compilados frente a la versión instalada de torch y CUDA; la instalación puede fallar si la versión no coincide.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan cláusulas ni limitaciones adicionales en la model card.
- No hay datos publicados sobre sesgos, comportamiento fuera de interiores ni rendimiento con nubes de puntos muy dispersas o de grandes superficies.
- No se han verificado los resultados de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/regionplc-sparseunet16.scannet20.cvmi-lab
- Paper RegionPLC (arXiv:2304.00962): https://arxiv.org/abs/2304.00962
- Repositorio original del método: https://github.com/CVMI-Lab/PLA
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- Codificador de texto CLIP: `openai/clip-vit-base-patch16` (referencia de pesos en la model card)
- DOI de PyTorch PointCloud (Zenodo): https://doi.org/10.5281/zenodo.22159632
