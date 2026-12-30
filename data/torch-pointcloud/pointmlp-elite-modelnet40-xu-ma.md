# torch-pointcloud/pointmlp-elite.modelnet40.xu-ma

## Resumen

PointMLP ("elite", variante Xu Ma) es un clasificador de nubes de puntos 3D publicado en el Hub bajo el identificador `torch-pointcloud/pointmlp-elite.modelnet40.xu-ma`. Lo distribuye la organización `torch-pointcloud` como conversión a la librería `torch-pointcloud` del modelo original de Xu Ma et al. (repositorio `ma-xu/pointMLP-pytorch`, Apache-2.0), descrito en el artículo "Rethinking Network Design and Local Geometry in Point Cloud: A Simple Residual MLP Framework" (ICLR 2022, arXiv:2202.07123).

El modelo resuelve clasificación de formas 3D a partir de nubes de puntos: recibe coordenadas (3 canales de entrada, con normales opcionales en el pipeline de datos) y devuelve logits sobre 40 clases de ModelNet40. Su interés práctico es que demuestra que un diseño puramente residual basado en MLP, sin convoluciones en grafo ni mecanismos de atención, puede competir con arquitecturas de vecindad más complejas con un coste computacional bajo (0,7 M de parámetros, vector de características de 256 dimensiones).

Es relevante ahora como pieza lista para usar en pipelines de visión 3D en PyTorch: el repositorio convierte el checkpoint original, expone creación del modelo con pesos preentrenados, transformación de datos y extracción de embeddings, y publica métricas declaradas de 93,31 % de precisión global (OA) y 90,29 % de precisión media por clase (mAcc) en ModelNet40.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PointMLP (MLP residual con agrupamiento geométrico afín), sin convoluciones en grafo ni atención |
| Parametros totales | 0,7 M (724.040 parámetros según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de nube de puntos; el ejemplo de la model card usa 8192 puntos por muestra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Canales de entrada | 3 |
| Clases de salida | 40 |
| Dimension de caracteristicas | 256 |
| Dataset de entrenamiento | ModelNet40 |
| Libreria | torch-pointcloud |
| Tamano del repositorio | 0.0 GB (según metadatos del Hub) |

## Arquitectura y entrenamiento

PointMLP es una red de clasificación de nubes de puntos compuesta por bloques residuales de MLP. Cada etapa aplica un módulo de agrupamiento geométrico afín que recalibra localmente las características de los puntos vecinos, seguido de capas MLP residuales. El diseño evita explícitamente operadores de convolución en grafo y módulos de auto-atención, de modo que el coste por punto es bajo y el modelo es fácil de entrenar y desplegar. La variante denominada "elite" corresponde a la configuración reducida del artículo original, con 0,7 M de parámetros y 256 canales de características, frente a las versiones más grandes de la familia.

El entrenamiento se realizó sobre ModelNet40 (40 categorías de objetos 3D, 12.311 mallas en la partición estándar de entrenamiento y prueba). La model card no documenta el número de tokens, la composición exacta del dataset, el número de épocas, el esquema de aumento de datos ni el uso de RLHF/DPO, por lo que esos datos deben considerarse no disponibles. El checkpoint del Hub es una conversión del modelo original de `ma-xu/pointMLP-pytorch` al formato de la librería `torch-pointcloud` (autor de la conversión: Arthur Dujardin, 2026). Como innovación destacable, la librería permite obtener directamente el vector de características de 256 dimensiones mediante `forward_features` o reiniciando el clasificador con `num_classes=0`, lo que habilita reutilizar el extractor en tareas posteriores.

## Capacidades

- Clasificación de nubes de puntos 3D en 40 categorías de ModelNet40 (sillas, mesas, aviones, etc.).
- Extracción de embeddings de 256 dimensiones por muestra para tareas posteriores (clasificación con cabeza nueva, recuperación, clustering).
- Procesamiento de nubes de puntos de tamaño variable: el ejemplo de la model card usa 8192 puntos.
- Entrada con coordenadas de posición y normales opcionales (claves `pos` y `normal` en el pipeline de datos).
- Soporte de lotes agregados mediante la función `collate`, con tensor de índices de lote (`batch`).
- Integración nativa con PyTorch y con la librería `torch-pointcloud` (creación por nombre de modelo, pesos preentrenados y transformaciones de datos incluidas en `info["transform"]`).
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente, generación de texto, visión 2D ni audio: es exclusivamente un modelo discriminativo de nubes de puntos.

## Casos de uso

- Clasificación de objetos escaneados: dado un escaneo LiDAR o de profundidad de un objeto aislado, el modelo devuelve la etiqueta entre 40 categorías; adecuado por su bajo coste (0,7 M de parámetros) en dispositivos con recursos limitados.
- Etiquetado automático de datasets 3D: usar el modelo para preanotar categorías de mallas y nubes de puntos antes de la revisión humana, acelerando la construcción de corpus propios.
- Recuperación de modelos 3D: extraer los embeddings de 256 dimensiones con `forward_features` y construir un índice vectorial para búsqueda de formas similares en catálogos CAD o bibliotecas de assets.
- Filtrado previo en pipelines de robótica: clasificar objetos detectados por el sensor de profundidad en una cinta o bandeja para decidir la pinza o la ruta de manipulación, gracias a la baja latencia típica de un MLP residual.
- Componente de preentrenamiento para tareas de segmentación: congelar el extractor PointMLP y entrenar cabezas ligeras sobre características de 256 dimensiones para segmentación semántica o detección de partes.
- Clasificación en el borde (edge): al tratarse de un modelo de 0,7 M de parámetros en safetensors, puede ejecutarse en CPU o en GPUs de gama de entrada sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`).

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificación de nubes de puntos | ModelNet40 | OA (precisión global) | 93,31 |
| Clasificación de nubes de puntos | ModelNet40 | mAcc (precisión media por clase) | 90,29 |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones con otros modelos verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 0,7 M de parámetros (unos 2,8 MB en fp32), la carga del modelo es despreciable; el consumo real lo determina el tamaño del lote y el número de puntos por muestra (8192 en el ejemplo de la model card).
- GPU recomendadas: cualquier GPU con PyTorch CUDA, incluida una RTX de gama de entrada; también es viable en CPU. No se requieren A100/H100.
- Cabe en GPU de consumo: sí, en cualquier RTX con al menos unos pocos cientos de MB de VRAM libres para el modelo y los tensores de entrada.
- Opciones de despliegue: inferencia directa con PyTorch y la librería `torch-pointcloud` (es la única documentada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a modelos de nubes de puntos.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Dataset de evaluacion | OA (ModelNet40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PointMLP elite (este modelo) | MLP residual con agrupamiento geométrico afín | 0,7 M | ModelNet40 | 93,31 (declarado, no verificado) | Apache-2.0 | Hub de Hugging Face + `torch-pointcloud` |
| PointMLP (configuración mayor del artículo original) | MLP residual con agrupamiento geométrico afín | no disponible | ModelNet40 | no disponible | Apache-2.0 | GitHub `ma-xu/pointMLP-pytorch` |
| PointNet++ | MLP jerárquico con muestreo y agrupación de vecinos | no disponible | ModelNet40 | no disponible | no disponible | Implementaciones comunitarias (p. ej. PyTorch3D) |
| DGCNN | Convolución en grafo dinámico | no disponible | ModelNet40 | no disponible | no disponible | Implementaciones comunitarias |

No se dispone de cifras comparativas verificadas en la información proporcionada para los modelos alternativos; las filas anteriores indican únicamente categoría y origen.

## Limitaciones y advertencias

- Dominio cerrado: el modelo solo predice las 40 clases de ModelNet40; no reconocerá categorías fuera de ese conjunto.
- Métricas no verificadas: los resultados (93,31 % OA y 90,29 % mAcc) están marcados como `verified: false` en el model-index; conviene reproducirlos antes de usarlos en decisiones técnicas.
- Sin datos de entrenamiento detallados: la model card no documenta esquema de aumento de datos, preprocesado, número de épocas ni sensibilidad al número de puntos de entrada, lo que limita la reproducibilidad.
- Sesgos de dominio: ModelNet40 son mallas CAD sintéticas y limpias; el rendimiento con escaneos reales con ruido, oclusiones o puntos faltantes no está cuantificado.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar atribución a los autores del modelo original y de la librería de conversión; no se han identificado restricciones adicionales en la información disponible.
- Sin soporte de otras modalidades: no procesa imágenes, texto ni audio, y no dispone de cuantización documentada para despliegue en dispositivos muy restringidos.
- Uso en producción: al tratarse de un repositorio con 63 descargas y 0 likes, y con el metadato "tamaño del repo 0.0 GB", conviene verificar la integridad de los pesos descargados antes de integrarlo en un pipeline.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/torch-pointcloud/pointmlp-elite.modelnet40.xu-ma)
- [Paper: Rethinking Network Design and Local Geometry in Point Cloud: A Simple Residual MLP Framework (arXiv:2202.07123)](https://arxiv.org/abs/2202.07123)
- [Repositorio original ma-xu/pointMLP-pytorch](https://github.com/ma-xu/pointMLP-pytorch)
- [Libreria torch-pointcloud (arthurdjn/pytorch-pointcloud)](https://github.com/arthurdjn/pytorch-pointcloud)
- DOI de la librería: 10.5281/zenodo.22159632
- [Dataset ModelNet40 (3D ShapeNets, CVPR 2015)](https://modelnet.cs.princeton.edu/)
