# torch-pointcloud/predator.kitti.prs-eth

## Resumen

`predator.kitti.prs-eth` es un checkpoint de registro de nubes de puntos 3D basado en la arquitectura PREDATOR, un modelo diseñado específicamente para el registro de nubes de puntos con bajo solapamiento (low overlap). El modelo original fue publicado por Shengyu Huang, Zan Gojcic, Mikhail Usvyatsov, Andreas Wieser y Konrad Schindler en CVPR 2021 (arXiv:2011.13005), y este checkpoint concreto ha sido convertido a la librería `torch-pointcloud` por Arthur Dujardin a partir del repositorio `prs-eth/OverlapPredator`.

El modelo resuelve el problema de estimar la transformación rígida (matriz de rotación y traslación 4x4) entre dos nubes de puntos 3D que comparten poco solapamiento, un escenario habitual en conducción autónoma, robótica y reconstrucción 3D con LiDAR. Para ello emplea codificadores de puntos con atención de solapamiento y descriptores de puntos, y está entrenado sobre el dataset KITTI.

Con 22,8 millones de parámetros y un tamaño de repositorio de 0,1 GB, el modelo es ligero y desplegable en GPUs de consumo. Declara métricas de RR 99,82, RRE 0,284 y RTE 6,76 sobre KITTI, lo que lo hace relevante para pipelines de odometría LiDAR y emparejamiento de escaneos donde el solapamiento entre capturas es reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de registro de nubes de puntos (PREDATOR: codificadores con overlap attention y descriptores de puntos) |
| Parametros totales | 22.766.642 (22,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa pares de nubes de puntos; el ejemplo usa 8192 puntos por nube) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo 3D, no textual) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales de la model card: canales de entrada 1, dimensión de características 2048, dataset de entrenamiento KITTI.

## Arquitectura y entrenamiento

PREDATOR es una red de registro de nubes de puntos con bajo solapamiento. La arquitectura se compone de codificadores de puntos que procesan cada nube de forma independiente y un módulo de atención de solapamiento (overlap attention) que permite a los descriptores de puntos razonar sobre la región compartida entre ambas nubes. El modelo produce descriptores de puntos y correspondencias que, tras el decodificador (`model.decode`), devuelven una matriz de transformación 4x4 y el conjunto de correspondencias asociado.

El checkpoint está entrenado sobre el dataset KITTI y fue convertido desde el repositorio original `prs-eth/OverlapPredator` (MIT). La información disponible no detalla el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO (no aplicables en este dominio). Tampoco se documentan innovaciones adicionales como decodificación especulativa o attention linear. La salida del decodificador es una transformación rígida (B, 4, 4) junto con las correspondencias estimadas.

## Capacidades

- Registro de pares de nubes de puntos 3D con bajo solapamiento, estimando la transformación rígida (rotación y traslación) entre nube fuente y nube de referencia.
- Extracción de descriptores de puntos y correspondencias entre nubes.
- Atención de solapamiento para identificar la región compartida entre dos escaneos.
- Procesamiento de nubes de puntos con coordenadas 3D (entrada de 1 canal en este checkpoint) y features de dimensión 2048.
- Inferencia en PyTorch mediante la librería `torch-pointcloud`, con API `tp.create_model` y `model.decode`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo 3D, no de lenguaje).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Odometría LiDAR en conducción autónoma: el modelo empareja escaneos consecutivos de KITTI para estimar el movimiento relativo del vehículo, incluso cuando el solapamiento entre capturas es bajo por desplazamientos grandes o giros.
- Reconstrucción 3D a partir de escaneos parciales: fusionar nubes de puntos capturadas desde distintos puntos de vista alineándolas mediante la transformación rígida estimada por el modelo.
- SLAM y localización en robótica: usar el modelo como módulo de registro entre la nube actual y un mapa previo para corregir la deriva de la trayectoria.
- Emparejamiento de nubes en pipelines de percepción: integrar el modelo en un sistema de percepción 3D que necesite alinear capturas de sensores LiDAR o depth.
- Registro de objetos 3D escaneados: alinear escaneos parciales de un mismo objeto capturados desde ángulos distintos, aprovechando la atención de solapamiento para regiones poco compartidas.
- Investigación en registro de nubes de puntos: servir como baseline reproducible (checkpoint convertido y ligero) para comparar métodos de registro con bajo solapamiento sobre KITTI.
- Prototipado en GPU de consumo: con 22,8 M de parámetros y 0,1 GB de repo, el modelo permite experimentar con registro 3D en equipos sin GPUs de datacenter.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset KITTI, tarea point-cloud-registration; no verificados):

| Metrica | Valor |
|---|---|
| RR (recall) | 99.82 |
| RRE | 0.284 |
| RTE | 6.76 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,8 M de parámetros y pesos en safetensors (repo de 0,1 GB), la huella de pesos es de aproximadamente 45 MB en FP32 y unos 23 MB en FP16, a lo que se suma la memoria de activaciones para procesar pares de nubes (el ejemplo usa 8192 puntos por nube).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 3080; también en A100 o H100 si se integra en pipelines de mayor escala.
- Cabe en consumer GPU: sí, por el tamaño reducido del modelo (22,8 M de parámetros).
- Opciones de despliegue: librería `torch-pointcloud` (`pip install torch-pointcloud`), que requiere además `pyg-lib` con una build compatible con la versión de torch y CUDA. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo 3D de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos de registro de nubes de puntos con bajo solapamiento en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| predator.kitti.prs-eth | 22,8 M | No disponible | RR 99.82, RRE 0.284, RTE 6.76 (KITTI) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo específico de dominio 3D: no procesa texto, imágenes ni audio, y no tiene capacidades de lenguaje, tool calling ni agentes.
- Entrenado sobre KITTI: el rendimiento puede degradarse en dominios distintos (otros sensores LiDAR, escenas interiores, objetos a otras escalas).
- Las métricas declaradas (RR 99.82, RRE 0.284, RTE 6.76) figuran como no verificadas en el model-index.
- No se documentan sesgos específicos ni riesgos de alucinación en el sentido de modelos de lenguaje; el riesgo principal es un registro incorrecto en escenarios fuera de distribución.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del repositorio original `prs-eth/OverlapPredator` y del dataset KITTI (que tiene sus propias condiciones de uso) antes de producción.
- Requiere `pyg-lib` compilado para la versión concreta de torch y CUDA, lo que puede complicar el despliegue en entornos con versiones distintas.
- No se documentan tipos de cuantización ni opciones de compresión para este checkpoint.
- El ejemplo de uso emplea nubes sintéticas de 8192 puntos con extensión [60, 60, 1.2]; no se garantiza el comportamiento con densidades o escalas muy distintas.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/predator.kitti.prs-eth
- Paper PREDATOR: https://arxiv.org/abs/2011.13005
- Repositorio original (prs-eth/OverlapPredator): https://github.com/prs-eth/OverlapPredator
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación: https://pytorch-pointcloud.org/latest/installation/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
