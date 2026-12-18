# turhancan97/visbench-corner-dinov2_vits14

## Resumen

`turhancan97/visbench-corner-dinov2_vits14` no es un modelo de lenguaje ni una red neuronal completa, sino una **cabeza de sondeo (probe head) lineal** entrenada sobre las características congeladas del backbone `dinov2_vits14`. Forma parte del proyecto VisBench, un marco de evaluación que mide qué información llevan realmente las representaciones visuales de distintos backbones mediante tareas de regresión supervisada. En concreto, esta cabeza mide la capacidad de las características de DINOv2 ViT-S/14 para predecir puntuaciones de "corner" (esquinas, tarea de bajo nivel, probablemente protocolo Shi-Tomasi).

El módulo es deliberadamente pequeño y específico: solo funciona con el backbone `dinov2_vits14` extraído con `pooling=mean` y `feature_mode=dense_only`, y la librería VisBench rechaza cargarlo contra cualquier otra configuración para evitar fallos silenciosos. Su relevancia es metodológica más que aplicada: permite reproducir y comparar la calidad de las representaciones visuales de DINOv2 frente a otros backbones dentro del benchmark VisBench.

El repositorio pesa 0.0 GB, no tiene descargas ni likes registrados, y no se le ha asignado licencia ni idiomas en la metadata de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo lineal sobre backbone congelado `dinov2_vits14` (ViT-S/14, visión) |
| Parametros totales | No disponible (cabeza lineal con `hidden_dim=512`; el backbone no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; backbone configurado a resolución 224 según la clave `dinov2/dinov2_vits14/224/7764ea0f912e`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | No disponible (cargado mediante `visbench.hub.load_probe_from_hub`) |

## Arquitectura y entrenamiento

La cabeza es un módulo lineal (`head: linear`, `hidden_dim: 512`, `activation: identity`) que se ajusta sobre las características congeladas de `dinov2_vits14` con `pooling=mean`, `feature_mode=dense_only` y `layers=None`. No se entrena el backbone: el sondeo mide únicamente la información ya presente en sus representaciones.

El entrenamiento se realizó con `batch_size=8`, `epochs=10`, `warmup_epochs=1.5`, optimizador AdamW (`lr=0.0005`, `weight_decay=0.0001`), pérdida L1 y estandarización de características (`standardize=True`). El protocolo es `visbench_shi_tomasi_regression+std`, correspondiente a la tarea `corner` de nivel bajo. No se dispone de información sobre el tamaño o la composición del conjunto de datos de sondeo.

## Capacidades

- Regresión de puntuaciones de esquina ("corner") a partir de características visuales de DINOv2 ViT-S/14.
- Evaluación de representaciones: mide qué información de bajo nivel contienen las características congeladas del backbone.
- Extracción de características con pooling medio sobre mapas densos (`dense_only`).
- No soporta generación de texto, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No tiene modo de razonamiento ni capacidades de audio.
- No es un modelo de propósito general: solo funciona emparejado con el backbone `dinov2_vits14` en la configuración exacta indicada.

## Casos de uso

- **Evaluación comparativa de backbones visuales**: usar esta cabeza dentro de VisBench para medir la calidad de las características de DINOv2 ViT-S/14 en la tarea de esquinas y compararla con otros backbones bajo el mismo protocolo.
- **Investigación en representaciones visuales**: analizar cuánta información de bajo nivel (bordes, esquinas) retienen las características congeladas de DINOv2 sin necesidad de reentrenar el backbone.
- **Reproducción de experimentos**: replicar exactamente los resultados reportados (correlación 0.6904, MAE 0.4088, RMSE 0.6604) con la configuración de entrenamiento documentada.
- **Selección de backbone para pipelines de visión**: servir como referencia cuantitativa al decidir si DINOv2 ViT-S/14 es adecuado para tareas de detección de esquinas o características de bajo nivel.
- **Validación de protocolos de sondeo**: comprobar que la configuración de extracción (`pooling=mean`, `dense_only`) produce las métricas esperadas antes de aplicar el mismo protocolo a otros modelos.
- **Docencia y formación**: ejemplo reproducible de cómo se evalúan representaciones congeladas mediante cabezas lineales en un benchmark estandarizado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `ceiling_corner_correlation` | 0.8316 |
| `ceiling_mae` | 0.2849 |
| `ceiling_rmse` | 0.4940 |
| `corner_correlation` | 0.6904 |
| `mae` | 0.4088 |
| `rmse` | 0.6604 |

No se han publicado resultados comparativos con otros backbones en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0.0 GB y la cabeza es lineal, por lo que el consumo vendrá dominado por el backbone `dinov2_vits14` (ViT-S/14, ~22M parámetros) y no por la cabeza.
- GPU recomendadas: cualquier GPU con suficiente memoria para ejecutar DINOv2 ViT-S/14 a 224 px; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna, aunque no hay datos oficiales.
- Opciones de despliegue: carga mediante la librería `visbench` (`visbench.hub.load_probe_from_hub`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras cabezas de sondeo comparables ni de otros backbones evaluados en el mismo protocolo.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el backbone `dinov2_vits14` con `pooling=mean` y `feature_mode=dense_only`; cargarlo con otra configuración es rechazado por VisBench para evitar resultados incorrectos silenciosos.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin datos de sesgos, alucinación ni cobertura idiomática (no aplica al ser un modelo de visión).
- Métricas moderadas: la correlación de 0.6904 y el MAE de 0.4088 indican un rendimiento limitado en la tarea de esquinas, alejado del techo de 0.8316.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.
- No apto para producción como componente de propósito general; su uso es exclusivamente de evaluación e investigación.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-corner-dinov2_vits14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
