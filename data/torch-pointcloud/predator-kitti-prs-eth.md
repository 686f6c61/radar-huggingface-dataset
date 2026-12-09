# torch-pointcloud/predator.kitti.prs-eth

## Resumen

PREDATOR es un modelo de registro de nubes de puntos 3D diseñado específicamente para escenarios de bajo solapamiento entre pares de escaneos. Lo desarrollan Shengyu Huang, Zan Gojcic, Mikhail Usvyatsov, Andreas Wieser y Konrad Schindler, y se publicó originalmente en CVPR 2021. El checkpoint que nos ocupa, `predator.kitti.prs-eth`, es una conversión del repositorio oficial OverlapPredator al formato de la librería `torch-pointcloud`, entrenado sobre el conjunto de datos KITTI.

El modelo resuelve el problema de estimar la transformación rígida (rotación y traslación) que alinea dos nubes de puntos parcialmente solapadas, algo crítico en odometría visual, SLAM y reconstrucción 3D. Su innovación principal es una arquitectura de atención de solapamiento que codifica qué puntos de cada nube caen en la región compartida, mejorando la extracción de correspondencias cuando el solapamiento es inferior al 30 %.

Con 22,8 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto y ligero, pensado para integrarse en pipelines de robótica y percepción 3D más que para generación de texto. Su relevancia actual radica en que sigue siendo una referencia habitual en benchmarks de registro de nubes de puntos y en que su conversión a `torch-pointcloud` facilita su uso con PyTorch moderno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predator (atención de solapamiento y descriptores de puntos) |
| Parametros totales | 22.766.642 (22,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de nubes de puntos, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 1 |
| Dimension de caracteristicas | 2048 |
| Dataset de entrenamiento | KITTI |
| Libreria | torch-pointcloud |

## Arquitectura y entrenamiento

PREDATOR es una red neuronal profunda para registro de nubes de puntos que combina un extractor de características basado en atención con un módulo de estimación de solapamiento. La arquitectura procesa dos nubes de puntos (referencia y origen) mediante capas de atención cruzada que permiten a cada punto consultar la información de la otra nube, generando descriptores de puntos robustos y una puntuación de solapamiento por punto. Esta puntuación se usa después para ponderar las correspondencias y alimentar un solver de transformación rígida.

El modelo se entrenó sobre el conjunto de datos KITTI, un benchmark de visión para conducción autónoma que incluye escaneos LiDAR de escenas urbanas. La model card no detalla el número de tokens ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovación técnica destacable es el mecanismo de atención de solapamiento, que permite al modelo identificar explícitamente qué regiones de cada nube son compartidas, lo que mejora el rendimiento en casos de bajo solapamiento donde los métodos clásicos fallan.

## Capacidades

- Registro de nubes de puntos 3D: estima la transformación rígida (matriz 4x4 de rotación y traslación) entre dos nubes de puntos parcialmente solapadas.
- Extracción de descriptores de puntos: genera características de 2048 dimensiones por punto, útiles para tareas de correspondencia y matching.
- Estimación de solapamiento: produce una puntuación por punto que indica la probabilidad de que un punto pertenezca a la región compartida entre ambas nubes.
- Manejo de bajo solapamiento: diseñado específicamente para escenarios donde el solapamiento entre nubes es reducido (inferior al 30 %).
- Procesamiento de pares de nubes: acepta dos nubes de puntos como entrada (referencia y origen) y devuelve la transformación y las correspondencias.
- Integración con PyTorch: compatible con la librería `torch-pointcloud` y el ecosistema PyTorch, incluyendo `pyg-lib` para operaciones de grafos.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Odometría LiDAR en vehículos autónomos: el modelo estima la transformación entre escaneos consecutivos de LiDAR para calcular el movimiento del vehículo, aprovechando su capacidad de manejar solapamientos bajos entre frames.
- SLAM (mapeo y localización simultáneos): se integra en pipelines de SLAM para alinear nubes de puntos de diferentes instantes y construir mapas 3D consistentes, gracias a su robustez en escenarios de bajo solapamiento.
- Reconstrucción 3D multi-vista: alinea escaneos parciales de un objeto o escena capturados desde distintos ángulos para fusionarlos en una reconstrucción completa, usando los descriptores de puntos para encontrar correspondencias.
- Registro de escaneos en robótica móvil: permite a un robot alinear lecturas de sensores 3D con un mapa previo para localizarse, con un coste computacional bajo (22,8 M de parámetros) adecuado para hardware embebido.
- Comparación de modelos de registro: sirve como baseline en investigación para evaluar nuevos métodos de registro de nubes de puntos sobre KITTI, gracias a sus métricas publicadas (RR 99,82, RRE 0,284, RTE 6,79).
- Procesamiento de datos de sensores en conducción autónoma: alinea nubes de puntos de distintos sensores o instantes para tareas de percepción, como detección de obstáculos o segmentación, donde la coherencia geométrica entre frames es necesaria.
- Registro de escaneos en patrimonio o ingeniería civil: alinea escaneos parciales de edificios o estructuras para generar modelos 3D, aprovechando la capacidad del modelo de manejar solapamientos limitados entre capturas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el dataset KITTI (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| RR (recall) | 99,82 |
| RRE (error de rotación relativo) | 0,284 |
| RTE (error de traslación relativo) | 6,79 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 22,8 M de parámetros (aproximadamente 91 MB en FP32), la VRAM necesaria es muy reducida, del orden de unos pocos cientos de MB incluyendo activaciones y buffers intermedios para nubes de puntos de tamaño moderado.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con soporte CUDA.
- Opciones de despliegue: PyTorch con la librería `torch-pointcloud`; requiere `pyg-lib` compilado para la versión de torch y CUDA correspondiente. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en KITTI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| predator.kitti.prs-eth | 22,8 M | Nubes de puntos (canal 1, features 2048) | RR 99,82, RRE 0,284, RTE 6,79 | MIT | Hugging Face, torch-pointcloud |
| Predator original (prs-eth/OverlapPredator) | no disponible | Nubes de puntos | Métricas equivalentes (origen de la conversión) | MIT | GitHub |
| Otros modelos de registro de nubes de puntos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas concretas como D3Feat, FCGF o GeoTransformer.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre KITTI, por lo que su generalización a otros dominios (interiores, objetos, otros sensores LiDAR) puede degradarse.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento, y no debe evaluarse con métricas de NLP.
- Las métricas de benchmark están declaradas por el autor y no han sido verificadas de forma independiente (`verified: false`).
- Requiere `pyg-lib` compilado para la versión específica de PyTorch y CUDA, lo que puede complicar el despliegue en entornos con versiones no estándar.
- La licencia MIT permite uso comercial, pero se recomienda revisar las licencias de las dependencias (`torch-pointcloud`, `pyg-lib`) y del dataset KITTI para uso comercial.
- Riesgo de fallo en escenarios con solapamiento extremadamente bajo o nubes de puntos muy ruidosas, aunque el modelo está diseñado para bajo solapamiento.
- No se dispone de información sobre sesgos, calibración o robustez frente a condiciones adversas (lluvia, nieve, sensores distintos).

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/predator.kitti.prs-eth
- Paper PREDATOR: https://arxiv.org/abs/2011.13005
- Repositorio original OverlapPredator: https://github.com/prs-eth/OverlapPredator
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Documentación de instalación de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- Dataset KITTI: https://www.cvlibs.net/datasets/kitti/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
