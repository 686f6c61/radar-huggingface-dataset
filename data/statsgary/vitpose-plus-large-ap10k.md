# StatsGary/vitpose-plus-large-ap10k

## Resumen

`vitpose-plus-large-ap10k` es un modelo de estimacion de pose animal (keypoint detection) publicado por StatsGary en el Hub de Hugging Face. Se trata de un ajuste fino de ViTPose++ Large (`usyd-community/vitpose-plus-large`) sobre el conjunto de datos AP-10K, que cubre 17 keypoints en 54 especies animales. El modelo funciona en modo top-down: recibe una caja delimitadora alrededor de un unico animal y devuelve las coordenadas de sus 17 puntos anatomicos. Con 434.405.649 parametros, un repositorio de 1,7 GB en safetensors y licencia CC BY 4.0, esta pensado como material didactico de la serie hug-and-tune (notebook 24) y no como un sistema de produccion listo para usar.

El punto mas relevante del modelo es la mejora medida frente a sus alternativas en la misma tarea: sobre las 1.272 fotos de test del split1 de AP-10K, alcanza un AP de 0,777 (IC 95 %: 0,761 a 0,792), frente al 0,014 del ViTPose++ Large original y al 0,018 del mejor modelo del Hub evaluado (ViTPose++ Base). Esa diferencia de mas de 0,76 puntos de AP se debe a que los ViTPose++ preentrenados en el Hub incluyen un experto para AP-10K (indice de dataset 3) que no esta afinado para esa tarea concreta.

El modelo se publica ahora como ejemplo practico de ajuste fino eficiente: el entrenamiento completo requirio 24 minutos en una NVIDIA L4 y 6 epocas sobre 8.233 animales de entrenamiento, con una validacion de 889 animales. La model card incluye un aviso explicito: los keypoints sobre una foto de animal no constituyen una evaluacion veterinaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViTPose++ (Vision Transformer con cabezal de estimacion de mapas de calor para keypoints) |
| Parametros totales | 434.405.649 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin procesamiento de texto) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; entrenado y evaluado en fp16) |
| Idiomas soportados | no disponible (modelo de vision sin componente de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Pipeline | keypoint-detection |
| Modelo base | usyd-community/vitpose-plus-large |
| Numero de keypoints | 17 |
| Number de especies | 54 |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ViTPose++: un transformer de vision que procesa el recorte del animal y produce mapas de calor para cada uno de los 17 keypoints. ViTPose++ incorpora expertos por dominio de datos; en esta publicacion el unico conjunto de pesos entrenado es el experto de AP-10K, que se invoca pasando `dataset_index=torch.tensor([3])` al modelo. El ajuste fino se aplico sobre los pesos del experto, no sobre el resto de expertos.

El entrenamiento se realizo sobre AP-10K con objetivos gaussianos (sigma = 2 pixeles de heatmap) y perdida MSE sobre los keypoints etiquetados. Se aplicaron aumentos de datos de flip aleatorio, rotaciones de hasta 30 grados y escalado de mas-menos 25 %. Se uso AdamW con tasa de aprendizaje de 2e-05 para el backbone y 0,0002 para el cabezal, planificador coseno, precision fp16, tamano de lote 32 y 6 epocas. La mejor epoca (la 6; 0 corresponde al modelo inicial) se selecciono por AP sobre 889 animales de validacion procedentes de fotos reservadas, sobre un total de 8.233 animales de entrenamiento. Una auditoria mediante hash perceptual no encontro ninguna foto de test con una foto de entrenamiento casi identica. El entrenamiento completo tardo 24 minutos en una NVIDIA L4.

## Capacidades

- Estimacion de pose animal top-down con 17 keypoints por animal, sobre un recorte definido por una caja delimitadora en formato COCO.
- Cobertura de 54 especies animales mediante el experto AP-10K (indice de dataset 3).
- Integracion nativa con la libreria `transformers` mediante `AutoImageProcessor` y `VitPoseForPoseEstimation`, con post-procesado incluido (`post_process_pose_estimation`).
- Salida de mapas de calor y keypoints con puntuaciones, compatible con la evaluacion OKS de COCO (`pycocotools`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, soporte de agentes ni capacidades multilingues.
- No se documenta modo thinking ni etiquetas think para este modelo.

## Casos de uso

- Etiquetado asistido de datasets de pose animal: el modelo sirve como punto de partida para preanotar keypoints sobre imagenes nuevas y reducir el trabajo manual de anotadores, dado su AP de 0,777 en el dominio AP-10K.
- Material didactico de ajuste fino: el repositorio se publica como tutorial de la serie hug-and-tune (notebook 24) y sirve para ensenar un pipeline completo de fine-tuning de ViTPose++ en 24 minutos sobre una GPU modesta.
- Investigacion en morfologia animal comparada: la salida de 17 keypoints por animal permite medir proporciones y angulos corporales en conjuntos de imagenes de 54 especies.
- Baseline de referencia en comparativas de modelos de pose animal: con IC 95 % publicados y protocolo reproducible, puede usarse como punto de comparacion frente a ViTPose++ Small/Base/Huge y `usyd-community/vitpose-plus-large`.
- Prototipado de aplicaciones de comportamiento animal en granjas o parques: combinado con un detector externo de cajas, el modelo puede seguir pose y postura de animales individuales en un flujo de vision por computador.
- Evaluacion de robustez de modelos de vision: las metricas PCK@0.1 por keypoint (con neck, left hip y right hip como keypoints mas dificiles) permiten estudiar fallos sistematicos en anatomias concretas.

## Benchmarks y rendimiento

Evaluacion sobre las fotos de test del split1 de AP-10K (1.272 animales), con cajas reales (sin detector), mismo recorte, mismo test de flip, misma decodificacion y puntuacion OKS con las sigmas de AP-10K. Los IC 95 % proceden de un bootstrap sobre fotos.

| Modelo | AP | IC 95 % | AP50 | AP75 | PCK@0.1 |
|---|---|---|---|---|---|
| ViTPose++ Small | 0,000 | 0,000 a 0,000 | 0,000 | 0,000 | 0,007 |
| Pose media en la caja (sin modelo) | 0,000 | 0,000 a 0,000 | 0,000 | 0,000 | 0,116 |
| ViTPose++ Large (punto de partida) | 0,014 | 0,011 a 0,018 | 0,077 | 0,000 | 0,297 |
| ViTPose++ Huge | 0,016 | 0,012 a 0,020 | 0,086 | 0,001 | 0,313 |
| ViTPose++ Base | 0,018 | 0,014 a 0,022 | 0,109 | 0,000 | 0,348 |
| **ViTPose++ Large afinado en AP-10K (este modelo)** | **0,777** | 0,761 a 0,792 | **0,968** | **0,864** | **0,951** |

Diferencias destacadas segun la model card:
- Frente al mejor modelo del Hub evaluado (ViTPose++ Base): +0,760 en AP (IC 95 %: +0,745 a +0,774).
- Frente a su punto de partida (ViTPose++ Large): +0,763 en AP (IC 95 %: +0,747 a +0,778).
- Keypoints mas dificiles para este modelo (PCK@0.1): neck, left hip, right hip.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 434,4 millones de parametros, la inferencia en fp16 se situa con holgura por debajo de las GPU de gama alta, aunque la model card no aporta cifras de VRAM ni de memoria pico.
- GPU recomendadas: NVIDIA L4, segun el entrenamiento documentado (24 minutos, fp16, lote 32). No se documentan otras GPU recomendadas.
- GPU de consumo: no hay datos publicados sobre ejecucion en GPU de consumo; el tamano de pesos (~1,7 GB en fp16) sugiere que puede caber en tarjetas consumer, pero no hay mediciones disponibles.
- Opciones de despliegue: `transformers` (flujo documentado con `AutoImageProcessor` + `VitPoseForPoseEstimation`). No se documentan vLLM, llama.cpp, Ollama ni TGI (son opciones para modelos de lenguaje, no aplicables directamente aqui).
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de entrenamiento (24 minutos en L4).

## Comparativa con modelos similares

| Modelo | Parametros | Keypoints / especies | AP en AP-10K split1 (cajas reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/vitpose-plus-large-ap10k | 434.405.649 | 17 / 54 | 0,777 | CC BY 4.0 | Hugging Face |
| ViTPose++ Large (`usyd-community/vitpose-plus-large`) | no disponible | experto AP-10K incluido | 0,014 | Apache 2.0 | Hugging Face |
| ViTPose++ Base | no disponible | experto AP-10K incluido | 0,018 | Apache 2.0 | Hugging Face |
| ViTPose++ Huge | no disponible | experto AP-10K incluido | 0,016 | Apache 2.0 | Hugging Face |
| ViTPose++ Small | no disponible | experto AP-10K incluido | 0,000 | Apache 2.0 | Hugging Face |

La diferencia principal no esta en el tamano del modelo sino en el ajuste fino: los ViTPose++ preentrenados disponibles en el Hub tienen los expertos sin afinar sobre AP-10K, lo que explica que un modelo Small rinda peor que una prediccion media y que el ajuste de 6 epocas eleve el AP de 0,014 a 0,777.

## Limitaciones y advertencias

- Aviso explicito del autor: los keypoints sobre una foto de animal no constituyen una evaluacion veterinaria.
- Modelo educativo: forma parte de una serie tutorial (hug-and-tune, notebook 24) y no esta orientado a produccion.
- Necesita cajas de entrada correctas: el protocolo es top-down y requiere una caja delimitadora por animal en formato COCO; los benchmarks se hicieron con cajas reales, sin detector.
- Rendimiento desigual por keypoint: neck, left hip y right hip son los puntos mas dificiles (PCK@0.1 dentro de una media global de 0,951).
- Cobertura limitada a las 54 especies de AP-10K y a la distribucion del conjunto de datos; no hay garantia fuera de ese dominio.
- El modelo Publicado tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por la comunidad.
- No se documentan sesgos especificos, riesgos de alucinacion (no es un modelo generativo), comportamiento multilingue ni requisitos de cuantizacion.
- Licencia CC BY 4.0: permite uso comercial con atribucion; la model card no anade restricciones diferentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StatsGary/vitpose-plus-large-ap10k
- Modelo base: https://huggingface.co/usyd-community/vitpose-plus-large
- Dataset AP-10K (via LibreYOLO): https://huggingface.co/datasets/LibreYOLO/ap10k-pose
- Serie de tutoriales hug-and-tune: https://github.com/StatsGary/hug-and-tune
- Paper de AP-10K (Yu et al., NeurIPS 2021 Datasets and Benchmarks): no disponible como URL en la informacion proporcionada
- Paper de ViTPose++ (Xu et al., 2022): no disponible como URL en la informacion proporcionada
