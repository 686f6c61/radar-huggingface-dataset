# tmhoanggg/so101-drawer-v3-pi05

## Resumen

`tmhoanggg/so101-drawer-v3-pi05` es un conjunto de checkpoints de política robótica (vision-language-action, VLA) obtenidos mediante fine-tuning de `lerobot/pi05_base` sobre el dataset `tmhoanggg/so101-drawer-v3`. Lo desarrolla el usuario de Hugging Face tmhoanggg y su propósito es el control de un brazo robótico SO-101 en una tarea de manipulación de cajón (drawer). No es un modelo de lenguaje de propósito general, sino un artefacto de investigación en robótica de imitación entrenado con LeRobot (commit f5c9bc02).

El repositorio contiene múltiples familias de checkpoints que comparten una receta común (encoder de visión congelado, Gemma + action expert entrenados, 30k pasos con batch 64, learning rate 2.5e-5 a 2.5e-6, warmup de 1k pasos, acciones articulares absolutas, chunk de 50, normalización por cuantiles) y se diferencian en el encoder visual utilizado: SigLIP original de pi0.5, VIRGIL, DINOv2-base o una rama lateral con encoder predictivo (método principal `option3_virgil_pred`). Se publican checkpoints cada 5k pasos en carpetas con el patrón `<policy>_<k>k`.

Su relevancia es acotada pero técnica: sirve como referencia reproducible para experimentos de sustitución de encoders visuales en políticas VLA y para comparar variantes de entrenamiento (congelado vs. rama lateral, acciones absolutas vs. relativas) sobre una misma tarea y dataset. El tamaño del repositorio, 391.8 GB, refleja la acumulación de decenas de checkpoints de gran tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (Gemma + action expert, encoder visual SigLIP/VIRGIL/DINOv2 según variante) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, una política VLA que combina un backbone de lenguaje Gemma con un "action expert" y un encoder visual. En todas las variantes el encoder de visión se mantiene congelado y se entrenan Gemma y el action expert con la misma receta: 30k pasos, batch 64, learning rate con decaimiento de 2.5e-5 a 2.5e-6, warmup de 1k pasos, acciones articulares absolutas, chunk de 50 y normalización por cuantiles. Solo se usan dos cámaras (SIDE y muñeca); la cámara frontal no se emplea.

Las variantes exploran cambios en la rama visual: `official_frozen_*` usa el SigLIP propio de pi0.5; `virgil_vit_*` y `dinov2_*` sustituyen SigLIP por VIRGIL o DINOv2-base con un proyector nuevo; `option3_virgil_pred_*` es el método principal, con un encoder (L_pred + delta L_sem, LIBERO 55.08) en una rama lateral de la opción 3; `option3_<enc>_*` y `dynaflip_<enc>_*` (solo stack-cup) entrenan ramas laterales con pi0.5 congelado o entrenado; `virgil_vit_swapv2_*` hace el intercambio en dos etapas (2k pasos solo proyector con lr 1e-4 y luego la receta, con aumento de imagen); y `official_frozen_relative_*` (solo drawer) usa acciones relativas con pinza absoluta. VIRGIL y DINOv2 requieren `github.com/tmhoanggg/r3m` (rama main) en `PYTHONPATH`.

## Capacidades

- Control de un brazo robótico SO-101 en una tarea específica de manipulación de cajón (drawer).
- Generación de acciones articulares en chunks de 50 pasos a partir de observaciones visuales (cámaras SIDE y muñeca).
- Variante con acciones relativas (`official_frozen_relative_*`) y pinza absoluta.
- Selección de encoder visual en tiempo de rollout mediante variables de entorno (`PI05_ENCODER=virgil_vit`, `PI05_ENCODER=dinov2`, `PI05_AUX=virgil_pred`).
- Checkpoints intermedios cada 5k pasos para estudiar la evolución del entrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, thinking mode, visión general, audio ni matemáticas.

## Casos de uso

- Investigación en sustitución de encoders visuales: comparar SigLIP, VIRGIL y DINOv2-base sobre la misma tarea y dataset usando los checkpoints `official_frozen_*`, `virgil_vit_*` y `dinov2_*` con el script `code/lerobot_rollout_pi05.py`.
- Reproducción de experimentos de rama lateral: evaluar `option3_virgil_pred_*` (método principal) frente a `option3_<enc>_*` y `dynaflip_<enc>_*` para medir el efecto de entrenar o congelar pi0.5.
- Estudio de acciones absolutas frente a relativas: usar `official_frozen_relative_*` y `official_frozen_*` sobre la tarea drawer para cuantificar diferencias en éxito de rollout.
- Punto de partida para fine-tuning en tareas de manipulación propias: partir de `lerobot/pi05_base` con la misma receta (30k pasos, batch 64, chunk 50) y sustituir el dataset por uno propio de SO-101.
- Análisis de currículo de entrenamiento: los checkpoints cada 5k pasos permiten trazar curvas de rendimiento y detectar sobreajuste o estancamiento.
- Docencia y divulgación en robótica de imitación: el repositorio incluye código de rollout (`lerobot_rollout_pi05.py`, `encoder_swap.py`, `aux_inject.py`) que sirve como ejemplo reproducible de evaluación de políticas VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona un valor aislado de LIBERO 55.08 asociado al encoder del método principal, sin tabla comparativa de tareas ni métricas de éxito de rollout para este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 391.8 GB por la acumulación de checkpoints, no por el tamaño de un único modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica LeRobot con el script `code/lerobot_rollout_pi05.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política robótica).
- Latencia y throughput: no disponibles. El autor recomienda usar el mismo `n_action_steps` y fps para todas las políticas al comparar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tmhoanggg/so101-drawer-v3-pi05` | no disponible | no disponible | no disponible (solo LIBERO 55.08 del encoder) | no disponible | Hugging Face, 0 descargas, 2 likes |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base de partida) |
| Otras políticas VLA de LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo específico para una única tarea (drawer) y un único robot (SO-101); no generaliza a otras tareas sin fine-tuning.
- Solo usa dos cámaras (SIDE y muñeca); la cámara frontal se descarta, lo que limita la percepción a esa configuración.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas y contexto no documentados; no es un modelo de lenguaje utilizable para texto general.
- Riesgo de sobreajuste al dataset de demostración; los checkpoints intermedios deben validarse con rollout real, no solo con pérdida de entrenamiento.
- Las variantes VIRGIL y DINOv2 requieren un repositorio externo (`github.com/tmhoanggg/r3m`) en `PYTHONPATH`, lo que añade dependencias frágiles para reproducir resultados.
- El repositorio de 391.8 GB dificulta su descarga y almacenamiento; conviene descargar solo las carpetas de checkpoint necesarias.
- Sin benchmarks publicados de éxito de rollout, el rendimiento real en producción es incierto.
- Riesgo de alucinación no aplicable en el sentido de texto, pero sí de acciones no válidas fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tmhoanggg/so101-drawer-v3-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/tmhoanggg/so101-drawer-v3 (referenciado en la model card)
- Repositorio de encoders: https://github.com/tmhoanggg/r3m
- LeRobot: https://github.com/huggingface/lerobot (commit f5c9bc02 citado en la model card)
