# turhancan97/visbench-scene_parsing-dinov2_vits14

## Resumen

`turhancan97/visbench-scene_parsing-dinov2_vits14` es una cabeza de sondeo (probe head) lineal entrenada sobre las características congeladas del backbone de visión `dinov2_vits14`, dentro del framework VisBench. No es un modelo generativo ni un backbone: es un módulo pequeño que se ajusta encima de las características del backbone para medir qué información geométrica y semántica codifican, en concreto para la tarea de *scene parsing* (segmentación semántica de escenas) con 40 clases.

Lo publica el usuario `turhancan97` como artefacto de investigación reproducible asociado al repositorio GitHub de VisBench. Su relevancia es metodológica: permite obtener métricas de referencia sobre un backbone concreto (`dinov2_vits14`, pooling `mean`, modo `dense_only`) y comparar distintos backbones o configuraciones de extracción de características con un protocolo estandarizado (`visbench_scene_parsing+std`).

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repositorio reportado es de 0.0 GB, coherente con un fichero de pesos de cabeza lineal muy pequeño (la cabeza tiene `hidden_dim` 512 y 40 clases).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (probe) sobre características congeladas de `dinov2_vits14` (ViT-S/14, DINOv2) |
| Parametros totales | no disponible (cabeza lineal de 512 dimensiones ocultas y 40 clases; el backbone no forma parte del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tarea de visión; backbone `dinov2_vits14` a resolución 224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible en la información proporcionada (artefacto consumido vía `visbench.hub.load_probe_from_hub`) |

## Arquitectura y entrenamiento

La cabeza es una capa lineal que se ajusta sobre las características extraídas de `dinov2_vits14` con `pooling=mean` y `feature_mode=dense_only`, sin selección de capas (`layers=None`). El backbone permanece congelado; las etiquetas corresponden a 40 clases de *scene parsing* con `ignore_index=-1`.

El entrenamiento se realizó con `batch_size=8`, `epochs=10`, `warmup_epochs=1.5`, optimizador AdamW, `lr=0.0005`, `weight_decay=0.0001`, pérdida `cross_entropy` y estandarización de características activada (`standardize=True`). El protocolo es `visbench_scene_parsing+std` y el cálculo de mIoU usa reducción `dataset_and_per_image`. No se reporta número de tokens ni composición de dataset (es un framework de visión, no de lenguaje) ni fases de RLHF/DPO.

Una salvaguarda técnica destacable es la clave de backbone `dinov2/dinov2_vits14/224/7764ea0f912e`: la carga contra un backbone distinto se rechaza explícitamente, porque una cabeza ajustada con un pooling y alimentada con otro produce formas correctas y métricas plausibles pero erróneas.

## Capacidades

- Segmentación semántica de escenas (*scene parsing*) sobre imágenes, con 40 clases de salida.
- Evaluación de características visuales de un backbone concreto mediante protocolo de sondeo estandarizado.
- Prioriza la reproducibilidad: parámetros de entrenamiento y clave de backbone documentados.
- Sin soporte de generación de texto, código, matemáticas, tool calling ni agentes (no es un modelo de lenguaje).
- Sin capacidades multilingües ni modo de razonamiento extendido.
- No incluye visión generativa ni audio.

## Casos de uso

- **Análisis comparativo de backbones de visión**: usar esta cabeza como referencia para comparar `dinov2_vits14` frente a otros backbones de VisBench en la tarea `scene_parsing`, midiendo si las diferencias de mIoU provienen de las características y no de variaciones en el protocolo.
- **Investigación en representaciones visuales**: cuantificar qué información semántica a nivel de píxel están codificando las características densas de DINOv2 ViT-S/14 sin reentrenar el backbone.
- **Prototipado rápido de segmentación de escenas**: cargar la cabeza con `load_probe_from_hub` para obtener una segmentación de 40 clases sobre escenas antes de invertir en un modelo de segmentación completo.
- **Validación reproducible de pipelines**: integrar la cabeza y el protocolo `visbench_scene_parsing+std` como test de regresión al cambiar la extracción de características o la versión de VisBench.
- **Selección de pooling y modo de características**: comparar `mean` frente a otras estrategias de pooling evaluando la misma tarea con cabezas equivalentes, usando la clave de backbone como control.
- **Benchmarking interno**: establecer una línea base cuantitativa (mIoU 0.4654, pixel_acc 0.7173) contra la que medir modelos propietarios o fine-tuned en el mismo conjunto de evaluación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mean_acc | 0.5937 |
| miou | 0.4654 |
| miou_per_image | 0.3085 |
| pixel_acc | 0.7173 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente, pero la cabeza es un módulo lineal pequeño (512 dimensiones ocultas, 40 clases); el consumo dominante es el del backbone `dinov2_vits14` (~21M parámetros) y las activaciones a resolución 224.
- GPU recomendadas: cualquier GPU con suficientes recursos para ejecutar `dinov2_vits14`; el entrenamiento reportado usó `batch_size=8` y 10 epochs, viable en GPU consumer.
- Cabe en GPU consumer: sí, con `dinov2_vits14` a 224 y batch moderado.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aplican a un probe de visión); el acceso es vía `visbench.hub.load_probe_from_hub` y el repositorio GitHub de VisBench.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Metrica principal (mIoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este probe (`visbench-scene_parsing-dinov2_vits14`) | `dinov2_vits14` | scene_parsing (40 clases) | 0.4654 | no disponible | Hugging Face (0 descargas) |
| Otros probes de VisBench | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Modelos de segmentación semántica completos (p. ej. DEC, SegFormer) | no aplica | segmentación semántica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- **Dependencia estricta del backbone**: solo funciona con `dinov2_vits14` en la configuración `pooling=mean` y `feature_mode=dense_only`; contra otro backbone la carga se rechaza porque la salida sería plausible pero incorrecta.
- **No es un modelo generativo**: no sirve para texto, razonamiento, código ni agentes.
- **Métricas modestas**: mIoU de 0.4654 y mIoU por imagen de 0.3085 indican un rendimiento limitado en segmentación densa; adecuado para sondeo, no para producción de alta precisión.
- **Licencia no disponible**: no se puede confirmar el uso comercial; hay que contactar con el autor antes de integrarlo en producto.
- **Riesgo de alucinación**: no aplica en sentido de lenguaje; sí existe el riesgo de métricas engañosas si se malinterpreta el protocolo o se compara con backbones distintos.
- **Sin datos de idioma ni sesgos**: al ser un modelo de visión, los sesgos dependen del dataset de entrenamiento de DINOv2 y del conjunto de evaluación de VisBench, no documentados aquí.
- **Adopción nula**: 0 descargas y 0 likes en el momento de la consulta; el artefacto es de investigación y no está validado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-scene_parsing-dinov2_vits14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
