# RoosterCogburn77/nodehome-gemma4-26b-a4b-calendar-exact

## Resumen

El modelo `RoosterCogburn77/nodehome-gemma4-26b-a4b-calendar-exact` es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base `google/gemma-4-26B-A4B-it` de Google DeepMind. Lo desarrolla el equipo liderado por Rooster-Cogburn77 en el marco de la competición "White Circle Halo Competition" (Track 14), y su propósito es muy concreto: resolver aritmética determinista de calendario bajo la tarea interna `calendar_exact_v1`, evaluada con un verificador exacto fijado por sha256.

El adaptador no busca mejorar la capacidad general de razonamiento del modelo base, sino comprimir el presupuesto de razonamiento para que el modelo entregue la respuesta dentro de una ventana de 2048 tokens. El modelo base, según la model card, tiende a consumir todo el presupuesto en su canal de pensamiento y se trunca antes de responder; el ajuste fino reduce drásticamente esa truncación.

La relevancia es metodológica más que de producto: es un ejemplo reproducible de cómo un LoRA pequeño (r=64) sobre las proyecciones de atención puede transformar el comportamiento de un modelo grande en una tarea acotada, con métricas pareadas, intervalos de confianza bootstrap y pruebas de McNemar. El repositorio ocupa 0,1 GB y contiene únicamente pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4, presumiblemente MoE según el sufijo A4B); adaptador LoRA sobre q_proj, k_proj, v_proj, o_proj |
| Parámetros totales | No disponible (el base se identifica como 26B; el adaptador LoRA no declara recuento) |
| Parámetros activos | No disponible (el sufijo A4B sugiere ~4B activos, no confirmado en la información) |
| Longitud de contexto | No disponible (el entrenamiento usa max_length=2048) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Rango LoRA | r=64, alpha=128 |
| Modelo base | google/gemma-4-26B-A4B-it (revisión 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado exclusivamente a las proyecciones de atención del modelo base (`q_proj`, `k_proj`, `v_proj`, `o_proj`), con `expert_parallel_size: 1` y gradient checkpointing activado. El entrenamiento se realizó con SFT sobre el conjunto `sft_train` de la tarea `calendar_exact_v1` (1200 filas, fijado por SHA-256 en `DATASET_CARD.md`), con una configuración de etapa 1: `max_length=2048`, `max_steps=110` (2 épocas × 55 pasos empaquetados), scheduler coseno, `warmup_steps=6`, `packing=true` (bloques empaquetados de 2048 tokens, B=220 por época) y un campo `reasoning_effort` inyectado.

El entrenamiento se ejecutó en HF Jobs sobre una GPU H200 con el entorno `hopper-1.3.0`, y la evaluación pareada con vLLM `vllm-0.32.0-1.3.0` en el mismo servidor con `--enable-lora`. La salud del entrenamiento: `global_step` 110, época 2.0, pérdida de 1,1847 a 0,003347, `train_runtime` 146,63 s, 873.692 tokens de entrada vistos y 558.648 tokens de salida sin enmascarar. El coste total de la etapa 1 fue de 2,69 dólares (0,32 de SFT y 2,37 de evaluación pareada). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento con canal de pensamiento (etiquetas think), heredado del modelo base.
- Aritmética determinista de calendario bajo la tarea `calendar_exact_v1`, con respuestas verificables por sha256.
- Compresión del presupuesto de razonamiento: responde dentro de 2048 tokens en la mayoría de casos OOD, frente a la truncación sistemática del base.
- Capacidad de operar como adaptador LoRA servido junto al base mediante vLLM con `--enable-lora`.
- Soporte de `reasoning_effort` como campo de control del esfuerzo de razonamiento.
- Capacidades multilingües, tool calling y agentes: no disponibles en la información proporcionada (dependen del base, no documentadas aquí).

## Casos de uso

- Automatización de cálculos de fechas en pipelines internos: el adaptador responde consultas de calendario deterministas (diferencias entre fechas, conversiones de epoch, días de la semana) dentro de un presupuesto de tokens acotado, lo que lo hace apto para servicios con latencia estricta.
- Evaluación de metodologías de ajuste fino: sirve como caso reproducible para estudiar compresión de presupuesto de razonamiento con métricas pareadas, intervalos bootstrap y McNemar.
- Servicio de bajo coste con LoRA sobre el base: al ser un adaptador pequeño (0,1 GB), puede cargarse dinámicamente con vLLM `--enable-lora` sobre una única instancia del modelo base, compartiendo GPU entre tareas.
- Generación de respuestas con latencia reducida: la mediana de latencia en OOD baja de 22,39 s a 2,01 s, lo que habilita su uso en asistentes interactivos donde el base sería demasiado lento por truncación.
- Investigación en truncación y presupuesto de tokens: permite medir el efecto de la truncación (de 96,25 % a 1,88 % en OOD) y diseñar políticas de `max_tokens` para producción.
- Prototipado de verificadores exactos: la tarea incorpora un verificador sha256 que puede reutilizarse como plantilla para otras tareas de aritmética determinista con validación automática.

## Benchmarks y rendimiento

Resultados medidos en `calendar_exact_v1` (base frente a adaptador, mismo servidor, `max_tokens=2048`, `reasoning_effort=medium`, semillas 42/137/2026 a T=0,7 más greedy; IC bootstrap pareado del 95 % y McNemar bilateral exacto):

| Split | Base pass | Adaptador pass | Delta | IC 95 % | McNemar p | Truncación (base → adaptador) |
|---|---|---|---|---|---|---|
| eval_seen (200 ítems) | 0,1250 | 0,7563 | +0,6313 | [+0,5750, +0,6876] | 3,78e-140 | 696 → 3 |
| eval_ood (200 ítems, held-out) | 0,0375 | 0,5375 | +0,5000 | [+0,4425, +0,5588] | 7,21e-113 | 770 → 15 |
| eval_canary (60 ítems) | 0,8375 | 0,9750 | +0,1375 | [+0,0708, +0,2083] | 3,61e-08 | 39 → 0 |

En `eval_ood`, los tokens de finalización medios bajan de 2033,1 a 203,9 y la latencia mediana de 22,39 s a 2,01 s (unas 10 veces). La familia más difícil, `epoch_conv`, se queda en 0,0250 (5/200) para el adaptador. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; el adaptador LoRA ocupa 0,1 GB en disco, pero requiere cargar el modelo base completo `google/gemma-4-26B-A4B-it`.
- GPU recomendadas: H200 para entrenamiento y evaluación según la model card; el base de 26B requiere GPUs de datacenter (A100 80 GB, H100, H200) para inferencia en precisión completa.
- GPU de consumo: no disponible; un modelo base de 26B no cabe en GPUs de consumo de 24 GB sin cuantización agresiva, y no se documenta soporte de cuantización.
- Despliegue: vLLM `vllm-0.32.0-1.3.0` con `--enable-lora` (documentado); llama.cpp, Ollama o TGI no documentados para este adaptador.
- Latencia y throughput: mediana de 2,01 s en OOD con el adaptador frente a 22,39 s del base; no se documenta throughput (tokens/s).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores o modelos de la misma categoría, ni datos de modelos alternativos para tareas de aritmética de calendario.

## Limitaciones y advertencias

- La mejora es compresión de presupuesto de razonamiento bajo `max_tokens=2048`, no una mejora general de capacidad: el base ya acierta entre el 96,15 % y el 100 % en las filas no truncadas.
- La familia `epoch_conv` (OOD held-out) se queda en 0,0250 (5/200); el ajuste no resuelve esa conversión.
- En `eval_ood`, la precisión condicional del adaptador en sus propias filas no truncadas (430/785 = 0,5478) es inferior a la del base (30/30 = 1,0000): el adaptador responde dentro de presupuesto pero no siempre acierta.
- Evaluación limitada a un conjunto de semillas (42/137/2026) más greedy, una sola H200 y únicamente la tarea `calendar_exact_v1`.
- Licencia no disponible: no puede confirmarse el uso comercial ni las restricciones de redistribución del adaptador ni del base.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- Riesgo de alucinación en tareas fuera de `calendar_exact_v1`: no hay evaluación que lo acote.
- El repositorio no declara pipeline ni datos de sesgos; no hay información sobre composición del dataset más allá de las 1200 filas fijadas por SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoosterCogburn77/nodehome-gemma4-26b-a4b-calendar-exact
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de configuración citado en la model card: `ft_gemma/configs/sft_lora_stage1.yaml` (no enlazado)
- Verificador citado: `pipeline/calendar_exact.py` (no enlazado)
- Dataset card citada: `DATASET_CARD.md` (no enlazado)
