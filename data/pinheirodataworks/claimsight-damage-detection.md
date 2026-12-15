# PinheiroDataworks/claimsight-damage-detection

## Resumen

ClaimSight Damage Detection es un clasificador binario de imagenes basado en ResNet50 que determina si la fotografia de un vehiculo muestra danos visibles (`00-damage`) o un vehiculo intacto (`01-whole`). Lo desarrolla PinheiroDataworks como herramienta de apoyo a la decision para el triaje inicial de siniestros de seguros, no como un sistema autonomo de peritacion. El modelo se publica en Hugging Face con licencia MIT y un checkpoint de PyTorch de aproximadamente 0,1 GB.

El modelo resuelve un problema concreto: filtrar de forma automatica las fotos de vehiculos sin danos aparentes para que no consuman cola de revision manual, priorizando el recall de la clase `damage` para minimizar falsos negativos que podrian cerrar incorrectamente una reclamacion legitima. Se entrenó mediante transfer learning sobre un dataset de Kaggle de 2.300 imagenes etiquetadas a nivel de carpeta, sin mascaras ni bounding boxes.

Es relevante ahora porque demuestra un flujo de trabajo completo y reproducible (codigo, API, informes de evaluacion, Grad-CAM y comprobaciones de atajos de aprendizaje) para un caso de uso industrial acotado, con metricas honestas y un caveat explicito sobre la ausencia de split de test independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (transfer learning desde ImageNet) |
| Parametros totales | no disponible (ResNet50 estandar, ~25,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_resnet50.pt`) |

## Arquitectura y entrenamiento

El modelo es una ResNet50 preentrenada en ImageNet adaptada mediante transfer learning en dos fases: primero con el backbone congelado y una cabeza nueva, y despues afinando el ultimo bloque con una tasa de aprendizaje reducida. Se emplearon `ReduceLROnPlateau` y early stopping sobre la perdida de validacion. El entrenamiento se ejecuto con semilla fija (`torch.manual_seed(42)`), cuDNN determinista y `requirements.txt` fijado; se corrieron 8 epocas en la fase 1 y 15 en la fase 2, con una mejor perdida de validacion de 0,1499.

Los datos provienen del dataset Car Damage Detection de Kaggle (`anujms/car-damage-detection`): 2.300 imagenes con etiquetas binarias de carpeta, divididas en 1.840 de entrenamiento y 460 de validacion, equilibradas en cada split. No hay mascaras ni bounding boxes, por lo que la supervision es exclusivamente a nivel de imagen. El preprocesado (`preprocess()` en el repositorio) se comparte entre el entrenamiento y la inferencia.

## Capacidades

- Clasificacion binaria de imagenes de vehiculos: dano visible frente a vehiculo intacto.
- Salida de probabilidades por clase mediante softmax, lo que permite ajustar el umbral de decision.
- Punto de operacion con recall priorizado: a umbral 0,25 el recall de `damage` es 0,9870 con precision 0,9080.
- Explicabilidad mediante Grad-CAM sobre la ultima capa convolucional, como senal de localizacion debil (no segmentacion).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No realiza clasificacion de severidad ni identificacion de piezas danadas.

## Casos de uso

- Triaje inicial de fotos de siniestros: el modelo descarta imagenes de vehiculos intactos antes de que entren en la cola de revision manual, reduciendo la carga del equipo pericial. Es adecuado porque su punto de operacion a umbral 0,25 prioriza recall (0,9870) y evita cerrar reclamaciones legitimas.
- Filtrado previo en la app del asegurado: al subir una foto, el sistema puede avisar de que no se detecta dano y solicitar imagenes adicionales o mejores angulos antes de abrir el expediente.
- Enrutado de expedientes: las predicciones con probabilidad alta de `damage` se asignan a peritos especializados, mientras que las de baja probabilidad pasan a una cola de verificacion rapida.
- Control de calidad de siniestros ya cerrados: ejecucion por lotes sobre historicos para detectar casos archivados como intactos que podrian contener danos no revisados.
- Generacion de heatmaps de apoyo para el perito: la salida de Grad-CAM se muestra junto a la foto para orientar la inspeccion visual, siempre como senal indicativa.
- Integracion en pipelines de aseguradoras: el checkpoint PyTorch y el codigo del repositorio permiten desplegar un microservicio de inferencia con preprocesado compartido, sin dependencias de modelos generativos.
- Validacion de dominio antes de produccion: el modelo sirve como referencia para medir el domain shift entre el dataset de Kaggle y la distribucion real de fotos de una aseguradora.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion retenido (460 imagenes):

| Metrica | Valor | IC 95% |
|---|---|---|
| Accuracy (@ umbral 0,5) | 94,35% | [92,17%, 96,30%] |
| ROC-AUC (clase damage) | 0,9858 | [0,9751, 0,9935] |
| Recall damage (@ 0,5) | 95,65% | [92,69%, 98,21%] |
| Recall damage (@ 0,25) | 98,70% | [97,00%, 100,00%] |
| Precision damage (@ 0,5) | 93,22% | no disponible |
| Matriz de confusion @ 0,5 (TN/FP/FN/TP) | 214/16/10/220 | no disponible |

Comparativa con baselines sobre el mismo split:

| Modelo | Accuracy @0,5 | ROC-AUC [IC 95%] | Recall @0,5 | Recall @0,25 |
|---|---|---|---|---|
| ResNet50 (este checkpoint) | 94,35% | 0,9858 [0,9751, 0,9935] | 95,65% | 98,70% |
| EfficientNet-B0 | 88,70% | 0,9620 [0,9469, 0,9761] | 88,70% | 95,65% |
| HistGradientBoosting (HSV + HOG + Canny) | 84,57% | 0,9240 [0,8999, 0,9457] | 81,74% | 94,35% |
| Regresion logistica (HSV + HOG + Canny) | 82,17% | 0,9097 [0,8832, 0,9333] | 78,70% | 96,96% |

Diferencia emparejada de ROC-AUC, ResNet50 menos HistGradientBoosting: +0,0618 (IC 95% +0,0418 a +0,0843). Los intervalos se calcularon con bootstrap percentil de 2.000 remuestreos sobre las 460 imagenes de validacion, semilla 42. Caveat del autor: no existe split de test independiente y las CNN usaron la perdida de validacion para early stopping y seleccion de checkpoint, por lo que sus cifras son ligeramente optimistas frente a los baselines.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequenos (ResNet50 estandar con entrada de imagen); no se publican medidas concretas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el checkpoint se cargo en CPU en el ejemplo de uso, y el entrenamiento se realizo en CUDA.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con el codigo del repositorio (`src/model.py`, `src/preprocessing.py`, `src/dataset.py`); no se mencionan exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy @0,5 | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ResNet50 (ClaimSight) | ResNet50 estandar (~25,6 M) | Clasificacion binaria dano/intacto | 94,35% | 0,9858 | MIT | Checkpoint PyTorch en HF |
| EfficientNet-B0 (baseline del mismo estudio) | no disponible | Clasificacion binaria dano/intacto | 88,70% | 0,9620 | no disponible | no disponible como checkpoint publicado |
| HistGradientBoosting (HSV + HOG + Canny) | no disponible | Clasificacion binaria dano/intacto | 84,57% | 0,9240 | no disponible | no disponible como artefacto |
| Regresion logistica (HSV + HOG + Canny) | no disponible | Clasificacion binaria dano/intacto | 82,17% | 0,9097 | no disponible | no disponible como artefacto |

Los baselines se entrenaron sobre el mismo split y con el mismo preprocesado; solo el checkpoint ResNet50 esta publicado. No se dispone de comparacion con otros modelos publicos de deteccion de danos en vehiculos.

## Limitaciones y advertencias

- Salida binaria unicamente: no clasifica severidad ni piezas danadas.
- Grad-CAM es localizacion debil, no segmentacion; no hay ground truth de mascaras ni metricas IoU/Dice.
- Dataset pequeno (2.300 imagenes, una sola fuente): riesgo real de domain shift frente a la distribucion de fotos de una aseguradora (marcas, angulos, iluminacion, camaras de movil).
- Falsos positivos observados en fotos de concesionario con iluminacion de estudio y superficies reflectantes.
- No hay split de test independiente: las metricas proceden del split de validacion usado tambien para early stopping, por lo que son ligeramente optimistas.
- No validado como estimador de coste de reparacion; es solo una senal de triaje.
- Requiere revision humana en todos los flujos de despliegue; no es un sistema de adjudicacion final.
- Licencia MIT: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- No se han documentado sesgos especificos por marca, color o tipo de vehiculo.

## Enlaces

- Hugging Face: https://huggingface.co/PinheiroDataworks/claimsight-damage-detection
- Repositorio del proyecto: https://github.com/pinheiro-dataworks/claim-sight
- Informes de metodologia: https://github.com/pinheiro-dataworks/claim-sight/tree/main/reports
- Issues y limitaciones rastreadas: https://github.com/pinheiro-dataworks/claim-sight/issues
- Dataset de entrenamiento: https://www.kaggle.com/datasets/anujms/car-damage-detection
