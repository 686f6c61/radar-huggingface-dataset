# turhancan97/visbench-edge-dinov2_vitb14

## Resumen

`visbench-edge-dinov2_vitb14` no es un modelo generativo ni un backbone de visión: es una cabeza de sondeo (probe head) lineal entrenada sobre características congeladas de `dinov2_vitb14` para la tarea de detección de bordes (*edge*, etiquetada como *low_level*) dentro del framework VisBench. Lo publica el usuario `turhancan97` como parte del ecosistema VisBench, una herramienta de evaluación por sondeo que mide qué información transportan las representaciones de un backbone congelado.

Su relevancia es metodológica más que aplicada: permite reproducir de forma exacta una medición concreta (correlación de bordes de 0,4981 y MAE de 0,4730) sobre las características de DINOv2 ViT-B/14 con pooling medio y modo `dense_only`. El repositorio tiene un tamaño de 0,0 GB, lo que es coherente con un módulo pequeño (una capa lineal de proyección sobre un vector de 768 dimensiones), y no incluye pesos del backbone.

No hay información sobre licencia, idiomas, pipeline ni descargas (0 descargas, 0 likes en el momento de la consulta), lo que indica un artefacto de investigación de nicho y no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo lineal (`head: linear`, `activation: identity`) sobre backbone congelado DINOv2 ViT-B/14 |
| Parámetros totales | No disponible (cabeza lineal sobre vector de 768 dimensiones; el backbone no se distribuye en este repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (entrada visual) |
| Licencia | No disponible |
| Formato de pesos | Pesos cargables mediante `visbench.hub.load_probe_from_hub`; formato de fichero no especificado |

Metadatos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Backbone | `dinov2_vitb14` |
| Clave de backbone | `dinov2/dinov2_vitb14/224/7764ea0f912e` |
| Tarea | `edge` (low_level) |
| Pooling | `mean` (solicitado `mean`) |
| Modo de características | `dense_only` |
| Capas | `None` |
| Librería | `visbench` |
| Tamaño del repo | 0,0 GB |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-08-07 / 2026-12-18 |

## Arquitectura y entrenamiento

El artefacto es una cabeza de regresión lineal sobre características de DINOv2 ViT-B/14 extraídas con `pooling=mean` y `feature_mode=dense_only`, sin selección de capas intermedias (`layers: None`). La cabeza usa activación identidad y dimensión oculta de 512, y se entrena con pérdida L1 sobre objetivos estandarizados (`standardize: True`, protocolo `visbench_edge_regression+std`).

Hiperparámetros de reproducción declarados: `batch_size=8`, `epochs=10`, `warmup_epochs=1.5`, `optimizer=adamw`, `lr=0.0005`, `weight_decay=0.0001`. No se documenta el conjunto de datos de entrenamiento, el número de muestras, la composición del dataset ni si hubo aumentos de datos. Tampoco se describe ninguna innovación técnica más allá del propio protocolo de sondeo de VisBench.

Un detalle relevante de diseño: la carga de los pesos se rechaza si el backbone, el pooling o el modo de características no coinciden con los usados en el ajuste. El autor justifica esta restricción porque una cabeza ajustada con un pooling y alimentada con otro produce formas correctas y un número plausible pero incorrecto, un fallo silencioso.

## Capacidades

- Regresión de mapas de bordes a partir de características densas de DINOv2 ViT-B/14.
- Evaluación de la calidad de representaciones de un backbone congelado mediante sondeo (no es un modelo entrenado de extremo a extremo).
- Verificación estricta de compatibilidad de backbone, pooling y modo de características en el momento de la carga.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Auditoría de representaciones de DINOv2: medir cuánta información de bajo nivel (bordes) conservan las características con pooling medio, comparando el resultado con el techo (`ceiling_edge_correlation` de 0,6351) para decidir si el backbone es adecuado para una tarea downstream de segmentación o detección de contornos.
- Selección de backbone en pipelines de visión: usar la correlación de bordes como criterio cuantitativo para elegir entre DINOv2 ViT-B/14 y alternativas antes de invertir en fine-tuning completo.
- Reproducción de experimentos: regenerar exactamente las métricas publicadas (correlación 0,4981, MAE 0,4730, RMSE 0,9118) con los hiperparámetros documentados, como comprobación de integridad de un entorno de evaluación.
- Docencia e investigación en interpretabilidad: ilustrar cómo se mide la información contenida en una capa congelada mediante una sonda lineal y qué significa la brecha entre el rendimiento de la sonda y el techo alcanzable.
- Línea base para nuevas cabezas: servir como referencia de partida al desarrollar sondas propias para la tarea `edge` con otros backbones o configuraciones de pooling, comparando siempre contra este resultado.
- Detección de bordes de bajo coste en entornos con recursos limitados: al ser una única capa lineal sobre características ya calculadas, la inferencia de la sonda añade un coste despreciable frente al paso por el backbone, siempre que DINOv2 ViT-B/14 ya esté desplegado.

## Benchmarks y rendimiento

Métricas declaradas por el autor en la model card:

| Métrica | Valor |
|---|---|
| `ceiling_edge_correlation` | 0,6351 |
| `ceiling_mae` | 0,4418 |
| `ceiling_rmse` | 0,7724 |
| `edge_correlation` | 0,4981 |
| `mae` | 0,4730 |
| `rmse` | 0,9118 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible, ni se especifica qué conjunto de evaluación se usó para obtener estas cifras.

## Requisitos de hardware

- VRAM para la sonda: despreciable; una capa lineal sobre un vector de 768 dimensiones ocupa del orden de kilobytes.
- VRAM para el backbone: no se documenta en la información disponible; DINOv2 ViT-B/14 con entrada de 224×224 requiere típicamente una GPU con varios GB de memoria, pero este dato no aparece en la ficha del repositorio.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: carga mediante la librería `visbench` con `visbench.hub.load_probe_from_hub`; no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros artefactos de sondeo de VisBench ni modelos comparables de la misma categoría, por lo que no es posible construir una comparativa con datos verificables.

## Limitaciones y advertencias

- Solo funciona con el backbone `dinov2_vitb14` y exactamente con `pooling=mean` y `feature_mode=dense_only`; cualquier otra configuración se rechaza o, si se sortea la comprobación, produce resultados incorrectos de forma silenciosa.
- No es un modelo autónomo: requiere descargar y ejecutar el backbone DINOv2 ViT-B/14 por separado.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- No se documenta el dataset de entrenamiento ni el de evaluación, lo que impide evaluar sesgos, fuga de datos o generalización a dominios distintos.
- La correlación de bordes de 0,4981 frente a un techo de 0,6351 indica una brecha sustancial; el artefacto no debe interpretarse como un detector de bordes de calidad de producción.
- Sin descargas ni likes y con tamaño de repositorio de 0,0 GB, se trata de un artefacto de investigación sin validación externa conocida.
- No apto para tareas de lenguaje, generación, agentes o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turhancan97/visbench-edge-dinov2_vitb14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
