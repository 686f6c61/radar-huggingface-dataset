# pranjalsaini/kidney-disease-vgg16

## Resumen

`pranjalsaini/kidney-disease-vgg16` es un clasificador binario de imagenes de tomografia computarizada (CT) para detectar la presencia de calculos renales ("Stone") frente a ausencia de ellos ("Non-Stone"). Lo desarrolla Pranjal Saini como parte del proyecto de investigacion Kidney-Disease-Classification-Research y se publica en Hugging Face con licencia MIT.

El modelo emplea una arquitectura VGG16 preentrenada en ImageNet y ajustada mediante transfer learning sobre el conjunto de datos `kidney_stone_classification_480`, compuesto por 480 imagenes de CT. La entrada es una imagen RGB de 224 x 224 pixeles y la salida es una distribucion de probabilidad sobre dos clases. Los pesos se distribuyen en formato PyTorch (`model.pth`, state_dict) y el repositorio ocupa aproximadamente 1,1 GB.

Es relevante como ejemplo reproducible de pipeline de vision por computador aplicada a imagen medica con un backbone clasico y bien conocido, entrenado durante 16 epocas. No es un modelo de lenguaje ni un modelo multimodal generativo: es un clasificador de imagenes de proposito acotado, pensado para experimentacion e investigacion, no para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG16 (transfer learning con pesos ImageNet) |
| Parametros totales | no disponible (VGG16 estandar, aproximadamente 138 millones en la capa clasificadora original; el numero exacto de este checkpoint no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224 x 224 x 3 RGB) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en punto flotante PyTorch) |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch state_dict) |
| Framework | PyTorch |
| Clases de salida | 2: `Non-Stone` (0), `Stone` (1) |
| Epocas de entrenamiento | 16 |
| Dataset de entrenamiento | `kidney_stone_classification_480` (480 imagenes de CT) |

## Arquitectura y entrenamiento

El modelo se basa en VGG16, una red convolucional profunda compuesta por bloques de convoluciones 3x3 con activaciones ReLU y capas de max pooling, seguida de capas totalmente conectadas. Se parte de pesos preentrenados en ImageNet y se realiza ajuste fino (transfer learning) sobre el dataset de CT renales, con la cabeza clasificadora adaptada a dos clases. La entrada se redimensiona a 224 x 224 y se normaliza con la media y desviacion estandar estandar de ImageNet (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`).

El entrenamiento se prolongo durante 16 epocas. La mejor epoca de validacion fue la 4, con una precision de validacion de 0,75 y una perdida de validacion de 0,5765. No se documenta en la informacion disponible el uso de tecnicas como aumento de datos, regularizacion especifica, optimizador concreto, tasa de aprendizaje ni estrategia de congelacion de capas. Tampoco se indica si se aplico algun esquema de balanceo de clases, aunque la matriz de confusion sugiere un conjunto de test ligeramente desbalanceado.

## Capacidades

- Clasificacion binaria de imagenes de CT renal en dos categorias: `Non-Stone` y `Stone`.
- Procesamiento de imagenes RGB de 224 x 224 pixeles con normalizacion ImageNet.
- Devuelve probabilidades por clase mediante softmax, lo que permite umbralizar la confianza de la prediccion.
- Integrable en pipelines de PyTorch mediante carga directa del state_dict.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No dispone de tool calling, function calling, soporte de agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa lenguaje natural.
- No incluye modo de pensamiento, audio ni otras modalidades.

## Casos de uso

- Clasificacion automatizada de estudios de CT en investigacion: el modelo permite etiquetar rapidamente imagenes como presencia o ausencia de calculo renal, util como primer filtro en conjuntos de datos de investigacion o para tareas de anotacion asistida.
- Prototipado de pipelines de imagen medica: sirve como punto de partida reproducible para equipos que quieran evaluar transfer learning con VGG16 sobre datos propios antes de escalar a arquitecturas mas modernas.
- Docencia y formacion en vision por computador aplicada a salud: el modelo y su codigo de uso son un ejemplo completo de carga de state_dict, preprocesado y prediccion con PyTorch.
- Comparacion de baselines: al ser VGG16 con transfer learning, puede usarse como referencia frente a modelos mas recientes (ResNet, EfficientNet, ViT) en experimentos academicos sobre clasificacion de calculos renales.
- Analisis de sensibilidad y confusiones: la matriz de confusion publicada (39 verdaderos negativos, 2 falsos positivos, 15 falsos negativos, 40 verdaderos positivos) permite estudiar el comportamiento del modelo en clases desbalanceadas y disenar mejoras.
- Integracion en demos o cuadernos de investigacion: el script de inferencia del model card facilita incorporar el clasificador en notebooks o aplicaciones de demostracion no clinicas.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de test:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8229 |
| Loss | 0,4116 |
| Precision | 0,8541 |
| Recall | 0,8229 |
| F1-score | 0,8232 |

Matriz de confusion (test):

| | Predicho Non-Stone | Predicho Stone |
|---|---|---|
| Real Non-Stone | 39 | 2 |
| Real Stone | 15 | 40 |

Mejor epoca de validacion: epoca 4, con `val_acc` de 0,75 y `val_loss` de 0,5765.

No se han publicado resultados de benchmarks adicionales (por ejemplo, sobre otros conjuntos de datos o comparativas con otros modelos) en la informacion disponible. El campo `model-index` del model card aparece con la lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un VGG16 estandar en punto flotante de 32 bits se situa en torno a 1-2 GB por imagen a 224 x 224, aunque el autor no publica mediciones.
- GPU recomendadas: no se especifican. Cualquier GPU con al menos 2-4 GB de VRAM deberia poder ejecutar inferencia en precision completa; GPU de datacenter como A100 o H100 no son necesarias para este modelo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4060 o superiores, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: al ser un checkpoint PyTorch (`.pth`), se carga con `torch.load` o `torch.hub.load_state_dict_from_url`. No se proporcionan exportaciones a ONNX, TorchScript, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia cualitativa de la categoria (clasificadores de imagen medica basados en CNN), podrian considerarse alternativas genericas como ResNet-50 o EfficientNet-B0 con transfer learning, pero no hay datos de rendimiento de este modelo frente a ellas en el material disponible.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pranjalsaini/kidney-disease-vgg16 | no disponible (VGG16) | 224 x 224 x 3 RGB | Accuracy 0,8229 en test | MIT | Hugging Face |
| ResNet-50 (transfer learning generico) | no disponible en esta ficha | 224 x 224 x 3 RGB | no disponible | variable | amplia |
| EfficientNet-B0 (transfer learning generico) | no disponible en esta ficha | 224 x 224 x 3 RGB | no disponible | variable | amplia |

## Limitaciones y advertencias

- Entrenado sobre un unico dataset de 480 imagenes de CT; los resultados pueden no generalizar a otros hospitales, escaneres o protocolos de adquisicion.
- Clasificacion binaria unicamente (Stone vs Non-Stone); no identifica tipo de calculo, tamano ni gravedad.
- No es un dispositivo medico ni esta destinado a diagnostico clinico; no debe usarse en entornos asistenciales sin validacion regulatoria y clinica independiente.
- Riesgo de sobreajuste al conjunto de entrenamiento: la mejor epoca de validacion fue la 4 con `val_acc` de 0,75, mientras que el test reporta 0,8229, lo que sugiere variabilidad entre particiones y un tamano de muestra reducido.
- Los falsos negativos (15 casos de Stone clasificados como Non-Stone) son relevantes en un contexto medico y deben tenerse en cuenta si se usa como filtro.
- No se documentan sesgos demograficos ni composicion del dataset por sexo, edad o etnia.
- La licencia MIT permite uso comercial, pero el caracter experimental y la ausencia de validacion clinica desaconsejan cualquier despliegue en produccion sanitaria.
- No se publican datos de cuantizacion ni de despliegue en entornos de bajo recurso.

## Enlaces

- Hugging Face: https://huggingface.co/pranjalsaini/kidney-disease-vgg16
- Repositorio del proyecto: https://github.com/avan-codes/Kidney-Disease-Classification-Research
- Pesos del modelo: https://huggingface.co/pranjalsaini/kidney-disease-vgg16/resolve/main/model.pth
- Dataset referenciado: `kidney_stone_classification_480` (no se proporciona URL directa en la informacion disponible)
