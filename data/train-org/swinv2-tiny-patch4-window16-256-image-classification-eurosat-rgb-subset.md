# train-org/swinv2-tiny-patch4-window16-256-image-classification-eurosat-rgb-subset

## Resumen

El modelo `swinv2-tiny-patch4-window16-256-image-classification-eurosat-rgb-subset` es un ajuste fino (fine-tuning) del clasificador de imágenes Swin Transformer V2 en su variante tiny, publicado por el usuario `train-org` en Hugging Face. Parte del checkpoint base `microsoft/swinv2-tiny-patch4-window16-256` y se ha entrenado específicamente para clasificación de imágenes sobre un subconjunto RGB del dataset EuroSAT, un corpus de imágenes satelitales Sentinel-2 orientado a la clasificación de usos del suelo.

El modelo resuelve una tarea concreta de visión por computador: clasificar imágenes de teledetección en categorías de cobertura terrestre. Con 27.585.844 parámetros (aproximadamente 27,6 millones) y un tamaño de repositorio de 0,1 GB, es un modelo compacto que puede ejecutarse en hardware modesto. El autor declara una precisión del 97,20 % y una pérdida de 0,0765 en el conjunto de evaluación.

Es relevante porque demuestra un flujo de trabajo reproducible de ajuste fino ligero (500 pasos, learning rate 1e-4, scheduler coseno) sobre un backbone SwinV2 preentrenado, ejecutado con Hugging Face Jobs en hardware `a10g-small`. No obstante, la model card está generada automáticamente y carece de información sobre el dataset exacto, la composición de las clases y las limitaciones de uso, lo que reduce su fiabilidad para producción sin una validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (transformer jerárquico con atención por ventanas desplazadas) |
| Parametros totales | 27.585.844 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 256x256 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Swin Transformer V2 es un transformer jerárquico que construye representaciones a múltiples escalas mediante atención por ventanas locales desplazadas entre capas, lo que reduce el coste computacional cuadrático de la atención global. La variante tiny con patch de 4x4 y ventana de 16 en resolución 256x256 es el backbone base sobre el que se ha realizado el ajuste fino. El modelo resultante añade una cabeza de clasificación adaptada al número de clases del subconjunto EuroSAT RGB.

El entrenamiento se realizó con Hugging Face Jobs en hardware `a10g-small` durante 500 pasos, con batch de entrenamiento de 64, batch de evaluación de 128, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, learning rate de 1e-4, scheduler coseno con warmup del 10 % y semilla 42. No se documenta el número de épocas exactas (el registro de validación sugiere aproximadamente 4,5 épocas), ni el volumen de tokens o imágenes de entrenamiento, ni si se aplicaron técnicas de aumento de datos o regularización adicionales. Tampoco se especifica si hubo fases de RLHF o DPO, algo que no aplica a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes de teledetección en categorías de cobertura terrestre (subconjunto RGB de EuroSAT).
- Extracción de características visuales jerárquicas mediante el backbone SwinV2 preentrenado.
- Inferencia sobre imágenes de 256x256 píxeles en formato RGB.
- Compatible con la librería `transformers` y con el pipeline `image-classification`.
- Etiquetado `endpoints_compatible`, lo que permite su despliegue en Hugging Face Inference Endpoints.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Clasificación de usos del suelo en imágenes Sentinel-2: el modelo puede etiquetar parcelas en categorías como bosque, cultivo, zona urbana o agua, aprovechando su ajuste específico sobre EuroSAT RGB y su resolución de entrada de 256x256.
- Monitorización medioambiental: integrado en un pipeline de ingesta de imágenes satelitales, permite detectar cambios en la cobertura vegetal o en masas de agua a lo largo del tiempo, con un coste computacional bajo gracias a sus 27,6 millones de parámetros.
- Preetiquetado en anotación humana: sirve como primer paso para etiquetar grandes volúmenes de imágenes de teledetección antes de la revisión manual, reduciendo el esfuerzo de anotación dado su 97,20 % de precisión declarada en evaluación.
- Prototipado rápido en investigación: al ser un fine-tuning ligero sobre un backbone público con licencia Apache 2.0, es adecuado para experimentos académicos que necesiten una línea base de clasificación de imágenes satelitales sin entrenar desde cero.
- Despliegue en entornos con recursos limitados: su tamaño de repositorio de 0,1 GB y su naturaleza compacta permiten ejecutarlo en GPUs de gama media o incluso en CPU para inferencia por lotes no crítica.
- Validación de pipelines de MLOps: útil como modelo de prueba en flujos de CI/CD de despliegue de modelos de visión, dado que es compatible con `transformers` e Inference Endpoints y su entrenamiento es reproducible con hiperparámetros documentados.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluación durante el entrenamiento. No se han publicado resultados comparativos con otros modelos en la información disponible.

| Metrica | Valor |
|---|---|
| Loss (evaluación final) | 0,0765 |
| Accuracy (evaluación final) | 0,9720 |
| Mejor accuracy registrada (paso 450) | 0,9750 |
| Loss en paso 450 | 0,0745 |

Evolución del entrenamiento (extracto):

| Paso | Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 50 | 0,4545 | 0,4432 | 0,3158 | 0,8950 |
| 200 | 1,8182 | 0,2281 | 0,1114 | 0,9645 |
| 350 | 3,1818 | 0,1605 | 0,0972 | 0,9695 |
| 450 | 4,0909 | 0,0927 | 0,0745 | 0,9750 |
| 500 | 4,5455 | 0,0905 | 0,0765 | 0,9720 |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de evaluación del propio entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (27,6 M de parámetros, aproximadamente 110 MB de pesos), más el overhead de activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA A10G (`a10g-small`).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o superiores; también puede ejecutarse en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con pipeline `image-classification`, Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`), exportación a ONNX o TorchScript para optimización.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swinv2-tiny-patch4-window16-256-eurosat-rgb-subset (este modelo) | 27,6 M | Imagen 256x256 | Accuracy 0,9720 (evaluación propia) | Apache 2.0 | Hugging Face |
| microsoft/swinv2-tiny-patch4-window16-256 (base) | 27,6 M | Imagen 256x256 | No disponible (preentrenado en ImageNet-22k) | Apache 2.0 | Hugging Face |
| ResNet-50 (clásico para teledetección) | 25,6 M | Imagen variable | No disponible en esta ficha | BSD-3 / Apache 2.0 según variante | Amplia disponibilidad |

La comparación con alternativas específicas para EuroSAT no está disponible en la información proporcionada. El modelo base de Microsoft es la referencia directa más cercana, pero no se han publicado métricas comparativas en esta ficha.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, la composición de clases ni el proceso de selección del subconjunto EuroSAT RGB, lo que impide evaluar su representatividad.
- El rendimiento declarado (97,20 % de accuracy) corresponde al conjunto de evaluación del propio entrenamiento; no hay validación en un conjunto de test independiente ni comparación con líneas base.
- Riesgo de sobreajuste al subconjunto específico: al entrenarse solo 500 pasos sobre un subconjunto, puede no generalizar a imágenes satelitales de otras regiones, sensores o condiciones atmosféricas.
- No se documentan sesgos conocidos, pero al ser un modelo de teledetección entrenado sobre EuroSAT (mayoritariamente Europa), puede tener un sesgo geográfico hacia paisajes europeos.
- Limitación de resolución: la entrada está fijada a 256x256 píxeles, lo que puede perder detalle en imágenes de alta resolución sin un preprocesado adecuado.
- Licencia Apache 2.0 permite uso comercial, pero al no documentarse el origen exacto de los datos de entrenamiento, conviene verificar la licencia del subconjunto EuroSAT utilizado.
- No apto para tareas fuera de la clasificación de imágenes: no genera texto, no razona y no soporta interacción conversacional.
- Ausencia de métricas de calibración, matrices de confusión o análisis por clase, lo que limita la evaluación de su fiabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/train-org/swinv2-tiny-patch4-window16-256-image-classification-eurosat-rgb-subset
- Modelo base: https://huggingface.co/microsoft/swinv2-tiny-patch4-window16-256
- Documentación de Swin Transformer V2 (Microsoft Research): no disponible en la información proporcionada
- Dataset EuroSAT (referencia): no disponible en la información proporcionada
- Paper de Swin Transformer V2: no disponible en la información proporcionada
