# train-org/dinov2-small-image-classification-eurosat-rgb-subset

## Resumen

`dinov2-small-image-classification-eurosat-rgb-subset` es un modelo de clasificación de imágenes obtenido mediante fine-tuning supervisado del backbone auto-supervisado `facebook/dinov2-small` de Meta. Lo publica la organización `train-org` y está pensado para clasificar imágenes de satélite del dataset EuroSAT en su variante RGB (es decir, imágenes multiespectrales Sentinel-2 convertidas a tres canales visibles). El modelo resuelve una tarea acotada de clasificación de uso del suelo (land use / land cover) y no es un modelo generativo ni conversacional.

Arquitectura y tamaño: se trata de un Vision Transformer (ViT) pequeño con 22.064.266 parámetros totales, sobre el que se ha añadido una cabeza de clasificación lineal. El repo ocupa 0,2 GB y los pesos están en formato safetensors. La model card no documenta la longitud de contexto visual ni el número de clases finales, aunque por el nombre y el dataset de origen se infiere que la cabeza está dimensionada para las clases de EuroSAT (10 categorías en la versión estándar), dato que no se confirma explícitamente en la información disponible.

Relevancia: es un ejemplo típico de modelo "pequeño, especializado y barato de servir" para teledetección. Su utilidad práctica está en pipelines de clasificación de imágenes satelitales a bajo coste, no en tareas generales de visión-lenguaje. Fue entrenado con Hugging Face Jobs sobre hardware `a10g-small`, lo que da una idea de la escala modesta del fine-tuning (500 pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) pequeño, base `facebook/dinov2-small` con cabeza de clasificación |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no documentada) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (no aplica; tarea de visión) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Modelo base | facebook/dinov2-small |
| Tamaño del repo | 0,2 GB |
| Descargas / likes | 49 / 0 |
| Fecha de creación | 2026-12-09 |
| Última actualización | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small`, un ViT auto-supervisado de Meta entrenado con destilación de características (DINOv2) sobre un corpus de imágenes a gran escala. Sobre ese backbone se ha realizado un fine-tuning supervisado con una cabeza de clasificación, usando el framework Transformers y el `Trainer` de Hugging Face. Los detalles del dataset de entrenamiento no están documentados en la model card ("unknown dataset"), aunque el nombre del modelo apunta a un subconjunto RGB de EuroSAT.

Hiperparámetros declarados: learning rate 0,0001, batch de entrenamiento 64, batch de evaluación 128, semilla 42, optimizador AdamW (`ADAMW_TORCH_FUSED`) con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 10 %, y 500 pasos de entrenamiento (aproximadamente 4,5 épocas según la tabla de resultados). No se documenta el número de tokens ni la composición exacta del dataset, ni si hubo aumentación de datos, RLHF o DPO (no aplica en clasificación). El entrenamiento se ejecutó con Hugging Face Jobs en hardware `a10g-small`.

## Capacidades

- Clasificación de imágenes de satélite en formato RGB (uso del suelo / land cover).
- Extracción de características visuales mediante el backbone ViT de DINOv2 (reutilizable para otras tareas de visión si se descarta la cabeza).
- Inferencia por lotes (batch) compatible con el pipeline `image-classification` de Transformers.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- No dispone de capacidades multilingües ni de visión-lenguaje.
- No se documentan modos especiales (thinking mode, audio, etc.).

## Casos de uso

- Clasificación de parcelas agrícolas: dado un recorte Sentinel-2 RGB, el modelo asigna una categoría de uso del suelo (cultivo, bosque, urbano, agua, etc.) con una precisión reportada del 97,75 % en validación, adecuado para inventarios agrícolas a escala regional.
- Monitorización de cambios en el territorio: procesando series temporales de imágenes, se pueden detectar transiciones de uso del suelo comparando las clases predichas entre fechas.
- Preprocesado en pipelines de teledetección: el modelo puede actuar como etiquetador automático de grandes volúmenes de recortes antes de un análisis más costoso (segmentación, detección de objetos).
- Filtrado y enriquecimiento de datasets: clasificar imágenes no etiquetadas para ampliar conjuntos de entrenamiento de otros modelos de visión.
- Prototipado rápido en investigación: al ser un ViT pequeño (22 M de parámetros) y con licencia Apache 2.0, sirve como baseline ligero para experimentos de clasificación de imágenes satelitales.
- Despliegue en entornos con recursos limitados: su tamaño reducido permite servir el modelo en CPU o en GPUs de gama baja para tareas de clasificación por lotes, sin necesidad de infraestructura pesada.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación (no se especifica el tamaño ni la composición de dicho conjunto):

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0,0702 |
| Accuracy (evaluación) | 0,9775 |

Evolución durante el entrenamiento (extracto de la tabla de la model card):

| Paso | Época | Validation loss | Accuracy |
|---|---|---|---|
| 50 | 0,4545 | 0,2068 | 0,9320 |
| 150 | 1,3636 | 0,1031 | 0,9645 |
| 250 | 2,2727 | 0,1003 | 0,9670 |
| 350 | 3,1818 | 0,0768 | 0,9770 |
| 450 | 4,0909 | 0,0687 | 0,9775 |
| 500 | 4,5455 | 0,0702 | 0,9775 |

No se han publicado resultados comparativos con otros modelos (el `model-index` está vacío). No se dispone de métricas por clase, matriz de confusión ni resultados en un test set independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22 M de parámetros; en la práctica, unos pocos cientos de MB incluyendo activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A10G, L4, A100 o H100. Para inferencia puntual, CPU es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: pipeline `image-classification` de Transformers, Hugging Face Inference Endpoints (tag `endpoints_compatible`), TorchServe o exportación a ONNX. No se documenta soporte para vLLM, llama.cpp ni Ollama (no aplican a un clasificador de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Contexto / resolución | Rendimiento reportado |
|---|---|---|---|---|---|
| dinov2-small-image-classification-eurosat-rgb-subset | 22,06 M | Clasificación EuroSAT RGB | apache-2.0 | no disponible | Accuracy 0,9775 (validación) |
| facebook/dinov2-small | 22,1 M aprox. | Backbone auto-supervisado (features) | apache-2.0 | no disponible | No es clasificador directo |
| ResNet-50 (baseline clásico) | 25,6 M | Clasificación de imágenes | BSD-3 / MIT según implementación | 224×224 típico | Depende del fine-tuning |
| ViT-base (patch 16) | 86 M | Clasificación de imágenes | Apache 2.0 (según checkpoint) | 224×224 típico | Depende del fine-tuning |

La comparación es orientativa: no hay datos públicos que permitan comparar directamente este checkpoint con alternativas sobre el mismo split de EuroSAT. El `model-index` del autor está vacío y no se aportan métricas de terceros.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: la model card indica "unknown dataset", por lo que no se puede verificar la composición, el split ni la posible fuga de datos entre entrenamiento y evaluación.
- Métricas solo en validación: no hay resultados en un test set independiente; la accuracy de 0,9775 puede no generalizar a imágenes de otras regiones, sensores o condiciones atmosféricas.
- Dominio restringido: entrenado para EuroSAT RGB; su rendimiento fuera de ese dominio (otras resoluciones, otras bandas espectrales, imágenes no satelitales) es incierto.
- Sin información sobre sesgos: no se documentan sesgos geográficos, estacionales ni de clase; EuroSAT está centrado en Europa, lo que puede limitar su uso en otras regiones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del modelo base y del dataset EuroSAT para usos derivados.
- Sin documentación de la cabeza de clasificación: no se detalla el número de clases ni el mapeo etiqueta-índice, lo que complica su integración directa en producción sin inspeccionar el `config.json`.
- Modelo de nicho con muy poca tracción (49 descargas, 0 likes): no hay comunidad ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/train-org/dinov2-small-image-classification-eurosat-rgb-subset
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Paper DINOv2 (referencia del backbone): https://arxiv.org/abs/2304.07193
- Repositorio DINOv2 de Meta: https://github.com/facebookresearch/dinov2
- Dataset EuroSAT (referencia): https://github.com/phelber/EuroSAT
- Paper EuroSAT: https://arxiv.org/abs/1709.00029
