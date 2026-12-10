# Purino/mobilenetv2-brain-mri-tumor-256-kd

## Resumen

MobileNetV2 Brain MRI Tumor Classifier es un modelo de clasificación de imágenes médicas desarrollado por el usuario Purino, diseñado para detectar tumores cerebrales en resonancias magnéticas (MRI). Se trata de un modelo estudiante basado en la arquitectura MobileNetV2, destilado a partir de un modelo profesor ResNet50 del mismo autor mediante técnicas de destilación de conocimiento multiescala. Con tan solo 2,23 millones de parámetros y 0,85 GFLOPs a 256×256 píxeles, está pensado para despliegue en entornos con recursos limitados.

El modelo emplea una combinación de tres estrategias de destilación: transferencia de atención multi-escala sin parámetros adicionales (Zero-Parameter Multi-Scale Attention Transfer) en resoluciones de 64×64, 32×32, 16×16 y 8×8; alineación forward-only de mapas CAM basados en GAP; y destilación de logits mediante divergencia KL con temperatura T=3.0. Esta combinación busca que el estudiante compacto reproduzca no solo las predicciones del profesor, sino también sus mapas de atención, lo que resulta relevante para aplicaciones de explicabilidad (XAI) en diagnóstico asistido.

La relevancia del modelo radica en su equilibrio entre precisión y eficiencia: alcanza una accuracy de 0,98 y un macro-F1 de 0,9794 en un conjunto de test de 499 muestras, con una tasa de acuerdo con el profesor del 97,39%, manteniendo un coste computacional muy bajo. Está etiquetado con términos como `cam`, `grad-cam` y `xai`, lo que indica que su diseño prioriza la interpretabilidad de las predicciones, un aspecto crítico en el ámbito clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN, estudiante destilado de ResNet50) |
| Parametros totales | 2.263.108 (2,23 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 256×256) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors, PyTorch |
| GFLOPs (256×256) | 0,85 |
| Tarea | Clasificación de imágenes (image-classification) |
| Numero de clases | No disponible en la información proporcionada (se infiere clasificación binaria tumor/no tumor por las métricas, pero no se confirma) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MobileNetV2, una red convolucional con bloques residuales invertidos y conexiones lineales en cuello de botella, diseñada originalmente para eficiencia en dispositivos móviles. En este caso, actúa como estudiante en un esquema de destilación de conocimiento cuyo profesor es `Purino/resnet50-brain-mri-tumor`. La innovación principal reside en el mecanismo de destilación: se aplica transferencia de atención multi-escala sin parámetros adicionales en cuatro resoluciones espaciales (64×64, 32×32, 16×16 y 8×8), lo que obliga al estudiante a alinear sus mapas de activación con los del profesor a distintos niveles de abstracción. Además, se emplea una alineación forward-only de mapas CAM basados en Global Average Pooling (GAP-CAM) y una destilación de logits mediante divergencia KL con temperatura 3.0.

El preprocesamiento es idéntico al del profesor para garantizar paridad: transposición EXIF, conversión a RGB, redimensionado bilineal con letterbox a 256×256 sobre un lienzo negro (0,0,0) y normalización ImageNet (media [0,485, 0,456, 0,406], desviación estándar [0,229, 0,224, 0,225]). No se especifican en la información disponible el número de tokens de entrenamiento (al ser imágenes, número de muestras), la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de visión). Tampoco se detalla si hubo aumento de datos más allá del preprocesamiento descrito.

## Capacidades

- Clasificación de imágenes de resonancia magnética cerebral en categorías relacionadas con presencia o ausencia de tumor (según las métricas reportadas, aunque el número exacto de clases no se confirma).
- Generación de mapas de explicabilidad mediante CAM y Grad-CAM, gracias a la alineación GAP-CAM durante el entrenamiento.
- Inferencia eficiente en resolución 256×256 con solo 0,85 GFLOPs, adecuada para entornos con recursos limitados.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso (modelo puramente perceptivo).
- Capacidades multilingües no aplicables (no procesa texto).
- No dispone de modo "thinking", visión general (solo MRI cerebral), audio ni otras modalidades.

## Casos de uso

- **Triaje automatizado en radiología**: el modelo puede clasificar rápidamente resonancias magnéticas cerebrales como sospechosas o no de tumor, actuando como primera criba antes de la revisión por un radiólogo. Su bajo coste (0,85 GFLOPs) permite procesar lotes grandes en hardware modesto.
- **Sistemas de ayuda al diagnóstico en entornos con recursos limitados**: al tener solo 2,23 M de parámetros, puede desplegarse en dispositivos edge (Raspberry Pi, GPUs de gama baja) en clínicas sin infraestructura de alto rendimiento, manteniendo una accuracy del 98% en el conjunto de test reportado.
- **Generación de mapas de calor para revisión clínica**: gracias a su alineación con mapas CAM del profesor, el modelo puede producir visualizaciones tipo Grad-CAM que señalan las regiones de la imagen que motivan la predicción, facilitando la interpretación por parte del personal médico.
- **Control de calidad en pipelines de datos médicos**: puede utilizarse para filtrar o etiquetar automáticamente grandes volúmenes de imágenes MRI en repositorios hospitalarios, identificando casos potencialmente tumorales para su revisión prioritaria.
- **Investigación en destilación de conocimiento**: el modelo sirve como caso de estudio reproducible de técnicas de destilación multi-escala y alineación de atención en dominios médicos, permitiendo a investigadores comparar estrategias de compresión.
- **Prototipado rápido de aplicaciones de imagen médica**: su formato safetensors y su integración con PyTorch permiten cargarlo fácilmente en notebooks o scripts para validar ideas antes de invertir en modelos más grandes.
- **Educación y formación**: puede emplearse en entornos docentes para ilustrar cómo un modelo compacto puede aproximar a uno grande, así como para enseñar técnicas de explicabilidad en imágenes médicas.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y corresponden a un conjunto de test held-out de 499 muestras. No se proporcionan comparaciones con otros modelos en la información disponible.

| Metrica | Valor |
|---|---|
| Accuracy | 0,9800 |
| Macro-F1 | 0,9794 |
| Teacher Agreement | 97,39% |
| Cross-Model Confidence Drop AUC (Frozen Teacher, Tumor) | 58,39 |
| Teacher–Student `v4_bilat_rest` Cosine Similarity (Tumor) | 0,9088 |
| Parametros | 2,23 M |
| GFLOPs (256×256) | 0,85 |
| Speedup vs Teacher (`v4_bilat_rest`) | 1,19× |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo de clasificación de imágenes.

## Requisitos de hardware

- **VRAM estimada para inferencia**: inferior a 1 GB en FP32 (2,23 M de parámetros ocupan ~8,9 MB en pesos, más activaciones para 256×256). Cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM; funciona en NVIDIA GTX 1050, RTX 2060, RTX 4090, A100, H100, así como en CPU (inferencia en pocos milisegundos por imagen).
- **Cabe en GPU consumer**: sí, en todas las GPU consumer modernas e incluso en iGPU y dispositivos edge.
- **Opciones de despliegue**: PyTorch nativo (carga directa con `torch.load` o `safetensors`), exportación a ONNX, TorchScript, o conversión a TensorFlow Lite para móviles. No se mencionan integraciones con vLLM, llama.cpp u Ollama (no aplicables a visión).
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. Dado el bajo GFLOPs (0,85), se espera latencia de pocos milisegundos en GPU moderna, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se podría comparar con el modelo profesor `Purino/resnet50-brain-mri-tumor` (ResNet50, presumiblemente ~25 M de parámetros), pero no se detallan sus especificaciones en la información disponible. Otras alternativas como EfficientNet-B0 o MobileNetV3 no se han evaluado en este contexto según los datos aportados.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MobileNetV2 KD) | 2,23 M | 256×256 imagen | Acc 0,98 / F1 0,9794 | No disponible | Hugging Face |
| Profesor ResNet50 (Purino) | No disponible | 256×256 imagen | No disponible | No disponible | Hugging Face |
| Otros modelos de clasificación MRI | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Sesgos desconocidos**: no se documenta la composición del dataset de entrenamiento (demografía, tipo de escáner, protocolos de adquisición), por lo que pueden existir sesgos no identificados que afecten a la generalización.
- **Riesgo de alucinación**: en clasificación de imágenes, el equivalente es la falsa confianza; el modelo puede predecir con alta seguridad casos ambiguos. No se reportan métricas de calibración más allá del confidence drop AUC.
- **Limitaciones de contexto o idioma**: no aplica contexto textual; el modelo está especializado exclusivamente en MRI cerebrales con un preprocesamiento muy concreto (letterbox a 256×256 sobre fondo negro). Cambios en el protocolo de imagen pueden degradar el rendimiento.
- **Restricciones de licencia**: la licencia no está disponible, lo que impide conocer si se permite uso comercial. Se recomienda contactar con el autor antes de cualquier despliegue en producción.
- **Caveats para producción**: el modelo se ha evaluado en un único conjunto de test de 499 muestras; no hay validación externa multicéntrica. La interpretabilidad vía CAM está alineada con el profesor, pero no se garantiza que los mapas sean clínicamente válidos. Además, el número de descargas y likes es 0, lo que sugiere que no ha sido validado por la comunidad.
- **Uso clínico**: no debe utilizarse como sustituto del diagnóstico médico profesional; cualquier aplicación debe ser validada regulatoramente y supervisada por especialistas.

## Enlaces

- [Hugging Face: Purino/mobilenetv2-brain-mri-tumor-256-kd](https://huggingface.co/Purino/mobilenetv2-brain-mri-tumor-256-kd)
- [Modelo profesor: Purino/resnet50-brain-mri-tumor](https://huggingface.co/Purino/resnet50-brain-mri-tumor)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
