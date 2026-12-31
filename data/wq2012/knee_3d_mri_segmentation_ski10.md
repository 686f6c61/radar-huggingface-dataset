# wq2012/knee_3d_mri_segmentation_SKI10

## Resumen

`wq2012/knee_3d_mri_segmentation_SKI10` es un repositorio de modelos de segmentación de hueso y cartílago de rodilla sobre resonancia magnética 3D, entrenados sobre el conjunto de datos SKI10 (Grand Challenge) y empaquetados para la librería Python `kneeseg`. Lo publica el usuario `wq2012` (Quan Wang, autor del paquete y del artículo original de MICCAI 2013 sobre "Semantic Context Forests"), y no es una red neuronal profunda: la arquitectura es un **Random Forest denso con auto-contexto** en dos pasadas por estructura, serializado con `joblib`.

El modelo resuelve la tarea clínica de delimitar cuatro estructuras —fémur, tibia, cartílago femoral y cartílago tibial— en volúmenes de MRI de rodilla, un problema clásico de imagen médica donde la precisión en cartílago es el cuello de botella. La versión publicada aquí es la línea base v1, entrenada con las 100 imágenes de `SKI10/TrainingData`, y el propio autor la marca como superada por su variante `subchondral_atlas`, de mayor precisión y checkpoints 3,6 veces más pequeños.

Su relevancia es doble: por un lado sirve como referencia reproducible y de bajo coste computacional frente a enfoques 3D U-Net; por otro, documenta de forma explícita la métrica Dice sobre el split estricto 80/20 sin solapamiento, lo que permite comparar rigorosamente ambos paradigmas. El repositorio ocupa 11,4 GB, sin descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest denso con auto-contexto (2 pasadas para hueso, 2 pasadas para cartilago); no es un transformer ni una CNN |
| Parametros totales | No disponible (no aplica: son bosques de arboles de decision, no una red parametrizada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada 3D de MRI de rodilla, volumen completo del estudio |
| Tipos de cuantizacion | No disponible; los artefactos son bosques serializados con `joblib` y no admiten cuantizacion de pesos |
| Idiomas soportados | No aplica (modelo de imagen medica; las etiquetas y la interfaz estan en ingles) |
| Licencia | MIT |
| Formato de pesos | `joblib` serializado: `bone_rf_p1.joblib` (3,70 GB), `bone_rf_p2.joblib` (734,22 MB), `cartilage_rf_p1.joblib` (923,73 MB), `cartilage_rf_p2.joblib` (305,17 MB); salidas en `TestData_labels/` |
| Tamano del repositorio | 11,4 GB |
| Libreria | `kneeseg` (PyPI) |
| Biblioteca de inferencia recomendada | `kneeseg` (clases `BoneClassifier` y `CartilageClassifier`) |
| Metricas declaradas | Dice / DSC |

## Arquitectura y entrenamiento

El pipeline es un clasificador de vóxeles en cascada basado en bosques aleatorios con auto-contexto. Para hueso se ejecuta una primera pasada que asigna probabilidades por vóxel (`bone_rf_p1.joblib`) y una segunda pasada de refinamiento que usa como características adicionales el mapa de probabilidad predicho en la primera pasada (`bone_rf_p2.joblib`). Para cartílago el esquema es análogo, pero la primera pasada es un **Semantic Context Forest**, es decir, un bosque que además de intensidades usa contexto semántico derivado de las etiquetas de hueso ya segmentadas, tal y como se describe en el artículo de MICCAI 2013. La segunda pasada de cartílago aplica el mismo mecanismo de auto-contexto.

Los datos de entrenamiento son las **100 imágenes de `SKI10/TrainingData`**. Conviene señalar que en esta versión v1 el subconjunto de 20 casos usado para evaluación está incluido dentro de los 100 de entrenamiento, de modo que las cifras "100-train in-sample" están infladas por solapamiento. El autor publica aparte las métricas del split estricto de 80 entrenamiento / 20 evaluación sin solapamiento (`ski10_full_split.json`). No se indica uso de RLHF, DPO ni técnicas de ajuste por preferencias; no aplican en este paradigma. Tampoco se detallan tamaño de vóxel, resolución nativa ni el número de árboles por bosque en la información disponible.

Los artefactos de `TestData_labels/` contienen las etiquetas predichas por estos modelos para los 50 casos oficiales de `SKI10/TestData`, lo que permite reproducir resultados de envío a la competición sin reejecutar la inferencia.

## Capacidades

- Segmentación 3D por vóxeles de cuatro estructuras: fémur, tibia, cartílago femoral y cartílago tibial, en MRI de rodilla de la distribución SKI10.
- Clasificación por vóxel con probabilidades utilizables como mapas de confianza (útil para umbralizado y posprocesado).
- Refinamiento iterativo mediante auto-contexto en dos pasadas por estructura.
- Generación de etiquetas de envío para los 50 casos oficiales de `SKI10/TestData`.
- No dispone de generación de texto, razonamiento simbólico, tool calling, function calling ni capacidades de agentes.
- No dispone de capacidades multilingües ni de procesamiento de lenguaje.
- No admite vision-language, audio ni modos "thinking"; su única modalidad es imagen médica 3D.

## Casos de uso

- Segmentación reproductible de referencia en investigación: el modelo sirve como línea base cuantitativa (0,9046 DSC en fémur, 0,6411 en cartílago tibial sobre split 80/20) contra la que medir arquitecturas 3D U-Net o transformer para documentar ganancias reales.
- Prototipado clínico de bajo coste: al ser un Random Forest serializado en `joblib`, permite levantar un servicio de segmentación sin GPU y validar flujos de lectura de estudios antes de invertir en inferencia acelerada.
- Docencia y formación en imagen médica: el auto-contexto por pasadas es fácil de explicar y de instrumentar, por lo que resulta adecuado para enseñar segmentación por clasificación de vóxeles frente a redes profundas.
- Medición de espesor de cartílago y volumen óseo: las etiquetas multiclase permiten calcular volúmenes y grosores medios en cohortes SKI10, un paso previo al cálculo de biomarcadores de artrosis.
- Control de calidad de datos de entrada: comparar la segmentación predicha con anotaciones manuales o con salidas de un segundo modelo para detectar estudios con artefactos o protocolos fuera de distribución.
- Generación masiva de etiquetas de preentrenamiento: los resultados sobre los 50 casos de `TestData` ya están precalculados y pueden servir como pseudoetiquetas para entrenar o preentrenar modelos convolucionales con menor coste de anotación.
- Integración en pipelines de I+D: la API `kneeseg` (`BoneClassifier`, `CartilageClassifier`) se integra en scripts Python y notebooks de análisis aunque no dispone de servicio HTTP nativo ni de soporte de batching gestionado.

## Benchmarks y rendimiento

Métricas Dice (DSC) por estructura, tal y como las publica el autor en la model card:

| Estructura | Split estricto 80/20 (20 casos no vistos) | Subconjunto 100-train (20 casos con solapamiento train/eval) |
|---|---|---|
| Fémur | 0,9046 ± 0,0361 | 0,9155 ± 0,0303 |
| Tibia | 0,9292 ± 0,0260 | 0,9383 ± 0,0194 |
| Cartílago femoral | 0,6767 ± 0,0481 | 0,7095 ± 0,0478 |
| Cartílago tibial | 0,6411 ± 0,0540 | 0,6799 ± 0,0429 |

Comparación interna con la versión recomendada `subchondral_atlas` (mismo dataset, arquitectura más reciente):

| Modelo | Fémur | Tibia | Cartílago femoral | Cartílago tibial | Checkpoint |
|---|---|---|---|---|---|
| Esta versión (v1, baseline) | 0,9046 | 0,9292 | 0,6767 | 0,6411 | 5,67 GB |
| `knee_3d_mri_segmentation_SKI10_subchondral_atlas` | 0,9689 | 0,9742 | 0,8026 | 0,8001 | 1,56 GB |

No se dispone de resultados de benchmarks frente a terceros (3D U-Net, nnU-Net u otras propuestas SKI10) en la información proporcionada.

## Requisitos de hardware

- VRAM/VBRAM: el modelo no es una red neuronal, por lo que no requiere VRAM de GPU; el cuello de botella es la RAM del sistema y el coste de carga de los bosques. Los cuatro artefactos suman aproximadamente 5,67 GB en disco (3,70 GB + 734,22 MB + 923,73 MB + 305,17 MB), por lo que se recomienda al menos 16 GB de RAM para cargar la pasada 1 de hueso junto con los datos del volumen.
- GPU recomendadas: no se requiere ninguna GPU. Nótese que los archivos son 3,6 veces mayores que los de `subchondral_atlas` (1,56 GB), lo que penaliza la huella de memoria.
- GPU de consumo: irrelevante para la inferencia; cualquier equipo sirve si tiene RAM suficiente. No cabe plantear "cabe en RTX 4090" porque no hay cómputo en GPU implicado.
- Opciones de despliegue: `pip install kneeseg` y carga con `BoneClassifier().load("bone_rf_p1.joblib")` y `CartilageClassifier()`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que son específicos de modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Se conocen los tamaños de los artefactos y que la inferencia se ejecuta sobre CPU, pero no hay cifras de tiempo por volumen.

## Comparativa con modelos similares

| Modelo | Arquitectura | Estructuras | Fémur DSC | Cartílago tibial DSC | Tamano de checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `wq2012/knee_3d_mri_segmentation_SKI10` (esta ficha) | Random Forest con auto-contexto | 4 | 0,9046 | 0,6411 | 5,67 GB | MIT | Hugging Face + PyPI `kneeseg` |
| `wq2012/knee_3d_mri_segmentation_SKI10_subchondral_atlas` | No detallada en la información disponible | 4 | 0,9689 | 0,8001 | 1,56 GB | MIT (según el uso del sufijo y la colección del autor) | Hugging Face |
| `wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas` | No detallada | 4 (SKI10) / 6 (OAI) | No disponible | No disponible | No disponible | MIT (según la colección del autor) | Hugging Face |
| `wq2012/knee_3d_mri_segmentation_OAI_downsampled` | Random Forest con auto-contexto (línea base v1) | 6 | No disponible | No disponible | No disponible | MIT (según la colección del autor) | Hugging Face |

Las diferencias clave frente a `subchondral_atlas` son de 6,4 puntos de Dice en fémur y de hasta 16 puntos en cartílago tibial, con un checkpoint 3,6 veces más ligero. Frente a los modelos de la colección OAI, la diferencia principal es el dominio de datos (OAI frente a SKI10) y el número de estructuras anotadas.

## Limitaciones y advertencias

- **Sesgo de evaluación por solapamiento**: las métricas "100-train in-sample" incluyen en el entrenamiento los 20 casos de evaluación; solo las cifras del split 80/20 son una estimación honesta. No debe citarse la columna in-sample como rendimiento en producción.
- **Dominio restringido**: entrenado exclusivamente con SKI10; no hay garantía de generalización a otros protocolos, secuencias, bobinas, teslas o resoluciones de MRI, ni a poblaciones con anatomía atípica o posoperatorio.
- **Rendimiento débil en cartílago**: con 0,64–0,68 DSC en cartílago tibial, la frontera entre cartílago y hueso subcondral es poco fiable, lo que limita su uso en medición de espesor o en diagnóstico asistido.
- **Alucinación en segmentación**: como clasificador por vóxel, puede producir etiquetas espacialmente incoherentes (islas, huecos) si no se aplica posprocesado morfológico o conectividad.
- **Licencia MIT**: permite uso comercial y modificación con atribución y aviso de copyright; no impone restricciones clínicas, pero la falta de marca CE/FDA y de validación clínica hace que **no deba usarse en diagnóstico sin validación regulatoria y supervisión médica**.
- **Versión obsoleta**: el propio autor recomienda `knee_3d_mri_segmentation_SKI10_subchondral_atlas` (o la versión unificada SKI10+OAI) por precisión y menor tamaño.
- **Atribución al autor del bosque**: el modelo requiere `kneeseg` como librería de inferencia; no se documenta la reproducibilidad bit a bit del entrenamiento.
- **Sin soporte de texto, agentes ni tool calling**: no puede integrarse en flujos conversacionales ni de razonamiento; su interfaz es exclusivamente numérica sobre volúmenes.
- **Idiomas**: no aplica, pero conviene advertir que la salida no es texto ni interpretable, por lo que no hay traducción ni explicación en lenguaje natural de las predicciones.
- **Tamaño**: 11,4 GB en el repositorio y 5,67 GB de checkpoints, elevado para despliegues con RAM limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10
- Versión recomendada (SKI10, subchondral atlas): https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10_subchondral_atlas
- Versión unificada SKI10 + OAI: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas
- Versión OAI downsampled (subchondral atlas): https://huggingface.co/wq2012/knee_3d_mri_segmentation_OAI_downsampled_subchondral_atlas
- Versión OAI downsampled (baseline v1): https://huggingface.co/wq2012/knee_3d_mri_segmentation_OAI_downsampled
- Colección completa: https://huggingface.co/collections/wq2012/knee-mri-segmentation
- Repositorio GitHub: https://github.com/wq2012/kneeseg
- Paquete PyPI: https://pypi.org/project/kneeseg/
- Dataset SKI10 (Grand Challenge): https://ski10.grand-challenge.org/
- Artículo (arXiv:1307.2965), MICCAI 2013 Workshop on Medical Computer Vision: https://arxiv.org/abs/1307.2965
- Tesis doctoral del autor (Rensselaer Polytechnic Institute, 2014): citada en la model card; enlace no disponible.
