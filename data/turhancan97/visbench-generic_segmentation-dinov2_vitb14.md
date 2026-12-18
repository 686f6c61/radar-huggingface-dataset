# turhancan97/visbench-generic_segmentation-dinov2_vitb14

## Resumen

`visbench-generic_segmentation-dinov2_vitb14` no es un modelo de lenguaje ni una red neuronal completa, sino una **cabeza de sondeo (probe head)** entrenada sobre las características congeladas del backbone de visión `dinov2_vitb14` (ViT-B/14 de DINOv2, aproximadamente 86 millones de parámetros). La desarrolla el usuario de Hugging Face `turhancan97` dentro del proyecto VisBench, un marco de evaluación que mide qué información llevan realmente las representaciones de distintos backbones visuales mediante tareas de sondeo.

El módulo resuelve una pregunta concreta de investigación: cuánta información semántica de segmentación genérica está codificada en las features de DINOv2 ViT-B/14 sin necesidad de ajustar el backbone. La cabeza es una capa lineal de dimensión oculta 512 que se entrena con pérdida masked BCE sobre características densas extraídas con pooling medio.

Su relevancia es metodológica más que aplicada: permite reproducir de forma aislada una métrica de segmentación (F1 0.8537, IoU 0.7735, precisión por píxel 0.9412) y comparar backbones bajo un protocolo estandarizado. No está pensado para despliegue en producción como segmentador autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo lineal sobre backbone ViT-B/14 de DINOv2 congelado |
| Parametros totales | No disponible (cabeza lineal de dimensión oculta 512; el backbone DINOv2 ViT-B/14 tiene ~86 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 224x224 según la clave del backbone) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | No disponible |
| Formato de pesos | Pesos del repositorio VisBench (no se especifica formato; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

La pieza entrenada es una cabeza lineal (`head: linear`, `hidden_dim: 512`) que se ajusta sobre características densas (`feature_mode=dense_only`) extraídas del backbone `dinov2_vitb14` con `pooling=mean`. El backbone permanece congelado; solo se optimiza la cabeza. La tarea de sondeo es `generic_segmentation` de nivel medio (`mid_level`), con protocolo `visbench_binary_seg+std` y estandarización de características activada (`standardize: True`).

El entrenamiento se realizó durante 10 épocas con tamaño de lote 8, optimizador AdamW, tasa de aprendizaje 0.0005, decaimiento de pesos 0.0001, 1.5 épocas de calentamiento, pérdida `masked_bce` y umbral de decisión 0.5. La cabeza solo es válida con el backbone exacto `dinov2_vitb14` bajo la clave `dinov2/dinov2_vitb14/224/7764ea0f912e`; el cargador de VisBench rechaza cualquier otro backbone porque, según la model card, una cabeza ajustada con un pooling distinto produce formas compatibles pero resultados silenciosamente erróneos.

## Capacidades

- Segmentación binaria genérica de nivel medio sobre características densas de DINOv2 ViT-B/14.
- Extracción de máscaras por píxel con umbral 0.5 sobre mapas de probabilidad.
- Evaluación reproducible de la información semántica contenida en un backbone congelado.
- Integración con la librería `visbench` mediante `load_probe_from_hub`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un módulo de visión de propósito específico.
- No incluye modo de razonamiento ni capacidades de audio.

## Casos de uso

- Evaluación comparativa de backbones visuales: usar la cabeza como sonda estandarizada para medir cuánta información de segmentación contiene DINOv2 ViT-B/14 frente a otros backbones bajo el mismo protocolo VisBench.
- Investigación en representaciones auto-supervisadas: cuantificar la calidad de las features congeladas de DINOv2 sin coste de fine-tuning completo, obteniendo F1 0.8537 e IoU 0.7735 como referencia.
- Reproducción de experimentos: regenerar las métricas publicadas con los hiperparámetros documentados (batch 8, 10 épocas, AdamW, lr 0.0005) para validar pipelines de evaluación.
- Prototipado rápido de segmentación binaria: obtener máscaras aproximadas sobre imágenes de 224x224 cuando ya se dispone de un backbone DINOv2 ViT-B/14 cargado, sin entrenar un decodificador completo.
- Docencia y formación: ilustrar el concepto de probing lineal sobre features congeladas con un caso concreto y métricas verificables.
- Auditoría de sesgos de representación: analizar en qué regiones o clases falla la sonda (comparando IoU y precisión por píxel) para detectar sesgos en las features del backbone.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 | 0.8537 |
| IoU | 0.7735 |
| Precision por pixel (pixel_acc) | 0.9412 |

No se han publicado resultados comparativos frente a otros modelos o backbones en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la cabeza lineal es mínima, pero requiere cargar el backbone DINOv2 ViT-B/14 (~86 M de parámetros, del orden de 350 MB en fp32 y ~170 MB en fp16).
- GPU recomendadas: cualquier GPU con al menos ~1-2 GB de VRAM libre para el backbone en fp16; cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, siempre que se disponga de una GPU con memoria suficiente para el backbone ViT-B/14.
- Opciones de despliegue: la librería `visbench` con `load_probe_from_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros probes de VisBench ni resultados comparativos con cabezas alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona acoplado al backbone `dinov2_vitb14` con `pooling=mean` y `feature_mode=dense_only`; cualquier otra configuración es rechazada por el cargador.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Métricas de segmentación binaria genérica de nivel medio; no cubre segmentación semántica multi-clase ni instancias.
- Riesgo de sobreinterpretación: los resultados reflejan la información linealmente accesible en las features, no el techo de rendimiento del backbone.
- Sin datos de cuantización, latencia ni requisitos de hardware documentados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso comunitario ni mantenimiento continuado.
- El tamaño del repo es 0.0 GB, lo que sugiere que los pesos pueden no estar materializados o son muy pequeños; conviene verificar la integridad antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-generic_segmentation-dinov2_vitb14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
