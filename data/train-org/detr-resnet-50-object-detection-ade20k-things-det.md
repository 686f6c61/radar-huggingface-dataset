# train-org/detr-resnet-50-object-detection-ade20k-things-det

## Resumen

DETR-resnet-50-object-detection-ade20k-things-det es un modelo de deteccion de objetos resultado del ajuste fino (fine-tuning) del checkpoint facebook/detr-resnet-50 sobre un conjunto de datos no especificado en la model card. Lo publica la organizacion train-org y emplea la arquitectura DETR (Detection Transformer), que combina un backbone convolucional ResNet-50 con un codificador-decodificador transformer para predecir directamente conjuntos de cajas delimitadoras y etiquetas de clase, eliminando la necesidad de anclas y de supresion no maxima (NMS) como post-proceso.

El modelo cuenta con 41.611.990 parametros y un peso de repositorio de 0,7 GB en formato safetensors, lo que lo situa en la gama ligera de detectores. La nomenclatura sugiere un entrenamiento orientado a las categorias de los conjuntos ADE20K y THINGS, aunque el autor no documenta la composicion exacta del dataset de entrenamiento ni el numero de imagenes o clases empleadas.

Es relevante como ejemplo de pipeline de ajuste fino ejecutado con Hugging Face Jobs sobre hardware a10g-small, pero sus resultados de evaluacion son muy modestos (mAP50-95 de 0,0614), por lo que debe considerarse un checkpoint experimental o de demostracion mas que un modelo listo para produccion. No se ha publicado informacion sobre idiomas, datos de entrenamiento ni usos previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (Detection Transformer) con backbone ResNet-50 |
| Parametros totales | 41.611.990 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DETR es un detector de objetos end-to-end que combina un backbone convolucional ResNet-50 para la extraccion de caracteristicas con un transformer codificador-decodificador. El decodificador genera un conjunto fijo de predicciones (cajas y clases) y el emparejamiento con las etiquetas reales se resuelve mediante un algoritmo hungaro con una funcion de perdida de conjuntos, lo que evita anclas y NMS. El modelo base facebook/detr-resnet-50 fue preentrenado originalmente sobre COCO.

El ajuste fino se realizo con Hugging Face Jobs en hardware a10g-small, con un learning rate de 1e-4, batch de 16, optimizador AdamW fused (betas 0,9 y 0,999, epsilon 1e-8), scheduler coseno con warmup del 5 % y 1600 pasos de entrenamiento (aproximadamente 5 epocas segun la tabla de resultados). Se uso semilla 42. El dataset de entrenamiento no esta documentado en la model card ("unknown dataset"). Las versiones de framework empleadas fueron Transformers 5.27.0, PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de objetos: prediccion de cajas delimitadoras y etiquetas de clase sobre imagenes, en una sola pasada end-to-end sin NMS.
- Inferencia con la pipeline `object-detection` de Transformers.
- Compatible con endpoints (tag `endpoints_compatible`), lo que permite desplegarlo como servicio gestionado.
- Entrenado (segun la nomenclatura) para categorias de ADE20K y THINGS, aunque las clases exactas no estan documentadas.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni vision-lenguaje.
- No soporta modo thinking ni etiquetas think.
- Capacidades multilingues: no aplica.

## Casos de uso

- Prototipado rapido de deteccion de objetos: sirve para validar un pipeline DETR completo en entornos de investigacion antes de invertir en un modelo con mayor mAP, dado su tamano reducido (0,7 GB) y su integracion directa con Transformers.
- Experimentacion academica con fine-tuning: util como referencia reproducible de un ajuste fino de DETR con Hugging Face Jobs, hiperparametros documentados y curvas de entrenamiento publicadas.
- Deteccion de clases especificas de ADE20K/THINGS: si el dominio de interes coincide con esas taxonomias, puede emplearse como punto de partida para anotacion asistida o pre-etiquetado, siempre con revision humana dada su baja precision.
- Despliegue en endpoints gestionados: gracias al tag `endpoints_compatible`, puede subirse a Hugging Face Inference Endpoints para pruebas de integracion de la API de deteccion.
- Baseline para comparativas: util como linea base ligera frente a detectores mas pesados (YOLO, Faster R-CNN) en estudios de coste/precision.
- Educacion y demos: adecuado para tutoriales sobre DETR y sobre el flujo `Trainer` de Hugging Face, por su bajo coste computacional (entrenado en una A10G small).

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model-index sin entradas; datos tomados de la tabla de entrenamiento de la model card):

| Metrica | Valor final (step 1600) |
|---|---|
| Loss de evaluacion | 14,0859 |
| mAP50-95 | 0,0614 |
| mAP50 | 0,1094 |
| mAP75 | 0,0650 |

Evolucion del mAP50-95 durante el entrenamiento:

| Step | Epoca | mAP50-95 | mAP50 | mAP75 |
|---|---|---|---|---|
| 200 | 0,62 | 0,0117 | 0,0252 | 0,0094 |
| 400 | 1,24 | 0,0235 | 0,0492 | 0,0201 |
| 600 | 1,86 | 0,0355 | 0,0710 | 0,0323 |
| 800 | 2,48 | 0,0466 | 0,0880 | 0,0454 |
| 1000 | 3,10 | 0,0520 | 0,0971 | 0,0529 |
| 1200 | 3,72 | 0,0579 | 0,1033 | 0,0581 |
| 1400 | 4,33 | 0,0601 | 0,1075 | 0,0628 |
| 1600 | 4,95 | 0,0614 | 0,1094 | 0,0650 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 para un batch pequeno, dado el tamano de 41,6 M de parametros y el backbone ResNet-50; en fp16 se reduce a aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo fue entrenado en una NVIDIA A10G small, y para inferencia basta una GTX 1650, RTX 3050 o superior.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 2060 en adelante) e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: pipeline `object-detection` de Transformers, Hugging Face Inference Endpoints (tag `endpoints_compatible`), TorchServe o un servidor FastAPI propio. No se documenta soporte GGUF ni llama.cpp (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| train-org/detr-resnet-50-object-detection-ade20k-things-det | 41,6 M | imagen (ResNet-50) | 0,0614 | apache-2.0 | Hugging Face |
| facebook/detr-resnet-50 | ~41 M | imagen (ResNet-50) | no disponible en esta ficha | apache-2.0 | Hugging Face |
| facebook/detr-resnet-101 | ~60 M | imagen (ResNet-101) | no disponible en esta ficha | apache-2.0 | Hugging Face |

La comparativa se limita a la familia DETR porque no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. El checkpoint ajustado presenta un mAP muy inferior al que cabria esperar de un detector DETR entrenado sobre COCO, lo que confirma su caracter experimental.

## Limitaciones y advertencias

- Precision muy baja: mAP50-95 de 0,0614 y mAP50 de 0,1094, valores propios de un entrenamiento incompleto o de un dataset pequeno; no es apto para produccion sin reentrenamiento.
- Dataset de entrenamiento desconocido: la model card indica "unknown dataset", por lo que no se puede evaluar la cobertura de clases ni el sesgo de dominio.
- Model card autogenerada y sin revisar: las secciones de descripcion, usos previstos y datos de evaluacion estan vacias ("More information needed").
- Riesgo de falsos negativos y falsos positivos elevado dada la baja mAP; cualquier uso en sistemas criticos requiere validacion exhaustiva.
- Sesgos: no documentados, pero al desconocerse el dataset de entrenamiento no se puede descartar sesgo de clase o de dominio.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin informacion sobre idiomas ni capacidades multimodales; no debe confundirse con un modelo vision-lenguaje.
- El nombre sugiere categorias ADE20K/THINGS, pero no se confirma la taxonomia exacta ni el numero de clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/train-org/detr-resnet-50-object-detection-ade20k-things-det
- Modelo base: https://huggingface.co/facebook/detr-resnet-50
- Paper DETR (End-to-End Object Detection with Transformers): https://arxiv.org/abs/2005.12872
- Documentacion de DETR en Transformers: https://huggingface.co/docs/transformers/model_doc/detr
- Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
