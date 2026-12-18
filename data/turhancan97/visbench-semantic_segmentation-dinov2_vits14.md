# turhancan97/visbench-semantic_segmentation-dinov2_vits14

## Resumen

`visbench-semantic_segmentation-dinov2_vits14` es una cabeza de sondeo (probe head) lineal entrenada por el usuario turhancan97 dentro del proyecto VisBench. No es un modelo de segmentacion autonomo ni un backbone: es un modulo pequeno que se ajusta sobre caracteristicas congeladas de `dinov2_vits14` para medir que informacion semantica contienen esas representaciones. La tarea evaluada es segmentacion semantica de alto nivel con 21 clases, y el probe se entrena con pooling `mean` y modo de caracteristicas `dense_only`.

Su relevancia es metodologica mas que aplicada: permite cuantificar la calidad de las representaciones de DINOv2 en una tarea densa concreta sin reentrenar el backbone, y sirve como referencia reproducible dentro del protocolo `visbench_semantic_seg+std`. El repo ocupa 0.0 GB y esta etiquetado con la libreria `visbench`, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (probe) sobre backbone congelado `dinov2_vits14` |
| Parametros totales | No disponible (cabeza lineal con `hidden_dim` 512 y 21 clases; cifra exacta no publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de 224 px segun la clave del backbone) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (vision) |
| Licencia | No disponible |
| Formato de pesos | No disponible (pesos cargados via `visbench.hub.load_probe_from_hub`) |

## Arquitectura y entrenamiento

El componente entrenado es una cabeza lineal con `hidden_dim` 512 y `num_classes` 21, acoplada a caracteristicas congeladas de `dinov2_vits14` extraidas con `pooling=mean` y `feature_mode=dense_only`, sin seleccion de capas (`layers: None`). La clave de backbone asociada es `dinov2/dinov2_vits14/224/7764ea0f912e`, y la carga contra cualquier otro backbone se rechaza de forma explicita para evitar fallos silenciosos.

El entrenamiento se realizo con `batch_size` 8, 10 epocas, `warmup_epochs` 1.5, optimizador AdamW, `lr` 0.0005, `weight_decay` 0.0001, funcion de perdida `cross_entropy`, `ignore_index` -1, estandarizacion activada y protocolo `visbench_semantic_seg+std`. La reduccion de mIoU se calcula tanto a nivel de dataset como por imagen (`dataset_and_per_image`).

## Capacidades

- Segmentacion semantica densa de 21 clases sobre caracteristicas de DINOv2 ViT-S/14.
- Evaluacion de representaciones: mide la lineal separabilidad de las features del backbone congelado.
- Reproducibilidad: hiperparametros y protocolo completos publicados en la model card.
- Integracion con la libreria VisBench mediante `load_probe_from_hub`.
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales fuera de la vision.
- No es un modelo generativo: no produce texto ni descripciones.

## Casos de uso

- Evaluacion de backbones de vision: usar el probe para comparar la calidad de features de DINOv2 ViT-S/14 frente a otros backbones bajo el mismo protocolo `visbench_semantic_seg+std`.
- Investigacion en representaciones: medir cuanto conocimiento semantico denso esta linealmente accesible en las features congeladas, sin coste de fine-tuning del backbone.
- Linea base en experimentos de segmentacion: establecer un punto de referencia rapido (10 epocas, cabeza lineal) antes de probar cabezas mas complejas o backbones mayores.
- Validacion de pipelines de extraccion de features: comprobar que el pooling (`mean`) y el modo (`dense_only`) producen caracteristicas consistentes antes de lanzar experimentos costosos.
- Docencia y formacion: ejemplo minimo y reproducible de sondeo lineal sobre un transformer de vision preentrenado.
- Control de regresion en VisBench: detectar cambios en la extraccion de features del backbone que degraden las metricas del probe.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `mean_acc` | 0.8660 |
| `miou` | 0.7494 |
| `miou_per_image` | 0.6707 |
| `pixel_acc` | 0.9302 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de una cabeza lineal sobre un ViT-S/14 (backbone pequeno, ~21-22 M de parametros), la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para el backbone y el probe; no se publican requisitos oficiales.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: carga mediante la libreria VisBench (`visbench.get_backbone` y `load_probe_from_hub`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada otros probes de segmentacion semantica comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Solo funciona con el backbone `dinov2_vits14` y la configuracion exacta (`pooling=mean`, `feature_mode=dense_only`); la carga con otro backbone se rechaza.
- No es un modelo autonomo: requiere descargar y ejecutar el backbone DINOv2 ViT-S/14.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- El repo aparece con 0.0 GB y 0 descargas; conviene verificar la integridad y disponibilidad real de los pesos antes de usarlo en produccion.
- Al ser una cabeza lineal, su rendimiento esta acotado por la lineal separabilidad de las features congeladas; no se beneficia de fine-tuning.
- Riesgo de alucinacion no aplica (no es generativo), pero si de interpretacion erronea de metricas si se usa con un pooling distinto al entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-semantic_segmentation-dinov2_vits14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
