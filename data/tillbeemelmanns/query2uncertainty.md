# TillBeemelmanns/query2uncertainty

## Resumen

Query2Uncertainty es un conjunto de checkpoints preentrenados para la cuantificación de incertidumbre y calibración en detección de objetos 3D a partir de imágenes multivista. Lo desarrolla Till Beemelmanns (junto con Nekrasov, Vilceanu, Steinhaus, Woopen, Leibe y Eckstein), y se corresponde con el artículo presentado en CVPR 2026 "Query2Uncertainty: Robust Uncertainty Quantification and Calibration for 3D Object Detection under Distribution Shift". No es un modelo de lenguaje: es un detector 3D basado en PETR (VoVNet-99, resolución 800x320) entrenado sobre nuScenes v1.0-trainval, al que se le añade una cabeza de incertidumbre basada en divergencia KL y modelos de densidad de características (Normalizing Flow y GMM) sobre las object queries.

El problema que resuelve es la falta de calibración de los detectores 3D cuando se enfrentan a cambios de distribución (condiciones meteorológicas, sensores, dominios distintos al de entrenamiento). En lugar de devolver solo cajas 3D y puntuaciones de confianza, el modelo produce estimaciones de incertidumbre calibradas, lo que permite filtrar detecciones poco fiables en producción. Es relevante para el despliegue de sistemas de percepción en conducción autónoma y robótica, donde saber cuándo el modelo no es fiable es tan importante como la propia detección.

El repositorio (1.0 GB) contiene cinco artefactos que siguen el layout `work_dirs/` del código oficial: el checkpoint base de PETR, el checkpoint con normalización espectral, el checkpoint con la cabeza KLUQ y dos ficheros de densidad de características (NF y GMM). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PETR (detector 3D multivista basado en transformer) con backbone VoVNet-99 y cabeza de incertidumbre `PETRHeadKLUQ` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en precisión completa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch, `state_dict` + `meta`, sin estado del optimizador); ficheros `.pt` para los modelos de densidad |
| Resolución de entrada | 800x320 (multivista, gridmask p4) |
| Dataset de entrenamiento | nuScenes v1.0-trainval |
| Framework | MMDetection3D (OpenMMLab), basado en PETR |

## Arquitectura y entrenamiento

El modelo parte de PETR, un detector 3D que proyecta características de imagen multivista en un espacio 3D mediante positional embeddings generados a partir de rayos de cámara, y decodifica cajas 3D con un transformer sobre object queries. El backbone es VoVNet-99 con gridmask en la etapa p4 y entrada de 800x320. Sobre esta base, Query2Uncertainty introduce una cabeza de incertidumbre (`PETRHeadKLUQ`) que estima una distribución sobre las predicciones mediante divergencia KL, y dos mecanismos de densidad de características sobre las object queries: un Normalizing Flow (uno por clase) y un GMM (una gaussiana por clase), ambos ajustados sobre el conjunto de entrenamiento.

El pipeline de entrenamiento se organiza en pasos numerados: el paso `00` produce el PETR base; el paso `01` añade normalización espectral (32 épocas); el paso `02` congela todos los parámetros excepto `pts_bbox_head.uq_branches` y entrena la cabeza KLUQ (12 épocas); el paso `03` ajusta los modelos de densidad NF y GMM sobre las queries. Un detalle relevante es que el checkpoint `epoch_32.pth` del paso `01` no se conservó y se extrajo del checkpoint del paso `02`; dado que el paso `02` congela todo salvo la cabeza de incertidumbre, los pesos son los del paso `01`, aunque los buffers de power iteration de la normalización espectral (`_u`, `_v`) corresponden al final del paso `02`. Los ficheros de densidad incluyen los modelos ajustados y los límites de log-densidad del conjunto de entrenamiento usados para normalizar.

## Capacidades

- Detección de objetos 3D a partir de imágenes multivista de cámara (cajas 3D en el marco LiDAR).
- Cuantificación de incertidumbre calibrada por detección mediante la cabeza KLUQ.
- Estimación de densidad de características sobre object queries con Normalizing Flow y GMM, una distribución por clase.
- Evaluación de robustez frente a cambios de distribución (distribution shift).
- Calibración de puntuaciones de confianza para filtrar detecciones poco fiables.
- Integración con el ecosistema MMDetection3D y el repositorio oficial de PETR.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo puramente de percepción visual 3D.

## Casos de uso

- Percepción en conducción autónoma: el detector produce cajas 3D calibradas y una medida de incertidumbre por objeto, lo que permite descartar detecciones dudosas antes de pasarlas al módulo de planificación, especialmente en condiciones de lluvia, noche o sensores distintos al de entrenamiento.
- Monitorización de degradation en flota: al comparar la densidad normalizada de las queries en val (0.431 para NF, 0.715 para GMM) frente a train (0.510 y 0.789), se puede detectar cuándo la distribución de entrada se aleja de la de entrenamiento y disparar una alerta.
- Validación de pipelines de percepción: los checkpoints permiten reproducir los resultados del paper (mAP 0.384 / NDS 0.450 en nuScenes val con umbral 0.05) y servir como baseline para comparar nuevas cabezas de incertidumbre.
- Investigación en calibración: los ficheros de densidad NF y GMM, junto con los límites de log-densidad, permiten estudiar métodos de calibración post-hoc sin reentrenar el detector.
- Selección de umbrales en producción: la cabeza KLUQ permite fijar umbrales de confianza por clase basados en la incertidumbre estimada, en lugar de umbrales globales de score.
- Robótica móvil y AGV: integración del detector calibrado en stacks de percepción basados en ROS o similares, donde la incertidumbre por objeto alimenta la lógica de seguridad.
- Benchmarking de robustez: uso del modelo como referencia para evaluar el impacto de distribution shift en detectores 3D de cámara.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre nuScenes val (umbral de score 0.05, emparejamiento en el marco LiDAR):

| Metrica | Valor |
|---|---|
| PETR + cabeza KLUQ, mAP | 0.384 |
| PETR + cabeza KLUQ, NDS | 0.450 |
| NF: densidad normalizada media en train / val | 0.510 / 0.431 |
| GMM: densidad normalizada media en train / val | 0.789 / 0.715 |

No se han publicado en la información disponible resultados comparativos con otros detectores 3D ni métricas de calibración (ECE, etc.) más allá de las densidades medias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 1.0 GB, pero el consumo en GPU depende del backbone VoVNet-99 y de la resolución 800x320.
- GPU recomendadas: no disponible; por el tamaño del backbone y el framework MMDetection3D, se espera que requiera GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090) para inferencia cómoda, aunque no hay cifras confirmadas.
- ¿Cabe en consumer GPU?: no confirmado; el checkpoint base de PETR VoVNet-99 suele requerir varios GB de VRAM, pero no se dispone de medición oficial.
- Opciones de despliegue: MMDetection3D (OpenMMLab) y el repositorio oficial de Query2Uncertainty; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros detectores 3D ni con otros métodos de cuantificación de incertidumbre. Como referencia cualitativa, el modelo se basa en PETR (megvii-research/PETR) y comparte ecosistema con el resto de detectores de MMDetection3D, pero no se dispone de datos numéricos comparativos.

| Modelo | Parametros | Contexto | mAP/NDS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Query2Uncertainty (PETR + KLUQ) | no disponible | no aplica | 0.384 / 0.450 | Apache 2.0 | Hugging Face |
| PETR base | no disponible | no aplica | no disponible | no disponible | GitHub |
| Alternativas de MMDetection3D | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de percepción 3D, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Entrenado exclusivamente sobre nuScenes v1.0-trainval; el rendimiento fuera de ese dominio (otros sensores, otras ciudades, otras condiciones) no está garantizado y es precisamente el escenario de distribution shift que el paper aborda.
- La calibración de la incertidumbre depende de los límites de log-densidad calculados sobre el conjunto de entrenamiento; si la distribución de producción se aleja mucho, la normalización puede dejar de ser válida.
- Riesgo de falsos negativos al filtrar por incertidumbre: umbrales demasiado agresivos pueden descartar objetos reales.
- El checkpoint `epoch_32.pth` no es el original del paso `01`; se extrajo del paso `02` y los buffers de normalización espectral corresponden al final del paso `02`, lo que puede introducir diferencias menores respecto al pipeline original.
- Los `.pth` no incluyen estado del optimizador, por lo que no sirven para reanudar entrenamiento desde ese punto sin ajustes.
- Licencia Apache 2.0: permite uso comercial, pero se debe mantener el aviso de licencia y la atribución a MMDetection3D y PETR.
- No se dispone de información sobre sesgos demográficos o geográficos más allá de los inherentes al dataset nuScenes.

## Enlaces

- Hugging Face: https://huggingface.co/TillBeemelmanns/query2uncertainty
- Código: https://github.com/TillBeemelmanns/query2uncertainty
- Paper: https://arxiv.org/abs/2605.05328
- Página del proyecto: https://tillbeemelmanns.github.io/query2uncertainty/
- MMDetection3D: https://github.com/open-mmlab/mmdetection3d
- PETR: https://github.com/megvii-research/PETR
