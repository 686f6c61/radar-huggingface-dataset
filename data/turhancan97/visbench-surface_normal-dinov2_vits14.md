# turhancan97/visbench-surface_normal-dinov2_vits14

## Resumen

`visbench-surface_normal-dinov2_vits14` es una cabeza de sondeo (probe head) entrenada por el usuario turhancan97 dentro del marco VisBench, no un modelo de visión completo. Su función es medir qué información sobre normales de superficie contienen las características congeladas del backbone DINOv2 ViT-S/14, mediante una regresión lineal sobre representaciones densas con pooling medio.

El artefacto es relevante para investigadores que evalúan representaciones visuales auto-supervisadas: permite reproducir una métrica concreta de tarea intermedia (mid-level) sin reentrenar el backbone. Al estar acoplado a una configuración exacta de extracción (`pooling=mean`, `feature_mode=dense_only`, backbone `dinov2_vits14` en resolución 224), funciona como una sonda de diagnóstico reproducible más que como un componente desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (probe) sobre características congeladas de DINOv2 ViT-S/14 |
| Parametros totales | no disponible (cabeza lineal con `hidden_dim` 512 sobre features de ViT-S/14) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 224×224 en el backbone) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB; empaquetado vía librería `visbench`) |

## Arquitectura y entrenamiento

La cabeza es una capa lineal entrenada sobre características densas extraídas de `dinov2_vits14` con `pooling=mean` y `feature_mode=dense_only`, sin selección de capas (`layers=None`). El entrenamiento se realizó con el protocolo `probe3d`, optimizador AdamW, `learning_rate=0.0005`, `weight_decay=0.0001`, `batch_size=8`, 10 épocas y 1.5 épocas de warmup, con `uncertainty_aware=True` y `normal_source=None`.

El diseño impone una verificación estricta del backbone: la carga se rechaza si el backbone, el pooling o el modo de características no coinciden con la clave `dinov2/dinov2_vits14/224/7764ea0f912e`, porque una cabeza entrenada con un pooling y evaluada con otro produce formas correctas pero valores incorrectos de manera silenciosa. No se documenta el volumen de datos de entrenamiento ni la composición del conjunto.

## Capacidades

- Predicción de normales de superficie a partir de características visuales congeladas de DINOv2 ViT-S/14.
- Evaluación de representaciones (probing) para tareas de nivel intermedio en visión por computador.
- Reproducción de métricas de referencia del protocolo `probe3d`.
- Integración programática mediante `visbench` (`load_probe_from_hub`).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No incluye modo de razonamiento ni procesamiento de audio.

## Casos de uso

- Investigación en representaciones auto-supervisadas: usar la sonda para comparar cuánta información geométrica (normales) capturan distintas configuraciones de extracción de DINOv2 sin reentrenar el backbone.
- Reproducción de experimentos: cargar el probe con `load_probe_from_hub` y verificar los valores `d1=0.2187`, `d2=0.4847`, `d3=0.6114`, `mean=29.4519`, `median=23.7981` y `rmse=36.4267` sobre el mismo protocolo.
- Diagnóstico de pipelines de features: detectar discrepancias de pooling o de modo de características comparando resultados esperados frente a observados.
- Benchmarking interno de backbones: servir como línea base fija para evaluar si un backbone alternativo mejora en la tarea `surface_normal`.
- Validación de extracción de características en entornos de investigación: comprobar que la configuración `mean` + `dense_only` + 224 px se aplica correctamente antes de lanzar experimentos mayores.
- Docencia y formación: ilustrar el concepto de probing lineal sobre representaciones congeladas con un artefacto pequeño y reproducible.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| d1 | 0.2187 |
| d2 | 0.4847 |
| d3 | 0.6114 |
| mean | 29.4519 |
| median | 23.7981 |
| rmse | 36.4267 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto es una cabeza lineal pequeña, pero requiere cargar el backbone `dinov2_vits14` (ViT-S/14, aproximadamente 22 M de parámetros) para la extracción de características.
- GPU recomendadas: cualquier GPU con capacidad suficiente para inferencia de ViT-S/14 a 224×224; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de gama media con varios GB de VRAM, aunque no se aportan cifras.
- Opciones de despliegue: carga mediante la librería `visbench` y `load_probe_from_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información suministrada; se trata de una sonda específica acoplada a un backbone concreto y no de un modelo de propósito general.

## Limitaciones y advertencias

- Solo funciona con el backbone `dinov2_vits14` y la configuración exacta `pooling=mean`, `feature_mode=dense_only`, `layers=None`; cualquier otra combinación se rechaza o produce resultados incorrectos.
- Es una cabeza de sondeo, no un modelo desplegable para predicción de normales en producción sin el backbone y el pipeline de extracción asociados.
- Licencia no disponible: no se puede confirmar el uso comercial.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática (modelo puramente visual).
- El repositorio aparece con tamaño 0.0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar materializados o que el artefacto es mínimo; conviene verificar la disponibilidad real antes de depender de él.
- Las métricas reportadas corresponden a un protocolo concreto (`probe3d`) y no son comparables con resultados obtenidos bajo otras condiciones de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-surface_normal-dinov2_vits14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
