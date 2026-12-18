# OpenRAL/rskill-act-aloha-aloha_insertion-fp32

## Resumen

rskill-act-aloha-aloha_insertion-fp32 es un paquete de inferencia para robótica publicado por OpenRAL que envuelve el checkpoint `lerobot/act_aloha_sim_insertion_human`, un modelo ACT (Action Chunking Transformer) de aproximadamente 52 millones de parámetros entrenado para la tarea de inserción bimanual de clavija en ranura (peg-in-socket) en el simulador `gym-aloha` (MuJoCo, entorno `AlohaInsertion-v0`). No se redistribuyen los pesos: el paquete aporta un manifiesto `rskill.yaml` con comprobación de capacidades, presupuesto de latencia, trazabilidad de licencia e integración con el registro local de OpenRAL.

El modelo resuelve el problema de generar acciones de manipulación bimanual de grano fino a partir de una única cámara RGB cenital (640 × 480) y del estado proprioceptivo de 14 grados de libertad (dos brazos de 7 DoF con pinzas paralelas). Es relevante como ejemplo reproducible de extremo a extremo de una política visomotora empaquetada con contrato de evaluación: incluye un benchmark local sobre 50 episodios con semillas 0–49 y un presupuesto declarado de 25 ms de latencia en fp32 sobre PyTorch.

La tarea de inserción es la más difícil de las dos publicadas en el artículo original de ALOHA (Zhao et al., 2023), y la tasa de éxito reportada en la reproducción local es del 20 % (10/50 episodios), coherente con la brecha que el propio artículo describe frente a la tarea de transferencia de cubo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT), transformer con decodificación por chunks de acciones |
| Parametros totales | ~52 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política visomotora con observación por paso, no modelo de lenguaje) |
| Tipos de cuantizacion | fp32 (único formato empaquetado en esta variante) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa lenguaje, solo visión y propriocepción) |
| Licencia | MIT (pesos upstream MIT; ficheros de envoltura OpenRAL bajo Apache-2.0) |
| Formato de pesos | no se copian pesos en el paquete; `weights_uri` apunta a `hf://lerobot/act_aloha_sim_insertion_human` (checkpoint LeRobot) |
| Tarea | `AlohaInsertion-v0` (inserción bimanual de clavija en ranura) |
| Chunk de acciones | 100 |
| Entradas | `observation.images.top` (RGB 640 × 480, float32), `observation.state` (vector de 14, float32) |
| Runtime | PyTorch |
| Latencia declarada | 25,0 ms |
| VRAM mínima declarada | no disponible (`min_vram_gb: null`) |
| Librería | lerobot |
| Pipeline | robotics |
| Versión del manifiesto | 0.1.0 |
| Rol rSkill | s1 |
| Embodiment | aloha (ALOHA bimanual Trossen, 14 DoF) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una política visomotora basada en transformer que predice secuencias de 100 acciones futuras (chunks) en lugar de una acción por paso, lo que reduce el error de acumulación y mitiga el problema de las paradas y arranques en tareas de manipulación de precisión. La entrada es una imagen RGB cenital y el vector de estado articular de 14 dimensiones; la salida es el chunk de acciones que se ejecuta en bucle cerrado con re-planificación.

El checkpoint está ajustado sobre el conjunto de demostraciones de simulación de inserción bimanual de ALOHA (`lerobot/act_aloha_sim_insertion_human`), derivado del trabajo de Zhao et al. (2023) sobre manipulación bimanual de grano fino con hardware de bajo coste. La model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO; para una política de imitación supervisada estos datos no se reportan en el paquete. La innovación técnica relevante es el propio mecanismo de chunking de acciones con horizonte 100, junto con el empaquetado rSkill que añade verificación de capacidades, control de latencia y trazabilidad de licencia sin duplicar pesos.

## Capacidades

- Generación de acciones de manipulación bimanual de grano fino: control coordinado de dos brazos de 7 DoF con pinzas paralelas.
- Inserción de precisión (peg-in-socket) en simulación MuJoCo (`AlohaInsertion-v0`).
- Predicción de chunks de 100 acciones por inferencia, con re-planificación en bucle cerrado.
- Consumo de una única cámara RGB cenital (640 × 480) más estado proprioceptivo de 14 dimensiones.
- Ejecución en simulación mediante `gym-aloha`; no se declara soporte de transferencia a hardware real en esta ficha.
- Integración con el registro local de OpenRAL y con el sistema de manifiestos `rskill.yaml` (comprobación de capacidades, licencia, presupuesto de latencia).
- No soporta tool calling, function calling, razonamiento multi-paso textual, ni capacidades de visión general fuera del dominio de la tarea.
- No procesa lenguaje natural: la etiqueta `en` refleja metadatos de la model card, no una capacidad multilingüe del modelo.

## Casos de uso

- Evaluación reproducible de políticas de manipulación: el paquete incluye el benchmark `aloha_insertion` con 50 episodios, semillas 0–49, `max_steps=400` y `success_key=is_success`, lo que permite comparar checkpoints bajo un protocolo fijo sin reescribir el arnés de evaluación.
- Línea base para investigación en inserción de precisión: con un 20 % de éxito (10/50), sirve como referencia inferior frente a la cual medir mejoras de arquitectura, datos o estrategias de chunking en la tarea más difícil de ALOHA.
- Integración en pipelines de CI de robótica: el manifiesto declara latencia (25 ms) y licencia (MIT), de modo que un pipeline puede validar presupuestos de tiempo y compatibilidad legal antes de ejecutar la simulación.
- Formación y demostración de manipulación bimanual: el escenario `scenes/benchmark/aloha_insertion.yaml` y la receta `just sim-custom` permiten ejecutar un episodio de demostración con `MUJOCO_GL=egl` y grabar vídeo de ejemplo.
- Estudio de modos de fallo: la model card publica un clip de caso de fallo (`aloha-insertion_fail.mp4`) con fotogramas de inicio, intermedio y fin, útil para analizar dónde se rompe la política en inserción.
- Comparación entre tareas del mismo embodiment: al compartir embodiment con el paquete hermano de transferencia de cubo, permite aislar el efecto de la dinámica de contacto de la tarea manteniendo constante el robot y la configuración de sensores.
- Prototipado de registro de habilidades: sirve como ejemplo de cómo declarar una habilidad robótica con `embodiment_tags`, `role`, `chunk_size` y `is_commercial_use_allowed` en un registro local.

## Benchmarks y rendimiento

| Suite | Episodios | Protocolo | Resultado |
|---|---|---|---|
| `aloha_insertion` | 50 | semillas 0–49, `success_key=is_success`, `max_steps=400` | 10/50 éxito (20 %) |

La evaluación se reprodujo localmente con `openral benchmark run --suite aloha --rskill act-aloha-insertion` (la suite `aloha` omite la tarea de transferencia de cubo mediante `evaluated_tasks`) y el resultado está marcado como `reproduced_locally: true` en `eval/aloha_insertion.json`. La model card señala que la cifra de inserción del artículo original es notablemente inferior a la de transferencia de cubo, y que la reproducción muestra la misma brecha, no una regresión; también advierte de que el protocolo upstream emplea intrínsecos de cámara distintos. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (`min_vram_gb: null`). Con ~52 M de parámetros en fp32, el peso de los parámetros ronda los 0,2 GB, pero no se declara un requisito de VRAM verificado.
- GPU recomendadas: no disponible. El paquete no especifica GPU objetivo; la ejecución de referencia es en simulación MuJoCo con `MUJOCO_GL=egl`.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de parámetros es compatible con GPU de consumo, pero no hay dato declarado.
- Opciones de despliegue: runtime PyTorch con la librería `lerobot`; ejecución vía `openral benchmark scene` y la receta `just sim-custom`. No se declaran soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política visomotora.
- Latencia: 25,0 ms declarada en el manifiesto para fp32 sobre PyTorch. Throughput no disponible.
- Entorno de ejecución: `MUJOCO_GL=egl uv run --all-packages --group sim openral benchmark scene --config scenes/benchmark/aloha_insertion.yaml --rskill rskills/act-aloha-insertion --no-write-eval --n-episodes 1 --save-dir example_videos`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rskill-act-aloha-aloha_insertion-fp32 | ~52 M | chunk de 100 acciones | Inserción bimanual ALOHA (sim) | 20 % éxito (10/50) | MIT | Paquete rSkill; pesos en `lerobot/act_aloha_sim_insertion_human` |
| rskill-act-aloha-aloha_transfer_cube-fp32 | ~52 M (misma familia ACT) | chunk de 100 acciones | Transferencia de cubo bimanual ALOHA (sim) | no disponible en esta ficha | MIT | Paquete hermano en el mismo repositorio OpenRAL |
| `lerobot/act_aloha_sim_insertion_human` | ~52 M | chunk de 100 acciones | Inserción bimanual ALOHA (sim) | no disponible en esta ficha (checkpoint upstream) | MIT | Hugging Face, librería lerobot |

La comparación relevante es con el checkpoint upstream y con el paquete hermano de transferencia de cubo: mismo embodiment, mismo tamaño y misma licencia, con diferencias únicamente en la dinámica de contacto de la tarea y en el empaquetado rSkill.

## Limitaciones y advertencias

- Tasa de éxito baja: 20 % (10/50) en el benchmark local de inserción; no es adecuado como política de producción sin un mecanismo de recuperación o re-planificación adicional.
- Solo simulación: la ficha declara soporte para `gym-aloha` MuJoCo; no se documenta transferencia a hardware físico.
- Entrada sensorial mínima: una única cámara RGB cenital de 640 × 480, sin vistas de muñeca ni de tercera persona; la política es sensible a cambios de intrínsecos de cámara, como advierte la propia model card.
- Dominio estrecho: entrenado exclusivamente para `AlohaInsertion-v0`; no generaliza a otras tareas de manipulación sin reentrenamiento o ajuste.
- Sin capacidades de lenguaje: no es un modelo de texto ni un VLA conversacional; la etiqueta `en` es metadato de la model card.
- Riesgo de alucinación en el sentido habitual de los LLM: no aplica; el riesgo equivalente es el fallo de la política ante estados fuera de distribución, que se manifiesta como intentos de inserción fallidos.
- Licencia: pesos MIT y envoltura Apache-2.0; el manifiesto declara `is_commercial_use_allowed: true`, pero conviene verificar las obligaciones de atribución de ambas licencias en un producto comercial.
- El paquete no copia pesos: la reproducibilidad depende de la disponibilidad del repositorio upstream `lerobot/act_aloha_sim_insertion_human`.
- Sin datos de sesgos, VRAM mínima ni throughput declarados; cualquier planificación de despliegue debe medirlos en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-act-aloha-aloha_insertion-fp32
- Checkpoint upstream: https://huggingface.co/lerobot/act_aloha_sim_insertion_human
- Artículo (arXiv 2304.13705): https://arxiv.org/abs/2304.13705
- Vídeo del caso de fallo: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/aloha-insertion_act_fail/full.mp4
- Catálogo de rSkills: https://openral.com/rskills
- Esquema del manifiesto: `python/core/src/openral_core/schemas.py` (repositorio OpenRAL)
- Evaluación local: `eval/aloha_insertion.json` (incluido en el paquete)
