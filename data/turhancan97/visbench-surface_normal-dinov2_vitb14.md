# turhancan97/visbench-surface_normal-dinov2_vitb14

## Resumen

`visbench-surface_normal-dinov2_vitb14` no es un modelo fundacional, sino una cabeza de sondeo (probe head) entrenada sobre las características congeladas del backbone `dinov2_vitb14`. La publica el usuario turhancan97 dentro del proyecto VisBench, un marco de evaluación que mide qué información transportan las representaciones de distintos backbones visuales mediante tareas de sondeo supervisado.

La tarea concreta de esta cabeza es la predicción de normales de superficie (`surface_normal`), clasificada como tarea de nivel medio (`mid_level`) dentro de la taxonomía de VisBench. El módulo es lineal con dimensión oculta de 512 y se entrenó durante 10 épocas con el protocolo `probe3d`, usando pooling `mean` y modo de características `dense_only` sobre `dinov2_vitb14`.

Su relevancia es metodológica: permite reproducir y comparar la calidad de las representaciones de DINOv2 ViT-B/14 en una tarea geométrica densa sin reentrenar el backbone. No está pensado para despliegue en producción como modelo de visión general, sino como componente de evaluación o como bloque auxiliar dentro de un pipeline que ya cargue el backbone correcto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo lineal (linear probe) sobre backbone ViT congelado `dinov2_vitb14` |
| Parametros totales | No disponible (cabeza lineal con `hidden_dim=512`; el backbone no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen 224x224 según la clave del backbone) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0.0 GB; se carga vía `visbench.hub.load_probe_from_hub`) |

## Arquitectura y entrenamiento

La cabeza es un módulo lineal que toma las características densas de `dinov2_vitb14` agregadas con pooling `mean` (`feature_mode=dense_only`, `layers=None`) y produce una predicción de normales de superficie. El backbone se mantiene congelado durante todo el entrenamiento; solo se ajustan los pesos de la cabeza.

El entrenamiento se realizó con el protocolo `probe3d` de VisBench, con `optimizer=adamw`, `lr=0.0005`, `weight_decay=0.0001`, `batch_size=8`, `epochs=10`, `warmup_epochs=1.5`, `hidden_dim=512` y `uncertainty_aware=True`. No se especifica en la información disponible el número de tokens, el dataset de entrenamiento ni si hubo aumento de datos o pérdidas auxiliares más allá de la configuración indicada.

Un detalle técnico relevante es que la carga de la cabeza está restringida al backbone exacto con el que fue ajustada (clave `dinov2/dinov2_vitb14/224/7764ea0f912e`). El autor indica que cargarla contra otro backbone o con otro pooling se rechaza explícitamente, porque el fallo sería silencioso: la cabeza produciría formas correctas y valores plausibles pero incorrectos.

## Capacidades

- Predicción de normales de superficie a partir de características densas de DINOv2 ViT-B/14.
- Funciona únicamente con el backbone `dinov2_vitb14` en configuración `pooling=mean`, `feature_mode=dense_only`, `layers=None`.
- Integración con la librería `visbench` mediante `load_probe_from_hub`.
- Soporte de evaluación con métricas de error angular (`d1`, `d2`, `d3`, `mean`, `median`, `rmse`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación de representaciones de DINOv2: medir cuánta información geométrica de superficie codifican las características de `dinov2_vitb14` con pooling `mean`, comparando el resultado con otras cabezas del mismo benchmark.
- Reproducción de experimentos de VisBench: cargar la cabeza con `load_probe_from_hub` y verificar las métricas publicadas (`mean=30.0925`, `median=24.4300`, `rmse=37.0971`) sobre el conjunto de evaluación del protocolo `probe3d`.
- Línea base en investigación de visión geométrica: usar esta cabeza como referencia mínima frente a cabezas más complejas (MLP, atención) o backbones más grandes.
- Selección de backbone: comparar el rendimiento de esta cabeza con las equivalentes para otros backbones del catálogo VisBench para decidir qué representación conviene usar en una tarea de normales de superficie.
- Componente auxiliar en pipelines de reconstrucción 3D: si el sistema ya carga `dinov2_vitb14` con pooling `mean`, esta cabeza puede aportar una estimación aproximada de normales sin añadir un segundo modelo.
- Docencia y formación: ejemplo reproducible de cómo se entrena y evalúa una sonda lineal sobre características congeladas, con hiperparámetros y métricas publicadas.

## Benchmarks y rendimiento

Resultados publicados en la model card para la tarea `surface_normal` (protocolo `probe3d`):

| Metrica | Valor |
|---|---|
| `d1` | 0.2106 |
| `d2` | 0.4733 |
| `d3` | 0.5984 |
| `mean` | 30.0925 |
| `median` | 24.4300 |
| `rmse` | 37.0971 |

No se han publicado resultados comparativos frente a otros backbones o cabezas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0.0 GB y la cabeza es lineal, por lo que el consumo dominante será el del backbone `dinov2_vitb14` (ViT-B/14, 224x224), que suele ejecutarse cómodamente en GPU de gama media.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del backbone, es viable en GPUs consumer (RTX 3060 en adelante) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, siempre que se cargue el backbone `dinov2_vitb14` en precisión adecuada; la cabeza en sí es despreciable en memoria.
- Opciones de despliegue: carga vía `visbench.hub.load_probe_from_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un probe visual).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre otras cabezas de sondeo comparables en el repositorio ni de resultados de otros backbones en la model card. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `visbench-surface_normal-dinov2_vitb14` | Cabeza lineal, `hidden_dim=512` | No disponible | `mean=30.0925`, `rmse=37.0971` | No disponible | Hugging Face (turhancan97) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo funciona con el backbone `dinov2_vitb14` en configuración `pooling=mean`, `feature_mode=dense_only`, `layers=None`. Cargarla con otro backbone o pooling se rechaza para evitar fallos silenciosos.
- No es un modelo de propósito general: no genera texto, no razona, no soporta agentes ni tool calling.
- La licencia no está indicada, por lo que el uso comercial queda sin claridad legal hasta que el autor la especifique.
- El repositorio tiene tamaño 0.0 GB y 0 descargas; no hay evidencia de uso en producción ni de mantenimiento continuado.
- El rendimiento publicado (`mean=30.0925`, `rmse=37.0971`) corresponde a la tarea de normales de superficie bajo el protocolo `probe3d`; no debe extrapolarse a otras tareas ni a otros conjuntos de datos.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones plausibles y erróneas si se usa con características que no coinciden exactamente con las de entrenamiento.
- No se documentan sesgos conocidos ni cobertura idiomática (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-surface_normal-dinov2_vitb14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
