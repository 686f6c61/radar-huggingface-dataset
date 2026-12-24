# turhancan97/visbench-scene_parsing-dinov2_vitb14

## Resumen

`turhancan97/visbench-scene_parsing-dinov2_vitb14` es una sonda de clasificación (probe head) entrenada por `turhancan97` sobre características congeladas de `dinov2_vitb14`, un ViT-B/14 de DINOv2 con aproximadamente 86 millones de parámetros. No es un modelo generativo ni un backbone: es un módulo lineal pequeño (dimensión oculta 512, 40 clases, función de pérdida cross-entropy, AdamW) que se ajusta sobre las características extraídas por el backbone para medir qué información de *scene parsing* de alto nivel contienen esas representaciones.

El propósito es de evaluación interpretativa dentro del banco de pruebas VisBench: comprobar qué puede extraerse de un backbone congelado mediante una sonda entrenada, no desplegar un segmentador en producción. Es relevante para investigadores que comparan backbones visuales y necesitan métricas controladas de separabilidad de features, además de reproducibilidad exacta de la configuración de entrenamiento.

Los resultados publicados por el autor son: `mean_acc` 0,6327, `miou` 0,5036, `miou_per_image` 0,3357 y `pixel_acc` 0,7421. El repositorio ocupa 0,0 GB y no incluye pesos de backbone, solo los de la sonda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (probe head) sobre características congeladas de `dinov2_vitb14` |
| Parametros totales | No disponible (el backbone no se incluye en el repositorio; el repo ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (no especificado en la model card) |

Datos adicionales relevantes:

| Parametro | Valor |
|---|---|
| Backbone | `dinov2_vitb14` |
| Backbone key | `dinov2/dinov2_vitb14/224/7764ea0f912e` |
| Tarea | `scene_parsing` (high_level) |
| Pooling | `mean` (solicitado `mean`) |
| Feature mode | `dense_only` |
| Layers | `None` |
| Numero de clases | 40 |
| Head | `linear`, `hidden_dim` 512 |
| Libreria | `visbench` |
| Fecha de creacion | 2026-11-25 |
| Ultima actualizacion | 2026-12-18 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La sonda es un módulo lineal de 40 clases que se alimenta de features densas (sin pooling global) extraídas de `dinov2_vitb14` a resolución 224, agregadas con `pooling=mean` y `feature_mode=dense_only` y sin selección de capas (`layers=None`). El entrenamiento utiliza cross-entropy con `ignore_index=-1`, optimizador AdamW, `learning_rate` 0,0005, `weight_decay` 0,0001, `batch_size` 8, 10 épocas y 1,5 épocas de warmup; se aplica estandarización de features (`standardize=True`) y la métrica mIoU se reduce con `miou_reduction=dataset_and_per_image`. El protocolo de evaluación es `visbench_scene_parsing+std`.

El backbone se mantiene congelado durante todo el ajuste. No hay datos publicados sobre número de tokens, composición del dataset de entrenamiento, ni sobre uso de RLHF o DPO (no aplica a una sonda supervisada). El autor advierte explícitamente que las ponderaciones se ajustaron sobre `pooling=mean` y `feature_mode=dense_only` y que la carga contra cualquier otra configuración u otro backbone es rechazada por la librería, porque el fallo sería silencioso (mismas formas de tensor, resultado numéricamente erróneo).

## Capacidades

- Segmentación de escenas de alto nivel por píxel con 40 clases, mediante clasificación lineal sobre features densas de DINOv2.
- Extracción de información semántica a nivel de píxel a partir de features congeladas, útil para medir la calidad representacional de un backbone.
- Reproducción exacta del protocolo de entrenamiento y evaluación de VisBench (`visbench_scene_parsing+std`).
- Integración directa con la librería `visbench` y con el hub de probetas mediante `load_probe_from_hub`.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, soporte multilingüe, visión multimodal ni modo de razonamiento; no es un modelo de propósito general.

## Casos de uso

- Evaluación comparativa de backbones visuales: entrenar y evaluar sondas equivalentes sobre distintos backbones (por ejemplo DINOv2 ViT-B, ViT-S, ViT-L) con el mismo protocolo para cuantificar diferencias brutas en `miou` y `pixel_acc`.
- Investigación en representaciones visuales congeladas: analizar cuánta información de *scene parsing* está linealmente accesible en las features de `dinov2_vitb14` sin fine-tuning del backbone, gracias a las métricas `mean_acc`, `miou`, `miou_per_image` y `pixel_acc`.
- Selección de backbone para pipelines de segmentación semántica: usar el resultado de la sonda como cribado rápido antes de invertir cómputo en un fine-tuning completo del Vit-B/14 u otro backbone mayor.
- Integración en pipelines de VisBench: cargar la sonda con `load_probe_from_hub` para reproducir exactamente las cifras publicadas en informes internos o artículos.
- Aprendizaje activo y selección de datos: la ponderación `miou_per_image` permite priorizar imágenes con bajo rendimiento para revisión manual.
- Auditoría de compatibilidad de features: el mecanismo de rechazo de carga contra configuraciones no coincidentes evita resultados falsos en bancos de pruebas automatizados.
- Docencia y prototipado de evaluación de visión: ejemplo mínimo de sonda lineal (head `linear`, 40 clases, 10 épocas) para explicar por qué el pooling y el modo de features condicionan los resultados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| `mean_acc` | 0,6327 |
| `miou` | 0,5036 |
| `miou_per_image` | 0,3357 |
| `pixel_acc` | 0,7421 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- No hay datos de VRAM para la sonda en la informacion disponible. El repositorio ocupa 0,0 GB; el coste real viene del backbone `dinov2_vitb14` que debe cargarse aparte para extraer features.
- Los requisitos de GPU dependen del backbone y del tamaño de las imágenes; no están documentados en la información proporcionada.
- Opciones de despliegue: carga mediante `visbench.get_backbone("dinov2_vitb14")` y `load_probe_from_hub(...)`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una sonda de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Tarea | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `turhancan97/visbench-scene_parsing-dinov2_vitb14` | Sonda lineal entrenada | `dinov2_vitb14` | `scene_parsing` (40 clases) | `mean_acc` 0,6327; `miou` 0,5036; `miou_per_image` 0,3357; `pixel_acc` 0,7421 | no disponible | Hugging Face (repo `visbench`) |
| `dinov2_vitb14` (facebookresearch) | Backbone ViT-B/14 | — | Representaciones visuales genéricas | no disponible | no disponible en esta informacion | Hugging Face |
| Otras sondas de VisBench para `scene_parsing` y otros backbones | Sonda lineal | no disponible | `scene_parsing` | no disponible en esta informacion | no disponible | Hugging Face |
| Segmentadores densos supervisados (por ejemplo segformer, Mask2Former) | Modelos de segmentación semántica completa | propios | segmentación semántica | no disponible en esta informacion | no disponible | Hugging Face |

La comparativa con segmentadores densos no es homogénea: esta sonda no produce segmentación entrenando el backbone, solo evalúa features congeladas.

## Limitaciones y advertencias

- No es un modelo desplegable para producción: es una sonda de evaluación; no incluye el backbone ni peso de segmentación entrenado de extremo a extremo.
- Solo funciona con `dinov2_vitb14` usando `pooling=mean` y `feature_mode=dense_only`; con otros backbones u otras configuraciones la librería rechaza la carga. Cambiar pooling o feature mode podría producir formas de tensor compatibles y métricas erróneas de forma silenciosa.
- No se especifica la licencia del repositorio, por lo que no puede confirmarse su uso comercial; el autor tampoco indica restricciones.
- No se publican datos de sesgo, idiomas ni dominio de imágenes de entrenamiento; las 40 clases siguen una taxonomía de *scene parsing* de alto nivel no detallada aquí.
- No hay resultados de comparación con otras sondas o backbones en la información disponible; los valores `miou` 0,5036 y `miou_per_image` 0,3357 indican un rendimiento moderado que depende de la resolución 224 y del pooling medio.
- Repositorio con 0 descargas y 0 likes: no hay evidencia pública de uso o validación externa.
- Los resultados dependen de la estandarización de features (`standardize=True`) y de 10 épocas con 1,5 de warmup; cambios en estos hiperparámetros invalidan la reproducibilidad de las cifras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turhancan97/visbench-scene_parsing-dinov2_vitb14
- Código VisBench: https://github.com/turhancan97/VisBench
- Backbone DINOv2: https://huggingface.co/facebookresearch/dinov2
