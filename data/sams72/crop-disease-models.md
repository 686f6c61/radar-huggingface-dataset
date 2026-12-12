# Sams72/crop-disease-models

## Resumen

Crop disease models es una colección de pesos de modelos de clasificación de imágenes publicada por Sams72 como parte de su proyecto de fin de grado "Intelligent Crop Disease Diagnosis and Context-aware Agricultural Recommendation System". No se trata de un único modelo, sino de un paquete de seis arquitecturas convolucionales y basadas en transformer (ConvNeXt-Tiny, EfficientNet-B0, ViT-B/16, ResNet50, MobileNetV2 y una variante ConvNeXt-Tiny con CBAM) entrenadas para clasificar 37 clases de enfermedades en cuatro cultivos: arroz, patata, tomate y mango.

El modelo resuelve una tarea acotada de visión por computador: dada una imagen de hoja de 224x224 píxeles con normalización ImageNet, predecir la clase de enfermedad o estado sano entre las 37 etiquetas del dataset Saon110/bd-crop-vegetable-plant-disease-dataset. La relevancia práctica está en el dominio agrícola, donde un clasificador ligero y exportable a ONNX (como el ConvNeXt-Tiny incluido) puede desplegarse en aplicaciones web o dispositivos de campo para diagnóstico temprano.

El repositorio ocupa 0,8 GB y combina un export ONNX listo para inferencia con los `state_dict` de PyTorch de cada arquitectura. La licencia MIT permite uso comercial, aunque el autor no documenta el proceso de entrenamiento, los hiperparámetros ni la composición exacta del dataset más allá de su identificador en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny, EfficientNet-B0, ViT-B/16, ResNet50, MobileNetV2 y ConvNeXt-Tiny + CBAM |
| Parámetros totales | no disponible (depende de la arquitectura; todas con la última capa adaptada a 37 clases) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantización | no disponible (solo se distribuye ONNX sin cuantizar y pesos PyTorch en fp32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`convnext_tiny.onnx`) y PyTorch `state_dict` `.pth` |

## Arquitectura y entrenamiento

La colección agrupa cinco arquitecturas de clasificación de imagen estándar en torchvision/timm, todas con la capa final reemplazada por una cabeza lineal de 37 clases: ConvNeXt-Tiny (CNN moderna con depthwise convolutions y diseño inspirado en transformers), EfficientNet-B0 (CNN con escalado compuesto), ViT-B/16 (Vision Transformer con parches de 16x16), ResNet50 (CNN residual) y MobileNetV2 (CNN ligera para despliegue). Además se incluye una variante de ConvNeXt-Tiny con el módulo de atención CBAM (Convolutional Block Attention Module), cuyo resultado se remite a un fichero de ablación externo.

El entrenamiento se realizó sobre el dataset Saon110/bd-crop-vegetable-plant-disease-dataset, con entrada de 224x224 y normalización ImageNet. La model card no detalla el número de imágenes, la partición train/val/test, el número de épocas, el optimizador ni si hubo aumento de datos. Sí se documenta un proceso de calibración posterior para la aplicación: temperatura T = 1,16 y umbral de "no seguro" por debajo de 0,58, lo que indica que se aplicó temperature scaling para mejorar la calibración de las probabilidades antes del despliegue.

## Capacidades

- Clasificación de imágenes de hojas en 37 clases correspondientes a enfermedades y estados sanos de arroz, patata, tomate y mango.
- Inferencia con entrada fija de 224x224 píxeles y normalización ImageNet.
- Export ONNX del modelo ConvNeXt-Tiny para despliegue en web o entornos sin PyTorch.
- Pesos independientes para cinco arquitecturas, lo que permite comparar precisión frente a coste computacional.
- Calibración de confianza incluida (temperatura y umbral de rechazo) para emitir una predicción "no seguro" cuando la probabilidad es baja.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto.
- No dispone de capacidades multilingües ni de generación de lenguaje.

## Casos de uso

- Diagnóstico de enfermedades en campo: una aplicación móvil o web carga el ONNX de ConvNeXt-Tiny, recibe una foto de hoja y devuelve la clase de enfermedad con una confianza calibrada; el umbral de 0,58 evita mostrar diagnósticos poco fiables al agricultor.
- Sistema de recomendación agrícola contextual: el clasificador actúa como primer eslabón de un pipeline que, tras identificar la enfermedad, consulta una base de conocimiento para sugerir tratamiento, tal como plantea el proyecto original.
- Triaje en estaciones de monitorización: un dispositivo con cámara captura hojas periódicamente y el modelo MobileNetV2, por su bajo coste, filtra imágenes sospechosas antes de enviarlas a un experto.
- Investigación agronómica: los pesos de ViT-B/16 y ConvNeXt-Tiny permiten comparar el rendimiento de arquitecturas CNN frente a transformer en el mismo dataset de 37 clases.
- Docencia y reproducibilidad: los `state_dict` sirven como punto de partida para fine-tuning en otros cultivos o para estudiar técnicas de calibración (temperature scaling) en clasificación de imágenes.
- Despliegue en aplicaciones de escritorio o web sin GPU: el export ONNX puede ejecutarse con ONNX Runtime en CPU, adecuado para entornos con recursos limitados.
- Análisis de atención: la variante ConvNeXt-Tiny + CBAM permite estudiar qué regiones de la hoja activan el modelo y comparar con la versión sin atención.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test del dataset:

| Modelo | Test accuracy | Test macro-F1 |
|---|---|---|
| ViT-B/16 | 0,9891 | 0,9539 |
| ConvNeXt-Tiny (y export ONNX) | 0,9869 | 0,9617 |
| EfficientNet-B0 | 0,9863 | 0,9560 |
| MobileNetV2 | 0,9824 | 0,9587 |
| ResNet50 | 0,9820 | 0,9433 |
| ConvNeXt-Tiny + CBAM (seed 42) | no disponible en la model card (ver `cbam_ablation.csv`) | no disponible |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~28M de parámetros (ConvNeXt-Tiny) en fp32 se requieren aproximadamente 0,1 GB de pesos, por lo que cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es válida para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, todas las arquitecturas incluidas son ligeras (MobileNetV2 ~3,5M parámetros, ResNet50 ~25M, ViT-B/16 ~86M).
- Opciones de despliegue: ONNX Runtime para el export `convnext_tiny.onnx`; PyTorch o timm para los `.pth`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Test accuracy (dataset) | Licencia | Formato |
|---|---|---|---|---|---|
| ViT-B/16 (este repo) | ~86M | 224x224 | 0,9891 | MIT | .pth |
| ConvNeXt-Tiny (este repo) | ~28M | 224x224 | 0,9869 | MIT | .pth, ONNX |
| EfficientNet-B0 (este repo) | ~5,3M | 224x224 | 0,9863 | MIT | .pth |
| MobileNetV2 (este repo) | ~3,5M | 224x224 | 0,9824 | MIT | .pth |
| ResNet50 (este repo) | ~25M | 224x224 | 0,9820 | MIT | .pth |

No se dispone de información sobre modelos comparables externos entrenados en el mismo dataset; la comparativa se limita a las variantes incluidas en el propio repositorio.

## Limitaciones y advertencias

- El modelo solo reconoce las 37 clases del dataset de entrenamiento; una imagen de un cultivo o enfermedad no incluidos se clasificará erróneamente dentro de esas clases.
- No se documenta la composición del dataset, el número de imágenes por clase ni el balance de clases, lo que impide evaluar posibles sesgos hacia clases mayoritarias.
- Riesgo de alucinación en el sentido de falsos positivos: sin el umbral de calibración (0,58) el modelo siempre devuelve una de las 37 clases, incluso ante imágenes irrelevantes.
- El rendimiento en condiciones de campo (iluminación variable, fondos complejos, oclusiones) puede ser inferior al reportado en test, ya que no se documenta aumento de datos ni validación cruzada.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el proceso de entrenamiento.
- La variante con CBAM no incluye métricas en la model card; hay que consultar el CSV del repositorio de GitHub.
- El repositorio no incluye código de carga; es necesario replicar la definición de cada arquitectura desde los notebooks del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sams72/crop-disease-models
- Repositorio de código y notebooks: https://github.com/Sams-BS/crop-disease-diagnosis
- Dataset: https://huggingface.co/datasets/Saon110/bd-crop-vegetable-plant-disease-dataset
