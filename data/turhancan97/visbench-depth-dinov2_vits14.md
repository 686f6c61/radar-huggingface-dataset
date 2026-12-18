# turhancan97/visbench-depth-dinov2_vits14

## Resumen

`turhancan97/visbench-depth-dinov2_vits14` no es un modelo generativo, sino una cabeza de sondeo (probe head) entrenada sobre características congeladas de `dinov2_vits14` para medir la capacidad de representación de profundidad (tarea de nivel medio, `mid_level`) de ese backbone concreto. Forma parte del proyecto VisBench, un framework de evaluación por sondeo que permite cuantificar qué información geométrica y visual contienen las representaciones internas de un modelo de visión sin necesidad de reentrenarlo.

El artefacto es un módulo lineal de dimensión oculta 512 que se ajusta sobre features extraídas con `pooling=mean` y `feature_mode=dense_only`. Su relevancia radica en que ofrece una métrica reproducible y aislada del backbone: al fijar las características y entrenar solo la cabeza, cualquier diferencia en las puntuaciones refleja la calidad de las representaciones de DINOv2, no la de un decodificador entrenado de forma conjunta.

El repositorio tiene un tamaño de 0,0 GB (solo los pesos de la cabeza), no declara licencia ni idiomas, y fue creado en agosto de 2026 y actualizado en diciembre del mismo año. Se distribuye a través de la librería `visbench`, no de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo lineal (`head: linear`) sobre backbone congelado `dinov2_vits14` (ViT-S/14, 224 px) |
| Parametros totales | No disponible (solo se indica `hidden_dim: 512` para la cabeza; los pesos del backbone no forman parte del repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen 224 px según la clave `dinov2/dinov2_vits14/224/7764ea0f912e`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica: tarea de profundidad sobre imágenes) |
| Licencia | No disponible |
| Formato de pesos | No disponible (carga mediante `load_probe_from_hub` de la librería `visbench`) |

## Arquitectura y entrenamiento

La cabeza de sondeo es un módulo lineal con dimensión oculta 512 que se aplica sobre las características del backbone `dinov2_vits14` extraídas con `pooling=mean` y `feature_mode=dense_only`, sin selección de capas (`layers: None`). El backbone permanece congelado durante todo el ajuste; solo se optimizan los pesos de la cabeza, lo que convierte el proceso en una evaluación de las representaciones más que en un entrenamiento de un modelo de profundidad de extremo a extremo.

El ajuste se realizó con `optimizer: adamw`, `lr: 0.0005`, `weight_decay: 0.0001`, `batch_size: 8`, `epochs: 10` y `warmup_epochs: 1.5`, bajo el protocolo `probe3d+std`. La configuración de profundidad usa `min_depth: 0.001`, `max_depth: 10.0`, `n_bins: 256`, `standardize: True` y `scale_invariant: False`. El autor advierte explícitamente que los pesos solo funcionan con el backbone y la configuración de pooling indicados: cargarlos contra otra combinación se rechaza porque, de lo contrario, el fallo sería silencioso (formas compatibles y resultados plausibles pero incorrectos). El código de carga es:

```python
import visbench
from visbench.hub import load_probe_from_hub

backbone = visbench.get_backbone("dinov2_vits14")
probe = load_probe_from_hub("turhancan97/visbench-depth-dinov2_vits14", backbone=backbone)
```

## Capacidades

- Estimación de profundidad por píxel o por región a partir de características densas de DINOv2 ViT-S/14.
- Evaluación de representaciones: mide cuánta información de profundidad contienen las features de un backbone congelado.
- Verificación de protocolos de sondeo: el artefacto está ligado a `pooling=mean`, `feature_mode=dense_only` y `layers=None`.
- Reproducibilidad: todos los hiperparámetros de ajuste están documentados en la model card.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación comparativa de backbones de visión: usar la cabeza como sonda para medir la calidad de las representaciones de profundidad de `dinov2_vits14` frente a otros backbones bajo el mismo protocolo `probe3d+std`.
- Investigación en representaciones auto-supervisadas: cuantificar qué información geométrica (profundidad) capturan las features de DINOv2 sin entrenar un decodificador completo.
- Selección de backbone para pipelines de visión: obtener una métrica objetiva (`abs_rel`, `d1`–`d3`, `rmse`) antes de comprometerse con un modelo mayor para una tarea de profundidad.
- Reproducción de experimentos: reentrenar o verificar la cabeza con los hiperparámetros documentados (`lr=0.0005`, `epochs=10`, `batch_size=8`) para validar resultados publicados.
- Análisis de sensibilidad al pooling: comparar esta sonda (`mean`) con sondas equivalentes entrenadas con otros esquemas de pooling para estudiar el efecto en la métrica de profundidad.
- Docencia y formación: ejemplo mínimo y reproducible de cómo se construye y evalúa una sonda lineal sobre un backbone congelado en el ecosistema VisBench.

## Benchmarks y rendimiento

Resultados reportados en la model card para la tarea `depth` (mid_level):

| Metrica | Valor |
|---|---|
| `abs_rel` | 0.1501 |
| `d1` | 0.7916 |
| `d2` | 0.9692 |
| `d3` | 0.9952 |
| `rmse` | 0.5258 |

No se han publicado resultados comparativos con otros backbones o sondas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de una cabeza lineal de dimensión oculta 512 sobre features de un ViT-S/14 a 224 px, el coste dominante es el del backbone `dinov2_vits14` (decenas de millones de parámetros), no el de la sonda.
- GPU recomendadas: no disponible; cualquier GPU capaz de ejecutar `dinov2_vits14` en inferencia es suficiente en principio.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del backbone ViT-S/14, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: la única vía documentada es la librería `visbench` mediante `load_probe_from_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este artefacto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras sondas de profundidad ni backbones comparables con métricas publicadas en el mismo protocolo.

## Limitaciones y advertencias

- Los pesos solo son válidos con el backbone `dinov2_vits14` y la configuración `pooling=mean`, `feature_mode=dense_only`, `layers=None`; cualquier otra combinación se rechaza o produce resultados incorrectos de forma silenciosa.
- No es un modelo de profundidad autónomo: requiere el backbone y la librería `visbench` para funcionar.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- No hay información sobre sesgos, dominios de entrenamiento ni generalización fuera del protocolo `probe3d+std`.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí de interpretación errónea de métricas si se compara con modelos de profundidad entrenados de extremo a extremo.
- El repositorio no incluye el backbone ni datos de entrenamiento; el tamaño de 0,0 GB indica que solo contiene la cabeza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turhancan97/visbench-depth-dinov2_vits14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
