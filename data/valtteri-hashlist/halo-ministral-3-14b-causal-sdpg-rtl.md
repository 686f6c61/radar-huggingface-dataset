# valtteri-hashlist/halo-ministral-3-14b-causal-sdpg-rtl

## Resumen

Halo-RTL Ministral-3-14B es un adaptador LoRA (PEFT) publicado por valtteri-hashlist que post-entrena el modelo mistralai/Ministral-3-14B-Instruct-2512-BF16 para el diseno y la reparacion de circuitos digitales en Verilog-2001. El adaptador se ha entrenado con la tecnica Turn-Causal Zero-Only Env-SDPG (una variante de aprendizaje por refuerzo con verificacion) dentro del entorno `halo_rtl`, que expone herramientas de escritura de RTL, lint, simulacion, sintesis y envio final. El trabajo se enmarca en la competicion White Circle Halo, en la pista `ft-mistral`.

El objetivo del modelo es resolver tareas de RTL multi-turno: el agente escribe codigo Verilog, lo pasa por lint y simulacion, corrige errores y vuelve a enviar hasta que la tarea verifica. Segun la model card, el adaptador mejora sustancialmente al modelo base en este dominio: pasa del 9,65% de pass@1 en el conjunto estandar (114 tareas) al 25,73% en las 342 episodios estandar, con una mejora pareada de +16,08 puntos sobre el base en el conjunto estandar (p < 0,0001) y de +9,17 puntos en un conjunto fresco de 120 tareas (p < 0,0001).

El modelo es relevante porque demuestra que un fine-tuning con RL verificable sobre un modelo denso de 14B puede mejorar de forma medible tareas de ingenieria de hardware, un dominio con poca cobertura en modelos abiertos. La licencia es Apache-2.0, lo que facilita su reutilizacion comercial, aunque el adaptador depende del modelo base y de su tokenizador y configuracion especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Ministral-3-14B) con adaptador LoRA; post-entrenamiento RL Turn-Causal Zero-Only Env-SDPG |
| Parametros totales | 14B (modelo base); el adaptador LoRA tiene r=64 sobre `language_model.layers` (tamano del repo 0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Ministral-3-14B; no se especifica el valor exacto) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base esta en BF16) |
| Idiomas soportados | no disponible (no se declaran idiomas en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusion con el base BF16 para inferencia |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 14B parametros (Ministral-3-14B-Instruct-2512-BF16) de Mistral AI. Sobre el se aplica un adaptador LoRA de rango 64 en las capas `language_model.layers`, entrenado con Turn-Causal Zero-Only Env-SDPG, una variante de policy gradient con verificacion ambiental. La configuracion reportada incluye `sdpg_beta_base: 0.15`, `sdpg_gate_mode: zero_only`, `sdpg_feedback_scope: next_edit`, y enmascaramiento de clases de accion y tokens de control. El checkpoint publicado es el paso 40 de un entrenamiento en 4x H100 (runs/ministral3-14b-turn-causal-324/checkpoint-40), fijado de antemano en el preregistro `ministral3_ablation_v1`.

Los datos de entrenamiento son `train_clean_v3_324.jsonl` del dataset `valtteri-hashlist/halo-rtl-cleanroom`: 324 tareas clean-room con licencia Apache-2.0 repartidas en 13 familias disjuntas, auditadas con `dedup_audit.py` contra `eval.jsonl`, `ood_family.jsonl` y dos conjuntos de items frescos. El entorno `halo_rtl` expone las herramientas `write_rtl`, `run_lint`, `run_sim`, `run_synth` y `submit_rtl`, de modo que la recompensa se obtiene de verificaciones reales de lint, simulacion y sintesis. Se incluye un brazo de control con GRPO ambiental de 1 bit (`use_env_sdpg: false`) con los mismos datos, hardware e hiperparametros, para aislar el efecto del metodo.

## Capacidades

- Generacion de codigo Verilog-2001 para diseno RTL: modulos, puertos, logica combinacional y secuencial.
- Depuracion multi-turno: interpreta errores de lint, simulacion y sintesis y aplica correcciones iterativas (hasta 12 turnos en evaluacion, 4096 tokens por turno).
- Uso de herramientas (tool calling) a traves del entorno `halo_rtl`: `write_rtl`, `run_lint`, `run_sim`, `run_synth`, `submit_rtl`.
- Razonamiento agentico de varios pasos: planificacion, edicion, verificacion y reenvio dentro del bucle de entorno.
- Capacidades generales heredadas del base Ministral-3-14B-Instruct (generacion de texto, instrucciones, codigo general); en la evaluacion general de 40 items el modelo mantiene un 80,0%, igual que el base y que el control.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision: el base es multimodal, pero en la evaluacion se desactiva la imagen (`--limit-mm-per-prompt '{"image": 0}'`); el adaptador no declara capacidades de vision.

## Casos de uso

- Reparacion automatica de RTL en CI: integrar el adaptador en un pipeline que reciba errores de lint o de simulacion de un modulo Verilog y proponga parches iterativos; el modelo esta entrenado especificamente para ese bucle write-lint-sim-submit.
- Generacion de modulos Verilog-2001 a partir de especificaciones: el agente escribe el modulo, lo valida con lint y simulacion y lo sintetiza antes de entregarlo, reduciendo el numero de iteraciones manuales.
- Asistente de diseno de hardware para equipos de FPGA/ASIC: apoyo en la escritura de logica combinacional y secuencial, con verificacion automatica en el propio flujo.
- Generacion de testbenches y correccion de errores de sintesis: usar `run_synth` para detectar problemas de sintetizabilidad y reescribir el codigo hasta que pase.
- Evaluacion comparativa de metodos de RL para codigo: el adaptador y su brazo de control (1-bit GRPO) sirven como referencia reproducible para estudiar SDPG frente a GRPO en tareas verificables.
- Investigacion en RLVR para dominios de hardware: el dataset clean-room de 324 tareas en 13 familias y el preregistro permiten replicar el experimento y medir mejoras pareadas con bootstrap.
- Formacion y docencia de Verilog: el modelo puede generar ejemplos de RTL y explicar correcciones a partir de los errores de simulacion, aunque requiere supervision por el riesgo de alucinacion.

## Benchmarks y rendimiento

Resultados reportados en la model card. La unidad es la tarea; pass@1 promediado sobre las semillas 101, 202 y 303, con `max_turns: 12` y `max_tokens: 4096`.

| Comparacion | Conjunto | Delta (pass@1) | IC95 | Tareas W/T/L | p |
|---|---|---:|---|---:|---:|
| Paso 40 vs base (prereg M2, misma ruta) | standard (114 tareas) | +16,08 | [+10,23, +22,22] | 35/73/6 | < 0,0001 |
| Paso 40 vs 1-bit Paso 40 (prereg M1) | standard (114 tareas) | +4,09 | [-0,88, +9,06] | 18/83/13 | 0,0690 |
| Paso 40 vs base (prereg M3, misma ruta) | fresh set_q (120 tareas) | +9,17 | [+5,00, +13,62] | 28/85/7 | < 0,0001 |
| Paso 40 vs 1-bit Paso 40 (prereg M3) | fresh set_q (120 tareas) | +2,22 | [-2,50, +6,94] | 20/84/16 | 0,2131 |

Evaluacion a 3 semillas:

| Brazo | fixed_eval (60) pass@1 / pass@3 | ood_family dsp_pipe (36) pass@1 / pass@3 | fresh_ood_s9999 (18) pass@1 / pass@3 | Tokens/episodio (fixed_eval) | General (40 items) |
|---|---:|---:|---:|---:|---:|
| Base (Ministral-3-14B-Instruct-2512-BF16, ruta HF) | 10,6% / 21,7% | 7,4% / 16,7% | 11,1% / 22,2% | 70.162,7 | 80,0% |
| 1-bit GRPO (Paso 40, control) | 26,1% / 40,0% | 14,8% / 27,8% | 20,4% / 33,3% | 63.270,7 | 80,0% |
| Turn-Causal Env-SDPG (Paso 40, publicado) | 27,2% / 35,0% | 22,2% / 30,6% | 27,8% / 38,9% | 58.489,8 | 80,0% |

Agregados sobre los 342 episodios estandar: pass@1 del 9,65% para el base en la misma ruta, 21,64% para el control 1-bit y 25,73% para Turn-Causal. En el conjunto fresco set_q (120 tareas, 360 episodios por brazo): 13,06% base, 20,00% control 1-bit y 22,22% Turn-Causal.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 14B parametros; en BF16 requiere aproximadamente 28 GB de pesos mas overhead de KV cache, por lo que no cabe en GPUs de consumo de 24 GB en BF16. El adaptador LoRA (0,5 GB) se fusiona con el base antes de servir.
- Cuantizaciones: no se publican cuantizaciones oficiales del adaptador; al ser un LoRA sobre un base BF16, la ruta recomendada es fusionar y servir en BF16, o cuantizar el base fusionado con herramientas externas (no documentado).
- GPU recomendadas: H100 (usadas en el entrenamiento, 4x H100) y A100 40/80 GB para inferencia en BF16. En GPUs de consumo (RTX 4090 24 GB) solo cabria con cuantizacion agresiva del base fusionado, no documentada por el autor.
- Opciones de despliegue: vLLM con `--config-format hf --tokenizer-mode mistral --limit-mm-per-prompt '{"image": 0}'`, sirviendo el adaptador fusionado con `merge_peft_adapter`. El script de evaluacion usa backend OpenAI contra un servidor vLLM en `http://127.0.0.1:8000/v1`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se reporta el consumo medio de tokens por episodio en `fixed_eval`: 58.489,8 tokens para Turn-Causal, 63.270,7 para el control 1-bit y 70.162,7 para el base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 RTL estandar | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Halo-RTL Ministral-3-14B (este) | 14B + LoRA r=64 | no disponible | 25,73% (342 episodios) | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 14B | no disponible | 9,65% (misma ruta) | Apache-2.0 | Hugging Face |
| Control 1-bit GRPO (mismo base, Paso 40) | 14B + LoRA | no disponible | 21,64% | Apache-2.0 | No publicado como checkpoint independiente en la informacion disponible |

No se dispone de datos de otros modelos abiertos especializados en Verilog/RTL en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- La ventaja sobre el control 1-bit GRPO es direccional y no alcanza significacion estadistica al nivel alpha 0,05 en ninguno de los dos conjuntos (p = 0,0690 en estandar y p = 0,2131 en set_q); la mejora solida y significativa es frente al modelo base.
- El modelo base resuelve solo el 9,65% de las tareas estandar y el 79,8% de sus tareas tienen 0/3 pases, por lo que el punto de partida es muy bajo y el margen de mejora absoluto sigue siendo grande.
- Riesgo de alucinacion en codigo Verilog: el modelo puede generar modulos sintacticamente validos pero funcionalmente incorrectos; la verificacion con lint, simulacion y sintesis es imprescindible antes de usar el RTL en produccion.
- El adaptador esta entrenado sobre 324 tareas de 13 familias clean-room; el rendimiento fuera de esas familias (ood_family, fresh_ood) cae respecto al conjunto estandar (22,2% y 27,8% de pass@1 frente al 27,2% en fixed_eval).
- Dependencia estricta del base y de la configuracion de servido: requiere fusionar el adaptador y servir con `--config-format hf --tokenizer-mode mistral`; otras rutas de tokenizacion o configuracion pueden degradar los resultados (la model card reporta diferencias entre rutas).
- Capacidades de vision desactivadas en la evaluacion; no se debe asumir comportamiento multimodal del adaptador.
- Idiomas soportados no declarados; el entrenamiento se centra en tareas tecnicas de RTL, no en conversacion general multilingue.
- Licencia Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base (tambien Apache-2.0 segun la model card) y de los datos de entrenamiento clean-room.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/valtteri-hashlist/halo-ministral-3-14b-causal-sdpg-rtl
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/valtteri-hashlist/halo-rtl-cleanroom
- Writeup de la competicion: https://huggingface.co/spaces/valtteri-hashlist/halo-competition-writeup
- Repositorio Halo: `whitecircle/halo` (referenciado en la model card; no se proporciona URL directa)
