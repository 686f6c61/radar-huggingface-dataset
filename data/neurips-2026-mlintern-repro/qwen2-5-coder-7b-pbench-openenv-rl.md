# Neurips-2026-MLIntern-Repro/qwen2.5-coder-7b-pbench-openenv-rl

## Resumen

El modelo `qwen2.5-coder-7b-pbench-openenv-rl` es un conjunto de adaptadores LoRA de tipo PEFT publicados por el equipo Neurips-2026-MLIntern-Repro (participante individual `mevlanayalcin`) sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. No es un modelo entrenado desde cero, sino un ajuste fino orientado a reforzar el comportamiento de agentes LLM en tareas de contraste de hipotesis estadisticas en R, dentro del benchmark P-Bench. El repositorio incluye dos checkpoints: un adaptador de ajuste por refuerzo supervisado (RFT) en la raiz con r=32 y alpha=64, y un adaptador DPO-positivo anclado por KL en el subdirectorio `rpo_v6_kl_anchored/` con r=16 y alpha=32.

El trabajo se asocia al articulo arXiv:2608.07437, titulado "Fisher-R1: Training LLM Agents for Reliable Hypothesis Testing", y forma parte de una reproduccion para el hackathon NeurIPS 2026. El interes practico reside en que demuestra como el ajuste fino con LoRA sobre un modelo de codigo de 7B puede mejorar marginalmente el rendimiento en tareas de razonamiento estadistico multi-turno, al tiempo que reduce de forma notable los fallos de formato (nudges) mediante anclaje KL contra una referencia congelada.

La relevancia actual es doble: por un lado, ofrece pesos verificados por SHA-256 y una evaluacion exhaustiva sobre 425 tareas held-out; por otro, ilustra la variabilidad entre ejecuciones (hasta ±2,4 pp) en recetas de RL a pequena escala, un dato util para quienes planean reproducir experimentos similares. El contexto nativo es el del modelo base (32.768 tokens), aunque el entrenamiento se realizo con max_seq_len de 3072.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA PEFT |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-Coder-7B-Instruct); adaptadores LoRA adicionales (r=32/alpha=64 y r=16/alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con max_seq_len de 3072 |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en precision completa de los adaptadores) |
| Idiomas soportados | No disponible en la model card; hereda los del modelo base Qwen2.5-Coder (mayoritariamente ingles y chino, con soporte limitado de otros idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el modelo base en formato original de Qwen |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen2.5-Coder-7B-Instruct, con 7,6 mil millones de parametros y atencion causal estandar. Sobre el se aplican adaptadores LoRA en las 7 proyecciones de atencion y MLP. El checkpoint raiz (`v3_r32_export`) se entreno con una receta de ajuste por refuerzo supervisado (RFT) sobre 519 trayectorias ganadoras del dataset sintetico `train_rollouts_660_v3.jsonl`, con 3 epocas, 195 pasos, learning rate de 1e-4 y r=32/alpha=64. El checkpoint `rpo_v6_kl_anchored/` emplea DPO-positivo con anclaje KL contra una referencia congelada (beta=2.0, alpha_nll=0.5), usando 132 pares exactos de misma tarea y 311 anclas limpias, con r=16/alpha=32.

El entrenamiento se realizo en un entorno HTTP estilo OpenEnv (endpoints `/reset`, `/step`, `/state`, `/schema`, `/health`, `/metadata`) con R_libs de solo lectura, acumulando 6.060 episodios sin errores HTTP 500 desde la version v3. Los datos sinteticos cubren 22 familias de tests estadisticos y no presentan solapamiento de tareas ni ficheros con el benchmark P-Bench. La innovacion principal es el anclaje KL contra el modelo base congelado (`model.disable_adapter()`), que reduce los bucles de formato (nudges) en un 59,7 % respecto al base y un 62,6 % respecto a v3.

## Capacidades

- Generacion de texto y codigo en R para tareas de contraste de hipotesis estadisticas.
- Razonamiento multi-turno con hasta 14 turnos y 2048 tokens por turno en evaluacion.
- Ejecucion de tests estadisticos en 22 familias distintas dentro del entorno OpenEnv.
- Soporte de tool calling implicito a traves del protocolo HTTP del servidor OpenEnv (`/reset`, `/step`, `/state`).
- Capacidad de agente con razonamiento paso a paso y correccion de errores de formato.
- Capacidades de codigo generales heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Evaluacion de agentes estadisticos: el adaptador permite reproducir el benchmark P-Bench con un agente de 7B, comparando recetas RFT y DPO sobre el mismo modelo base para medir el impacto del ajuste.
- Investigacion en RL para LLMs: sirve como punto de partida para estudiar el efecto del anclaje KL en la reduccion de fallos de formato en entornos multi-turno con herramientas.
- Generacion asistida de scripts R: el modelo puede producir codigo R para tests estadisticos (t-test, ANOVA, chi-cuadrado, etc.) dentro de pipelines de analisis, aunque con validacion humana recomendada.
- Reproduccion de articulos: util para verificar los resultados de arXiv:2608.07437 y comparar checkpoints intermedios (v3, v4, v5, v6) sobre el mismo conjunto held-out de 425 tareas.
- Prototipado de entornos OpenEnv: el servidor HTTP y los adaptadores sirven como plantilla para construir entornos de evaluacion de agentes con R de solo lectura.
- Docencia e investigacion academica: permite estudiar la variabilidad entre ejecuciones (±2,4 pp) en recetas de RL a pequena escala con presupuesto limitado.

## Benchmarks y rendimiento

Resultados sobre el conjunto held-out P-Bench (N=425), con T=0,3, top_p=0,9, max_turns=14, max_tokens=2048 y 16 workers:

| Checkpoint | Easy Strict | Hard Strict | All Strict | All Raw | Mean Reward | Turnos | Nudges (fin) | Survival-55 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (Qwen2.5-Coder-7B-Instruct) | 52,71 % | 28,83 % | 40,24 % | 54,12 % | 0,4825 | 7,17 | 539 (48) | 65,45 % |
| v3_rft (merged-only) | 54,68 % | 33,33 % | 43,53 % | 59,53 % | 0,5243 | 6,33 | 580 (60) | 61,82 % |
| v3_r32_export (raiz `/`) | 55,67 % | 30,18 % | 42,35 % | 58,12 % | 0,5124 | 6,76 | 704 (71) | 61,82 % |
| v4_iter1 | 52,71 % | 25,68 % | 38,59 % | 53,65 % | 0,4776 | 8,07 | 956 (85) | 52,73 % |
| v4_iter2 | 40,89 % | 22,07 % | 31,06 % | 46,59 % | 0,4019 | 9,38 | 1.402 (127) | 45,45 % |
| v5_clean | 45,81 % | 29,73 % | 37,41 % | 50,59 % | 0,4509 | 7,86 | 957 (90) | 43,64 % |
| v6_rpo (`rpo_v6_kl_anchored/`) | 55,17 % | 28,83 % | 41,41 % | 56,94 % | 0,5027 | 6,47 | 217 (26) | 67,27 % |

El checkpoint raiz mejora al base en +2,12 pp estricto (McNemar p=0,42) y +4,00 pp bruto (p=0,162), sin significacion estadistica. El checkpoint v6_rpo reduce los nudges totales un 59,7 % frente al base (539 a 217) y los nudges finales un 45,8 % (48 a 26, McNemar p=0,0071), con la mejor tasa de supervivencia (67,27 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B requiere aproximadamente 14-16 GB en FP16, 8-10 GB en cuantizacion de 8 bits y 4-6 GB en 4 bits. Los adaptadores LoRA anaden una fraccion minima (el repo pesa 0,7 GB en total).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a gran escala con 16 workers; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en FP16 de una sola instancia.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en cuantizacion 8 bits, y en GPUs de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y el servidor OpenEnv propietario del proyecto (basado en HTTP). Para los adaptadores PEFT se requiere cargar el modelo base y aplicar `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion uso 16 workers y max_tokens=2048 por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | P-Bench Strict | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| qwen2.5-coder-7b-pbench-openenv-rl (raiz) | 7,6B + LoRA | 32.768 | 42,35 % | MIT | Hugging Face |
| qwen2.5-coder-7b-pbench-openenv-rl (v6_rpo) | 7,6B + LoRA | 32.768 | 41,41 % | MIT | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6B | 32.768 | 40,24 % | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-14B-Instruct | 14,7B | 32.768 | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante de 14B del mismo fabricante, ya que no se han publicado resultados de P-Bench para otros modelos en la informacion disponible.

## Limitaciones y advertencias

- Las mejoras sobre el modelo base no alcanzan significacion estadistica en la metrica principal (McNemar p=0,42 para strict y p=0,162 para raw), por lo que la ganancia practica es marginal.
- Existe una variabilidad entre ejecuciones de hasta ±2,4 pp, como demuestra la diferencia entre v3 original (43,53 %) y el reentrenamiento v3_r32_export (42,35 %).
- El ajuste esta especializado en tareas de contraste de hipotesis en R y 22 familias de tests; el rendimiento en dominios fuera de P-Bench no esta documentado.
- El checkpoint v4_iter2 muestra degradacion severa (31,06 % strict) por sobreentrenamiento con datos sin filtrar, lo que evidencia sensibilidad a la composicion del dataset.
- Los adaptadores requieren cargar el modelo base Qwen2.5-Coder-7B-Instruct, lo que anade complejidad de despliegue frente a un modelo fusionado.
- La licencia MIT se aplica a los adaptadores, pero el modelo base Qwen2.5-Coder-7B-Instruct tiene licencia Apache 2.0, que debe respetarse en uso comercial.
- No se documentan sesgos especificos ni evaluaciones de seguridad; se heredan los del modelo base.
- Riesgo de alucinacion en la generacion de codigo R y en la interpretacion de resultados estadisticos; se recomienda validacion humana en produccion.
- El contexto de entrenamiento (3072 tokens) es inferior al contexto nativo del modelo base (32.768), lo que puede limitar el rendimiento en tareas que requieran ventanas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/qwen2.5-coder-7b-pbench-openenv-rl
- Articulo arXiv: https://arxiv.org/abs/2608.07437
- Space interactivo Harbor/OpenEnv: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/pbench-2608-07437-harbor-rl
- Dataset de benchmark y checkpoints RL: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/pbench-2608-07437-harbor-rl
- Trazas de agente y auditoria: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/neurips2026-repro-agent-traces
- Dataset P-Bench original: https://huggingface.co/datasets/May2222/P-Bench
- Coleccion del portfolio NeurIPS 2026: https://huggingface.co/collections/mevlanayalcin/neurips-2026-ml-intern-repro-portfolio-6-papers-6b0db8ef7e67dc1cfd086f09
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
