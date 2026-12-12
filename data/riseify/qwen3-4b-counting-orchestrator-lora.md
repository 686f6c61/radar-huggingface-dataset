# Riseify/qwen3-4b-counting-orchestrator-lora

## Resumen

El modelo `Riseify/qwen3-4b-counting-orchestrator-lora` es un adaptador LoRA entrenado sobre `Qwen/Qwen3-4B-Instruct-2507` para orquestar herramientas de conteo visual. Lo desarrolla el usuario Riseify en el contexto de la competición White Circle Halo, y su funcion principal no es responder directamente sobre imagenes, sino actuar como controlador que decide que herramienta de conteo invocar, con que temperatura de muestreo, cuando detenerse y como agregar el resultado final en un conteo generativo. La parte visual la resuelve un estimador congelado, `Qwen/Qwen3-VL-30B-A3B-Instruct`, servido a traves de vLLM.

El adaptador se entrena con Halo Async-GRPO, una variante de RL asincrona sobre el modelo base de 4 mil millones de parametros en BF16. La configuracion LoRA usa rango 32, alpha 64 y dropout 0.05 sobre los modulos de atencion y MLP. El entrenamiento se realizo en 432 pasos con 1.872 rollouts y 208.346 tokens generados, en aproximadamente 332 minutos, sobre una A100 de 40 GB y una H100 de 80 GB.

Su relevancia es acotada pero tecnica: demuestra como un modelo pequeno de 4B puede especializarse via RL para coordinar un sistema mayor de vision en una tarea concreta de conteo, con ganancias medidas en splits de evaluacion y sin degradacion significativa en capacidades generales como MMLU o GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; adaptador de 132.188.392 bytes (checkpoint-80) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4B parametros. La configuracion LoRA es r=32, alpha=64, dropout 0.05, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El modelo base permanece congelado en BF16, y el adaptador aprende exclusivamente la politica de orquestacion. El estimador visual `Qwen3-VL-30B-A3B-Instruct` tambien esta congelado y se sirve a 768x768 con 589.824 pixeles via vLLM 0.32.0 en BF16.

El entrenamiento usa Halo Async-GRPO con loss tipo DAPO, `num_generations=8`, `num_iterations=2`, epsilon 0.2 y epsilon_high 0.28, learning rate 1.5e-05 con schedule coseno y 5 pasos de warmup, `max_vlm_calls=5`, `max_turns=6`, `t_cap=0.8`, `reward_scale=0.025` y `call_penalty=0.025`. Se usaron 240 escenas balanceadas (120 `halo_train` y 120 `kubri_train`, con `zero_overlap=true` sobre 520 escenas). El entrenamiento completo duro 432 pasos con 1.872 rollouts y cero actualizaciones omitidas. Se publican dos checkpoints: `checkpoint-80` en la raiz del repositorio, seleccionado por recompensa interna de train-val de 0.697862, y `step-432` bajo `checkpoints/step-432/`.

## Capacidades

- Orquestacion de herramientas de conteo visual: decide que herramienta invocar entre cinco disponibles, en que orden y con que parametros.
- Asignacion de temperatura de muestreo por turno y control de pasos de parada.
- Generacion de conteos finales agregando las salidas de las herramientas invocadas.
- Razonamiento multi-turno acotado a un maximo de 6 turnos y 5 llamadas al VLM.
- Integracion con un VLM externo congelado (`Qwen3-VL-30B-A3B-Instruct`) mediante llamadas HTTP.
- No incluye vision propia: el adaptador no procesa imagenes directamente, solo coordina el estimador visual.
- Soporte de tool calling en el sentido de invocacion de herramientas del entorno `counting_orchestrator`.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- No se documentan modos de pensamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Conteo visual automatizado en entornos controlados: el adaptador coordina el VLM para contar objetos en escenas sinteticas (estilo Halo y KubriCount) con un maximo de 5 llamadas por episodio, lo que acota coste y latencia.
- Investigacion en RL para orquestacion de herramientas: sirve como referencia reproducible de Halo Async-GRPO con configuracion DAPO, util para estudiar politicas de asignacion de temperatura y parada temprana.
- Evaluacion de controladores sobre modelos mayores: al mantener congelado un VLM de 30B-A3B, permite medir cuanto aporta un controlador de 4B frente a un controlador base sin reentrenar el estimador.
- Pipelines de vision con presupuesto de llamadas: en escenarios donde cada invocacion al VLM tiene coste, el adaptador aprende a limitar llamadas y a reducir tokens de completado del VLM (20-33,5% menos que la alternativa `5x_vol_cot_t07`).
- Transferencia a dominios de conteo no vistos: los resultados en `ood_transfer` (SLE -24,26% frente al base) sugieren uso en tareas de conteo con distribuciones distintas a las de entrenamiento, siempre con validacion previa.
- Baseline para competiciones o benchmarks de agentes visuales: el repositorio incluye scripts de evaluacion (`train_orchestrator.py`, `async_grpo_orchestrator.yaml`, `RESULTS.md`) que permiten reproducir las comparaciones de 11 brazos.

## Benchmarks y rendimiento

Resultados publicados en la model card. SLE es la metrica principal (menor es mejor); MAE es error absoluto medio del conteo.

| Split | Episodios | Brazo | SLE medio | SLE mediana | MAE | Llamadas | Tokens VLM | Fallback |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| confirmatory | 300 | Base Qwen3-4B-Instruct-2507 | 0,039502 | 0,059412 | 48,67 | 4,00 | 341,8 | 0,0% |
| confirmatory | 300 | checkpoint-80 LoRA | 0,037355 | 0,061746 | 47,54 | 4,00 | 343,1 | 0,0% |
| confirmatory | 300 | step-432 final | 0,036840 | 0,061384 | 47,18 | 4,00 | 342,6 | 0,0% |
| ood_transfer | 120 | Base | 0,036077 | 0,050175 | 44,10 | 4,00 | 341,1 | 0,0% |
| ood_transfer | 120 | checkpoint-80 LoRA | 0,027326 | 0,048227 | 41,19 | 4,00 | 341,6 | 0,0% |
| ood_transfer | 120 | step-432 final | 0,023134 | 0,043800 | 38,21 | 4,00 | 340,0 | 0,0% |
| kubricount_transfer | 150 | Base | 0,037318 | 0,036761 | 7,62 | 4,01 | 286,9 | 0,0% |
| kubricount_transfer | 150 | checkpoint-80 LoRA | 0,032739 | 0,033215 | 6,73 | 4,35 | 328,0 | 0,0% |
| kubricount_transfer | 150 | step-432 final | 0,046226 | 0,033352 | 15,83 | 4,00 | 310,3 | 0,0% |

Contrastes pareados frente al controlador base: en `confirmatory`, SLE -0,002147 (-5,44%) con Wilcoxon p=0,6108; en `ood_transfer`, -0,008751 (-24,26%) con IC 95% BCa [-0,032308, -0,000465]; en `kubricount_transfer`, -0,004579 (-12,27%) con IC 95% BCa [-0,017594, -0,000471]. El checkpoint-80 quedo primero de 11 brazos en KubriCount.

Regresion en capacidades generales (7.377 ejecuciones greedy): MMLU estratificado 70,96% frente a 71,05% del base (1.140 items, McNemar p=1,0000); GSM8K completo 91,89% frente a 92,80% (-0,91 pp, p=0,0227, con 14 de 18 perdidas a `max_tokens=768`); en los 1.257 items no truncados, 95,94% frente a 96,02%.

## Requisitos de hardware

- El adaptador en si ocupa unos 132 MB (checkpoint-80) o 106 MB comprimido (step-432); el coste real esta en el modelo base de 4B.
- Inferencia del modelo base Qwen3-4B-Instruct-2507 en BF16: aproximadamente 8-9 GB de VRAM; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones generales, no publicadas por el autor).
- GPU consumer: cabe en RTX 3090, RTX 4090, RTX 4080 y GPUs con 8 GB o mas en cuantizacion, aunque la evaluacion oficial se hizo en BF16 sobre H100.
- El sistema completo requiere ademas servir `Qwen3-VL-30B-A3B-Instruct` (modelo MoE de 30B con 3B activos) via vLLM 0.32.0, lo que exige una GPU de 40-80 GB o configuracion multi-GPU.
- Entrenamiento documentado: 1x NVIDIA A100-SXM4-40GB con `sdpa` sincronizado por TCP NCCL con 1x NVIDIA H100 80GB HBM3, en Vertex AI Spot (job 8902468787920437248).
- Opciones de despliegue: PEFT sobre transformers, vLLM (usado en la evaluacion), integracion con el entorno `counting_orchestrator`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion reporta 26.992 peticiones HTTP sin errores non-200, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-counting-orchestrator-lora (checkpoint-80) | 4B + adaptador LoRA | No disponible | Orquestacion de conteo visual via RL | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Modelo instructivo general | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-30B-A3B-Instruct | 30B totales, 3B activos (MoE) | No disponible | Vision-lenguaje | No disponible | Hugging Face |
| Brazo `5x_vol_cot_t07` (mencionado en la model card) | No disponible | No disponible | Controlador alternativo con CoT volumetrico | No disponible | No disponible |

La comparacion mas directa es contra el modelo base sin adaptador: en `ood_transfer` el adaptador reduce SLE un 24,26% y en `kubricount_transfer` un 12,27%, mientras que en `confirmatory` la mejora es marginal (-5,44%, p=0,6108). Frente al brazo `5x_vol_cot_t07`, el checkpoint-80 usa entre un 20% y un 33,5% menos de tokens de completado del VLM en los tres splits. No se dispone de comparaciones con otros adaptadores de orquestacion publicos.

## Limitaciones y advertencias

- El adaptador no procesa imagenes: depende de un VLM externo congelado, por lo que su calidad esta acotada por el estimador visual.
- Entrenado sobre escenas sinteticas (Halo y KubriCount); la generalizacion a imagenes reales no esta validada en la informacion disponible.
- En `confirmatory` la mejora no es estadisticamente significativa (p=0,6108) y la mediana de SLE empeora ligeramente (0,061746 frente a 0,059412).
- El checkpoint final `step-432` degrada en `kubricount_transfer` (SLE 0,046226 frente a 0,037318 del base), por lo que no debe asumirse que el ultimo checkpoint sea el mejor.
- Regresion pequena pero significativa en GSM8K (-0,91 pp, p=0,0227), concentrada en items truncados a `max_tokens=768`.
- Limites operativos del entorno: maximo 6 turnos y 5 llamadas al VLM por episodio.
- Idiomas soportados no documentados; el modelo base Qwen3 tiene cobertura multilingue, pero el adaptador no reporta evaluacion por idioma.
- Riesgo de alucinacion en el conteo final no cuantificado en la model card.
- No se documentan sesgos especificos.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del VLM `Qwen3-VL-30B-A3B-Instruct` introduce una licencia adicional que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Riseify/qwen3-4b-counting-orchestrator-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- VLM estimador: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Resultados completos (referenciados en la model card): `RESULTS.md`, `results/phase5/report.md`, `results/phase5/phase5_audit_summary.json`
- Regresion general (referenciado): `results/phase5/general_regression_summary.json`
- Codigo de entorno y entrenamiento (referenciado): `temp_alloc/halo_env/orchestrator_env.py`, `temp_alloc/halo_env/train_orchestrator.py`, `temp_alloc/configs/async_grpo_orchestrator.yaml`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
