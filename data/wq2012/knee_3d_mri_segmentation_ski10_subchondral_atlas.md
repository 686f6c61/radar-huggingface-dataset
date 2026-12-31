# wq2012/knee_3d_mri_segmentation_SKI10_subchondral_atlas

## Resumen

Repositorio de modelos de segmentación 3D de rodilla sobre resonancia magnética del dataset SKI10, publicados por el usuario wq2012 bajo la librería `kneeseg` (>= 0.2.4). El paquete resuelve la segmentación de cuatro estructuras (fémur, cartílago femoral, tibia y cartílago tibial) combinando bosques aleatorios, HistGradientBoosting y ExtraTrees con features de espacio físico, atlas probabilísticos y refinadores de superficie subcondral. No es una red neuronal: se trata de un pipeline de machine learning clásico serializado en ficheros `joblib`, con inferencia puramente en CPU.

La relevancia práctica está en su coste de despliegue: no requiere GPU, el checkpoint comprimido ocupa unos 1,56 GB y procesa un volumen completo en 45-90 segundos en un CPU de 8 núcleos con 4,0-5,5 GB de RAM pico. Frente a los enfoques basados en CNN 3D, esta aproximación prioriza reproducibilidad, trazabilidad de features y ejecución en equipos sin acelerador. El entrenamiento se hizo estrictamente sobre 80 casos de `SKI10/TrainingData` con 4-fold out-of-fold stacking y Leave-One-Out para los atlas, y la evaluación sobre los 20 casos restantes sin solapamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de bosques aleatorios y HistGradientBoosting / ExtraTrees en cascada (no red neuronal); cuatro etapas: Bone Pass 1, Bone Pass 2 + Subchondral Surface Refiner, Cartilage Pass 1 y Cartilage Pass 2 + Out-Of-Fold Subchondral Calibrator |
| Parametros totales | No aplicable (modelos basados en árboles; el checkpoint más grande, `cartilage_rf_p2.joblib`, ocupa 1.212,65 MB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplicable; entrada = volumen 3D de MRI, features por voxel/rayo (62-597 features según etapa) |
| Tipos de cuantizacion | No aplicable; serialización `joblib` (sin cuantización de pesos) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `joblib` (scikit-learn) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de cuatro etapas. `bone_rf_p1.joblib` (10,07 MB, stage `v2_p1`) usa 62 features: intensidades normalizadas por percentiles, suavizados gaussianos multi-escala en espacio físico, magnitudes de gradiente, marcos de coordenadas 3D anclados en la articulación, atlas probabilísticos de hueso y Random Shift Intensity Differences en milímetros, cascado con un corrector global 1D Cortical Ray Enclosure. `bone_rf_p2.joblib` (292,81 MB, stage `v2_p2`) es un Boundary-Shell Auto-Context Forest de 77 features, seguido de un refinador binario de superficie subcondral con dos variantes (V1 de 108 features; V2 de 156 features de rayos normal-superficie y gradientes, con ensembles `hgbt_all`/`et_all` y `hgbt_sub`/`et_sub`), combinadas como 0,35·V1 + 0,65·V2 para fémur y 0,50/0,50 para tibia.

En cartílago, `cartilage_rf_p1.joblib` (42,05 MB, stage `v6_p1`) es un 4-Class Compartment-Specialist Semantic Context Forest con 183 features: transforms de distancia firmados en espacio físico (`d_F`, `d_T`), perfiles de rayos normal-superficie (`s` en [-2,5, +4,0] mm), atlas 4D de coordenadas articulares (36x36x28x24), 18 landmarks anatómicos por hueso, autovalores del tensor de estructura y RSID. `cartilage_rf_p2.joblib` (1.212,65 MB, stage `v6_p2`) combina autocontexto con geometría de ambos huesos (`m_v5` con 481 features sobre RefBone V1, `m_v6` con 481 sobre RefBone V2, `m_v7` tibial con 429/597 features), clasificadores de frontera de etapa 3 en 4-fold out-of-fold (127-167 features) y un calibrador `StandardScaler + Ridge` ajustado solo con las predicciones out-of-fold de los 80 scans de entrenamiento (umbral base 0,508).

## Capacidades

- Segmentación 3D en resonancia magnética de rodilla con cuatro etiquetas: `0` fondo, `1` fémur, `2` cartílago femoral, `3` tibia y `4` cartílago tibial.
- Refinado específico de la superficie articular subcondral para mitigar el efecto de volumen parcial en cóndilos femorales y plateau tibial.
- Extracción de features en espacio físico (unidades en milímetros) con atlas probabilísticos 4D y landmarks anatómicos.
- Inferencia únicamente en CPU con `numpy`, `scipy` y `scikit-learn`.
- Clasificador binario de superficie (0 = no hueso, 1 = hueso) en la etapa Bone Pass 2.
- Calibración por scan mediante estadísticas de nivel de volumen y regresión Ridge.
- No dispone de generación de texto, tool calling, capacidades de agente, visión general fuera del dominio MRI ni modo de razonamiento.

## Casos de uso

- Segmentación automatizada en estudios de investigación de artrosis: el pipeline procesa volúmenes SKI10 completos en 45-90 segundos en CPU, lo que permite segmentar cohortes de decenas de estudios sin depender de GPUs.
- Extracción de biomarcadores de cartílago: las etiquetas 2 y 4 permiten calcular espesor y volumen de cartílago femoral y tibial, útiles para seguimiento longitudinal de degeneración.
- Integración en pipelines de preprocesado para modelos posteriores: la salida multiclase sirve como máscara de entrada para redes de registro, cuantificación de cartílago o sistemas de puntuación de artrosis.
- Control de calidad de anotaciones manuales: al comparar la máscara predicha con la anotación del radiólogo se detectan regiones mal etiquetadas en el subcondral.
- Despliegue en hospitales con hardware limitado: al no requerir GPU y consumir 4,0-5,5 GB de RAM pico, el modelo cabe en estaciones de trabajo convencionales o en contenedores de investigación.
- Reproducibilidad de estudios comparativos: la evaluación con partición 80/20 sin solapamiento y cero caché en disco facilita replicar experimentos sobre SKI10.
- Punto de partida para ajuste con datos propios: al ser árboles serializados y features interpretables, permite auditar la contribución de cada feature o reentrenar con el paquete `kneeseg`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona métrica `dice` y remite a `evaluation_report.json` y `EvalData_labels/` sobre la partición 80/20 de SKI10, pero los valores numéricos de Dice no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM: 0 GB, inferencia exclusivamente en CPU.
- RAM pico: aproximadamente 4,0-5,5 GB, con huella comprimida de checkpoints de unos 1,56 GB.
- GPU: no necesaria; el modelo no aprovecha CUDA.
- Cabe en cualquier equipo con 8 GB de RAM o más, incluido un portátil de gama media.
- CPU recomendada: 8 núcleos con `n_jobs=-1` para alcanzar los 45-90 segundos por volumen.
- Despliegue: paquete `kneeseg` (>= 0.2.4) instalable desde PyPI; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia estimada: 45-90 segundos por volumen completo de SKI10 en 8 núcleos; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Estructuras | Contexto / datos | Licencia | Inferencia |
|---|---|---|---|---|---|
| `wq2012/knee_3d_mri_segmentation_SKI10_subchondral_atlas` (este) | Bosques + boosting en cascada | 4 (fémur, cartílago femoral, tibia, cartílago tibial) | SKI10, split 80/20 | MIT | CPU, 45-90 s/volumen |
| `wq2012/knee_3d_mri_segmentation_SKI10` | Baseline v1 del mismo autor | No disponible en detalle | SKI10 | MIT (según colección) | CPU |
| `wq2012/knee_3d_mri_segmentation_OAI_downsampled_subchondral_atlas` | Bosques + boosting en cascada | 6 (según nombre del repo) | OAI downsampled | MIT (según colección) | CPU |
| `wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas` | Bosques + boosting en cascada | Cross-domain SKI10 + OAI | SKI10 + OAI | MIT (según colección) | CPU |

No se dispone de comparación cuantitativa entre hermanos ni frente a redes neuronales de segmentación de rodilla, porque los valores de Dice no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Especializado en los 4 etiquetas definidos sobre SKI10; no cubre meniscos, rótula ni ligamentos como clases de salida, aunque sí aparecen como contexto en features de cartílago.
- Entrenado con 80 casos: la generalización a otros equipos de resonancia, protocolos de adquisición o poblaciones distintas de SKI10 no está validada en la información disponible.
- El calibrador Ridge y los umbrales dependen de las estadísticas de nivel de scan de SKI10; en dominios nuevos puede ser necesario recalibrar.
- Alto coste por volumen en comparación con una CNN en GPU: 45-90 segundos en CPU, frente a tiempos inferiores por volumen en aceleradores.
- Requiere una versión concreta del paquete: `kneeseg >= 0.2.4`.
- La licencia MIT permite uso comercial sin restricciones del autor, pero el uso clínico en pacientes exige validación regulatoria adicional y no está cubierto por el modelo.
- Riesgo de error en bordes de volumen parcial y en patologías severas no representadas en el conjunto de entrenamiento; no se proporcionan métricas de incertidumbre calibradas.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no es posible verificar el rendimiento declarado sin ejecutar la evaluación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10_subchondral_atlas
- GitHub de `kneeseg`: https://github.com/wq2012/kneeseg
- Paquete en PyPI: https://pypi.org/project/kneeseg/
- Colección de segmentación de rodilla: https://huggingface.co/collections/wq2012/knee-mri-segmentation
- Modelo hermano OAI downsampled: https://huggingface.co/wq2012/knee_3d_mri_segmentation_OAI_downsampled_subchondral_atlas
- Modelo hermano cross-domain SKI10 + OAI: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas
- Modelo baseline SKI10: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10
- Modelo baseline OAI downsampled: https://huggingface.co/wq2012/knee_3d_mri_segmentation_OAI_downsampled
- Dataset SKI10 Grand Challenge: https://ski10.grand-challenge.org/
- Paper referenciado en tags (arXiv:1307.2965): https://arxiv.org/abs/1307.2965
