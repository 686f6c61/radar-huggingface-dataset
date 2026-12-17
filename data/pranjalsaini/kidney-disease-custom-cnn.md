# pranjalsaini/kidney-disease-custom-cnn

## Resumen

`pranjalsaini/kidney-disease-custom-cnn` es un clasificador binario de imagenes de tomografia computarizada (CT) para la deteccion de calculos renales (Stone frente a Non-Stone), desarrollado por Pranjal Saini y publicado en Hugging Face bajo licencia MIT. Se trata de una red neuronal convolucional (CNN) propia entrenada desde cero en PyTorch, con una entrada fija de 224 x 224 x 3 pixeles RGB y una salida de dos clases.

El modelo forma parte del proyecto de investigacion Kidney-Disease-Classification-Research y se ha entrenado sobre el dataset `kidney_stone_classification_480`, compuesto por 480 imagenes de CT. Su relevancia es limitada desde el punto de vista de rendimiento: las metricas publicadas en el conjunto de test son bajas (accuracy 0,583, F1 0,464), lo que lo convierte en un ejemplo docente de pipeline de vision por computador aplicado a imagen medica mas que en una herramienta lista para produccion clinica.

No es un modelo de lenguaje ni un modelo fundacional: no procesa texto, no tiene ventana de contexto y no soporta tool calling. Su unico proposito es la inferencia sobre imagenes medicas preprocesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN personalizada entrenada desde cero (custom CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en `.pth` de PyTorch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (state_dict de PyTorch) |

Otros datos tecnicos declarados en la model card:

| Parametro | Valor |
|---|---|
| Entrada | Imagen RGB de 224 x 224 x 3 |
| Salida | 2 clases: `Non-Stone` (indice 0), `Stone` (indice 1) |
| Framework | PyTorch |
| Epocas de entrenamiento | 6 |
| Dataset | `kidney_stone_classification_480` (480 imagenes de CT) |
| Tamano del repositorio | 0,4 GB |
| Normalizacion de entrada | media [0.485, 0.456, 0.406], desviacion [0.229, 0.224, 0.225] |
| Mejor epoca de validacion | epoca 4 (val_acc 0,4896, val_loss 0,6941) |

## Arquitectura y entrenamiento

La arquitectura es una CNN personalizada desarrollada desde cero (no se especifica el numero de capas, canales ni bloques convolucionales). El modelo se entrena con PyTorch durante 6 epocas sobre el dataset `kidney_stone_classification_480`, que contiene 480 imagenes de CT. Las etiquetas de los tags incluyen `transfer-learning`, aunque la model card describe explicitamente la arquitectura como "Custom CNN (scratch)"; no se detalla si se empleo algun backbone preentrenado ni que tecnica de transferencia se aplico.

No se documenta el numero de tokens ni el regimen de datos (no aplica, es vision), ni el uso de tecnicas como data augmentation, regularizacion, learning rate schedule o funciones de perdida mas alla de la perdida de clasificacion estandar. El historial de entrenamiento por epoca se publica en `training_history.json` y `training_history.png`, y la matriz de confusion en `confusion_matrix.png`. La mejor epoca de validacion fue la 4, con val_acc 0,4896 y val_loss 0,6941, lo que sugiere un modelo que no llega a converger a un rendimiento util.

## Capacidades

- Clasificacion binaria de imagenes de CT renal en dos clases: `Stone` y `Non-Stone`.
- Inferencia sobre imagenes RGB redimensionadas a 224 x 224 con normalizacion ImageNet estandar.
- Salida de probabilidades mediante `torch.softmax` sobre dos logits, lo que permite obtener una confianza por clase.
- Ejecucion en CPU o GPU con PyTorch estandar (carga de `state_dict` mediante `torch.hub.load_state_dict_from_url`).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No soporta tool calling, function calling ni agentes.
- No dispone de modo de razonamiento (thinking mode), vision multimodal, audio ni video.
- No se documenta segmentacion, deteccion de localizacion ni clasificacion del tipo de calculo o gravedad.

## Casos de uso

- Docencia y prototipado de pipelines de clasificacion de imagen medica: el modelo sirve como ejemplo completo y reproducible (pesos, metricas, matriz de confusion, historial de entrenamiento) para ensenar el ciclo de vida de un clasificador CNN en PyTorch.
- Pruebas de integracion de extremo a extremo en un proyecto de investigacion: al estar integrado en el repositorio Kidney-Disease-Classification-Research, permite validar el pipeline de carga de datos, preprocesado, inferencia y evaluacion antes de sustituir el modelo por uno mejor entrenado.
- Generacion de lineas base (baseline) para comparar futuros modelos: sus metricas publicadas (accuracy 0,583, F1 0,464) sirven como referencia minima frente a la que medir mejoras con arquitecturas preentrenadas o mas datos.
- Filtrado preliminar de imagenes en un entorno de investigacion no clinico: puede usarse para separar de forma aproximada imagenes con indicios de calculo en conjuntos de datos de CT, siempre con revision humana posterior.
- Demostracion de despliegue de modelos PyTorch en Hugging Face: el repositorio incluye pesos, JSON de metricas y graficos, lo que facilita montar una demo de inferencia con `torch.hub` y `torchvision.transforms`.
- Evaluacion de tecnicas de preprocesado de imagen medica: al fijar una entrada concreta (224 x 224, normalizacion ImageNet), permite comparar el efecto de distintas estrategias de aumento de datos o normalizacion sobre un mismo conjunto de 480 imagenes.
- Analisis de errores y calibracion: la matriz de confusion publicada (54 verdaderos negativos, 2 falsos positivos, 38 falsos negativos, 2 verdaderos positivos) permite estudiar el sesgo hacia la clase mayoritaria `Non-Stone` y disenar estrategias de reequilibrado.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (conjunto de test):

| Metrica | Valor |
|---|---|
| Accuracy | 0,5833 |
| Loss | 0,6913 |
| Precision | 0,5507 |
| Recall | 0,5833 |
| F1-score | 0,4636 |

Matriz de confusion (test):

| | Predicho Non-Stone | Predicho Stone |
|---|---|---|
| Real Non-Stone | 54 | 2 |
| Real Stone | 38 | 2 |

Mejor epoca de validacion: epoca 4, con val_acc 0,4896 y val_loss 0,6941.

El bloque `model-index` del autor declara `results: []`, es decir, no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no aplican a un clasificador de imagen. Los datos anteriores son las unicas metricas disponibles y provienen exclusivamente de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser una CNN pequena con entrada 224 x 224 y pesos en `.pth` de un repositorio de 0,4 GB (que incluye graficos y JSON, no solo pesos), el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requieren A100, H100 ni RTX 4090. Una RTX 3060 o superior ofrece margen de sobra.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 3050, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (carga de `state_dict` con `torch.hub.load_state_dict_from_url`), TorchScript o exportacion a ONNX si se desea; no se publican versiones para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible; no se publican mediciones. Por el tamano de la red y la resolucion de entrada, la inferencia por imagen es del orden de milisegundos en GPU y decenas de milisegundos en CPU, pero es una estimacion no verificada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor frente a otros clasificadores de calculos renales. Como referencia cualitativa de la categoria (clasificacion de imagen medica con CNN), se pueden citar alternativas genericas, aunque no se han evaluado sobre el mismo dataset:

| Modelo | Tipo | Parametros | Contexto | Rendimiento en este dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pranjalsaini/kidney-disease-custom-cnn | CNN custom desde cero | no disponible | no aplica | accuracy 0,583; F1 0,464 (test) | MIT | Hugging Face |
| ResNet-50 preentrenado en ImageNet (fine-tuning) | CNN con transfer learning | ~25,6 M | no aplica | no disponible en este dataset | BSD-3 / MIT segun implementacion | torchvision |
| EfficientNet-B0 preentrenado (fine-tuning) | CNN con transfer learning | ~5,3 M | no aplica | no disponible en este dataset | Apache 2.0 | torchvision / timm |
| ViT-B/16 preentrenado (fine-tuning) | Transformer de vision | ~86 M | no aplica | no disponible en este dataset | Apache 2.0 | timm / Hugging Face |

La comparativa cuantitativa con estos modelos requeriria reentrenarlos sobre `kidney_stone_classification_480`, dato que no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un unico dataset de 480 imagenes de CT; los resultados pueden no generalizar a otros hospitales, escaneres o protocolos de adquisicion.
- Clasificacion binaria unicamente (Stone frente a Non-Stone); no identifica tipo de calculo, tamano, localizacion ni gravedad.
- No es un dispositivo medico y no esta destinado a diagnostico clinico; cualquier uso en contexto sanitario requiere validacion regulatoria y supervision profesional.
- Rendimiento bajo en el conjunto de test: accuracy 0,583 y F1 0,464, con solo 2 verdaderos positivos de 40 casos de calculo reales (38 falsos negativos). El modelo tiene una fuerte tendencia a predecir la clase mayoritaria `Non-Stone`.
- Precision de 0,551 y recall de 0,583 indican que, incluso cuando predice `Stone`, acierta poco mas de la mitad de las veces.
- Entrenado solo 6 epocas, con mejor validacion en la epoca 4 (val_acc 0,4896), lo que sugiere infraentrenamiento o falta de datos.
- No se documenta la arquitectura exacta ni el numero de parametros, lo que dificulta reproducir el modelo a partir del `state_dict`.
- La model card menciona `transfer-learning` en los tags pero describe la arquitectura como entrenada desde cero; la informacion es contradictoria.
- La URL de descarga de pesos en el ejemplo de uso (`kidney-disease-custom_cnn`, con guion bajo) no coincide exactamente con el ID del repositorio (`kidney-disease-custom-cnn`, con guion), lo que puede provocar errores al cargar el modelo.
- Licencia MIT: permite uso comercial y modificacion, pero al no ser un dispositivo medico no exime de las obligaciones regulatorias aplicables a software sanitario.
- Riesgo de sobreajuste y de sesgo hacia la clase mayoritaria; no se publican metricas por clase desagregadas en la model card (aunque se indica que estan en `evaluation_metrics.json`).
- No se publican datos de calibracion de probabilidades ni curvas ROC/PR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranjalsaini/kidney-disease-custom-cnn
- Repositorio del proyecto: https://github.com/avan-codes/Kidney-Disease-Classification-Research
- Dataset referenciado: `kidney_stone_classification_480` (no se proporciona URL directa en la informacion disponible)
- Pesos del modelo (segun la model card): https://huggingface.co/pranjalsaini/kidney-disease-custom_cnn/resolve/main/model.pth
