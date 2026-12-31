# torch-pointcloud/ptv3-ppt.s3dis-area5.pointcept

## Resumen

`ptv3-ppt.s3dis-area5.pointcept` es un checkpoint de segmentación semántica de nubes de puntos 3D basado en Point Transformer V3 (PTV3), publicado por el usuario `torch-pointcloud` en Hugging Face y convertido desde la implementación de referencia Pointcept. El modelo toma nubes de puntos con coordenadas y color (6 canales de entrada) y asigna a cada punto una de las 13 clases semánticas de S3DIS (suelo, pared, silla, mesa, etc.). Tiene 36,9 millones de parámetros y un tamaño de repositorio de 0,1 GB.

Su interés radica en que aplica Point Prompt Training (PPT): un entrenamiento conjunto sobre ScanNet, S3DIS y Structured3D con normalización por dataset y una cabeza que puntúa las clases contra los embeddings de texto de CLIP ViT-B/16 de sus nombres. Este checkpoint conserva las capas de normalización de S3DIS y la cabeza como una única capa lineal sobre las 13 clases, de modo que predice las mismas clases que el modelo original, aunque con probabilidades menos afiladas.

En S3DIS (Area 5) declara un mIoU de 74,04 y una precisión global (OA) del 92,29, ambas no verificadas por terceros. Está pensado para integrarse en pipelines de PyTorch mediante la librería `torch-pointcloud`, con kernels que requieren GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (atención de vecindad serializada) |
| Parametros totales | 36,9 M (37.070.076 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de nube de puntos; el ejemplo de la model card usa 8192 puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión 3D, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 6 (posiciones xyz + color RGB) |
| Clases de salida | 13 (S3DIS) |
| Dimension de caracteristicas | 64 |
| Dataset de entrenamiento | S3DIS Area 5 (evaluado con hold-out) |
| Libreria | torch-pointcloud (requiere spconv y pyg-lib) |
| Hardware requerido | GPU (kernels solo CUDA) |

## Arquitectura y entrenamiento

El modelo es un Point Transformer V3, una arquitectura de atención sobre nubes de puntos que sustituye la búsqueda exacta de vecinos por una organización serializada de la vecindad, lo que reduce el coste computacional y mejora el rendimiento frente a versiones anteriores según el paper de CVPR 2024. La configuración concreta del checkpoint es de 36,9 millones de parámetros, 6 canales de entrada, 13 clases de salida y 64 canales de característica.

El entrenamiento se realizó de forma conjunta sobre ScanNet, S3DIS y Structured3D con Point Prompt Training: se usan capas de normalización específicas por dataset y una cabeza que compara las características con los embeddings de texto de CLIP ViT-B/16 correspondientes a los nombres de las clases. La conversión desde Pointcept descarta las normalizaciones de los otros datasets y colapsa la cabeza en una capa lineal sobre las 13 clases de S3DIS, lo que puede producir distribuciones de probabilidad menos contrastadas que el modelo original. No se documentan en la información disponible el número de tokens ni el detalle del dataset de entrenamiento, ni si hubo ajuste posterior con RLHF/DPO (no aplicable a una tarea de segmentación).

## Capacidades

- Segmentación semántica por punto de nubes de puntos 3D en 13 clases de interior (S3DIS).
- Entrada multimodal básica: coordenadas espaciales y color RGB (6 canales).
- Extracción de características: `forward_features` y `reset_classifier(num_classes=0)` devuelven un vector de 64 dimensiones por punto, utilizable para tareas posteriores (clasificación, recuperación o fine-tuning).
- Inferencia por lotes mediante `collate` de `torch_pointcloud.utils.data`.
- Conversión de la nube de puntos con la función de transformación incluida en `info["transform"]`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión 3D.

## Casos de uso

- Inventario de interiores: clasificar cada punto de un escaneo LiDAR o fotogramétrico como suelo, pared, silla, mesa, etc., para generar planos etiquetados y conteos de mobiliario.
- Robotica de interior: dotar a un robot móvil de percepción semántica del entorno a partir de su nube de puntos, alimentando la planificación de navegación con clases de obstáculo y superficie transitable.
- Gemelos digitales de edificios: etiquetar nubes de puntos de edificaciones para separar elementos estructurales (paredes, columnas) de mobiliario antes de construir el gemelo digital.
- Extracción de características para búsqueda y recuperación 3D: usar el vector de 64 dimensiones por punto como entrada a un índice de similitud o a un clasificador ligero downstream.
- Verificación y control de calidad de escaneos: detectar puntos mal etiquetados o regiones sin clase coherente tras segmentar con un modelo base y revisar las discrepancias.
- Fine-tuning sobre un dataset propio de interiores: partiremos de los pesos preentrenados y sustituyendo la cabeza de 13 clases por la del dominio objetivo, aprovechando que las características ya están entrenadas con PPT.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Dataset | Valor | Verificado |
|---|---|---|---|
| mIoU | S3DIS (Area 5) | 74,04 | no |
| OA | S3DIS (Area 5) | 92,29 | no |
| simple/mIoU | S3DIS (Area 5) | 72,71 | no |
| simple/OA | S3DIS (Area 5) | 91,74 | no |

No se han publicado resultados de benchmarks en la información disponible más allá de los cuatro valores anteriores.

## Requisitos de hardware

- GPU obligatoria: la model card indica que el modelo usa kernels solo CUDA (`model.cuda().eval()`), por lo que no funciona en CPU.
- VRAM estimada: no disponible en la información proporcionada; con 36,9 millones de parámetros en precisión completa (FP32) los pesos ocupan aproximadamente 148 MB, más el coste de activaciones y del procesado de vecindad con spconv, que depende del número de puntos de la muestra.
- GPU recomendadas: no disponible; por volumen de parámetros es viable en GPUs de consumo como RTX 3090 o RTX 4090, siempre que el número de puntos por lote no sature la memoria.
- Opciones de despliegue: la librería oficial es `torch-pointcloud` sobre PyTorch, con dependencias nativas `spconv` y `pyg-lib` compiladas para la versión de torch y CUDA instaladas. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica a un modelo de segmentación 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Dataset | mIoU (S3DIS Area 5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ptv3-ppt.s3dis-area5.pointcept | 36,9 M | Segmentación semántica 3D | S3DIS | 74,04 | MIT | Hugging Face + torch-pointcloud |
| Point Transformer V3 (Pointcept) | no disponible en la información | Segmentación semántica 3D | S3DIS | no disponible en la información | MIT | Repositorio Pointcept |
| Otros modelos de segmentación de S3DIS | no disponible | Segmentación semántica 3D | S3DIS | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con la implementación de origen (Pointcept), que es la fuente de la conversión de este checkpoint; no hay datos de otros modelos en la búsqueda proporcionada.

## Limitaciones y advertencias

- Ámbito restringido a interiores de S3DIS: la cabeza predice solo 13 clases de ese dataset; para otras clases o escenas exteriores sería necesario adaptar o reentrenar el modelo.
- Probabilidades menos afiladas: al colapsar la cabeza de CLIP en una capa lineal, la model card advierte de que las probabilidades son menos contrastadas que en el modelo original, lo que afecta a umbrales de confianza.
- Evaluación no verificada: los valores de mIoU y OA están marcados como `verified: false` en el model-index; no han sido reproducidos de forma independiente.
- Datos de sesgo, alucinación y cobertura por idioma: no disponibles; al ser un modelo sin componente lingüístico, los sesgos se refieren al dominio de escenas y a la distribución de clases de S3DIS.
- Dependencias nativas: exige `spconv` y `pyg-lib` compilados a medida, lo que complica el despliegue en entornos con CUDA versiones concretas.
- Rendimiento de tan solo 142 descargas: no hay comunidad que haya validado el checkpoint en producción.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/ptv3-ppt.s3dis-area5.pointcept
- Paper Point Transformer V3: https://arxiv.org/abs/2312.10035
- Paper Point Prompt Training: https://arxiv.org/abs/2308.09718
- Repositorio Pointcept (fuente de la conversión): https://github.com/Pointcept/Pointcept
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Documentación de instalación: https://pytorch-pointcloud.org/latest/installation/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
