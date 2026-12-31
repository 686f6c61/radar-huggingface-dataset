# torch-pointcloud/segment-any-tree.for-instance.nibio

## Resumen

SegmentAnyTree (variante `.for-instance.nibio`) es un modelo de segmentación de instancias sobre nubes de puntos 3D desarrollado por el grupo SmartForest (NIBIO) y empaquetado por la organización `torch-pointcloud` para su uso con la librería PyTorch PointCloud. Su tarea es identificar árboles individuales dentro de nubes de puntos LiDAR, tanto aerotransportado (ALS) como de dron (ULS), de forma agnóstica al sensor y a la plataforma. La arquitectura es una PointGroup con una cabeza de embedding de instancias, con 11,3 millones de parámetros, canales de entrada de color/intensidad (4 canales) y 16 características por vóxel.

El modelo se entrenó sobre el conjunto de datos FOR-instance, un benchmark de segmentación semántica y de instancias de árboles individuales a partir de LiDAR con dron. En la model card declara un F1 de 78,51, una precisión de 75,79, una recall de 81,42, un MUCov de 78,54 y un mIoU de 99,44 sobre FOR-instance. Se distribuye con licencia MIT, lo que permite uso comercial sin restricciones más allá de la atribución, y viene acompañado de dos artículos en *Remote Sensing of Environment* que documentan el modelo y la metodología de inventario forestal automatizado.

Es relevante porque la segmentación de árboles individuales es una de las tareas críticas para el inventario forestal y la monitorización de biomasa, y hasta hace poco los modelos existentes dependían fuertemente del sensor o de las condiciones de captura. SegmentAnyTree propone una solución que funciona con datos LiDAR de distintas plataformas y resoluciones. El repo ocupa 0,0 GB y el checkpoint está en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PointGroup con cabeza de embedding de instancias (backbone ForAINet) |
| Parametros totales | 11,3 M (11.360.443 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (nube de puntos 3D; el ejemplo de la model card usa 8.192 puntos) |
| Tipos de cuantizacion | no disponible (checkpoint safetensors en float) |
| Idiomas soportados | no aplica (modelo 3D no textual) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 4 |
| Clases | 1 (árbol individual) |
| Caracteristicas por voxel | 16 |
| Libreria | torch-pointcloud (requiere spconv y pyg-lib) |

## Arquitectura y entrenamiento

El modelo es una PointGroup, el paradigma de segmentación de instancias 3D que predice desplazamientos de cada punto hacia el centro de su instancia, agrupa los votos y refina las máscaras resultantes. En esta variante la cabeza de segmentación se sustituye o complementa con un módulo de *embedding* por instancia que permite separar árboles individuales adyacentes en nubes de puntos forestales densas. El backbone sigue la propuesta ForAINet (Xiang et al., 2024), diseñada específicamente para inventario forestal a partir de LiDAR aéreo de alta densidad.

En cuanto a los datos, se entrenó sobre FOR-instance (Puliti et al., 2023), un benchmark publicado en arXiv que contiene nubes LiDAR con dron (ULS) con anotaciones semánticas y de instancias a nivel de árbol. No hay información en la model card sobre el número exacto de puntos de entrenamiento, la composición detallada del dataset, la función de pérdida exacta, el uso de RLHF/DPO ni si hubo etapas de preentrenamiento adicionales. Tampoco se detalla el procedimiento de aumento de datos o de muestreo de vóxeles.

La librería `torch-pointcloud` (Dujardin, 2026) actúa como capa de acceso: convierte el checkpoint original de SmartForest-no/SegmentAnyTree a un formato recogido por `tp.create_model(...)`, con transformaciones de datos incluidas en los metadatos (`info["transform"]`) y utilidades para *collate*. El ejemplo de la model card expone también un método `forward_features` que devuelve 16 características por vóxel.

## Capacidades

- Segmentación de instancias de árboles individuales sobre nubes de puntos 3D.
- Segmentación semántica binaria de árbol frente a fondo (clase única).
- Predicción de desplazamientos hacia el centro de instancia y decodificación de máscaras con etiquetas y puntuaciones (`model.decode`).
- Extracción de características por vóxel (16 dimensiones) mediante `forward_features`.
- Funciona con nubes de puntos de diferentes plataformas LiDAR (ALS y ULS), según el planteamiento de SegmentAnyTree.
- Entrada de 4 canales, lo que permite incorporar intensidad o color junto con las coordenadas XYZ.
- No dispone de capacidades de texto, *tool calling*, agentes, visión 2D, audio ni multilingüismo.

## Casos de uso

- Inventario forestal automatizado: procesar nubes LiDAR de dron (ULS) de parcelas para contar y delimitar árboles individuales, sustituyendo el conteo manual y alimentando estimaciones de densidad y estructura del rodal.
- Monitorización de biomasa y carbono: al obtener la instancia de cada árbol, se pueden calcular volumen, altura y diámetro por individuo para estimaciones de stock de carbono por parcela.
- Gestión de rodales mixtos con copas solapadas: la cabeza de embedding de instancias permite separar árboles adyacentes que en una segmentación semántica simple quedarían fusionados; útil para inventarios en bosques densos.
- Procesamiento de datos ALS a gran escala: aplicar el modelo sobre nubes aerotransportadas para cartografía forestal regional, gracias a que el modelo es agnóstico al sensor y a la plataforma.
- Extracción de características para modelos posteriores: usar `forward_features` para obtener un embedding de 16 dimensiones por vóxel y alimentar un clasificador de especies o de estado sanitario.
- Integración en pipelines de análisis forestal con Python/PyTorch: el checkpoint se carga con `tp.create_model` y se ejecuta en GPU; encaja en scripts de procesado por lotes de nubes de puntos que ya usen `torch-pointcloud`.
- Investigación en segmentación 3D: punto de partida para comparar variantes de PointGroup o para transferencia a otras escenas naturales con instancias repetitivas (por ejemplo, cultivos agrícolas).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el conjunto FOR-instance (task: point-cloud-instance-segmentation):

| Metrica | Valor |
|---|---|
| F1 | 78,51 |
| Precision | 75,79 |
| Recall | 81,42 |
| MUCov | 78,54 |
| mIoU | 99,44 |

Los cinco valores figuran como `verified: false` en el `model-index` del Hub, es decir, no han sido verificados de forma independiente por la plataforma. No se han encontrado en la información disponible resultados comparativos frente a otros modelos sobre el mismo dataset.

## Requisitos de hardware

- El checkpoint pesa 11,3 M de parámetros; en float32 ocupa aproximadamente 45 MB de pesos, por lo que la VRAM depende más de los buffers intermedios de PointGroup/spconv sobre la nube de puntos que del tamaño del modelo.
- Requiere GPU: la model card indica explícitamente `model.cuda()` y "GPU-only kernels". Las dependencias `spconv` y `pyg-lib` deben compilarse para la versión de PyTorch y CUDA concretas.
- GPU recomendadas: no hay datos oficiales de latencia ni throughput. Por el tamaño del modelo y la naturaleza de PointGroup/spconv, es viable en GPUs de consumo con CUDA compatible (por ejemplo, RTX 30xx/40xx). Para lotes grandes de nubes de puntos de 8.192+ puntos se recomienda al menos 8-12 GB de VRAM, aunque este dato no está publicado y debe medirse.
- No se ofrecen opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI); es un modelo 3D que se ejecuta con `torch-pointcloud` en un script de PyTorch.
- No se publican cifras de latencia ni de throughput. El ejemplo de la model card procesa una muestra sintética de 8.192 puntos por llamada a `model(...)`, lo que sirve como referencia de tamaño de lote.

## Comparativa con modelos similares

No disponible en la información proporcionada. La model card no ofrece comparaciones con otros modelos de segmentación de instancias 3D o de árboles individuales, ni se han encontrado en el material disponible benchmarks frente a alternativas como PointGroup, SoftGroup o SegmentAnyTree en otras variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información. Al entrenarse sobre FOR-instance (LiDAR con dron), cabe esperar una degradación en dominios muy alejados (densidades muy bajas, especies no representadas), pero esto no está cuantificado en la model card.
- Riesgo de alucinación: en segmentación no aplica el concepto clásico; sí existe riesgo de falsos positivos (árboles inexistentes) y de fusionar o dividir instancias en copas solapadas. Los valores de precisión (75,79) y recall (81,42) indican margen de mejora.
- El mIoU de 99,44 es muy alto y conviene interpretarlo con cautela: probablemente corresponda a la segmentación semántica binaria árbol/fondo, no a la segmentación de instancias; los autores no detallan la definición exacta en la model card.
- La tarea tiene una sola clase: no distingue especies ni estados sanitarios.
- No soporta texto ni otros dominios; no es multilingüe.
- Licencia MIT: uso comercial permitido con atribución. Hay que citar los artículos de Wielgosz et al. (2024), Xiang et al. (2024), Puliti et al. (2023) y el software de Dujardin (2026) según corresponda.
- Dependencias de compilación: `spconv` y `pyg-lib` requieren build compatible con PyTorch y CUDA; esto puede complicar el despliegue en entornos sin GPU o con versiones de CUDA no soportadas.
- El modelo exige GPU para ejecución; no se ha documentado un modo CPU funcional.
- Los datos de benchmarks están marcados como no verificados en el Hub (`verified: false`), por lo que conviene reproducirlos antes de usarlos como criterio de selección en producción.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/segment-any-tree.for-instance.nibio
- Repositorio original: https://github.com/SmartForest-no/SegmentAnyTree
- Librería: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación: https://pytorch-pointcloud.org/latest/installation/
- Paper SegmentAnyTree (arXiv 2401.15739): https://arxiv.org/abs/2401.15739
- Paper FOR-instance (arXiv 2309.01279): https://arxiv.org/abs/2309.01279
- Artículo ForAINet: Remote Sensing of Environment, vol. 305 (2024), 114078
