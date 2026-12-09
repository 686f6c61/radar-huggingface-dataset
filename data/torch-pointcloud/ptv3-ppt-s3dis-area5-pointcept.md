# torch-pointcloud/ptv3-ppt.s3dis-area5.pointcept

## Resumen

ptv3-ppt.s3dis-area5.pointcept es un checkpoint de segmentación semántica de nubes de puntos 3D basado en Point Transformer V3 (PTV3), publicado por el usuario torch-pointcloud y convertido desde la implementación de referencia Pointcept. El modelo resuelve la tarea de asignar una clase semántica a cada punto de una escena, en este caso las 13 clases de interior de S3DIS (suelo, pared, silla, mesa, etc.), y se distribuye a través de la librería torch-pointcloud.

La arquitectura es un transformer de atención serializada sobre vecindarios, con 37,07 millones de parámetros, 6 canales de entrada (coordenadas más color RGB) y 64 características internas. El checkpoint se ha entrenado de forma conjunta en ScanNet, S3DIS (con el Área 5 reservada para evaluación) y Structured3D mediante Point Prompt Training (PPT), una técnica que mantiene estadísticas de normalización por dataset y condiciona la cabeza de clasificación con embeddings de texto CLIP ViT-B/16 de los nombres de clase.

Es relevante para quienes trabajan en percepción 3D, robótica de interiores, escaneado arquitectónico o gemelos digitales, porque ofrece un modelo preentrenado listo para inferencia y extracción de características con licencia MIT, algo poco habitual en checkpoints de segmentación 3D de calidad. El checkpoint predice por defecto las 13 clases de S3DIS, pero permite seleccionar el conjunto de etiquetas de ScanNet o Structured3D mediante el parámetro `condition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (transformer con atención serializada sobre vecindarios) |
| Parametros totales | 37.070.076 (37,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre nubes de puntos de tamaño variable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo 3D, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 6 (coordenadas xyz + color RGB) |
| Clases de salida | 13 (S3DIS) |
| Dimension de caracteristicas | 64 |
| Libreria | torch-pointcloud |
| Dependencia adicional | spconv (compilacion acorde a torch y CUDA) |

## Arquitectura y entrenamiento

PTV3 sustituye los mecanismos de atención clásicos de los transformers de nubes de puntos por una atención serializada sobre vecindarios, lo que simplifica el diseño, reduce el coste computacional y mejora el rendimiento frente a versiones anteriores. El modelo procesa cada punto con 6 canales de entrada y proyecta a 64 características, con un total de 37,0 M de parámetros. La inferencia requiere kernels específicos de GPU (el propio autor indica "GPU-only kernels").

El checkpoint se entrenó de forma conjunta en tres datasets (ScanNet, S3DIS con el Área 5 reservada y Structured3D) aplicando Point Prompt Training: cada capa de normalización conserva un conjunto de estadísticas por dataset y la cabeza de clasificación puntúa las clases de cada dataset contra los embeddings de texto CLIP ViT-B/16 de sus nombres. Este esquema permite un único modelo que cubre varios dominios y conjuntos de etiquetas. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Segmentación semántica de nubes de puntos 3D: asigna una de las 13 clases de S3DIS a cada punto de la escena.
- Predicción multicondicional: el parámetro `condition="ScanNet"` o `condition="Structured3D"` en la llamada forward selecciona otro conjunto de etiquetas.
- Extracción de características: `forward_features` devuelve descriptores de 64 dimensiones por punto, útiles para tareas downstream.
- Clasificación configurable: `reset_classifier(num_classes=0)` permite obtener solo las características.
- Entrada multimodal a nivel de punto: coordenadas xyz más color RGB (6 canales).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un modelo puramente perceptivo 3D.

## Casos de uso

- Segmentación de escenas de interior: dado un escaneo de una habitación u oficina, el modelo etiqueta suelo, paredes, mesas, sillas y demás clases de S3DIS, lo que permite generar mapas semánticos para planificación de robots móviles.
- Digitalización arquitectónica: separar elementos estructurales y mobiliario en nubes de puntos de edificios para alimentar modelos BIM o gemelos digitales.
- Preprocesado para robótica de manipulación: identificar superficies de apoyo y objetos sobre mesas antes de planificar agarres, usando la salida por punto como máscara semántica.
- Extracción de características para aprendizaje downstream: usar `forward_features` para obtener descriptores de 64 dimensiones y entrenar clasificadores de escena o detectores con menos datos etiquetados.
- Anotación asistida de datasets 3D: preetiquetar automáticamente nubes de puntos nuevas y revisar manualmente solo los puntos de baja confianza, reduciendo el coste de anotación.
- Análisis de interiores en tiempo casi real: al ser un modelo de 37 M de parámetros, es viable desplegarlo en estaciones de trabajo con GPU para procesar escaneos de forma interactiva.
- Transferencia entre dominios: aprovechar el entrenamiento conjunto en ScanNet y Structured3D para escenas sintéticas o de interiores no vistas, cambiando el conjunto de etiquetas con `condition`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| S3DIS (Area 5) | mIoU | 74,02 |
| S3DIS (Area 5) | OA | 92,31 |
| S3DIS (Area 5) | simple/mIoU | 72,71 |
| S3DIS (Area 5) | simple/OA | 91,74 |

No se han publicado en la información disponible resultados comparativos con otros checkpoints de PTV3 ni con arquitecturas alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 37 M de parámetros el peso del modelo es de decenas de MB, pero el consumo real depende del número de puntos procesados y de las estructuras intermedias de spconv.
- GPU recomendadas: cualquier GPU NVIDIA compatible con la compilación de spconv y CUDA usada; el autor indica que los kernels son exclusivos de GPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con suficiente memoria para el tamaño de nube procesado (no se especifica un mínimo).
- Opciones de despliegue: librería torch-pointcloud con PyTorch y spconv; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptv3-ppt.s3dis-area5.pointcept | 37,0 M | Segmentación semántica 3D | Nube de puntos variable, 6 canales | MIT | Hugging Face (torch-pointcloud) |
| Point Transformer V3 (referencia Pointcept) | no disponible en la información | Segmentación semántica 3D | Nube de puntos variable | MIT | GitHub Pointcept |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de los modelos comparables, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo puramente perceptivo 3D: no genera texto, no razona y no soporta instrucciones en lenguaje natural; no debe evaluarse con criterios de LLM.
- Entrenado para interiores: las 13 clases de S3DIS y los dominios ScanNet/Structured3D limitan su generalización a escenas exteriores, industriales o de otro tipo.
- Requiere spconv compilado para la versión concreta de torch y CUDA, lo que complica el despliegue y puede fallar en entornos sin GPU NVIDIA.
- Inferencia exclusiva en GPU según el autor; no hay ruta CPU documentada.
- Métricas no verificadas (`verified: false`): los valores de mIoU y OA proceden del propio autor y no han sido contrastados de forma independiente.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (S3DIS, ScanNet, Structured3D) si se redistribuye el modelo o se usa en productos.
- Sin datos sobre sesgos, calibración de confianza ni comportamiento ante nubes de puntos incompletas o ruidosas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/ptv3-ppt.s3dis-area5.pointcept
- Paper PTV3: https://arxiv.org/abs/2312.10035
- Paper Point Prompt Training: https://arxiv.org/abs/2308.09718
- Repositorio Pointcept: https://github.com/Pointcept/Pointcept
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación: https://pytorch-pointcloud.org/latest/installation/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
