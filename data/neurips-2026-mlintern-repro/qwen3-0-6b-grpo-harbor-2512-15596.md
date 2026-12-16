# Neurips-2026-MLIntern-Repro/qwen3-0.6b-grpo-harbor-2512.15596

## Resumen

`qwen3-0.6b-grpo-harbor-2512.15596` es un checkpoint de Qwen3-0.6B ajustado con GRPO (Group Relative Policy Optimization) sobre el entorno de reparación de programas Harbor, desarrollado por Neurips-2026-MLIntern-Repro como validación end-to-end del pipeline de RL del paper "Corrective Diffusion Language Models" (arXiv:2512.15596v3). El modelo base es Qwen/Qwen3-0.6B, un transformer autoregresivo de 0,6 mil millones de parámetros con modo de razonamiento, y el ajuste se realizó sobre 72 tareas de reparación de código (24 de entrenamiento, 48 reservadas para evaluación) con recompensa binaria basada en tests unitarios ocultos.

El propósito declarado no es producir un modelo de reparación de código listo para producción, sino demostrar que el verificador Harbor es resistente a atajos y reproducible, y documentar los modos de fallo que deben corregirse antes de escalar. El entrenamiento consistió en 60 rollouts GRPO sobre una única A100-40GB con un coste estimado de 1,04 dólares, y los resultados en held-out se mantuvieron planos (0,1250 en el modelo base frente a 0,1042 en el checkpoint final). Es relevante como artefacto de reproducibilidad y como ejemplo documentado de por qué el RL de bajo presupuesto sobre modelos pequeños requiere presupuestos de respuesta más largos y grupos GRPO con mayor varianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Qwen3) |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (repo en safetensors, 1,5 GB) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (conversion desde Megatron, iteracion `iter_0000059`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B, un transformer autoregresivo con capacidad de generacion de texto y modo de razonamiento. Sobre esa base se aplico un ajuste GRPO de 60 rollouts (iteracion `iter_0000059`, step 59) en el entorno Harbor `tasks/crb-repair/`, que contiene 72 tareas de reparacion de programas divididas en 24 de entrenamiento y 48 held-out. La recompensa es binaria y proviene de tests unitarios ocultos (`dojo_reward.py`), de modo que el modelo no puede ver ni filtrar los tests durante la generacion. El entrenamiento se ejecuto en una sola A100-40GB con `n_samples_per_prompt=2` y un presupuesto de respuesta de 768 tokens, con un coste estimado de 1,04 dolares y un coste de observabilidad de 0,17 dolares durante 21 horas.

El paper de referencia (arXiv:2512.15596v3) describe la clase de fallos que el entorno busca reproducir: errores sintacticamente validos y preservadores de tipos en programas reales, como operadores intercambiados (`<` frente a `<=`), identificadores erroneos o literales corruptos que compilan pero rompen tests ocultos. El modelo CDLM a escala completa (LLaDA-8B y LLaDA2.0-mini 16B) aborda esta tarea con reparacion paralela in-place en aproximadamente 2 pasadas de forward; este checkpoint de 0,6B es una politica autoregresiva complementaria, pensada para ediciones de longitud variable (inserciones, borrados, refactorizaciones multilinea) que el remask-then-repredict de difusion no cubre bien. No se documento el numero de tokens de entrenamiento ni la composicion del dataset mas alla de las 24 tareas de entrenamiento del entorno Harbor.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (el tag `conversational` aparece en los metadatos).
- Razonamiento en modo extendido: el modelo base Qwen3-0.6B soporta modo de razonamiento con etiquetas think, y el autor documenta que el checkpoint pasa el presupuesto de 768 tokens razonando en prosa sin emitir un bloque de codigo.
- Reparacion de codigo en el entorno Harbor: la politica fue entrenada con recompensa de tests unitarios ocultos sobre tareas `crb-repair`.
- Generacion de codigo Python: el modo de fallo documentado (no emitir bloque de codigo) sugiere que el modelo puede producir codigo, pero con fiabilidad baja bajo el presupuesto de tokens del ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; el autor propone usarlo como politica de reparacion dentro de bucles de agentes de codigo, pero no se reportan resultados de ese uso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Validacion de entornos de RL para reparacion de codigo: el checkpoint sirve como artefacto de referencia para comprobar que el verificador Harbor es resistente a atajos y que la recompensa es reproducible; se usaria ejecutando los 48 ids held-out con `dojo_reward.py` y comparando contra el step 0.
- Reproducibilidad de experimentos GRPO: investigadores que quieran replicar el pipeline de RL del paper pueden partir de este checkpoint y de los logs del dataset `repro-2512.15596-cdlm-logs` para inspeccionar curvas de recompensa, truncamiento y varianza por grupo.
- Diagnostico de modos de fallo en politicas pequenas: el dashboard de Modal Dojo permite analizar por que un modelo de 0,6B agota el presupuesto de 768 tokens en prosa; util para disenar presupuestos de respuesta y tamanos de grupo antes de escalar.
- Reparacion de codigo en CI/CD (solo tras escalar): el autor indica que una version a mayor escala con presupuesto de respuesta mayor y `n_samples_per_prompt=8` podria reparar defectos de operadores, identificadores y literales contra suites de tests reales en sandboxes aislados; este checkpoint concreto no alcanza ese nivel.
- Politica de reparacion dentro de agentes de codigo (solo tras escalar): el paper sugiere integrar una politica autoregresiva de reparacion en bucles agénticos que localicen el bug, emitan un parche minimo y verifiquen contra tests ejecutables, cubriendo inserciones, borrados y refactorizaciones multilinea.
- Edicion estructural de codigo (solo tras escalar): como complemento a los CDLM de difusion, una politica autoregresiva entrenada con ejecucion puede manejar ediciones de longitud variable que el remask-then-repredict de longitud fija no puede alcanzar.
- Estudio academico de GRPO con recompensa verificable: el checkpoint y sus logs permiten analizar el fenomeno de grupos con varianza cero (39 de 60 lotes con `zero_std/count_0.0 = 2`) y su efecto en la senal de aprendizaje.

## Benchmarks y rendimiento

Resultados en los 48 ids held-out del entorno Harbor (recompensa = exito en tests ocultos, `dojo_reward.py`):

| Modelo | Recompensa | Aciertos | Evaluacion truncada @ 768 tok |
|---|---:|---:|---:|
| Qwen3-0.6B base (step 0) | 0,1250 | 6 / 48 | 85,4 % |
| Pico intermedio (step 35) | 0,1458 | 7 / 48 | 85,4 % |
| Entrenado, 60 rollouts (`iter_0000059`, step 59) | 0,1042 | 5 / 48 | 87,5 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor concluye que la recompensa Harbor es resistente a atajos y reproducible, pero que este run de 60 rollouts se mantuvo plano y no mejoro la precision de reparacion en held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 1,5 GB en safetensors. No se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: el entrenamiento se ejecuto en una A100-40GB; para inferencia de un modelo de 0,6B se espera que quepa en GPUs consumer, pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato operativo es que la evaluacion trunca el 87,5 % de las respuestas a 768 tokens.
- Coste de entrenamiento documentado: 1,04 dolares estimados (60 rollouts, una A100-40GB) mas 0,17 dolares de observabilidad durante 21 horas; el tope de 20 dolares no se alcanzo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Harbor held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-0.6B GRPO Harbor) | 0,6B | No disponible | 0,1042 (5/48) | Apache 2.0 | Hugging Face |
| Qwen3-0.6B base (step 0) | 0,6B | No disponible | 0,1250 (6/48) | Apache 2.0 | Hugging Face |
| LLaDA-8B (CDLM del paper) | 8B | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |
| LLaDA2.0-mini (CDLM del paper) | 16B | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

La comparativa relevante es frente al modelo base: el ajuste GRPO de 60 rollouts no supera al step 0 en held-out (0,1042 frente a 0,1250), aunque el pico intermedio en el step 35 alcanzo 0,1458. Frente a los CDLM de difusion del paper (LLaDA-8B y LLaDA2.0-mini 16B), el autor senala explicitamente que este checkpoint no es un sustituto de esos adaptadores y que su valor es la validacion del entorno, no el rendimiento de reparacion.

## Limitaciones y advertencias

- No es un modelo de produccion: el autor lo describe como un artefacto de validacion de RL a pequena escala, no como un modelo de reparacion listo para usar.
- Truncamiento silencioso del 85-94 %: `eval/eval-truncated_ratio` se mantuvo entre 85,4 % y 93,8 % en las 6 evaluaciones (87,5 % en el step 59), con `response_len/median = 768,0`. El modelo gasta todo el presupuesto de 768 tokens razonando en prosa sin emitir un bloque de codigo Python.
- Grupos GRPO con varianza cero: con `n_samples_per_prompt=2` y una tasa base de acierto de ~12 %, `rollout/zero_std/count_0.0` alcanzo 2 en 39 de 60 lotes de entrenamiento, lo que degrada la senal de aprendizaje.
- Rendimiento plano o inferior al base: la recompensa held-out cae de 0,1250 (step 0) a 0,1042 (step 59); el pico intermedio (0,1458 en el step 35) no se consolido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B y los artefactos del paper deben verificarse por separado; no se documentan restricciones adicionales en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el modo de fallo documentado es la ausencia de codigo emitido, no la generacion de codigo incorrecto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada; el tag `conversational` sugiere uso conversacional, pero no se detallan idiomas.
- Entrenamiento con solo 24 tareas: la cobertura del ajuste es muy reducida y no permite generalizar a repositorios o clases de bugs fuera del entorno Harbor.
- Presupuesto de respuesta insuficiente: el autor recomienda un presupuesto mayor (>768 tokens o modo sin razonamiento) y `n_samples_per_prompt=8` antes de escalar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/qwen3-0.6b-grpo-harbor-2512.15596
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper: https://arxiv.org/abs/2512.15596v3
- Space de reproducibilidad: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/repro-2512.15596-cdlm
- Dataset de logs: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/repro-2512.15596-cdlm-logs
- Trazas de agente: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/trace-2512-15596-cdlm-cursor
- Coleccion CDLM Table 4: https://huggingface.co/collections/Neurips-2026-MLIntern-Repro/cdlm-251215596-table-4-repro-harbor-rl-and-grpo-6b1de1d6f24ef608ec6a4349
