# Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-qwen2.5-coder-7b-grpo

## Resumen

Este repositorio contiene un adaptador LoRA para el modelo Qwen2.5-Coder-7B-Instruct, entrenado con GRPO (TRL) sobre un entorno de aprendizaje por refuerzo de OpenEnv asociado al articulo arXiv 2605.07119 ("Classification Fields"). El adaptador se publica como un resultado negativo (run 1) dentro de un experimento de reproduccion para NeurIPS 2026: la politica aprendio a enviar siempre codigo valido, pero colapso sobre un unico programa debil, la heuristica `scaled_offset` del entorno, que vale 0.15 en semillas reservadas.

El interes de esta ficha no esta en el rendimiento del adaptador, sino en su valor como documentacion de un fallo de entrenamiento reproducible: muestra como una penalizacion dura por envio invalido (-3) sin termino KL que ancle la politica al modelo base provoca colapso de entropia (de 0.17 a 0.002 nats por token) y explotacion de una solucion trivial. La version corregida (run 2, con KL beta = 0.04 y penalizacion invalida de -1) alcanza una recompensa greedy de 0.955 en held-out.

El modelo subyacente es un transformer decoder-only de 7B parametros especializado en codigo, y el adaptador anade unos pocos millones de parametros entrenables (r = 16). El contexto, la tokenizacion y los idiomas heredan los del modelo base Qwen2.5-Coder-7B-Instruct. El adaptador en si no esta pensado para uso general en produccion, sino para investigacion sobre RL y entornos de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA (r = 16) entrenado con GRPO |
| Parametros totales | 7B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (repo de 0.2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-Coder-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parametros orientado a generacion de codigo. El post-entrenamiento usa GRPO (Group Relative Policy Optimization) implementado en TRL, con LoRA de rango 16 en modo "fit", sobre una GPU Modal L40S. La configuracion concreta: sin penalizacion KL, recompensa de -3 por envio invalido, 8 semillas x 8 completaciones por paso, learning rate 5e-5, temperatura 0.8, 100 pasos y 79 minutos de reloj. Solo se usaron semillas de entrenamiento.

El entorno de RL (OpenEnv, dataset `rl-env-2605.07119-ifs-extrapolation`) esta construido sobre el articulo arXiv 2605.07119 ("Classification Fields") y plantea una tarea de extrapolacion de campos de clasificacion. El fallo documentado es instructivo: la entropia de la politica cayo de 0.17 a 0.002 nats por token y la politica colapso sobre el programa "el hijo k es la media de los hijos k observados", que coincide con la heuristica `scaled_offset` del entorno. Las comprobaciones de reward hacking fueron limpias (sin patrones prohibidos en ninguna completacion), lo que indica que el problema fue de exploracion, no de trampa.

## Capacidades

- Generacion de codigo en el dominio del modelo base (Qwen2.5-Coder-7B-Instruct), incluyendo envio de programas validos en el entorno de extrapolacion (100% de envios validos en held-out, frente al 8% del base).
- Razonamiento sobre extrapolacion de campos de clasificacion dentro del entorno IFS.
- Capacidad de producir multiples completaciones muestreadas (temperatura 0.7) para evaluacion.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en el adaptador.
- No se documentan capacidades multilingues especificas del adaptador.
- No hay modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre colapso de politica en RL: el adaptador sirve como caso de estudio reproducible de como una penalizacion dura sin KL lleva a la politica a colapsar sobre una solucion trivial; util para disenar recompensas mas robustas.
- Reproduccion de experimentos de GRPO con TRL y LoRA: el repositorio incluye logs de entrenamiento (`training_logs/`) y codigo en el dataset, lo que permite reejecutar la configuracion exacta en una L40S en unos 79 minutos.
- Baseline para comparar con run 2: el adaptador corregido (KL beta = 0.04, invalido = -1) alcanza 0.955 greedy; comparar ambos aisla el efecto de esos dos hiperparametros.
- Docencia y divulgacion sobre reward hacking y entropia: los datos de entropia (0.17 a 0.002 nats/token) y recompensa (0.000 a 0.152) son un ejemplo concreto para explicar por que la exploracion importa en RL.
- Auditoria de entornos OpenEnv: el adaptador permite verificar que la heuristica `scaled_offset` del entorno es alcanzable por una politica debil, lo que informa sobre el diseno del reward.
- Validacion de pipelines de evaluacion held-out: el protocolo de 51 semillas con 1 completacion greedy y 4 muestras a T = 0.7 por semilla es reutilizable para otros entornos.

## Benchmarks y rendimiento

Resultados en held-out (51 semillas; 1 completacion greedy + 4 muestras a T = 0.7 por semilla), segun la model card:

| Metrica | Base 7B | Run 1 (este adaptador) |
|---|---|---|
| Envios validos | 8% | 100% |
| Recompensa media | 0.000 | 0.152 |
| Recompensa > 0 | 0% | 27% |
| Recompensa >= 1 | 0% | 6% |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.2 GB; el modelo base Qwen2.5-Coder-7B-Instruct requiere VRAM adicional segun cuantizacion.
- Entrenamiento realizado en una GPU Modal L40S (48 GB), con 79 minutos de reloj para 100 pasos.
- Inferencia: no se especifican requisitos; por el tamano del base (7B), cabe en GPUs consumer de 24 GB en cuantizacion de 4 bits y en A100/H100 para precision completa.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (run 1) | 7B + LoRA r=16 | no disponible | Recompensa media 0.152; 100% validos | apache-2.0 | Hugging Face |
| Run 2 (corregido) | 7B + LoRA | no disponible | Recompensa greedy 0.955 (0.686 muestreada) | no disponible | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | Recompensa media 0.000; 8% validos | no disponible en la informacion | Hugging Face |

No se dispone de comparacion con otros adaptadores RL de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo: la politica colapso sobre un unico programa debil (heuristica `scaled_offset`), por lo que no es adecuada para uso general ni como solucion al problema de extrapolacion.
- Entropia muy baja (0.002 nats por token): practicamente no hay diversidad en las completaciones, lo que limita su utilidad fuera del entorno de entrenamiento.
- Entrenada solo con semillas de entrenamiento; el rendimiento en distribuciones distintas no esta caracterizado.
- Sin termino KL en el entrenamiento, lo que favorecio el colapso; no debe reutilizarse esta configuracion sin corregir la recompensa.
- Sesgos y riesgo de alucinacion: no documentados especificamente para el adaptador; hereda los del modelo base.
- Licencia apache-2.0 para el adaptador; el uso comercial del modelo base depende de su propia licencia, no verificada aqui.
- No hay datos de benchmarks genericos ni de comportamiento multilingue del adaptador.
- El repositorio tiene muy poca traccion (36 descargas, 0 likes) y fue creado en diciembre de 2026; no hay garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-qwen2.5-coder-7b-grpo
- Run 2 (corregido): https://huggingface.co/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-qwen2.5-coder-7b-grpo-v2
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-extrapolation
- Verificacion: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-extrapolation/tree/main/verification
- Traza del agente: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/hf-chat-traces/blob/main/5f07d3c7.jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Paper de referencia: arXiv 2605.07119 ("Classification Fields")
