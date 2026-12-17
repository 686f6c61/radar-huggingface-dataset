# pranjalsaini/kidney-disease-resnet50

## Resumen

El modelo `pranjalsaini/kidney-disease-resnet50` es un clasificador binario de imagenes de tomografia computarizada (TC) renal desarrollado por Pranjal Saini. Distingue entre dos clases: presencia de calculo renal ("Stone") y ausencia ("Non-Stone"). Se basa en una arquitectura ResNet50 preentrenada en ImageNet y ajustada mediante transfer learning en PyTorch sobre el dataset `kidney_stone_classification_480`, compuesto por 480 imagenes de TC.

El modelo recibe imagenes RGB de 224x224 pixeles y devuelve una prediccion entre dos clases. Fue entrenado durante 20 epocas, alcanzando su mejor resultado de validacion en la epoca 7 (val_acc 0,71875). En el conjunto de test obtiene una accuracy de 0,7396 y un F1-score de 0,7342. Es relevante como ejemplo de pipeline de clasificacion medica con transfer learning, aunque su rendimiento y el tamano reducido del dataset limitan su uso fuera de entornos de investigacion.

El repositorio ocupa 0,2 GB e incluye los pesos en formato `.pth` (state_dict de PyTorch), metricas de evaluacion, historial de entrenamiento y graficas de confusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (transfer learning con pesos ImageNet) |
| Parametros totales | no disponible (ResNet50 estandar: aproximadamente 25,6 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224x3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta del repositorio; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch state_dict) |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional ResNet50 con pesos preentrenados en ImageNet, adaptada mediante transfer learning a una tarea de clasificacion binaria. La capa final se sustituye por una cabeza de dos clases (`Non-Stone`: 0, `Stone`: 1). El framework utilizado es PyTorch y la entrada esperada es una imagen RGB de 224x224 pixeles normalizada con la media y desviacion estandar de ImageNet.

El entrenamiento se realizo durante 20 epocas sobre el dataset `kidney_stone_classification_480`. El mejor punto de validacion se registro en la epoca 7, con una accuracy de validacion de 0,71875 y una perdida de 0,5801. No se dispone de informacion sobre tecnicas de aumento de datos, optimizador, tasa de aprendizaje ni composicion detallada del dataset mas alla del numero total de imagenes (480).

## Capacidades

- Clasificacion binaria de imagenes de TC renal en dos clases: "Stone" y "Non-Stone".
- Procesamiento de imagenes RGB de 224x224 pixeles.
- Inferencia con PyTorch mediante carga del `state_dict` desde el repositorio.
- Salida de probabilidades por clase mediante softmax.
- Integracion en pipelines de prediccion del proyecto asociado (Kidney-Disease-Classification-Research).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.
- No procesa audio ni video.

## Casos de uso

- Prototipado de clasificacion de calculos renales en investigacion: el modelo permite obtener una linea base rapida para experimentos academicos sobre deteccion de calculos en imagenes de TC, cargando los pesos en PyTorch y aplicando el pipeline de transformacion incluido en la model card.
- Evaluacion comparativa de tecnicas de transfer learning: sirve como referencia para comparar el rendimiento de ResNet50 frente a otras arquitecturas (EfficientNet, ViT) en tareas de clasificacion medica con datasets pequenos.
- Integracion en pipelines de investigacion sobre imagenes medicas: el modelo forma parte del proyecto Kidney-Disease-Classification-Research y puede insertarse en flujos de preprocesamiento y evaluacion existentes.
- Generacion de conjuntos de datos etiquetados de forma asistida: con una precision de 0,7787 y un recall de 0,7396, puede utilizarse como etiquetador preliminar para triaje de imagenes en estudios retrospectivos, siempre con revision humana posterior.
- Docencia y formacion en vision por computador aplicada a salud: el repositorio incluye metricas, historial de entrenamiento y graficas de confusion, lo que facilita su uso como ejemplo didactico de un pipeline completo de clasificacion medica.
- Validacion de infraestructura de despliegue de modelos de vision: al ser un modelo pequeno (0,2 GB), permite probar flujos de carga de pesos, inferencia y monitorizacion en entornos de desarrollo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de test:

| Metrica | Valor |
|---|---|
| Accuracy | 0,7396 |
| Loss | 0,4886 |
| Precision | 0,7787 |
| Recall | 0,7396 |
| F1-score | 0,7342 |

Matriz de confusion (conjunto de test):

| | Predicho Non-Stone | Predicho Stone |
|---|---|---|
| **Real Non-Stone** | 30 | 21 |
| **Real Stone** | 4 | 41 |

Mejor epoca de validacion: epoca 7, con val_acc de 0,71875 y val_loss de 0,5801. El desglose por clase esta disponible en `evaluation_metrics.json` dentro del repositorio. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP32 para ResNet50 con entrada de 224x224; menos de 1 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; adecuada para RTX 3060, RTX 4090, A100 o H100, aunque el modelo es lo suficientemente pequeno para ejecutarse en GPU de gama baja.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (carga de `state_dict`), TorchScript, ONNX Runtime tras exportacion, o como servicio dentro de un pipeline Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pranjalsaini/kidney-disease-resnet50 | ResNet50 (transfer learning) | no disponible (ResNet50 estandar: aprox. 25,6 M) | Imagen 224x224x3 | Accuracy 0,7396 en test | MIT | Hugging Face |
| ResNet50 preentrenado en ImageNet (torchvision) | ResNet50 | aprox. 25,6 M | Imagen 224x224x3 | No especifico para calculos renales | BSD-3-Clause | torchvision |
| EfficientNet-B0 (referencia general) | EfficientNet | aprox. 5,3 M | Imagen 224x224x3 | No especifico para calculos renales | Apache 2.0 | torchvision / timm |

No se dispone de datos publicados de otros clasificadores especificos de calculos renales en la informacion proporcionada para establecer una comparativa directa de rendimiento.

## Limitaciones y advertencias

- Entrenado sobre un unico dataset de 480 imagenes de TC; los resultados pueden no generalizar a otros hospitales, escaneres o protocolos de adquisicion.
- Clasificacion binaria unicamente (Stone vs Non-Stone); no identifica tipo de calculo, tamano ni gravedad.
- No es un dispositivo medico y no esta destinado a diagnostico clinico.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: la matriz de confusion muestra 21 falsos positivos y 4 falsos negativos en el conjunto de test.
- Accuracy moderada (0,7396); insuficiente para uso clinico sin validacion adicional y supervision profesional.
- Sesgos potenciales derivados de la composicion del dataset de entrenamiento, no documentada en detalle.
- Licencia MIT: permite uso comercial, pero el autor declara explicitamente que no es un dispositivo medico.
- Sin soporte para texto, audio ni otras modalidades; limitado exclusivamente a clasificacion de imagenes.
- No se documentan tecnicas de calibracion de probabilidades ni evaluacion de incertidumbre.

## Enlaces

- Hugging Face: https://huggingface.co/pranjalsaini/kidney-disease-resnet50
- Repositorio del proyecto: https://github.com/avan-codes/Kidney-Disease-Classification-Research
- Pesos del modelo: https://huggingface.co/pranjalsaini/kidney-disease-resnet50/resolve/main/model.pth
