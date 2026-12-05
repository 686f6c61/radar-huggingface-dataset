# pranjalsaini/kidney-disease-googlenet

## Resumen

El modelo `pranjalsaini/kidney-disease-googlenet` es un clasificador binario de imagenes de tomografia computarizada (TC) para la deteccion de calculos renales (litiasis). Lo desarrolla Pranjal Saini y se publica bajo licencia MIT en Hugging Face. No es un modelo de lenguaje: es un modelo de vision por computador entrenado mediante aprendizaje por transferencia sobre GoogLeNet (Inception-v1) con pesos preentrenados en ImageNet.

El modelo resuelve una tarea acotada: dada una imagen de TC de 224 x 224 x 3 canales en formato RGB, predice una de dos clases, `Non-Stone` (indice 0) o `Stone` (indice 1). Se entrenó durante 14 epocas sobre el dataset `kidney_stone_classification_480`, que contiene 480 imagenes de TC. El repositorio tiene un tamano practicamente nulo (0.0 GB segun Hugging Face), lo que sugiere que los pesos no estan efectivamente alojados o que el peso del fichero es muy reducido.

Su relevancia es limitada y experimental: se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado y con metricas de validacion modestas (mejor `val_acc` de 0.6875 en la epoca 6). Es util como ejemplo docente de flujo de transfer learning aplicado a imagen medica, no como componente listo para produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GoogLeNet / Inception-v1 (transfer learning con pesos ImageNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 x 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta declarada; la tarea es de vision, no linguistica) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch `state_dict`) |
| Framework | PyTorch |
| Entrada | Imagen RGB 224 x 224 x 3 |
| Salida | 2 clases: `Non-Stone` (0), `Stone` (1) |
| Epocas de entrenamiento | 14 |
| Dataset | `kidney_stone_classification_480` (480 imagenes de TC) |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura es GoogLeNet, tambien conocida como Inception-v1, una red convolucional con modulos Inception que combinan convoluciones de distintos tamanos de kernel (1x1, 3x3, 5x5) y pooling en paralelo dentro del mismo bloque. El modelo parte de pesos preentrenados en ImageNet y se ajusta mediante aprendizaje por transferencia para la tarea binaria de clasificacion de calculos renales. La entrada se redimensiona a 224 x 224 y se normaliza con las medias y desviaciones estandar de ImageNet (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`).

El entrenamiento se realizo durante 14 epocas sobre un unico dataset de 480 imagenes de TC. No se documenta el numero de tokens (no aplica), la composicion exacta del dataset, ni si hubo aumento de datos, regularizacion, ajuste fino selectivo de capas o estrategias de validacion cruzada. Tampoco se indica si se aplico algun esquema de ponderacion de clases pese al desbalanceo observable en la matriz de confusion. La mejor epoca de validacion fue la 6, con `val_acc` de 0.6875 y `val_loss` de 0.6325, lo que sugiere cierto sobreajuste en las epocas posteriores. No se declaran innovaciones tecnicas adicionales.

## Capacidades

- Clasificacion binaria de imagenes de TC renal en dos clases: `Stone` y `Non-Stone`.
- Inferencia sobre imagenes RGB redimensionadas a 224 x 224.
- Salida de probabilidades por clase mediante `softmax`, lo que permite obtener un nivel de confianza junto a la prediccion.
- Integracion en pipelines de PyTorch mediante carga del `state_dict` desde el repositorio de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la clasificacion de imagen.

## Casos de uso

- Docencia y practicas de vision por computador: el modelo sirve como ejemplo completo de transfer learning con GoogLeNet sobre un dataset medico pequeno, incluyendo scripts de evaluacion y graficas de entrenamiento en el repositorio.
- Prototipado de pipelines de triaje en investigacion: se puede usar como primer clasificador para separar imagenes con posible calculo renal y derivarlas a revision, siempre en entornos de investigacion y nunca como diagnostico.
- Pruebas de integracion de modelos PyTorch en Hugging Face: util para validar flujos de carga de `state_dict` remoto, preprocesado con `torchvision.transforms` y ejecucion en CPU o GPU.
- Benchmark de referencia interna: sirve como linea base (accuracy 0.7917 en test) contra la que comparar arquitecturas mas modernas (ResNet, EfficientNet, ViT) en el mismo dataset.
- Experimentos de aumento de datos y desbalanceo: la matriz de confusion (12 falsos positivos y 8 falsos negativos) permite estudiar tecnicas de reequilibrio y calibracion.
- Demostraciones educativas de limitaciones en IA medica: el contraste entre `val_acc` (0.6875) y accuracy de test (0.7917) es un caso practico para discutir sobreajuste y seleccion de umbrales.

## Benchmarks y rendimiento

El model-index del autor no incluye resultados (`results: []`). Sin embargo, la model card declara metricas de evaluacion sobre el conjunto de test:

| Metrica | Valor |
|---|---|
| Accuracy | 0.7917 |
| Loss | 0.5006 |
| Precision | 0.7948 |
| Recall | 0.7917 |
| F1-score | 0.7918 |

Matriz de confusion (test):

| | Predicho Non-Stone | Predicho Stone |
|---|---|---|
| **Real Non-Stone** | 39 | 12 |
| **Real Stone** | 8 | 37 |

Mejor epoca de validacion: epoca 6, con `val_acc` 0.6875 y `val_loss` 0.6325. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB; GoogLeNet es una red convolucional ligera y la entrada es de 224 x 224. No se dispone de una cifra exacta declarada por el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (carga de `state_dict`), TorchScript, ONNX Runtime tras exportacion, o integracion en el pipeline del proyecto `Kidney-Disease-Classification-Research`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A modo de referencia estructural, se podria comparar con otras arquitecturas de clasificacion de imagen medica entrenadas sobre el mismo dataset, pero no se han publicado resultados de dichas alternativas en la documentacion disponible.

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pranjalsaini/kidney-disease-googlenet` | GoogLeNet / Inception-v1 | no disponible | no aplica | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre un unico dataset de 480 imagenes de TC; los resultados pueden no generalizar a otros hospitales, escaneres o protocolos de adquisicion.
- Clasificacion binaria unicamente (`Stone` vs `Non-Stone`); no distingue tipo de calculo, tamano, localizacion ni gravedad.
- No es un dispositivo medico y no esta destinado a diagnostico clinico.
- Riesgo de alucinacion no aplica en sentido linguistico, pero si existe riesgo de falsos positivos y falsos negativos: la matriz de confusion muestra 12 falsos positivos y 8 falsos negativos sobre el conjunto de test.
- Brecha notable entre validacion (mejor `val_acc` 0.6875) y test (accuracy 0.7917), lo que sugiere posible sobreajuste o una particion de test poco representativa.
- El repositorio figura con 0.0 GB, por lo que conviene verificar la disponibilidad real de `model.pth` antes de integrarlo.
- Sin pipeline declarado en Hugging Face; la carga debe hacerse manualmente mediante `torch.hub.load_state_dict_from_url` y una instanciacion explicita de la arquitectura GoogLeNet.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias; el autor no asume responsabilidad por uso clinico.
- Idioma declarado `en`, aunque al ser un modelo de vision la etiqueta linguistica es meramente informativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranjalsaini/kidney-disease-googlenet
- Repositorio del proyecto: https://github.com/avan-codes/Kidney-Disease-Classification-Research
- Pesos del modelo: https://huggingface.co/pranjalsaini/kidney-disease-googlenet/resolve/main/model.pth
- Dataset referenciado: `kidney_stone_classification_480` (no se proporciona URL directa en la informacion disponible)
