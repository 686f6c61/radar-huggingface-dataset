# neonforestmist/ropemover-sft-grpo-v2-qwen25-3b

## Resumen

RoPEMover 3D Relocation Controller es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario neonforestmist. Su funcion es mapear la geometria 3D compacta de una escena fuente y un brief en lenguaje natural sobre oclusion a una unica accion de reubicacion con cuatro parametros: desplazamientos en los ejes x, y, z y un factor de escala. El modelo se ha post-entrenado sobre el split de entrenamiento de 24 escenas del entorno de RL Harbor denominado RoPEMover 3D Depth-Aware Object Relocation (arXiv:2606.27332).

El adaptador combina una fase de ajuste supervisado (SFT) con una fase posterior de optimizacion mediante GRPO (Group Relative Policy Optimization) usando la libreria TRL. Se distribuye como adaptador PEFT (no como modelo completo), con pesos en safetensors y un tamano de repositorio de 0,1 GB, lo que refleja que unicamente contiene los pesos del adaptador y no el modelo base.

La relevancia de este modelo es acotada y experimental: se trata de un artefacto de investigacion ligado a un benchmark especifico de razonamiento espacial y control de reubicacion, no de un modelo de proposito general. Su interes radica en demostrar que un modelo pequeno (3B) con un adaptador LoRA entrenado con SFT + GRPO puede superar a un modelo frontera (gpt-5.4) en la tarea concreta del entorno Harbor, aunque con un margen estadisticamente limitado y sobre una muestra muy reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-3B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponibles |
| Licencia | qwen-research (Qwen Research License Agreement; solo investigacion y evaluacion no comercial) |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json + ficheros de tokenizer |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. La contribucion del adaptador es un modulo LoRA entrenado en dos etapas. La primera etapa (Arm 1, SFT-only) uso el SFTTrainer de TRL 0.19.1 con completion_only_loss activado, enmascarando el 100% del system prompt y del JSON de escena a -100 (verificado en 24 de 24 ejemplos), durante 8 epocas sobre 24 trayectorias de solver de observacion del split de entrenamiento, con lr=2e-4, scheduler coseno y seed=123, en una GPU a100-large (132,9 s).

La segunda etapa (Arm 2, este repositorio) parte exactamente del checkpoint SFT (commit 3a72eba9) y aplica 40 pasos de GRPOTrainer de TRL 0.19.1 con num_generations=4, per_device_train_batch_size=4, gradient_accumulation_steps=2, lr=2e-5, beta=0.04 y seed=123, optimizando la recompensa exacta del verificador v2 de Harbor sin bonificaciones de shaping. El entrenamiento se ejecuto en una a100-large durante 365,3 s. El manifiesto congelado tiene SHA-256 b7cf63564f81a0495c944ceb1fe130e93f728389d0d5b87eb8105aab6c89b4a1. La innovacion tecnica destacable es el uso de un entorno de RL verificado (Harbor) con recompensa determinista y sin shaping, lo que permite comparaciones pareadas fiables entre checkpoints.

## Capacidades

- Generacion de acciones de reubicacion 3D en formato JSON con los campos dx, dy, dz y scale.
- Razonamiento espacial sobre relaciones de oclusion (in_front_of, behind_partial) a partir de geometria de escena y un brief en lenguaje natural.
- Salida estructurada JSON valida (100% de validez en la evaluacion held-out de 8 escenas).
- Capacidades generales de Qwen2.5-3B-Instruct heredadas del base (generacion de texto, codigo, matematicas), aunque no evaluadas en esta ficha.
- No se documenta soporte de tool calling ni de function calling mas alla de la generacion del JSON de accion.
- No se documenta soporte de agentes multi-paso ni modo thinking.
- Capacidades multilingues no disponibles.

## Casos de uso

- Control de reubicacion de objetos en entornos 3D simulados: el modelo recibe la geometria de la escena y un brief de oclusion y devuelve una accion de reubicacion concreta, adecuado para pipelines de simulacion donde se necesita una politica ligera y determinista.
- Evaluacion de entornos de RL verificados: sirve como checkpoint de referencia para comparar recetas SFT frente a SFT+GRPO en el benchmark Harbor, gracias a su recompensa determinista y reproducible.
- Investigacion en razonamiento espacial: permite estudiar como un modelo de 3B con LoRA aborda relaciones de oclusion y profundidad, con resultados pareados frente a un modelo frontera.
- Generacion de datos sinteticos de acciones: puede usarse para producir trayectorias de reubicacion candidatas en el split de entrenamiento o en escenas nuevas, siempre dentro del dominio del entorno.
- Baseline de bajo coste en produccion experimental: al ser un adaptador de 0,1 GB sobre un base de 3B, el coste de despliegue es bajo frente a modelos frontera, adecuado para prototipos internos de investigacion.
- Comparacion de tecnicas de post-entrenamiento: su receta documentada (SFT con enmascarado de completion, GRPO con beta=0.04, 40 pasos) sirve como plantilla reproducible para experimentos con TRL en otras tareas de accion estructurada.
- Filtrado de escenas dificiles: dado que el modelo falla de forma sistematica en escenas con oclusion oculta (0/4 en behind para el frontera y fallos concretos en scene_035), puede emplearse para identificar casos limite que requieran supervision adicional.

## Benchmarks y rendimiento

Resultados held-out sobre n=8 escenas selladas (scene_033 a scene_040) con el verificador v2 congelado (SHA-256 ceea24ab...):

| Modelo (n=8 held-out) | v2 Mean | v1 Mean | JSON valido | Target Overlap | Depth-Order Pass | Mean term_depth |
|---|---:|---:|---:|---:|:---:|---:|
| Base (Qwen2.5-3B-Instruct) | 0,0027 | 0,0095 | 100% (8/8) | 0,0000 | 0/8 | 0,0000 |
| Frontier (gpt-5.4 via Maritime) | 0,4567 | 0,4726 | 100% (8/8) | 0,4492 | 4/8 (4/4 front, 0/4 behind) | 0,5000 |
| Supervised-Only (SFT-only) | 0,7465 | 0,7465 | 100% (8/8) | 0,8629 | 3/8 | 0,6429 |
| Supervised + GRPO v2 | 0,7874 | 0,7874 | 100% (8/8) | 0,9418 | 3/8 | 0,7283 |

Comparaciones pareadas v2 con bootstrap (10.000 remuestreos, seed=20261210):

| Comparacion pareada (n=8) | Media delta v2 | IC 95% pareado | Win / Tie / Loss |
|---|---:|---|---:|
| SFT-only − Base | +0,7438 | [+0,6459, +0,8283] | 8 / 0 / 0 |
| SFT+GRPO v2 − Base | +0,7847 | [+0,6985, +0,8667] | 8 / 0 / 0 |
| SFT+GRPO v2 − Frontier (gpt-5.4) | +0,3308 | [+0,0306, +0,6528] | 4 / 0 / 4 |
| SFT+GRPO v2 − SFT-only | +0,0409 | [-0,0373, +0,1544] | 5 / 0 / 3 |

Desglose por escena held-out (v2 Reward / Target Overlap / Depth-Order Pass):

| Escena | Relacion | Base (v2) | Frontier gpt-5.4 | SFT-Only | SFT+GRPO v2 | Delta (GRPO − SFT) |
|---|---|---:|---|---|---|---:|
| scene_033_held_out_behind | behind_partial | 0,0000 | 0,0000 · 0,00 · FAIL (hidden) | 0,9225 · 1,00 · PASS | 0,9694 · 1,00 · PASS | +0,0469 |
| scene_034_held_out_front | in_front_of | 0,0033 | 0,8319 · 0,81 · PASS | 0,6454 · 0,50 · FAIL | 0,6536 · 0,73 · FAIL | +0,0082 |
| scene_035_held_out_behind | behind_partial | 0,0009 | 0,0000 · 0,00 · FAIL (hidden) | 0,8275 · 1,00 · PASS | 0,7868 · 1,00 · FAIL | −0,0407 |
| scene_036_held_out_front | in_front_of | 0,0000 | 0,8822 · 0,89 · PASS | 0,8167 · 1,00 · FAIL | 0,8452 · 1,00 · FAIL | +0,0285 |
| scene_037_held_out_behind | behind_partial | 0,0129 | 0,0000 · 0,00 · FAIL (hidden) | 0,4875 · 0,83 · FAIL | 0,8915 · 0,92 · PASS | +0,4040 |
| scene_038_held_out_front | in_front_of | 0,0042 | 0,8773 · 0,88 · PASS | 0,8063 · 0,69 · PASS | 0,8300 · 0,89 · PASS | +0,0237 |
| scene_039_held_out_behind | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: el desglose por escena de scene_039 y scene_040 no esta completo en la informacion proporcionada.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el modelo base Qwen2.5-3B-Instruct en bfloat16 requiere aproximadamente 6 GB de VRAM, y en cuantizacion de 4 bits puede reducirse a unos 2-3 GB (estimacion, no confirmada en la informacion).
- GPU recomendadas: el entrenamiento documentado uso a100-large (SFT y GRPO) y a10g-small (evaluacion). Para inferencia, una RTX 4090 (24 GB) o superior es suficiente para el base en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en 6 GB o mas con cuantizacion de 4 bits (estimacion).
- Opciones de despliegue: PEFT + transformers (receta oficial del repositorio), y potencialmente vLLM o TGI con soporte de adaptadores LoRA; llama.cpp y Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponibles. La evaluacion held-out completo en 142 s en una a10g-small para 8 escenas, y el entrenamiento SFT en 132,9 s y el GRPO en 365,3 s en a100-large.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento v2 (n=8) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| RoPEMover SFT+GRPO v2 (este) | 3B + LoRA | no disponible | 0,7874 | qwen-research (no comercial) | Hugging Face |
| RoPEMover SFT-only (Arm 1) | 3B + LoRA | no disponible | 0,7465 | qwen-research (no comercial) | Checkpoint intermedio (commit 3a72eba9) |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible | 0,0027 | qwen-research | Hugging Face |
| gpt-5.4 (via Maritime) | no disponible | no disponible | 0,4567 | propietaria | API Maritime |

La comparativa se limita al entorno Harbor; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador.

## Limitaciones y advertencias

- Licencia qwen-research: uso restringido a investigacion y evaluacion no comercial; el uso comercial requiere autorizacion expresa del titular de la licencia Qwen.
- El modelo es un adaptador de dominio muy especifico: solo genera acciones de reubicacion en el formato del entorno RoPEMover; no es un modelo de proposito general.
- Muestra de evaluacion muy reducida (n=8 escenas held-out), lo que limita la significancia estadistica; la mejora de GRPO sobre SFT-only no es concluyente (IC 95% incluye cero: [-0,0373, +0,1544]).
- Fallo sistematico en escenas con oclusion oculta (behind): 0/4 en el modelo frontera y fallos concretos en scene_035 con GRPO.
- Rendimiento inferior al frontera gpt-5.4 en 4 de 8 escenas, con diferencia media de +0,3308 pero IC amplio.
- Riesgo de alucinacion en la geometria de escena si la entrada no sigue el formato esperado; el JSON de salida puede ser valido sintacticamente pero incorrecto espacialmente.
- Idiomas soportados no documentados; el brief de entrada esta en lenguaje natural pero no se especifica cobertura multilingue.
- Sin datos de sesgos conocidos ni de comportamiento fuera del dominio Harbor.
- Requiere el modelo base Qwen2.5-3B-Instruct en el commit aa8e72537993ba99e69dfaafa59ed015b17504d1 para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neonforestmist/ropemover-sft-grpo-v2-qwen25-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset del entorno Harbor: https://huggingface.co/datasets/neonforestmist/ropemover-harbor-rl
- Paper de referencia: arXiv:2606.27332 (RoPEMover 3D Depth-Aware Object Relocation)
- Repositorio TRL: https://github.com/huggingface/trl
- API Maritime LLM: https://api.maritime.sh/api/llm/v1
