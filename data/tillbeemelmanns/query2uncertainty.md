# TillBeemelmanns/query2uncertainty

## Resumen

Query2Uncertainty es un conjunto de checkpoints preentrenados para cuantificación y calibración de incertidumbre en detección de objetos 3D bajo cambios de distribución (*distribution shift*), presentado en CVPR 2026 por Till Beemelmanns y colaboradores (Universidad RWTH Aachen, entre otros). No es un modelo de lenguaje, sino un repositorio de pesos para dos detectores 3D de referencia sobre el dataset nuScenes v1.0-trainval: el detector multi-vista basado en cámara PETR (VoVNet-99, resolución 800x320) y el detector LiDAR SECONDETR (backbone SECOND con decodificador estilo DETR, 900 queries y 6 capas de decodificador).

El método añade una cabeza de incertidumbre basada en divergencia KL (`PETRHeadKLUQ` y `SECONDETRHeadKLUQ`) sobre las *object queries* de 256 dimensiones, junto con modelos de densidad de características por clase: Normalizing Flows (uno por clase) y modelos GMM (una gaussiana por clase). El repositorio incluye los checkpoints intermedios de cada paso del pipeline (entrenamiento base, normalización espectral, cabeza KLUQ y ajuste de densidades), lo que permite reproducir el flujo completo del paper sin reentrenar.

Su relevancia radica en que aborda un problema crítico en percepción para conducción autónoma: estimar cuándo las predicciones del detector no son fiables bajo dominios distintos al de entrenamiento. El repositorio ocupa 4,5 GB y se distribuye bajo licencia Apache 2.0, con las restricciones derivadas del dataset nuScenes (CC BY-NC-SA 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos detectores 3D: PETR (cámara, VoVNet-99, 800x320) y SECONDETR (LiDAR, backbone SECOND + decodificador DETR, 900 queries, 6 capas) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; modelos de visión/LiDAR) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0; aplican además los términos de uso de nuScenes (CC BY-NC-SA 4.0) |
| Formato de pesos | `.pth` (state_dict y meta, sin estado del optimizador) y `.pt` (modelos de densidad y caché de características) |

## Arquitectura y entrenamiento

PETR es un detector 3D multi-vista basado en cámara que proyecta características de imagen en un espacio 3D mediante *positional embeddings* de rayos, con backbone VoVNet-99 a resolución 800x320. SECONDETR sustituye el decodificador original de SECOND por uno estilo DETR con 900 queries y 6 capas, manteniendo el backbone de convoluciones dispersas (spconv) sobre nubes de puntos LiDAR. Sobre ambos se aplica normalización espectral en el backbone y una cabeza de incertidumbre KLUQ que modela la incertidumbre de las object queries (256-d).

El entrenamiento se realiza sobre nuScenes v1.0-trainval. El pipeline tiene varios pasos: (00) checkpoint base, (01) entrenamiento con normalización espectral (32 épocas), (02) congelación del modelo y entrenamiento de la cabeza KLUQ (12 épocas), (03) ajuste de modelos de densidad de características (Normalizing Flow y GMM, uno por clase) sobre las queries emparejadas con ground truth a IoU 0.01, y (04/05) evaluación. El checkpoint base de SECONDETR (`epoch_24.pth`) se entrenó 24 épocas con CBGS, mientras que la configuración publicada entrena 32 épocas sin CBGS. El checkpoint PETR de 32 épocas se extrajo del checkpoint del paso 02 (que congela todo salvo `pts_bbox_head.uq_branches`), por lo que los pesos coinciden con el paso 01 salvo los buffers de power-iteration de la normalización espectral. No se detallan en la información disponible datos sobre RLHF, DPO ni composición exacta del dataset más allá de nuScenes.

## Capacidades

- Detección de objetos 3D a partir de imágenes multi-vista (PETR) y de nubes de puntos LiDAR (SECONDETR).
- Cuantificación de incertidumbre por objeto mediante cabeza KLUQ basada en divergencia KL sobre object queries.
- Calibración de incertidumbre mediante modelos de densidad de características por clase: Normalizing Flows y GMM.
- Evaluación bajo *distribution shift* (cambios de dominio respecto al entrenamiento).
- Extracción de características de object queries (256-d) y etiquetas emparejadas con ground truth para análisis posteriores.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Percepción para conducción autónoma con cámara: usar PETR + KLUQ para detectar objetos 3D en nuScenes y filtrar predicciones de baja confianza antes de pasarlas al planificador de trayectoria, aprovechando la calibración de incertidumbre bajo cambios de iluminación o clima.
- Percepción LiDAR en vehículos autónomos: desplegar SECONDETR con la cabeza KLUQ para obtener detecciones 3D con puntuaciones de incertidumbre calibradas y activar modos de conducción conservadores cuando la densidad de características se aleje del dominio de entrenamiento.
- Investigación en robustez y detección de dominio fuera de distribución: usar los modelos de densidad (NF y GMM) ajustados sobre queries para puntuar *out-of-distribution* y estudiar el comportamiento del detector bajo *distribution shift*.
- Benchmarking de calibración: emplear los checkpoints y la caché de características (`features_cache.pt`) para reproducir las métricas del paper (mAP, NDS, densidad normalizada train/val) y comparar métodos de calibración.
- Integración en pipelines MMDetection3D: los ficheros siguen la estructura `work_dirs/` del repositorio de código, por lo que se pueden cargar directamente en scripts de entrenamiento y evaluación sin modificar configuración.
- Análisis de incertidumbre por clase: los modelos NF y GMM se ajustan uno por clase, lo que permite estudiar qué categorías de objetos (coche, peatón, ciclista, etc.) presentan mayor incertidumbre y peor calibración.
- Docencia y prototipado en percepción 3D: servir como punto de partida reproducible para experimentos con PETR y SECONDETR sobre nuScenes.

## Benchmarks y rendimiento

Resultados esperados en nuScenes val (umbral de score 0.05, cajas emparejadas en el marco LiDAR):

| Metrica | PETR | SECONDETR |
|---|---|---|
| + cabeza KLUQ, mAP / NDS | 0.384 / 0.450 | 0.544 / 0.637 |
| NF: densidad normalizada media train / val | 0.510 / 0.431 | 0.488 / 0.389 |
| GMM: densidad normalizada media train / val | 0.789 / 0.715 | 0.707 / 0.614 |

La inferencia de SECONDETR es ligeramente no determinista (barajado de puntos y voxelización en GPU), por lo que sus métricas varían en el cuarto decimal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 4,5 GB, lo que da una cota inferior del espacio en disco necesario; la VRAM dependerá del detector (PETR con VoVNet-99 a 800x320 y SECONDETR con 900 queries).
- GPU recomendadas: no disponible. Por el tipo de modelos (MMDetection3D, spconv, voxelización en GPU) se requiere una GPU NVIDIA con soporte CUDA, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: integración con MMDetection3D y spconv; los checkpoints se descargan con `hf download` y se colocan en `work_dirs/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (nuScenes val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Query2Uncertainty (PETR + KLUQ) | Detector 3D cámara con incertidumbre | No disponible | No aplica | mAP 0.384 / NDS 0.450 | Apache 2.0 + términos nuScenes | Hugging Face |
| Query2Uncertainty (SECONDETR + KLUQ) | Detector 3D LiDAR con incertidumbre | No disponible | No aplica | mAP 0.544 / NDS 0.637 | Apache 2.0 + términos nuScenes | Hugging Face |
| PETR (original) | Detector 3D cámara | No disponible | No aplica | No disponible en la información | No disponible | GitHub megvii-research/PETR |
| SECOND (original) | Detector 3D LiDAR | No disponible | No aplica | No disponible en la información | No disponible | GitHub traveller59/second.pytorch |

No se han publicado en la información disponible comparativas numéricas frente a otros métodos de cuantificación de incertidumbre para detección 3D.

## Limitaciones y advertencias

- Los modelos están entrenados exclusivamente sobre nuScenes v1.0-trainval; su generalización fuera de ese dataset no está garantizada más allá del estudio de *distribution shift* del paper.
- La licencia Apache 2.0 se ve restringida por los términos de uso de nuScenes (CC BY-NC-SA 4.0), lo que limita el uso comercial de los pesos derivados del dataset.
- La inferencia de SECONDETR es ligeramente no determinista (barajado de puntos y voxelización en GPU), con variación en el cuarto decimal de las métricas.
- El checkpoint PETR `epoch_32.pth` no es el original del paso 01, sino una extracción del paso 02; los buffers de power-iteration de la normalización espectral corresponden al final del paso 02.
- El checkpoint base de SECONDETR (`epoch_24.pth`) se entrenó con CBGS y 24 épocas, distinto de la configuración publicada (32 épocas sin CBGS); el checkpoint del paso 01 se entrenó desde una ejecución base diferente.
- Los ficheros `.pth` contienen solo `state_dict` y `meta`, sin estado del optimizador, por lo que no permiten reanudar entrenamiento directamente.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica), cuantizaciones soportadas ni requisitos de hardware detallados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/TillBeemelmanns/query2uncertainty
- Código: https://github.com/TillBeemelmanns/query2uncertainty
- Paper (arXiv): https://arxiv.org/abs/2605.05328
- Project page: https://tillbeemelmanns.github.io/query2uncertainty/
- Dataset nuScenes: https://www.nuscenes.org/
- Términos de uso de nuScenes: https://www.nuscenes.org/terms-of-use
- MMDetection3D: https://github.com/open-mmlab/mmdetection3d
- PETR: https://github.com/megvii-research/PETR
- SECOND: https://github.com/traveller59/second.pytorch
- spconv: https://github.com/traveller59/spconv
