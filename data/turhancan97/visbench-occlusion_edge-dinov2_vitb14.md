# turhancan97/visbench-occlusion_edge-dinov2_vitb14

## Resumen

`turhancan97/visbench-occlusion_edge-dinov2_vitb14` es una cabeza de sondeo (probe head) lineal entrenada sobre las características congeladas del backbone de visión `dinov2_vitb14`. No es un modelo generativo ni un backbone: es un módulo pequeño que VisBench ajusta sobre un backbone fijo para medir qué información contiene la representación de ese backbone sobre la tarea `occlusion_edge` (nivel mid-level de la taxonomía de VisBench).

El módulo resuelve una pregunta de evaluación de representaciones: cuantificar hasta qué punto las características de DINOv2 ViT-B/14 capturan información sobre bordes de oclusión. Se carga con la librería `visbench` mediante `load_probe_from_hub`, y solo es válido contra el backbone `dinov2_vitb14` con `pooling=mean` y `feature_mode=dense_only`; cualquier otra combinación se rechaza para evitar fallos silenciosos.

Es relevante en el contexto de evaluación de modelos de visión: proporciona una métrica reproducible y comparable (correlación y error de regresión) sobre una capacidad concreta de la representación, en lugar de evaluaciones agregadas. El repositorio de pesos tiene tamaño 0,0 GB, coherente con una cabeza lineal de dimensión oculta 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo lineal (`head: linear`, `hidden_dim: 512`) sobre características congeladas de `dinov2_vitb14` |
| Parametros totales | No disponible (cabeza lineal de 512 dimensiones; el backbone no forma parte del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; el backbone opera a resolución 224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | No disponible |
| Formato de pesos | No disponible (librería `visbench`; tamaño del repo 0,0 GB) |

## Arquitectura y entrenamiento

La cabeza es un módulo lineal con dimensión oculta 512 y activación `identity`, ajustado sobre características extraídas de `dinov2_vitb14` con `pooling=mean` y `feature_mode=dense_only`, sin selección de capas (`layers: None`). El backbone key registrado es `dinov2/dinov2_vitb14/224/7764ea0f912e`, lo que fija la resolución de 224 y el hash de configuración del backbone.

El entrenamiento usó el protocolo `visbench_occlusion_edge_regression+std` con estandarización de características (`standardize: True`), pérdida L1, optimizador AdamW, tasa de aprendizaje 0,0005, weight decay 0,0001, batch size 8, 10 épocas y 1,5 épocas de warmup. La tarea es de regresión sobre la señal `occlusion_edge` de nivel mid-level. No se documenta el número de tokens ni el conjunto de datos de entrenamiento más allá de lo que implica el protocolo de VisBench.

## Capacidades

- Regresión sobre la señal `occlusion_edge` a partir de características densas de DINOv2 ViT-B/14.
- Evaluación de representaciones: mide qué información sobre bordes de oclusión porta el backbone congelado.
- Carga programática a través de `visbench.hub.load_probe_from_hub` con verificación de compatibilidad de backbone.
- No realiza generación de texto, código, matemáticas ni visión generativa.
- No soporta tool calling, function calling ni flujos de agentes.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación de backbones de visión: cargar la cabeza contra `dinov2_vitb14` y obtener `mae`, `rmse` y `occlusion_edge_correlation` para comparar representaciones entre checkpoints o configuraciones de pooling.
- Auditoría de reproducibilidad: replicar el entrenamiento con los hiperparámetros publicados (L1, AdamW, lr 0,0005, 10 épocas) y verificar que se alcanzan las métricas reportadas.
- Selección de backbone para tareas de segmentación de oclusiones: usar la correlación de 0,3573 como referencia cuantitativa frente a otros backbones evaluados con el mismo protocolo VisBench.
- Estudio de pooling y modo de características: comparar `pooling=mean` con otras variantes manteniendo el resto del pipeline, ya que la cabeza está ligada a una configuración concreta.
- Análisis de brecha respecto al techo: comparar `mae` (0,1818) con `ceiling_mae` (0,1497) para estimar cuánto margen queda en la tarea de regresión.
- Integración en pipelines de investigación: incorporar la métrica como señal de calidad en experimentos de preentrenamiento auto-supervisado, sin necesidad de reentrenar el backbone.

## Benchmarks y rendimiento

Métricas reportadas por el autor en la model card:

| Metrica | Valor |
|---|---|
| `mae` | 0,1818 |
| `rmse` | 0,4216 |
| `occlusion_edge_correlation` | 0,3573 |
| `ceiling_mae` | 0,1497 |
| `ceiling_rmse` | 0,3753 |
| `ceiling_occlusion_edge_correlation` | 0,5313 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo de pesos ocupa 0,0 GB y la cabeza es lineal de 512 dimensiones, por lo que el coste dominante es el backbone `dinov2_vitb14` congelado.
- GPU recomendadas: no disponible; cualquier GPU capaz de ejecutar DINOv2 ViT-B/14 a 224 píxeles es suficiente.
- Cabe en GPU de consumo: previsiblemente sí, dado que ViT-B/14 a 224 es un modelo de visión de tamaño moderado, aunque no se proporcionan cifras de VRAM.
- Opciones de despliegue: librería `visbench` (carga vía `visbench.hub.load_probe_from_hub`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye cabezas de sondeo comparables ni resultados de otros backbones bajo el mismo protocolo VisBench.

## Limitaciones y advertencias

- Solo funciona con el backbone `dinov2_vitb14` y con `pooling=mean` y `feature_mode=dense_only`; la carga contra otra configuración se rechaza porque produciría métricas plausibles pero incorrectas.
- Es una cabeza de sondeo, no un modelo desplegable para tareas de producción de visión: no genera predicciones útiles fuera del protocolo VisBench.
- La licencia no está disponible, por lo que el uso comercial no puede asumirse permitido.
- La correlación reportada (0,3573) es moderada y queda lejos del techo (0,5313), lo que indica que la representación captura solo parcialmente la señal de bordes de oclusión.
- No hay información sobre sesgos, composición del dataset de ajuste ni riesgos de alucinación (no aplica a un modelo generativo).
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-occlusion_edge-dinov2_vitb14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
