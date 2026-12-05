# pranjalsaini/kidney-disease-vgg16

## Resumen

El modelo `kidney-disease-vgg16` es un clasificador binario de imagenes de tomografia computarizada (CT) para la deteccion de calculos renales (kidney stones). Lo desarrolla Pranjal Saini y se publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje ni un modelo generativo: es una red convolucional VGG16 ajustada mediante transfer learning desde pesos de ImageNet para distinguir entre las clases `Non-Stone` (0) y `Stone` (1) a partir de imagenes RGB de 224 x 224 pixeles.

El modelo se enmarca en el proyecto Kidney-Disease-Classification-Research, que incluye una API de inferencia basada en FastAPI. Su relevancia es limitada: se trata de un experimento academico con un conjunto de datos muy pequeno (480 imagenes, 240 por clase) y unos resultados de validacion pobres, con una exactitud declarada de 0,354 y una matriz de confusion que revela un colapso hacia la clase positiva. Resulta util como ejemplo didactico de transfer learning aplicado a imagen medica, pero no como herramienta de produccion.

Arquitectonicamente es una CNN VGG16 clasica, sin mecanismos de atencion, contexto extendido ni capacidades multimodales. Su tamano de repo es de aproximadamente 0,5 GB, coherente con los pesos de una VGG16 con cabecera fully connected completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG16 (CNN convolucional, transfer learning desde ImageNet) |
| Parametros totales | no disponible (VGG16 estandar, aproximadamente 138 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision completa, `.pth`) |
| Idiomas soportados | en (etiqueta de idioma de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pth`) |

## Arquitectura y entrenamiento

El modelo emplea una VGG16 preentrenada en ImageNet como extractor de caracteristicas, con la cabecera clasificadora sustituida por una secuencia `Linear(512*7*7, 4096) -> ReLU -> Dropout(0.5) -> Linear(4096, 2)`. La entrada es una imagen RGB de 224 x 224 normalizada con las medias y desviaciones estandar de ImageNet. El entrenamiento usa PyTorch, optimizador Adam con learning rate 0,001, funcion de perdida CrossEntropyLoss, batch size 16 y 20 epocas, con data augmentation activada, dropout de 0,5 y early stopping con paciencia 5.

El conjunto de datos es `kidney_stone_classification_480`, con 240 imagenes de la clase `Non-Stone` y 240 de la clase `Stone`, 480 en total. No se documenta composicion adicional del dataset, procedencia de las imagenes ni procesos de validacion cruzada. No hay RLHF, DPO ni ninguna fase de alineacion, al no tratarse de un modelo generativo. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal, que no aplican a esta arquitectura.

## Capacidades

- Clasificacion binaria de imagenes CT renales en las clases `Non-Stone` y `Stone`.
- Extraccion de caracteristicas visuales mediante una VGG16 preentrenada en ImageNet.
- Inferencia sobre imagenes RGB de 224 x 224 pixeles.
- Integracion con una API FastAPI del proyecto Kidney-Disease-Classification-Research.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Prototipo docente de transfer learning en imagen medica: sirve para ilustrar como se ajusta una VGG16 preentrenada a un problema de clasificacion binaria con un dataset pequeno, usando el codigo de ejemplo de la model card.
- Prueba de concepto en un pipeline de investigacion: se puede integrar en el proyecto Kidney-Disease-Classification-Research para validar el flujo completo de carga de pesos, preprocesado y prediccion con FastAPI.
- Benchmark de referencia negativa: util para comparar el rendimiento de arquitecturas mas modernas (ResNet, EfficientNet, ViT) frente a una VGG16 con transfer learning en el mismo dataset de 480 imagenes.
- Experimentacion con augmentation y regularizacion: el dropout de 0,5 y el early stopping permiten estudiar el efecto de distintas estrategias de regularizacion en un regimen de pocos datos.
- Generacion de ejemplos sinteticos de evaluacion: la matriz de confusion publicada permite reproducir el analisis de errores y estudiar el sesgo hacia la clase positiva.
- Docencia sobre metricas engañosas: la combinacion de precision 1,0 con recall 0,354 es un caso practico para explicar por que la exactitud y la precision aisladas no bastan en clasificacion desbalanceada o colapsada.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes (conjunto de validacion):

| Metrica | Valor |
|---|---|
| Accuracy | 0,3542 |
| Loss | 1,2840 |
| Precision | 1,0000 |
| Recall | 0,3542 |
| F1-score | 0,5231 |

Matriz de confusion (validacion):

| | Predicho Non-Stone | Predicho Stone |
|---|---|---|
| **Real Non-Stone** | 0 | 0 |
| **Real Stone** | 62 | 34 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible. El model-index no contiene resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precision completa para una sola imagen de 224 x 224, dado el tamano de VGG16 (unos 528 MB de pesos en fp32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada con PyTorch CPU es viable para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch nativo (carga de `state_dict`), exportacion a TorchScript u ONNX para servir con ONNX Runtime, y la API FastAPI incluida en el proyecto de referencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kidney-disease-vgg16 | no disponible (VGG16, ~138 M) | 224 x 224 x 3 | Clasificacion binaria CT renal | MIT | Hugging Face |
| ResNet50 con transfer learning | no disponible (~25 M) | 224 x 224 x 3 | Clasificacion de imagen medica | variable segun pesos | Ampliamente disponible |
| EfficientNet-B0 con transfer learning | no disponible (~5,3 M) | 224 x 224 x 3 | Clasificacion de imagen medica | variable segun pesos | Ampliamente disponible |

No se dispone de datos de rendimiento de estos modelos alternativos sobre el mismo dataset en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Entrenado sobre un unico dataset de 480 imagenes CT; probablemente no generaliza a otros hospitales, escaneres o protocolos de adquisicion.
- Clasificacion binaria unicamente (Stone frente a Non-Stone); no distingue tipo de calculo ni gravedad.
- Rendimiento muy bajo en validacion: accuracy de 0,354 y recall de 0,354, con un colapso que predice siempre la clase Stone (34 aciertos y 62 falsos negativos). La precision de 1,0 es enganosa en este contexto.
- La matriz de confusion muestra cero predicciones correctas para la clase Non-Stone, lo que indica un fallo sistematico del clasificador.
- No es un dispositivo medico y no esta destinado a diagnostico clinico; su uso en entornos sanitarios requeriria validacion regulatoria.
- Riesgo elevado de falsos negativos en un contexto clinico, lo que lo hace inadecuado para cribado real.
- Sesgos desconocidos en la poblacion de origen del dataset, no documentados.
- Licencia MIT permite uso comercial, pero la falta de validacion clinica desaconseja cualquier aplicacion en produccion sanitaria.
- El modelo solo procesa imagenes; no admite texto ni otras modalidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranjalsaini/kidney-disease-vgg16
- Proyecto de investigacion en GitHub: https://github.com/avan-codes/Kidney-Disease-Classification-Research
- Pesos del modelo: https://huggingface.co/pranjalsaini/kidney-disease-vgg16/resolve/main/model.pth
- Repositorio de torchvision (VGG16): https://github.com/pytorch/vision
