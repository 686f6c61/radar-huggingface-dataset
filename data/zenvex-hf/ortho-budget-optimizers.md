# zenvex-hf/ortho-budget-optimizers

## Resumen

`ortho-budget-optimizers` es un repositorio de código publicado por `zenvex-hf` que agrupa una serie de optimizadores personalizados orientados al ajuste fino de modelos con presupuestos reducidos de memoria GPU, concretamente escenarios de 8 GB de VRAM con adaptadores QLoRA. No es un modelo de lenguaje: es un kit de optimizadores y utilidades de entrenamiento distribuido como repositorio de PyTorch con pesos en formato safetensors (tamaño del repositorio 0,0 GB en el momento de la consulta, descargas 0 y likes 0).

El paquete incluye cinco componentes principales: `OrthoBudgetAdam` (momentum ortogonalizado mediante Newton-Schulz sobre tensores 2D, inspirado en Muon, combinado con momentos Adam para parámetros 1D), `SpectralClippedAdamX` (Adam con suelo de segundo momento y tope de confianza de Frobenius por tensor), `Rank1FisherEMAOptimizer` (precondicionamiento de curvatura diagonal más rango 1 con EMA, pensado para entrenamiento conjunto de `lm_loss` y `kv_loss`), `AsyncPagedLionOrtho` (actualización Lion basada en signo, con momentum paginado opcional en CPU y ortogonalización periódica en 2D) y `RetentionWeightedWrapper`, un envoltorio que escala gradientes según la tasa de retención de tokens y KV.

La relevancia actual del repositorio radica en su enfoque experimental: permite comparar optimizadores alternativos frente a opciones estándar en ejecuciones de adaptadores pequeños, y entrena además un `EvictionScorer` que aprende qué tokens en caché son relevantes para políticas de desalojo de KV-cache, un aspecto crítico cuando se opera con ventanas de contexto limitadas por memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de optimizadores, no un modelo de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA (inferido del nombre y de los scripts de ejemplo); no se detallan otros esquemas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (etiqueta del repositorio); no se especifican pesos concretos |

## Arquitectura y entrenamiento

El repositorio implementa optimizadores de entrenamiento en PyTorch, no una arquitectura neural. `OrthoBudgetAdam` ortogonaliza el momentum de parámetros 2D mediante iteraciones de Newton-Schulz, siguiendo la idea del optimizador Muon, y mantiene momentos Adam clásicos en parámetros 1D y en los parámetros del scorer. `SpectralClippedAdamX` añade un suelo de segundo momento (`v_floor`) y un tope de confianza de Frobenius (`max_delta_fro`) por tensor, que limitan los saltos efectivos durante la actualización. `Rank1FisherEMAOptimizer` aplica un precondicionamiento de curvatura que combina la diagonal de Fisher con un componente de rango 1 con media móvil exponencial, diseñado para entrenar simultáneamente una pérdida de lenguaje y una pérdida sobre la KV-cache.

`AsyncPagedLionOrtho` usa la actualización Lion basada en signo, admite momentum paginado en CPU fijada (pinned memory) y realiza ortogonalización periódica sobre tensores 2D. `RetentionWeightedWrapper` actúa como capa intermedia que escala los gradientes según la proporción activa de tokens o entradas KV retenidas antes de invocar `optimizer.step()`. El repositorio incluye dos scripts: `ablation_optimizers.py` para ejecutar ablaciones sintéticas con número de pasos y tasa de retención configurables, y `train_qlora_with_optimizer.py` para lanzar un entrenamiento QLoRA de 8 GB con un `EvictionScorer` entrenado conjuntamente, con parámetros como `--keep-ratio` y `--seq-len`.

## Capacidades

- Comparación directa de múltiples optimizadores en una misma ejecución de ablación, con tasa de retención configurable.
- Ortogonalización del momentum en tensores 2D mediante Newton-Schulz, reduciendo componentes de gran magnitud.
- Control de magnitud de actualización por tensor mediante topes de Frobenius y suelo de segundo momento.
- Entrenamiento conjunto de `lm_loss` y `kv_loss` para apejar la capacitación de un scorer de desalojo con las actualizaciones del modelo.
- Optimización con Lion basada en signo y con paginación de momento en CPU.
- Escalado de gradientes en función de la retención efectiva de tokens y entradas KV.
- Integración con QLoRA y con una ventana de contexto configurable (`--seq-len 512` en los ejemplos).
- No aplican capacidades de generación, vision, tool calling ni agentes porque se trata de un componente de entrenamiento, no de un modelo de inferencia.

## Casos de uso

- Ajuste fino con presupuesto de 8 GB de VRAM: el script `train_qlora_with_optimizer.py` proporciona un flujo completo de QLoRA con ventana de 512 tokens, orientado a entornos de consumo sin necesidad de GPUs de servidor.
- Investigación en optimizadores alternativos: `ablation_optimizers.py` permite comparar `OrthoBudgetAdam`, `SpectralClippedAdamX`, `Rank1FisherEMAOptimizer` y `AsyncPagedLionOrtho` en iguales condiciones, con un número de pasos y una tasa de retención controlados, útil para laboratorios que estudian estabilidad de actualizaciones.
- Mejora de políticas de evicción de KV-cache: el `EvictionScorer` aprende a puntuar la importancia de tokens en caché y puede integrarse en sistemas de inferencia con ventanas largas y memoria restringida, reduciendo la degradación por desalojo.
- Entrenamiento de adaptadores en modelos de lenguaje de código abierto: los wrappers y optimizadores son compatibles con gradientes de adaptadores LoRA/QLoRA y permiten integrar el entrenamiento en pipelines de investigación de modelos pequeños.
- Prototipado de técnicas de estabilidad: los topes de Frobenius y el suelo de segundo momento de `SpectralClippedAdamX` sirven para evitar actualizaciones descontroladas en tensores grandes, una práctica relevante al entrenar con learning rates relativamente altos.
- Reducción de huella de memoria en entrenamiento multi-grupo: la paginación de estado de optimizador en CPU fijada de `AsyncPagedLionOrtho` permite sacar el estado de momento de la VRAM cuando el presupuesto es muy ajustado.
- Investigación de capas de retención activa: `RetentionWeightedWrapper` permite experimentar con escalado de gradientes por tasa de retención sin modificar los ciclos de entrenamiento existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no ha registrado descargas ni likes en el momento consultado, y la model card no incluye métricas, tablas de comparación ni curvas de entrenamiento asociadas a los optimizadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un componente de entrenamiento. Los ejemplos se enmarcan en un presupuesto de 8 GB de VRAM, según los tags y la model card.
- GPU recomendadas: no disponible. Por sus requisitos declarados de 8 GB de VRAM, se asocian GPUs de rango de consumo, aunque el repositorio no publica una lista de modelos validados.
- Cabe en GPU de consumo: sí, según la model card (entrenamiento QLoRA diseñado para 8 GB).
- Opciones de despliegue: no procede despliegue de inferencia; las dependencias visibles son PyTorch y el formato safetensors. Los scripts requieren Python 3 y, en el caso de `AsyncPagedLionOrtho`, memoria fijada en CPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas frente a otros conjuntos de optimizadores ni frente a implementaciones de referencia como Muon, Lion o AdamW estándar, ni publica resultados numéricos que permitan comparación.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni pesos; las etiquetas de pipeline y de idiomas están vacías, y el tamaño del repositorio es de 0,0 GB.
- La model card no documenta la composición de datos, el número de tokens de entrenamiento ni los resultados de las ablaciones propuestas; no hay evidencia publicada del comportamiento de los optimizadores.
- Las implementaciones de optimizadores personalizados requieren revisión técnica antes de usarse en producción, ya que no se han validado ni comparado con benchmarks.
- La ortogonalización vía Newton-Schulz sobre tensores 2D añade coste computacional al paso de optimización; el repositorio no publica mediciones de overhead.
- La etiqueta `kv-cache` y el componente `EvictionScorer` implican un flujo de entrenamiento conjunto con pérdida de lenguaje y pérdida de KV, lo que aumenta la complejidad y la memoria del entrenamiento frente a un ajuste LoRA estándar.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y distribución de avisos, sin garantías.
- Repositorio recién creado (2026-12-30), con 0 descargas y 0 likes; no hay evidencia de mantenimiento ni de compatibilidad más allá de las versiones actuales de PyTorch.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zenvex-hf/ortho-budget-optimizers
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios adicionales) en la información proporcionada.
