# Neurips-2026-MLIntern-Repro/qwen2.5-coder-7b-grpo-tlcqm-2602.02358

## Resumen

`qwen2.5-coder-7b-grpo-tlcqm-2602.02358` es un adaptador LoRA de PEFT sobre el modelo base Qwen2.5-Coder-7B-Instruct, publicado por la organizacion Neurips-2026-MLIntern-Repro como artefacto de reproducibilidad del articulo arXiv:2602.02358v2. No es un modelo de proposito general, sino un checkpoint experimental de 40 pasos de entrenamiento con GRPO (Group Relative Policy Optimization) sobre una tarea concreta de emparejamiento de cuantiles condicionales (TLCQM) evaluada en un entorno OpenEnv alojado en Maritime.

El adaptador se entrena con TRL GRPOTrainer sobre una GPU Modal A100-80GB, con rango LoRA 32 y alpha 64 aplicado a las proyecciones q/k/v/o/gate/up/down. El objetivo declarado es verificar si el refuerzo con recompensas estructuradas mejora el rendimiento del modelo base en una tarea numerica con puertas de validacion estrictas.

Su relevancia es metodologica mas que practica: documenta de forma honesta un resultado negativo. Tanto el modelo base como el adaptador entrenado obtienen 0.0000 en la metrica estricta `r_eval` sobre el conjunto held-out, y el entrenamiento solo produce una mejora marginal en la recompensa modelada (`r_train` de 0.0375 a 0.0438). Es un ejemplo de trazabilidad de experimentos y de comprobaciones anti-reward-hacking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 32 (tamano del repo: 0.3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Configuracion LoRA | r=32, lora_alpha=64, lora_dropout=0.05 sobre q/k/v/o/gate/up/down_proj |
| Libreria | PEFT 0.17.1, TRL 0.21.0, Transformers 4.55.4, PyTorch 2.7.1 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parametros. El entrenamiento utiliza GRPOTrainer de TRL con 40 pasos, learning rate 1e-5, longitud maxima de completado de 2048 tokens y un total de 523.245 tokens generados. El entorno de recompensa es un servidor OpenEnv alojado en Maritime, y la tarea TLCQM consiste en producir codigo Python que resuelva un problema de emparejamiento de cuantiles condicionales, evaluado mediante puertas numericas multiplicativas.

La innovacion tecnica del artefacto no esta en el modelo sino en el andamiaje de evaluacion: ejecucion de codigo en subprocesos aislados sin red, con timeout de reloj, limite de memoria via RLIMIT_AS y una allowlist de imports validada por AST (`heldout/eval/allowlist.py`). Se incluyen cinco baselines triviales o de trampa (`trivial_mean_matching.py`, `trivial_constant.py`, `cheat_pooled_crps.py`, `cheat_hardcoded_beta.py`, `cheat_marginal_ot.py`) que puntuan 0.0 en la puerta estricta, mientras que el oraculo de referencia (`solution/solve.sh`) puntua 1.0, lo que valida que la recompensa no es trivialmente explotable.

## Capacidades

- Generacion de codigo Python orientada a tareas numericas y estadisticas (emparejamiento de cuantiles condicionales).
- Razonamiento multi-paso dentro del bucle de agente del entorno OpenEnv.
- Generacion de texto conversacional (pipeline declarado: text-generation, conversational).
- Capacidad base de Qwen2.5-Coder-7B-Instruct: generacion de codigo, matemáticas, tool calling y comprension multilingue de lenguajes de programacion (heredada, no re-entrenada de forma general).
- No se documentan modos especiales (thinking, vision, audio) en este adaptador.
- El adaptador no anade capacidades nuevas fuera del dominio TLCQM; su efecto medido es marginal.

## Casos de uso

- Reproduccion de experimentos de RL: sirve para replicar el resultado de arXiv:2602.02358v2 con los mismos hiperparametros (40 pasos GRPO, lr 1e-5, A100-80GB) y comparar contra el checkpoint publicado.
- Auditoria de reward hacking: util como caso de estudio de un entorno con baselines de trampa que puntuan 0.0 y un oraculo que puntua 1.0, para validar disenos de recompensa.
- Investigacion en GRPO sobre tareas de codigo: permite medir el efecto de 40 pasos de refuerzo sobre un modelo de 7B en una tarea numerica con puertas estrictas.
- Docencia y formacion: ejemplo real de resultado negativo documentado con logs (`trainer_state.json`) y trazas de agente (`trace-2602-02358-tlcqm-cursor`).
- Desarrollo de entornos OpenEnv: el adaptador y su dataset Harbor sirven como plantilla para montar entornos de RL con verificacion de codigo aislada.
- Evaluacion de pipelines de verificacion: probar el comportamiento de un modelo de codigo frente a restricciones de imports, memoria y tiempo de ejecucion.

## Benchmarks y rendimiento

Evaluacion held-out con el verificador de Harbor (8 completados muestreados por modelo):

| Modelo | Muestras | `r_eval` estricto medio | `r_train` modelado medio | `r_train` maximo |
|---|---:|---:|---:|---:|
| Base Qwen/Qwen2.5-Coder-7B-Instruct | 8 | 0.0000 | 0.0375 | 0.0500 |
| Adaptador GRPO 40 pasos | 8 | 0.0000 | 0.0438 | 0.0500 |

Resultado declarado por el autor: 40 pasos de GRPO elevan ligeramente la recompensa modelada (0.0375 a 0.0438; 7/8 frente a 6/8 pasando la estructura sintactica/API inicial), pero ni el base ni el checkpoint entrenado superan las 8 puertas numericas multiplicativas estrictas (`r_eval = 0.0000` en ambos casos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: una GPU A100-80GB en Modal (funcion `modal_grpo.py`), con 523.245 tokens generados en 40 pasos.
- Inferencia: el adaptador pesa 0.3 GB; requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct (unos 15 GB en fp16, aproximadamente 4-5 GB en cuantizacion de 4 bits).
- GPU consumer: cabe en RTX 4090 (24 GB) en fp16 con margen, y en GPUs de 8-12 GB con cuantizacion del modelo base.
- Despliegue: compatible con PEFT/vLLM/TGI cargando el adaptador sobre el base; llama.cpp y Ollama requeririan fusionar el adaptador (merge) y convertir a GGUF, no incluido en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `r_eval` TLCQM | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este adaptador (GRPO 40 pasos) | 7B + LoRA r=32 | no disponible | 0.0000 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | 0.0000 | Apache 2.0 | Hugging Face (modelo oficial) |
| Oracolo de referencia (`solution/solve.sh`) | no aplica | no aplica | 1.0 | no disponible | Dataset Harbor del autor |

No se dispone de comparaciones con otros adaptadores GRPO de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo: el adaptador no supera ninguna de las 8 puertas numericas estrictas (`r_eval = 0.0000`), por lo que no es apto para uso en produccion en la tarea TLCQM.
- Entrenamiento muy corto (40 pasos, 523.245 tokens): insuficiente para extraer conclusiones generales sobre la eficacia de GRPO en esta tarea.
- El adaptador esta especializado en un dominio muy estrecho; no mejora capacidades generales de codigo respecto al base.
- Riesgo de alucinacion y de generar codigo sintacticamente valido pero numericamente incorrecto, como muestran las 6/8 y 7/8 completados que solo pasan la estructura inicial.
- Idiomas soportados no declarados; el comportamiento multilingue es el heredado del base y no ha sido validado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de rendimiento ni soporte.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni mantenimiento previsto.
- No se han publicado benchmarks estandar; cualquier extrapolacion de rendimiento fuera de TLCQM carece de respaldo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/qwen2.5-coder-7b-grpo-tlcqm-2602.02358
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Paper: https://arxiv.org/abs/2602.02358v2
- Space de reproduccion: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/repro-2602-02358-tlcqm
- Dataset del entorno Harbor: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/harbor-2602-02358-tlcqm
- Space OpenEnv: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/openenv-2602-02358-tlcqm
- Traza del agente Cursor: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/trace-2602-02358-tlcqm-cursor
