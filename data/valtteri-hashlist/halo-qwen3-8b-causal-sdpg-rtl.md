# valtteri-hashlist/halo-qwen3-8b-causal-sdpg-rtl

## Resumen

Halo-RTL Qwen3-8B es un ajuste fino (adapter PEFT/LoRA) del modelo base Qwen/Qwen3-8B, desarrollado por valtteri-hashlist para la competicion White Circle Halo (pista `ft-hf`). El modelo esta post-entrenado especificamente para el diseno y la reparacion de circuitos RTL en Verilog-2001 dentro de un entorno multi-turno con herramientas (`write_rtl`, `run_lint`, `run_sim`, `run_synth`, `submit_rtl`). No es un modelo de proposito general: es un especialista en un dominio muy concreto, entrenado con refuerzo sobre un entorno de ejecucion real.

El metodo de entrenamiento es Turn-Causal Zero-Only Env-SDPG, una variante de aprendizaje por refuerzo con verificacion (RLVR) en la que la senal de recompensa proviene del entorno (lint, simulacion, sintesis) y se aplica con enmascaramiento KL por etiquetas de control y con `rollout_thinking: false`. Se compara contra un control de GRPO ambiental de 1 bit con datos, hardware y hiperparametros identicos. El checkpoint publicado corresponde al paso 60 sobre 4x H100.

La relevancia del modelo es metodologica y de nicho: demuestra que el RL con recompensa ambiental mejora la resolucion de tareas RTL frente al modelo base (paso de 8,9% a 16,1% de pass@1 en el conjunto `fixed_eval`) y frente al control de GRPO de 1 bit en el conjunto estandar, aunque la ventaja sobre el control no se reproduce en items frescos preregistrados. Es un artefacto de investigacion, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adapter PEFT/LoRA |
| Parametros totales | 8B (modelo base Qwen3-8B); el adapter se distribuye como pesos PEFT |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-8B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8 mil millones de parametros, y se ajusta mediante PEFT (LoRA) sobre un entorno de agente RTL. El entrenamiento usa Turn-Causal Zero-Only Env-SDPG con `sdpg_gate_mode: zero_only` y `sdpg_feedback_scope: next_edit`, ademas de enmascaramiento KL por etiquetas de control y `rollout_thinking: false`. La senal de recompensa no es un reward model aprendido, sino el resultado del entorno `halo_rtl`: lint, simulacion y sintesis sobre el codigo Verilog generado en cada turno.

Los datos de entrenamiento son las particiones RTL clean-room de `valtteri-hashlist/halo-rtl-cleanroom` (Apache-2.0), auditadas con `dedup_audit.py` para garantizar cero solapamiento con `eval.jsonl` y `ood_family.jsonl`. El entrenamiento se ejecuto en 4x H100 hasta el paso 60. La innovacion principal es el esquema de RLVR con causalidad por turno y feedback acotado a la siguiente edicion, comparado contra un control de GRPO ambiental de 1 bit con identicos datos, hardware e hiperparametros.

## Capacidades

- Generacion de codigo Verilog-2001 para diseno RTL.
- Reparacion iterativa de errores de diseno a partir de feedback de lint, simulacion y sintesis.
- Razonamiento multi-turno dentro de un entorno de agente con herramientas (`write_rtl`, `run_lint`, `run_sim`, `run_synth`, `submit_rtl`).
- Tool calling / function calling orientado al entorno `halo_rtl`.
- Capacidades generales heredadas de Qwen3-8B (mantiene 95,0% en el conjunto General de 40 items, igual que el base nothink).
- No se documentan capacidades de vision, audio ni thinking mode en rollout (se entrena con `rollout_thinking: false`).

## Casos de uso

- Reparacion automatica de modulos Verilog: el modelo recibe el codigo, ejecuta lint y simulacion via herramientas y propone ediciones sucesivas hasta pasar las comprobaciones; es adecuado porque fue entrenado exactamente con ese bucle de feedback.
- Generacion de RTL a partir de especificaciones: dado un enunciado de diseno, produce un modulo Verilog-2001 y lo valida con `run_synth` antes de `submit_rtl`.
- Asistente de depuracion en entornos de verificacion: integrado en un pipeline que expone lint y simulador como herramientas, el modelo itera sobre errores de compilacion y de testbench.
- Investigacion en RLVR: sirve como referencia reproducible de RL con recompensa ambiental para tareas de codigo con verificador determinista.
- Evaluacion comparativa de metodos de RL: el checkpoint y el control de 1 bit permiten replicar los experimentos pareados descritos en la model card.
- Prototipado de agentes para EDA: util para experimentar con bucles agente-entorno en flujos de diseno electronico antes de invertir en modelos mayores.
- Generacion de codigo RTL en tareas educativas o de benchmark: adecuado para medir pass@1 en familias de diseno como `dsp_pipe`.

## Benchmarks y rendimiento

Evaluacion a 3 semillas (101, 202, 303), `max_turns: 12`, `rollout_thinking: false`:

| Arm | `fixed_eval` (60) pass@1 / pass@3 | `ood_family` `dsp_pipe` (36) pass@1 / pass@3 | `fresh_ood_s9999` (18) pass@1 / pass@3 | Tok/ep (`fixed_eval`) | General (40) |
|---|---:|---:|---:|---:|---:|
| Base Qwen3-8B (nothink) | 8,9% / 18,3% | 3,7% / 5,6% | 1,8% / 5,6% | 45.212,5 | 95,0% |
| 1-bit GRPO (paso 60, control) | 11,1% / 13,3% | 10,2% / 19,4% | 11,1% / 11,1% | 54.346,8 | 92,5% |
| Turn-Causal Env-SDPG (paso 60, publicado) | 16,1% / 21,7% | 9,3% / 13,9% | 16,7% / 16,7% | 51.193,8 | 95,0% |

Conjunto fresco `set_q` (120 tareas, 360 episodios por brazo): base 3,9%, 1-bit paso 60 10,6%, Turn-Causal paso 60 12,5%.

Tests pareados (pass@1 medio sobre semillas, delta en puntos):

| Comparacion | Conjunto | Delta | IC95 | Tareas W/T/L | p |
|---|---|---:|---|---:|---:|
| Paso 60 vs base | standard (114) | +7,89 | [+2,92, +13,45] | 16/93/5 | 0,0031 |
| Paso 60 vs 1-bit paso 60 | standard (114) | +3,22 | [+0,58, +6,14] | 11/100/3 | 0,0197 |
| Paso 60 vs base | fresh `set_q` (120) | +8,61 | [+4,17, +13,33] | 19/98/3 | 0,0002 |
| Paso 60 vs 1-bit paso 60 | fresh `set_q` (120) | +1,94 | [-1,67, +5,56] | 13/101/6 | 0,1857 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un modelo de 8B en FP16 se requieren del orden de 16-18 GB, y en cuantizacion de 8 bits o 4 bits menos, pero no se publican cifras oficiales.
- GPU recomendadas: el entrenamiento se realizo en 4x H100; para inferencia no se especifican.
- Cabe en GPU consumer: probablemente si, dado el tamano de 8B, pero no se confirma en la informacion disponible.
- Opciones de despliegue: el ejemplo de reproduccion usa un backend compatible con la API de OpenAI (`--backend openai --base-url .../v1`), lo que sugiere servidores tipo vLLM o similar; no se detallan otras opciones.
- Latencia y throughput: no disponibles. Se reporta un consumo medio de 51.193,8 tokens por episodio en `fixed_eval` para el modelo publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 `fixed_eval` | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Halo-RTL Qwen3-8B (Turn-Causal SDPG) | 8B (adapter) | no disponible | 16,1% | apache-2.0 | Hugging Face |
| Halo-RTL Qwen3-8B (1-bit GRPO, control) | 8B (adapter) | no disponible | 11,1% | apache-2.0 | no publicado como checkpoint independiente en la informacion disponible |
| Qwen/Qwen3-8B (base, nothink) | 8B | no disponible | 8,9% | apache-2.0 | Hugging Face |

No se dispone de comparacion con otros modelos especializados en RTL en la informacion proporcionada.

## Limitaciones y advertencias

- La ventaja sobre el control de GRPO de 1 bit se observa en `fixed_eval` pero no se reproduce en items frescos preregistrados (p = 0,1857); la mejora sobre el modelo base si se mantiene.
- Las particiones `ood_family` y `fresh_ood_s9999` no separan al modelo del control.
- El modelo es un adapter PEFT: requiere cargar Qwen3-8B como base y aplicar el adapter; no es un checkpoint autonomo.
- Entrenado con `rollout_thinking: false`; no se documenta comportamiento con modo thinking activado.
- Dominio muy restringido (Verilog-2001 RTL); el rendimiento fuera de ese dominio no esta caracterizado mas alla del conjunto General de 40 items.
- Riesgo de alucinacion en la generacion de codigo RTL no validado por el entorno; el diseno del sistema asume verificacion via lint/sim/synth.
- No se documentan sesgos conocidos ni idiomas soportados.
- Uso comercial permitido por la licencia Apache-2.0, pero al ser un artefacto de investigacion con validacion limitada, no se recomienda su despliegue en produccion sin evaluacion propia.
- Los checkpoints intermedios (pasos 20 y 40) se describen como post-hoc y no sustentan ninguna afirmacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/valtteri-hashlist/halo-qwen3-8b-causal-sdpg-rtl
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/valtteri-hashlist/halo-rtl-cleanroom
- Writeup de la competicion: https://huggingface.co/spaces/valtteri-hashlist/halo-competition-writeup
