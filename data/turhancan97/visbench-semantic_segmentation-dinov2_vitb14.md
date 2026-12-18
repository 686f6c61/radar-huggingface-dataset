# turhancan97/visbench-semantic_segmentation-dinov2_vitb14

## Resumen

`turhancan97/visbench-semantic_segmentation-dinov2_vitb14` es una cabeza de sondeo (*probe head*) entrenada, no un modelo de visión completo ni un backbone. La publica el usuario `turhancan97` dentro del proyecto VisBench, un marco de evaluación que ajusta módulos pequeños sobre características congeladas de backbones de visión para medir qué información contienen esas representaciones.

En concreto, esta cabeza se ha ajustado sobre las características de `dinov2_vitb14` (ViT-B/14 de DINOv2) para la tarea de segmentación semántica de alto nivel, con 21 clases. Su utilidad es metodológica: permite cuantificar de forma reproducible cuánta información semántica a nivel de píxel llevan las características de DINOv2 sin reentrenar el backbone.

El repositorio ocupa 0.0 GB, no registra descargas ni likes y la model card no declara licencia ni idiomas. Es relevante únicamente como artefacto de evaluación reproducible dentro del ecosistema VisBench, no como modelo desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (*probe head*) sobre características congeladas de `dinov2_vitb14` (ViT-B/14) |
| Parametros totales | No disponible (cabeza lineal con `hidden_dim` 512 y 21 clases; el backbone no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 224x224 segun la clave del backbone) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de visión, sin componente de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Pesos del repositorio VisBench (no se especifica safetensors ni GGUF; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

La cabeza es un módulo lineal (`head: linear`) con dimensión oculta de 512 y 21 clases, ajustado sobre características extraídas de `dinov2_vitb14` con `pooling=mean` y `feature_mode=dense_only`, sin selección de capas (`layers: None`). El backbone permanece congelado durante todo el ajuste; solo se entrena la cabeza.

El entrenamiento usó `cross_entropy` con `ignore_index=-1`, optimizador AdamW, `lr=0.0005`, `weight_decay=0.0001`, `batch_size=8`, 10 épocas con 1.5 épocas de calentamiento, estandarización de características (`standardize=True`) y protocolo `visbench_semantic_seg+std`. La métrica de mIoU se reduce tanto a nivel de dataset como por imagen (`miou_reduction: dataset_and_per_image`). La carga de los pesos contra cualquier backbone distinto de `dinov2_vitb14` con el mismo pooling se rechaza explícitamente para evitar fallos silenciosos.

## Capacidades

- Segmentación semántica densa de 21 clases sobre imágenes de entrada de 224x224 (según la clave del backbone `dinov2/dinov2_vitb14/224/7764ea0f912e`).
- Evaluación de la calidad de las representaciones de DINOv2 mediante sondeo lineal congelado.
- Integración con la librería `visbench` mediante `load_probe_from_hub`, que valida el backbone y el pooling antes de cargar los pesos.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación comparativa de backbones de visión: usar esta cabeza para medir la calidad de las características de `dinov2_vitb14` en segmentación semántica y compararla con otros backbones bajo el mismo protocolo VisBench.
- Reproducción de resultados de investigación: replicar las métricas publicadas (`mean_acc` 0.8776, `miou` 0.7646) con los hiperparámetros documentados para validar pipelines de sondeo.
- Análisis de representaciones: estudiar qué información semántica a nivel de píxel capturan las características densas de DINOv2 con pooling medio.
- Línea base (*baseline*) en experimentos de segmentación: servir como referencia rápida y barata (cabeza lineal sobre características congeladas) frente a modelos ajustados de extremo a extremo.
- Docencia y formación: ilustrar el concepto de *linear probing* en visión por computador con un artefacto pequeño y reproducible.
- Integración en pipelines de VisBench: alimentar informes automáticos de evaluación de backbones dentro de un flujo de experimentación.

## Benchmarks y rendimiento

Resultados reportados en la model card:

| Metrica | Valor |
|---|---|
| `mean_acc` | 0.8776 |
| `miou` | 0.7646 |
| `miou_per_image` | 0.6360 |
| `pixel_acc` | 0.9341 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de una cabeza lineal sobre un ViT-B/14 congelado, el consumo lo determina casi por completo el backbone `dinov2_vitb14` (ViT-Base, ~86 M de parámetros) y el tamaño de lote de inferencia.
- GPU recomendadas: cualquier GPU con memoria suficiente para ViT-B/14 a 224x224; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: previsiblemente sí (ViT-B/14 es un backbone de tamaño base), aunque no hay datos oficiales de VRAM en la model card.
- Opciones de despliegue: carga mediante la librería `visbench` (`load_probe_from_hub`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a un probe de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros probes de VisBench ni modelos comparables con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el backbone `dinov2_vitb14` y falla (o se rechaza la carga) si se usa con otro backbone o pooling.
- Solo funciona con `pooling=mean` y `feature_mode=dense_only`; cualquier otra configuración invalida los resultados.
- Entrenada para 21 clases de segmentación semántica; no generaliza a otros conjuntos de clases sin reajuste.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin datos de sesgos, robustez ni comportamiento fuera de dominio.
- Repositorio sin descargas ni validación comunitaria; el soporte y mantenimiento no están garantizados.
- El tamaño del repositorio es 0.0 GB, por lo que los pesos pueden no estar realmente disponibles o ser mínimos; conviene verificar su integridad antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-semantic_segmentation-dinov2_vitb14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
