# train-org/dinov2-small-image-classification-eurosat-rgb-subset

## Resumen

`dinov2-small-image-classification-eurosat-rgb-subset` es un modelo de clasificación de imágenes obtenido mediante fine-tuning de `facebook/dinov2-small`, el backbone ViT auto-supervisado de Meta. Lo publica el usuario `train-org` y está pensado para clasificar imágenes de satélite del dataset EuroSAT en su variante RGB. El modelo resuelve una tarea concreta: asignar una de las clases de uso del suelo (bosque, cultivo, urbano, agua, etc.) a un recorte de imagen satelital.

Técnicamente es un transformer de visión (ViT-S/14) con 22,06 millones de parámetros, cabeza de clasificación lineal y pesos en safetensors. El entrenamiento se realizó con Hugging Face Jobs sobre hardware `a10g-small` durante 500 pasos, con un learning rate de 1e-4, optimizador AdamW fused y scheduler coseno. El resultado declarado en la model card es una accuracy de 0,9805 sobre el conjunto de evaluación.

Su relevancia es acotada: no es un modelo de propósito general ni compite con los grandes modelos multimodales, sino un clasificador especializado y ligero (0,1 GB de repo) que puede desplegarse en CPU o GPU modesta para tareas de teledetección. Es útil como ejemplo de fine-tuning reproducible de DINOv2 y como componente en pipelines de análisis geoespacial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14), backbone DINOv2 + cabeza de clasificación |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización no documentada) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small`, un ViT pequeño (embedding de 384 dimensiones, 12 capas, patch size 14) preentrenado con destilación auto-supervisada sobre imágenes naturales. Sobre ese backbone se añade una cabeza de clasificación y se hace fine-tuning supervisado para la tarea de clasificación de escenas en EuroSAT RGB.

El entrenamiento se ejecutó con Hugging Face Jobs en una `a10g-small`, con batch de 64, batch de evaluación de 128, semilla 42, AdamW fused (betas 0,9/0,999, epsilon 1e-08), scheduler coseno con warmup del 10 % y 500 pasos totales (aproximadamente 4,5 épocas). La loss de entrenamiento bajó de 0,4487 a 0,0923 y la accuracy de validación pasó de 0,93 a 0,9805. No se documenta composición del dataset, número de tokens ni uso de RLHF/DPO, que no aplican a este tipo de modelo. Tampoco se detalla ninguna innovación técnica adicional más allá del propio preentrenamiento DINOv2.

## Capacidades

- Clasificación de imágenes satelitales en la variante RGB de EuroSAT (escenas de uso del suelo).
- Extracción de representaciones visuales mediante el backbone DINOv2 (embeddings de 384 dimensiones).
- Inferencia sobre imágenes individuales o lotes mediante `transformers` (`AutoModelForImageClassification`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües, de texto, audio ni vídeo.
- No dispone de modo thinking ni de generación de texto.

## Casos de uso

- Clasificación de recortes Sentinel-2 en pipelines de teledetección: el modelo asigna una clase de uso del suelo a cada tile, integrándose en flujos batch con `transformers` para inventariar cobertura terrestre.
- Preetiquetado de datasets geoespaciales: sirve para generar etiquetas preliminares sobre imágenes nuevas que luego se revisan manualmente, reduciendo el coste de anotación.
- Filtrado y enrutado de imágenes en catálogos: descartar o agrupar escenas por tipo (agua, urbano, bosque) antes de pasarlas a modelos más caros.
- Prototipado rápido en investigación: al ser un ViT-S de 22 M de parámetros, permite experimentar con fine-tuning y evaluación en una sola GPU consumer.
- Despliegue en el borde o en CPU: su tamaño reducido (0,1 GB) permite servir el clasificador en entornos con recursos limitados, como estaciones de recepción de imágenes.
- Baseline para comparativas de modelos de teledetección: sirve como referencia ligera frente a clasificadores más grandes en experimentos de EuroSAT.
- Extracción de features para búsqueda por similitud: usar los embeddings del backbone para recuperar imágenes visualmente parecidas en un archivo satelital.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluación (no se especifica el tamaño ni la composición exacta de dicho conjunto):

| Metrica | Valor |
|---|---|
| Loss de evaluación | 0,0661 |
| Accuracy | 0,9805 |

Evolución durante el entrenamiento (extracto de la model card):

| Paso | Epoch | Validation loss | Accuracy |
|---|---|---|---|
| 50 | 0,4545 | 0,2169 | 0,9300 |
| 250 | 2,2727 | 0,0946 | 0,9690 |
| 400 | 3,6364 | 0,0765 | 0,9760 |
| 500 | 4,5455 | 0,0661 | 0,9805 |

El `model-index` del autor no incluye resultados adicionales (lista vacía). No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) porque no aplican a este modelo; no se dispone de comparación numérica con otros clasificadores en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo completo (22 M de parámetros); en la práctica, unos pocos cientos de MB incluyendo activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se hizo en `a10g-small` (24 GB), pero es sobredimensionada para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con PyTorch, `optimum`/ONNX Runtime para CPU, y endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta soporte GGUF ni llama.cpp (no aplica a un ViT de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2-small-image-classification-eurosat-rgb-subset | 22,06 M | Clasificación EuroSAT RGB | Imagen (ViT-S/14) | apache-2.0 | Hugging Face |
| facebook/dinov2-small | 22,06 M | Backbone visual auto-supervisado | Imagen (ViT-S/14) | apache-2.0 | Hugging Face |
| facebook/dinov2-base | ~86 M | Backbone visual auto-supervisado | Imagen (ViT-B/14) | apache-2.0 | Hugging Face |

La comparación con clasificadores específicos de EuroSAT (ResNet, EfficientNet, etc.) no está disponible en la información proporcionada. El modelo se diferencia de `facebook/dinov2-small` únicamente por la cabeza de clasificación y el fine-tuning; frente a `dinov2-base` ofrece menor tamaño a costa de menor capacidad representacional.

## Limitaciones y advertencias

- La model card indica explícitamente "More information needed" en descripción, usos previstos y datos de entrenamiento; no hay documentación sobre la composición del dataset ni sobre posibles sesgos.
- El nombre sugiere un subconjunto de EuroSAT RGB, pero el autor no confirma el número de clases ni el tamaño del conjunto de evaluación; la accuracy de 0,9805 debe interpretarse con cautela hasta conocer la partición exacta.
- Al ser un clasificador especializado, no generaliza a dominios fuera de imágenes satelitales RGB similares a EuroSAT; su uso en otras resoluciones o sensores no está validado.
- No procesa texto ni tiene capacidades generativas; no es adecuado para tareas multimodales o de razonamiento.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de robustez; conviene validar en el dominio objetivo antes de producción.
- El modelo se actualizó por última vez en diciembre de 2026 con cero descargas y cero likes; no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/train-org/dinov2-small-image-classification-eurosat-rgb-subset
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Repositorio DINOv2 (Meta): no disponible en la información proporcionada
- Paper DINOv2: no disponible en la información proporcionada
- Dataset EuroSAT: no disponible en la información proporcionada
