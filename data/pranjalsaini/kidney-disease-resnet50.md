# pranjalsaini/kidney-disease-resnet50

## Resumen

El modelo `kidney-disease-resnet50` es un clasificador binario de imágenes de tomografía computarizada (TC) diseñado para distinguir entre presencia y ausencia de cálculos renales (Stone vs Non-Stone). Lo desarrolla Pranjal Saini como parte del proyecto de investigación Kidney-Disease-Classification-Research y se publica bajo licencia MIT. No es un modelo de lenguaje, sino una red convolucional ResNet50 con pesos preentrenados en ImageNet y ajuste fino supervisado sobre un conjunto de 480 imágenes de TC.

El modelo resuelve una tarea acotada de visión por computador aplicada a imagen médica: clasificación de imágenes de 224 x 224 x 3 píxeles en dos clases. Su relevancia es limitada y de carácter didáctico o experimental, ya que el propio autor reconoce un rendimiento bajo (accuracy de 0,448 sobre el conjunto de validación) y advierte de que no es un dispositivo médico. La arquitectura es una CNN transformer-free clásica, sin ventana de contexto ni capacidades generativas.

El repositorio es pequeño (0,1 GB) y contiene únicamente los pesos en formato `.pth` (state_dict de PyTorch), un fichero `evaluation_metrics.json` y la model card. No hay pipeline declarado en Hugging Face, ni descargas, ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (CNN, transfer learning desde pesos ImageNet) |
| Parametros totales | no disponible (ResNet50 estándar ronda 25,6 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 x 224 x 3) |
| Tipos de cuantizacion | no disponible (solo se publican pesos `.pth` en precisión original) |
| Idiomas soportados | en (etiqueta de idioma del repo; la tarea es clasificación visual, no lingüística) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch state_dict) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet50 estándar de torchvision, inicializada con pesos preentrenados en ImageNet y ajustada mediante transfer learning para una cabeza de clasificación de 2 clases. La entrada es una imagen RGB de 224 x 224 píxeles normalizada con las medias y desviaciones típicas de ImageNet. La configuración de entrenamiento declarada incluye batch size 16, 20 épocas, learning rate 0,001, optimizador Adam por defecto, función de pérdida CrossEntropyLoss, dropout de 0,5, aumento de datos activado y early stopping con paciencia 5.

El conjunto de entrenamiento es `kidney_stone_classification_480`, con 240 imágenes Non-Stone y 240 Stone (480 en total). No se documenta el número de tokens (no aplica), la composición detallada del dataset, ni si hubo validación cruzada o partición train/val/test más allá del conjunto de validación reportado. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, RLHF/DPO, etc.), ya que no son aplicables a este tipo de modelo.

Cabe señalar una inconsistencia en la model card: el ejemplo de uso carga una arquitectura VGG16 con una cabeza personalizada en lugar de una ResNet50, lo que puede inducir a error al replicar la inferencia. El autor indica que se debe ajustar al modelo real.

## Capacidades

- Clasificación binaria de imágenes de TC renal en dos clases: `Non-Stone` (0) y `Stone` (1).
- Entrada de imagen RGB de 224 x 224 x 3 píxeles con normalización ImageNet.
- Salida de logits de 2 clases y probabilidades vía softmax.
- Inferencia en CPU o GPU con PyTorch (`torch.no_grad()`).
- Integración con el pipeline del proyecto original mediante una API FastAPI (`app.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo thinking; la etiqueta `en` del repo es administrativa.
- No procesa audio, vídeo ni secuencias; es estrictamente un clasificador de imagen única.

## Casos de uso

- Prototipado académico de clasificación de cálculos renales: sirve como base para prácticas de transfer learning en cursos de visión por computador aplicada a imagen médica, dado su bajo coste computacional y su licencia permisiva.
- Baseline en investigación comparativa: puede utilizarse como línea base débil frente a arquitecturas más modernas (EfficientNet, ViT, ConvNeXt) para justificar mejoras en trabajos académicos.
- Pipeline de demostración end-to-end: el proyecto original incluye una API FastAPI, útil para enseñar cómo empaquetar un modelo de imagen médica en un servicio de inferencia.
- Aumento de datos y experimentación con desbalanceo: el conjunto equilibrado (240/240) permite estudiar técnicas de augmentation y regularización en un escenario controlado.
- Filtro de segunda opinión no clínico: en un contexto educativo, podría usarse para ilustrar cómo un clasificador débil (precision 1,0, recall 0,448) genera muchos falsos negativos y por qué no es apto para cribado real.
- Reproducción de experimentos de transfer learning con ImageNet: útil para comparar el efecto del fine-tuning parcial vs total en un dataset pequeño de 480 imágenes.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes (conjunto de validación):

| Metrica | Valor |
|---|---|
| Accuracy | 0,4479 |
| Loss | 0,9827 |
| Precision | 1,0 |
| Recall | 0,4479 |
| F1-score | 0,6187 |

Matriz de confusión (validación):

| | Predicho Non-Stone | Predicho Stone |
|---|---|---|
| **Real Non-Stone** | 0 | 0 |
| **Real Stone** | 53 | 43 |

El `model-index` oficial no incluye resultados adicionales (`results: []`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo. La matriz de confusión revela un comportamiento degenerado: el modelo predice siempre la clase `Stone`, lo que explica la precision de 1,0 y el recall bajo. No se dispone de comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una ResNet50 estándar (los pesos del repo ocupan aproximadamente 0,1 GB, coherente con un state_dict de ResNet50 en FP32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque están sobredimensionadas para esta carga.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (script de ejemplo de la model card), TorchServe, FastAPI (pipeline del proyecto original), ONNX Runtime tras exportación, o TorchScript. No hay soporte directo para vLLM, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en una GPU moderna se espera del orden de milisegundos por imagen, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `pranjalsaini/kidney-disease-resnet50` | ResNet50 | no disponible (~25,6 M estándar) | Imagen 224 x 224 x 3 | Accuracy 0,448; F1 0,619 (validación) | MIT | Hugging Face, 0 descargas |
| ResNet50 ImageNet (torchvision) | ResNet50 | ~25,6 M | Imagen 224 x 224 x 3 | Top-1 ImageNet ~76 % | BSD-3-Clause | Público, ampliamente usado |
| EfficientNet-B0 (torchvision) | EfficientNet | ~5,3 M | Imagen 224 x 224 x 3 | Top-1 ImageNet ~77,7 % | BSD-3-Clause | Público |
| ViT-B/16 (torchvision) | Vision Transformer | ~86 M | Imagen 224 x 224 x 3 | Top-1 ImageNet ~81,1 % | BSD-3-Clause | Público |

La comparación con alternativas de la misma categoría (clasificadores de imagen) es desfavorable: el modelo ajustado rinde muy por debajo de sus alternativas preentrenadas en ImageNet en su tarea específica, y no hay datos que permitan comparar con otros clasificadores de cálculos renales. No se dispone de información sobre modelos comparables específicos de imagen médica renal en la documentación proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: accuracy de 0,448 y matriz de confusión degenerada (predice siempre `Stone`), lo que lo hace inútil para uso real.
- Entrenado sobre un único dataset de 480 imágenes; no se garantiza generalización a otros hospitales, escáneres o protocolos de adquisición.
- Clasificación binaria únicamente: no distingue tipo de cálculo, tamaño, severidad ni localización.
- No es un dispositivo médico; el autor indica explícitamente que no está pensado para diagnóstico clínico.
- Riesgo elevado de falsos negativos (53 de 96 casos Stone mal clasificados en validación) y de sesgos derivados del dataset reducido.
- Inconsistencia en la model card: el snippet de uso carga VGG16 en lugar de ResNet50, lo que puede provocar errores al replicar la inferencia.
- Licencia MIT permite uso comercial, pero las advertencias clínicas y el bajo rendimiento desaconsejan cualquier aplicación en producción sanitaria.
- Sin cuantizaciones publicadas (GGUF, ONNX, etc.), lo que limita su despliegue en entornos ligeros sin trabajo adicional de exportación.
- Sin datos de benchmarks estándar ni comparativas con otros modelos de la misma tarea.

## Enlaces

- Hugging Face: https://huggingface.co/pranjalsaini/kidney-disease-resnet50
- Proyecto original en GitHub: https://github.com/avan-codes/Kidney-Disease-Classification-Research
- Pesos del modelo: https://huggingface.co/pranjalsaini/kidney-disease-resnet50/resolve/main/model.pth
- Dataset referenciado: `kidney_stone_classification_480` (no se proporciona URL directa en la model card)
- ResNet50 en torchvision: https://pytorch.org/vision/stable/models/resnet.html
