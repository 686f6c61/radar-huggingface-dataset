# yrpark/openvtla-empty_can_selection-dagger_sense_nodrop-ftbest

## Resumen

`openvtla_empty_can_selection_dagger_sense_nodrop` es un modelo de política visomotora (vision-language-action, VLA) desarrollado por el usuario yrpark, orientado a manipulación robótica. Concretamente, es un fine-tuning del modelo `yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1`, ya entrenado previamente con DAgger, sobre la base del proyecto openpi/pi0.5. El modelo está especializado en la tarea de selección de una lata vacía ("empty can selection") y combina entradas visuales con señales táctiles ("sense"), empleando una arquitectura MoE por modalidad sensorial.

El modelo se enmarca en el repositorio `tactile_base` del autor y sigue la configuración `openvtla_empty_can_selection_dagger_sense_nodrop`. Se ha entrenado durante 3000 pasos adicionales con un schedule de learning rate coseno de 2.5e-5 a 2.5e-6, partiendo del checkpoint del paso 4999 del modelo DAgger previo. El autor advierte explícitamente que este entrenamiento no es directamente comparable con las ejecuciones de 5000 pasos desde la base demo-only.

Es relevante por su enfoque en políticas robóticas táctiles con mezcla de expertos por sentido y por la inclusión de estados de entrenamiento reanudables (optimizer state en `2999/train_state/`), lo que facilita la reproducibilidad. La evaluación en simulador está pendiente según la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE por sentido (per-sense MoE) sobre base pi0.5 / openpi; VLA (vision-language-action) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (arquitectura MoE, sin cifras publicadas) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (repo contiene `params/`, `assets/`, `train_state/`) |

## Arquitectura y entrenamiento

El modelo se basa en openpi/pi0.5 y adopta una arquitectura de mezcla de expertos por sentido ("per-sense MoE"), documentada en `docs/moe.md` del repositorio `tactile_base` del autor. Integra señales táctiles junto con observaciones visuales (variante `_sense`, con `_vdrop_wrist` en el modelo antecesor). El entrenamiento se realizó mediante DAgger (Dataset Aggregation), una técnica de imitación interactiva que corrige la distribución de estados visitados por la política.

El fine-tuning parte del checkpoint del paso 4999 del modelo `openvtla-empty_can_selection-dagger_vdrop_wrist-r1` (ya entrenado con DAgger), no de la base demo-only, y se ejecutó durante 3000 pasos con un schedule coseno de learning rate de 2.5e-5 a 2.5e-6. El autor señala que este procedimiento difiere del protocolo estándar de `docs/moe.md` y que el resultado no es equivalente a una ejecución ininterrumpida de 5000 pasos. El repositorio incluye el estado del optimizador en `2999/train_state/` para permitir reanudar el entrenamiento hasta 5000 pasos, aunque el autor advierte que al reanudar el LR vuelve a subir a ~1.1e-5 y decae de nuevo, por lo que el resultado no es idéntico.

## Capacidades

- Generación de acciones robóticas para manipulación visomotora (política VLA).
- Integración de percepción visual y señales táctiles ("sense") mediante MoE por modalidad.
- Ejecución de la tarea específica de selección de lata vacía ("empty can selection").
- Entrenamiento con DAgger, lo que implica capacidad de corregir desviaciones respecto a la política de imitación.
- Reanudación de entrenamiento desde checkpoints con estado del optimizador.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modo thinking.

## Casos de uso

- Selección de objetos en línea de manipulación robótica: el modelo ejecuta la política de agarre/selección de una lata vacía combinando visión y tacto, adecuado por su entrenamiento específico en esa tarea.
- Investigación en políticas táctiles: sirve como checkpoint de referencia para estudiar la contribución de cada sentido, ya que el repo incluye `contribution/` con `scripts/sense_contribution.py` sobre frames de entrenamiento.
- Reproducción de experimentos DAgger: el estado del optimizador permite reanudar hasta 5000 pasos, útil para comparar schedules de LR y duraciones de entrenamiento.
- Base para fine-tuning en tareas de pick-and-place: al partir de un modelo ya entrenado con DAgger, puede servir de inicialización para tareas de manipulación similares.
- Evaluación de arquitecturas MoE por modalidad en robótica: permite analizar el comportamiento de la mezcla de expertos por sentido frente a arquitecturas monolíticas.
- Despliegue en pipelines de simulación robótica: el autor indica que la evaluación en simulador está pendiente, por lo que el modelo puede usarse para preparar dicha evaluación con `params/` y `assets/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Simulator evaluation: pending".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (tamaño del repo 9.7 GB, que incluye pesos, norm stats y estado del optimizador; solo `params/` y `assets/` son necesarios para inferencia).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible (el autor referencia scripts de `tactile_base` y `scripts/train.py`, pero no documenta servidores de inferencia como vLLM, llama.cpp u Ollama).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openvtla_empty_can_selection_dagger_sense_nodrop` (este) | MoE por sentido sobre pi0.5 | no disponible | no disponible | other | Hugging Face |
| `yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1` | pi0.5 VLA con DAgger | no disponible | no disponible | other | Hugging Face |
| openpi / pi0.5 (base) | VLA | no disponible | no disponible | no disponible | Repositorio openpi |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte que este fine-tuning no es directamente comparable con ejecuciones de 5000 pasos desde la base demo-only, por partir de un checkpoint ya entrenado con DAgger y usar 3000 pasos.
- La evaluación en simulador está pendiente, por lo que no hay evidencia publicada de rendimiento en la tarea.
- La licencia es "other": es necesario revisar los términos exactos antes de cualquier uso comercial.
- Modelo altamente especializado en una única tarea (selección de lata vacía); su generalización a otras tareas no está documentada.
- No se documentan idiomas soportados, sesgos ni riesgos de alucinación en el contexto de políticas robóticas.
- Al reanudar el entrenamiento hasta 5000 pasos, el schedule de LR no reproduce una ejecución ininterrumpida, lo que puede afectar a la reproducibilidad.
- El repositorio es de 9.7 GB e incluye estado del optimizador; para inferencia solo se requieren `params/` y `assets/`.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_sense_nodrop-ftbest
- Modelo antecesor: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1
- Repositorio del autor: https://github.com/YuriPark0123/tactile_base
- Documentación MoE: `docs/moe.md` dentro de https://github.com/YuriPark0123/tactile_base
