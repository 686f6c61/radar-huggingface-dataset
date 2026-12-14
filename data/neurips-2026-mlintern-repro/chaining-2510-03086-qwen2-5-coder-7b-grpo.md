# Neurips-2026-MLIntern-Repro/chaining-2510-03086-qwen2.5-coder-7b-grpo

## Resumen

El modelo `chaining-2510-03086-qwen2.5-coder-7b-grpo` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-Coder-7B-Instruct` mediante GRPO (Group Relative Policy Optimization) en línea puro, sin fase de calentamiento SFT. Lo desarrolla el equipo Neurips-2026-MLIntern-Repro en el contexto del hackathon de reproducción de NeurIPS 2026, y su objetivo es reproducir y evaluar el artículo `arXiv:2510.03086` ("Chaining 2-FWL GNNs for Combinatorial Graph Alignment") mediante un entorno de aprendizaje por refuerzo llamado Chaining-GAP OpenEnv.

El modelo no es un modelo de propósito general, sino un artefacto de investigación: un adaptador de 154 MiB que enseña al modelo base a resolver tareas de alineación de grafos combinatoria (graph alignment) emitiendo secuencias de intercambios de vértices. El interés radica en que demuestra que el RL puro en línea, sin SFT previo, puede mejorar a un modelo de código de 7B en una tarea estructurada y verificable, con ganancias estadísticamente significativas frente al modelo base.

La relevancia actual está en su valor como caso de estudio reproducible de entrenamiento con GRPO sobre entornos OpenEnv, con trazas, artefactos y métricas publicadas. No está pensado como modelo de producción para generación de texto general, sino como evidencia empírica de un pipeline de RL verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B en el modelo base; adaptador LoRA de 154 MiB (r=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); `adapter_model.safetensors` de 154 MiB |
| Libreria | peft (entrenado con trl 1.20.0) |
| Configuracion LoRA | r=16, lora_alpha=32, lora_dropout=0.05; modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |
| Dataset de entorno | Neurips-2026-MLIntern-Repro/chaining-gap-openenv |
| SHA-256 del adaptador | 78cb8e3bc2a9c7c2af1f4ea813981f489489a459b07fa343c04a990e33e03c7b |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 7B (Qwen2.5-Coder-7B-Instruct) mediante LoRA con rango 16 y alpha 32 sobre los módulos de atención y MLP (q, k, v, o, gate, up, down). El entrenamiento usa GRPO en línea puro con `sft_warmup = false`, es decir, sin calentamiento supervisado. Se ejecutaron 120 pasos de GRPO con 16 rollouts por paso, totalizando 1.920 rollouts puntuados. Hiperparámetros: learning_rate 2e-5, beta 0.04, num_generations 8, per_device_train_batch_size 8, gradient_accumulation_steps 2 (batch efectivo de 16 completions por paso de optimización) y max_swaps 10.

Antes de entrenar se verificó la varianza de recompensa en 32 prompts de entrenamiento: el modelo base mostró varianza no nula en el 81,25% (26/32) de los grupos, lo que justificó el RL puro sin SFT. El entorno es Chaining-GAP OpenEnv, un entorno combinatorio de alineación de grafos basado en el artículo `arXiv:2510.03086`, donde el modelo emite secuencias de intercambios de vértices y un verificador determinista en CPU (0,005 ms por llamada) puntúa cada rollout. En 1.920 llamadas al verificador se registraron 69 rechazos por guardas. El cómputo se realizó en Modal con 1× NVIDIA L40S, con 3.208,5 s de tiempo total y 2.865,65 s de entrenamiento, a un coste estimado de 1,7379 USD.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen2.5-Coder-7B-Instruct (código, matemáticas, instrucciones).
- Resolución de tareas de alineación de grafos combinatoria mediante emisión de secuencias de intercambios de vértices (hasta 10 swaps).
- Formato de salida estructurado y validado por un verificador: 100% de formato válido en la evaluación held-out, frente al 98,44% del modelo base.
- Cumplimiento de guardas del entorno: 0 rechazos en 128 tareas evaluadas, frente a 2 del modelo base.
- Generalización a grafos isomorfos con relabelado de vértices (heldout_relabeled): mantiene ganancia positiva (0,1654 de recompensa media).
- Capacidad de tool calling / function calling: no disponible en la información proporcionada (no se documenta).
- Soporte de agentes y razonamiento multi-paso: orientado a un bucle de entorno con verificador, no a agentes generales.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no dispone de modo thinking, visión ni audio documentados.

## Casos de uso

- Reproducción de investigación en RL: sirve como artefacto reproducible para validar el pipeline GRPO en línea sobre entornos OpenEnv, con trazas y artefactos publicados que permiten auditar cada paso del entrenamiento.
- Estudio de alineación de grafos: el adaptador puede integrarse en experimentos que comparen políticas aprendidas frente a heurísticas greedy (0,1674 de recompensa en solvable) y oráculos de referencia (1,0000), aportando una línea base de RL puro.
- Evaluación de generalización estructural: útil para medir cómo una política entrenada en grafos `sparse_er`, `regular`, `watts_strogatz`, `sbm` y `realworld_ego` se comporta en copias relabeladas isomorfas, un escenario clásico de test de invariancia.
- Docencia y formación en RL verificable: el entorno con verificador determinista de 0,005 ms y las métricas publicadas lo convierten en un ejemplo didáctico de recompensa verificable y control de guardas.
- Benchmarking de modelos de código en tareas estructuradas: permite comparar Qwen2.5-Coder-7B-Instruct con y sin adaptador en una tarea no generativa, aislando el efecto del RL.
- Prototipado de pipelines de entrenamiento con TRL y PEFT: la configuración LoRA (r=16, alpha=32) y los hiperparámetros documentados sirven de plantilla para experimentos similares en otros entornos OpenEnv.

## Benchmarks y rendimiento

Evaluación held-out con N=128 (104 resolubles + 24 noise_trap) y N=104 relabelados:

| Politica | All (N=128) | Solvable (N=104) | Relabeled (N=104) | Pos-Gain Rate | Exact Solve | Formato valido | Rechazos de guarda |
|---|---:|---:|---:|---:|---:|---:|---:|
| Oráculo de referencia | 0,8125 | 1,0000 | 1,0000 | 100,00% | 100,00% (104/104) | 100,00% | 0/128 |
| Heuristica Greedy 1-Swap | 0,1360 | 0,1674 | 0,1959 | 62,50% | 0,96% (1/104) | 100,00% | 0/128 |
| Pure-GRPO (120 pasos, sin SFT) | 0,1110 | 0,1367 | 0,1654 | 52,88% | 0,96% (1/104) | 100,00% | 0/128 |
| Base Qwen2.5-Coder-7B-Instruct | 0,0688 | 0,0866 | 0,1203 | 38,46% | 0,00% (0/104) | 98,44% | 2/128 |
| Random Swaps (seed=0) | 0,0615 | 0,0757 | 0,0524 | 29,81% | 0,00% (0/104) | 100,00% | 0/128 |
| Frontier API (groq/qwen/qwen3.8-27b) | 0,0051 | 0,0255 | no ejecutado | no ejecutado | 0,00% (0/104) | 61,72% | 49/128 (43 errores API) |
| No-Op | 0,0000 | 0,0000 | 0,0000 | 0,00% | 0,00% (0/104) | 100,00% | 0/128 |
| Cheating Invalid | -0,2000 | -0,2000 | -0,2000 | 0,00% | 0,00% (0/104) | 100,00% | 128/128 |

Significancia estadística (base vs. Pure-GRPO, N=104 resolubles):

| Prueba | Resultado |
|---|---|
| Wilcoxon signed-rank pareado | delta medio +0,0501; p = 0,00237 |
| McNemar exacto sobre tasa de ganancia positiva | 21 mejoras solo GRPO vs. 6 solo base; p = 0,00592 |
| McNemar exacto sobre resolución exacta | 1 solo GRPO vs. 0 solo base; p = 1,0 |

Desglose por familia de grafos (N=128):

| Familia | N | Recompensa media base | Recompensa media Pure-GRPO | Pos-Gain base | Pos-Gain Pure-GRPO |
|---|---:|---:|---:|---:|---:|
| sparse_er | 21 | 0,0902 | 0,1422 | 33,33% | 61,90% |
| regular | 21 | 0,1310 | 0,1888 | 57,14% | 66,67% |
| watts_strogatz | 21 | 0,0755 | 0,1476 | 33,33% | 47,62% |
| sbm | 21 | 0,0711 | 0,0952 | 42,86% | 52,38% |
| realworld_ego | 20 | 0,0639 | 0,1083 | 25,00% | 35,00% |
| noise_trap (no resoluble) | 24 | -0,0083 | 0,0000 | no disponible | no disponible |

## Requisitos de hardware

- El adaptador LoRA pesa 154 MiB; el modelo base Qwen2.5-Coder-7B-Instruct requiere cargarse completo para la inferencia.
- VRAM estimada para inferencia en FP16: aproximadamente 14-16 GB para el modelo base de 7B, más el adaptador (muy reducido).
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 4-5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para entrenamiento: la configuración documentada usó 1× NVIDIA L40S (48 GB) en Modal.
- GPU para inferencia: cabe en GPU de consumo como RTX 4090 (24 GB) en FP16 y en RTX 3090/4080; en cuantización 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `transformers` + `peft`; para servir con vLLM, llama.cpp u Ollama es necesario fusionar el adaptador con el modelo base o usar soporte de LoRA del servidor.
- Latencia y throughput: no disponible en la información proporcionada; solo se documenta el tiempo de entrenamiento (3.208,5 s totales, 2.865,65 s de entrenamiento) y el coste estimado (1,7379 USD).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pure-GRPO (este adaptador) | 7B + LoRA r=16 | no disponible | 0,1110 all / 0,1367 solvable | MIT | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | 0,0688 all / 0,0866 solvable | no disponible en esta ficha | Hugging Face |
| Heuristica Greedy 1-Swap | no aplica (algoritmo) | no aplica | 0,1360 all / 0,1674 solvable | no disponible | Baseline del repo |
| Frontier API groq/qwen/qwen3.8-27b | 27B (aproximado por nombre) | no disponible | 0,0051 all / 0,0255 solvable | no disponible | API |

La comparación relevante es frente al modelo base y a la heurística greedy: el adaptador supera al base de forma significativa (p = 0,00237) pero aún queda por debajo de la heurística greedy 1-swap en recompensa media. No se dispone de comparación con otros adaptadores GRPO de la misma categoría.

## Limitaciones y advertencias

- El adaptador está especializado en una única tarea (alineación de grafos combinatoria); no debe usarse como modelo de generación de texto general sin el modelo base.
- Rendimiento inferior a la heurística greedy 1-swap (0,1367 vs. 0,1674 en solvable) y muy lejos del oráculo (1,0000); la resolución exacta es de solo 1/104.
- Entrenamiento corto (120 pasos, 1.920 rollouts) y con un único seed documentado (seed=0 en baselines); no se reportan intervalos de confianza sobre múltiples semillas.
- Riesgo de alucinación en la generación de secuencias de swaps: aunque el formato válido es del 100% en held-out, el verificador puede rechazar propuestas fuera de las guardas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de idioma: no disponible; el modelo base es multilingüe pero la tarea es estructural y no lingüística.
- Licencia MIT en el adaptador, pero el uso comercial depende también de la licencia del modelo base Qwen2.5-Coder-7B-Instruct, que no se detalla en esta ficha.
- El artefacto incluye una API de referencia (Frontier API) con 43 errores y 38,28% de rechazos de guarda, lo que indica fragilidad del entorno ante modelos externos.
- No apto para producción en tareas de alineación de grafos sin validación adicional: la generalización a familias no vistas no está evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/chaining-2510-03086-qwen2.5-coder-7b-grpo
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/chaining-gap-openenv
- Space OpenEnv en Docker: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/chaining-2510-03086-openenv
- Space principal de reproducción: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/chaining-2510-03086-repro
- Trazas y artefactos: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/chaining-2510-03086-artifacts
- Paper de referencia: https://arxiv.org/abs/2510.03086
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
