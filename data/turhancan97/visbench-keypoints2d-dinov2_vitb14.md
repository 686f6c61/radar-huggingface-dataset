# turhancan97/visbench-keypoints2d-dinov2_vitb14

## Resumen

`turhancan97/visbench-keypoints2d-dinov2_vitb14` no es un modelo de lenguaje ni una red neuronal completa, sino una cabeza de sondeo (probe head) lineal entrenada sobre las características congeladas de `dinov2_vitb14`. Forma parte del proyecto VisBench, un marco de evaluación que mide qué información contienen realmente las representaciones de un backbone visual congelado. El probe resuelve una tarea concreta de regresión de puntos clave 2D (`keypoints2d`, categoría `low_level`).

Su relevancia es metodológica: permite cuantificar de forma reproducible la capacidad de las características de DINOv2 ViT-B/14 para localizar puntos clave, sin reentrenar el backbone. La cabeza se ajustó con pooling `mean` y modo de características `dense_only`, y el cargador rechaza cualquier backbone distinto para evitar resultados silenciosamente incorrectos. El repositorio ocupa 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo lineal (probe head) sobre backbone congelado `dinov2_vitb14` |
| Parametros totales | No disponible (solo se indica `hidden_dim`: 512 para la cabeza; el backbone no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo visual; entrada de imagen 224 px segun la clave del backbone `dinov2/dinov2_vitb14/224/7764ea0f912e`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica; tarea visual) |
| Licencia | No disponible |
| Formato de pesos | No disponible (cargado mediante `visbench.hub.load_probe_from_hub`) |

## Arquitectura y entrenamiento

El artefacto es una cabeza lineal (`head: linear`, `hidden_dim: 512`, `activation: identity`) que se aplica sobre las características de `dinov2_vitb14` extraidas con `pooling=mean` y `feature_mode=dense_only`, sin selección de capas (`layers: None`). El backbone permanece congelado; solo se entrena la cabeza.

El ajuste se realizó durante 10 épocas (`epochs: 10`) con `batch_size: 8`, optimizador AdamW (`lr: 0.0005`, `weight_decay: 0.0001`), `warmup_epochs: 1.5`, pérdida L1 (`loss: l1`), estandarización activada (`standardize: True`) y el protocolo `visbench_keypoint2d_regression+std`. No se dispone de información sobre el conjunto de datos de entrenamiento, su composición ni el número de muestras.

## Capacidades

- Regresión de puntos clave 2D sobre imágenes, evaluando la información contenida en las características de DINOv2 ViT-B/14.
- Medición reproducible de la calidad de representaciones mediante métricas de correlación, MAE y RMSE.
- Carga programática a través de `visbench.hub.load_probe_from_hub`, con verificación estricta del backbone, el pooling y el modo de características.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de pensamiento, visión generativa, audio ni otras modalidades.

## Casos de uso

- Evaluación de representaciones visuales: usar el probe para medir cuánta información de puntos clave 2D capturan las características de `dinov2_vitb14` antes de decidir si conviene ajustar el backbone.
- Comparación de backbones: ejecutar el mismo protocolo VisBench sobre distintos modelos congelados para comparar su capacidad de localización de puntos clave con métricas homogéneas.
- Selección de configuración de pooling: validar si `pooling=mean` con `dense_only` es adecuada frente a otras variantes antes de invertir en entrenamiento completo.
- Reproducción de experimentos: replicar exactamente el ajuste con los hiperparámetros documentados (`lr`, `epochs`, `loss`, `standardize`) para verificar resultados publicados.
- Análisis de techo de rendimiento: comparar las métricas del probe (`keypoint_correlation`, `mae`, `rmse`) con las métricas de techo (`ceiling_*`) para estimar el margen de mejora disponible.
- Integración en pipelines de investigación: incorporar el probe como componente de diagnóstico en flujos de VisBench para auditar modelos visuales antes de desplegarlos en tareas de detección de puntos clave.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `ceiling_keypoint_correlation` | 0.6877 |
| `ceiling_mae` | 0.8917 |
| `ceiling_rmse` | 1.8568 |
| `keypoint_correlation` | 0.2720 |
| `mae` | 1.0952 |
| `rmse` | 2.5143 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,0 GB y la cabeza es lineal con `hidden_dim` 512, por lo que el consumo dominante proviene del backbone `dinov2_vitb14` cargado aparte.
- GPU recomendadas: no disponible; al ser un backbone ViT-B/14 de 224 px, es habitual ejecutarlo en GPU consumer, pero no se confirma en la información proporcionada.
- Cabe en GPU consumer: no disponible (depende del backbone, no del probe).
- Opciones de despliegue: carga mediante la librería `visbench` (`visbench.get_backbone` y `visbench.hub.load_probe_from_hub`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye probes comparables ni resultados de otros backbones bajo el mismo protocolo.

## Limitaciones y advertencias

- Solo funciona con el backbone `dinov2_vitb14` y con `pooling=mean` y `feature_mode=dense_only`; el cargador rechaza otras combinaciones porque el fallo sería silencioso (formas correctas y resultado plausible pero erróneo).
- No es un modelo autónomo: requiere cargar el backbone por separado.
- La licencia no está declarada, por lo que el uso comercial queda sin garantías hasta confirmarla con el autor.
- El rendimiento reportado (`keypoint_correlation` 0.2720) es notablemente inferior al techo (`ceiling_keypoint_correlation` 0.6877), lo que indica margen de mejora considerable en la tarea.
- No hay información sobre sesgos, idiomas ni dominio de entrenamiento del probe.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-keypoints2d-dinov2_vitb14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
