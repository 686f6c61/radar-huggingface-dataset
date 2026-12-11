# Neurips-2026-MLIntern-Repro/chaining-2510-03086-qwen2.5-coder-7b-grpo

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base Qwen2.5-Coder-7B-Instruct mediante GRPO (Group Relative Policy Optimization) online puro, sin fase de calentamiento SFT. El entrenamiento se ha realizado en el entorno combinatorio Chaining-GAP OpenEnv, construido a partir del articulo arXiv:2510.03086 sobre alineacion de grafos combinatorios con GNNs de 2-FWL encadenadas. El autor es el equipo Neurips-2026-MLIntern-Repro, en el contexto del hackathon de reproduccion de NeurIPS 2026.

El modelo no es un LLM de proposito general: es un adaptador especializado en una tarea muy concreta de alineacion de grafos, donde el modelo debe proponer permutaciones de vertices mediante pares de intercambio (swaps) para maximizar una recompensa verificable. La relevancia radica en que demuestra que el RL online puro (sin SFT previo) puede mejorar de forma estadisticamente significativa una politica base de 7B parametros en una tarea estructurada, con ganancias medibles en recompensa media, tasa de formato valido y robustez frente a reetiquetado de vertices.

El adaptador tiene un tamano de repositorio de 0,2 GB, se distribuye bajo licencia MIT y utiliza la libreria PEFT. El modelo base Qwen2.5-Coder-7B-Instruct aporta la arquitectura transformer decoder-only y las capacidades de generacion de texto y codigo subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA (r=16, alpha=32, dropout=0.05) sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | 7B en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parametros. El entrenamiento utiliza GRPO online puro con `sft_warmup = false`, `learning_rate = 1e-5`, `beta = 0.04`, `num_generations = 8` y un batch efectivo de 32 completions por ciclo de optimizacion. Se ejecutaron 120 pasos de GRPO con 16 rollouts por paso, totalizando 1.920 rollouts puntuados. Antes del entrenamiento se verifico la varianza de recompensa en 32 prompts: el modelo base mostro varianza no nula en el 81,25% (26/32) de los grupos, lo que habilito el RL online sin SFT.

El entorno Chaining-GAP OpenEnv implementa una tarea de alineacion de grafos combinatoria con recompensa verificable en CPU (0,005 ms por llamada determinista). El sistema de recompensa incluye guardas que penalizan con -0,20 las permutaciones invalidas, indices fuera de rango, indices booleanos, auto-intercambios [u, u], pares duplicados o cancelados y presupuestos de mas de 8 swaps. El entrenamiento se ejecuto en Modal con 1 GPU NVIDIA L40S, `trl==1.20.0`, 3.208,5 s de tiempo total y 2.865,65 s de entrenamiento, con un coste estimado de 1,7379 USD.

## Capacidades

- Generacion de texto y razonamiento estructurado orientado a la tarea de alineacion de grafos.
- Produccion de acciones en formato JSON valido (tasa de formato valido del 100% tras el entrenamiento, frente al 98,44% del modelo base).
- Propuesta de permutaciones mediante pares de intercambio (swaps) con presupuesto limitado a 8 swaps por episodio.
- Razonamiento multi-paso dentro de un episodio de RL (secuencia de swaps hasta resolver o agotar presupuesto).
- Capacidades de codigo heredadas del modelo base Qwen2.5-Coder-7B-Instruct (no evaluadas especificamente en este adaptador).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Alineacion de grafos combinatoria en investigacion: el adaptador se usa como politica para proponer swaps de vertices en el entorno Chaining-GAP, adecuado porque ha sido entrenado especificamente con la recompensa de ese entorno y mejora la recompensa media de 0,0866 a 0,1367 en el split solvable.
- Reproduccion de experimentos de RL con recompensa verificable: sirve como referencia para validar pipelines GRPO online puro sin SFT, ya que documenta hiperparametros, numero de pasos, rollouts y resultados estadisticos.
- Estudio de robustez a reetiquetado de vertices: el adaptador mantiene ganancia positiva (0,1654 de recompensa media) sobre copias isomorfas con vertices permutados, lo que lo hace util para experimentos de invarianza.
- Evaluacion de reward hacking: el adaptador y su auditoria de 4 partes permiten estudiar colapso de entropia, trampas de ruido y padding de swaps en entornos RL con verificador determinista.
- Generacion de acciones JSON validas en agentes con restricciones de formato: la tasa de formato valido del 100% y 0 rechazos de guardas lo hacen adecuado como componente de un agente que debe emitir acciones estructuradas.
- Base para fine-tuning posterior en tareas de grafos: al ser un adaptador LoRA ligero (0,2 GB) sobre Qwen2.5-Coder-7B-Instruct, se puede combinar o continuar entrenando en entornos similares con coste reducido.
- Docencia y divulgacion de RL para LLMs: el bajo coste de entrenamiento (1,74 USD en una L40S) y la trazabilidad de artefactos lo hacen util para replicar experimentos en cursos o talleres.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la tarea de alineacion de grafos del entorno Chaining-GAP, no a benchmarks estandar de LLM (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks estandar en la informacion disponible.

| Politica | All (N=128) | Solvable (N=104) | Relabeled (N=104) | Pos-Gain Rate (N=104) | Relabeled Pos-Gain | Exact Solve (N=104) | Valid Format | Guard Rejections |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen2.5-Coder-7B-Instruct | 0,0688 | 0,0866 | 0,1203 | 38,46% | 44,23% | 0,00% (0/104) | 98,44% | 1,56% |
| Pure-GRPO (120 pasos, zero SFT) | 0,1110 | 0,1367 | 0,1654 | 52,88% | 63,46% | 0,96% (1/104) | 100,00% | 0,00% |

Significancia estadistica (base vs. Pure-GRPO):

- Wilcoxon signed-rank pareado en held-out solvable (N=104): delta medio de recompensa +0,0501, p = 0,00237.
- McNemar exacto en tasa de ganancia NCE positiva (N=104): 21 tareas mejoradas solo por Pure-GRPO frente a 6 solo por base, p = 0,00592.
- McNemar exacto en resolucion exacta (N=104): 1 solo Pure-GRPO frente a 0 solo base, p = 1,0.

Desglose por familia de grafos (N=128):

| Familia | N | Base Mean Reward | Pure-GRPO Mean Reward | Base Pos-Gain | Pure-GRPO Pos-Gain |
|---|---:|---:|---:|---:|---:|
| sparse_er | 21 | 0,0902 | 0,1422 | 33,33% | 61,90% |
| regular | 21 | 0,1310 | 0,1888 | 57,14% | 66,67% |
| watts_strogatz | 21 | 0,0755 | 0,1476 | 33,33% | 47,62% |
| sbm | 21 | 0,0711 | 0,0952 | 42,86% | 52,38% |
| realworld_ego | 20 | 0,0639 | 0,1083 | 25,00% | 35,00% |
| noise_trap (no resoluble) | 24 | -0,0083 | 0,0000 | 0,00% | 0,00% |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Qwen2.5-Coder-7B-Instruct requiere aproximadamente 14-15 GB en FP16/BF16 y unos 4-5 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion disponible).
- Entrenamiento documentado: 1 GPU NVIDIA L40S en Modal, con `trl==1.20.0`, 3.208,5 s de tiempo total y coste estimado de 1,7379 USD.
- GPU recomendadas para inferencia: L40S (usada en el entrenamiento), A100, H100; en consumer GPU cabe en RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantizacion de 4 bits del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `peft.PeftModel` sobre transformers; el modelo base combinado puede servirse con vLLM, TGI o llama.cpp/Ollama tras fusionar y cuantizar el adaptador (no documentado explicitamente en la informacion disponible).
- Latencia y throughput: no disponibles para inferencia general; el verificador del entorno tiene un coste de 0,005 ms por llamada en CPU determinista.

## Comparativa con modelos similares

No se dispone de adaptadores comparables documentados en la informacion proporcionada. La comparacion mas directa es con el propio modelo base sin adaptador, que se incluye en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Recompensa media (solvable, N=104) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | 0,0866 | Apache 2.0 (modelo base) | Hugging Face |
| Este adaptador (Pure-GRPO) | 7B + LoRA | no disponible | 0,1367 | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta especializado en la tarea de alineacion de grafos del entorno Chaining-GAP; su rendimiento fuera de ese entorno no esta evaluado y probablemente degrade las capacidades generales del modelo base.
- La resolucion exacta sigue siendo muy baja (0,96%, 1/104); el modelo mejora la recompensa media pero no resuelve la tarea de forma fiable.
- Riesgo de alucinacion en la generacion de acciones: aunque la tasa de formato valido es del 100% en held-out, el modelo puede proponer swaps suboptimos o no resolver grafos complejos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no documentadas; el adaptador se entreno solo con prompts del entorno, en un idioma no especificado.
- La licencia MIT se aplica al adaptador; el uso del modelo base Qwen2.5-Coder-7B-Instruct esta sujeto a su propia licencia (Apache 2.0 segun la informacion disponible del modelo base).
- El entrenamiento se realizo con un unico seed y 120 pasos; la significancia estadistica se reporta sobre el split held-out, pero la generalizacion a otras distribuciones de grafos no esta validada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/chaining-2510-03086-qwen2.5-coder-7b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/chaining-gap-openenv
- Space OpenEnv en Docker: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/chaining-2510-03086-openenv
- Space principal de reproduccion: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/chaining-2510-03086-repro
- Artefactos y trazas del agente: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/chaining-2510-03086-artifacts
- Paper de referencia: https://arxiv.org/abs/2510.03086
