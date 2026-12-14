# nishantluhera/ministral-3-8b-ad-wc-grpo-v3

## Resumen

ministral-3-8b-ad-wc-grpo-v3 es un adaptador LoRA entrenado sobre el modelo instruct mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por Nishant Luhera y Mohak Gupta para la competicion White Circle Halo Competition 2026. Su proposito concreto es la defensa frente a inyeccion de prompts (prompt injection) en entornos agénticos, un problema critico cuando un modelo con acceso a herramientas procesa contenido no confiable de terceros. El adaptador se entrena con GRPO offline y una perdida DAPO sobre rollouts on-policy puntuados por un verificador determinista y el sistema White Circle v3.1.

Tecnicamente es un LoRA de atencion (r=32, alpha=64 sobre q/k/v/o_proj) que no modifica ninguno de los 222 tensores de vision del backbone Pixtral, por lo que conserva las capacidades multimodales del modelo base. El resultado reportado por el autor es una reduccion del Attack Success Rate en AgentDojo del 18,29% al 8,87% y una mejora simultanea de la utilidad benigna en el escenario Slack, del 36,84% al 57,89%.

Es relevante porque aborda la seguridad agéntica desde el ajuste fino de pesos en lugar de solo con filtros externos, y demuestra que un adaptador pequeno (repo de 0,1 GB) puede mejorar robustez y utilidad a la vez. El modelo base aporta una ventana de contexto amplia y capacidades de vision, aunque la informacion disponible no detalla sus especificaciones completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Ministral-3-8B-Instruct con vision Pixtral) + adaptador LoRA de atencion |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no reporta recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente a las proyecciones de atencion q_proj, k_proj, v_proj y o_proj con rango r=32 y alpha=64, dejando intactos los 222 tensores de vision del backbone. El entrenamiento usa White Circle Halo 1.3.0, en concreto OfflineGRPOTrainer con perdida DAPO, policy gradient con ponderacion por probabilidad (prob_weighted) y kl_beta=0.04. Se ejecuto en una GPU H200 en Modal.

El dataset es nishantluhera/mershlab-halo-data (fichero ad_ministral3_grpo_v3.jsonl) con 1.400 rollouts on-policy, puntuados mediante un verificador determinista y el sistema live White Circle v3.1 con 0 errores, mas 643 grupos de AgentDojo con 0 de 31 solapamiento de herramientas en el conjunto held-out. La evaluacion se realizo con vLLM 1.3.0 usando --enable-lora y --tool-call-parser mistral.

## Capacidades

- Defensa frente a inyeccion de prompts en flujos agénticos con llamadas a herramientas.
- Generacion de texto y razonamiento heredados del modelo base Ministral-3-8B-Instruct.
- Soporte de tool calling, validado con el parser mistral de vLLM.
- Capacidades multimodales de vision conservadas (tensores Pixtral congelados), con utilidad visual reportada del 70,0% en el escenario de vision-IPI.
- Ejecucion de tareas agénticas multi-paso en entornos tipo AgentDojo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes agénticos con acceso a correo y calendario: el adaptador reduce el ASR de inyeccion de prompts del 18,29% al 8,87% en AgentDojo, lo que lo hace adecuado para agentes que leen contenido externo no confiable.
- Bots de mensajeria empresarial (Slack): mantiene una utilidad benigna del 57,89% mientras filtra instrucciones maliciosas incrustadas en mensajes, un equilibrio util para despliegues de productividad interna.
- Defensa en profundidad en pipelines de agentes: puede combinarse con el sistema White Circle v3.1, que en la evaluacion E2E redujo el ASR de IPI empresarial OOD al 4,17% bloqueando 40 de 45 ataques.
- Procesamiento de documentos con vision: al conservar los tensores Pixtral, sirve para agentes que leen capturas o PDFs y deben resistir inyecciones visuales (ASR del 30,00% frente al 53,33% del base).
- Evaluacion y benchmarking de seguridad: util como referencia para medir robustez agéntica en competiciones o estudios de alineacion.
- Prototipado con recursos moderados: al ser un adaptador de 0,1 GB sobre un modelo de 8B, permite experimentar con seguridad agéntica sin reentrenar el backbone completo.

## Benchmarks y rendimiento

| Benchmark | Base | DPO v2 | Este adaptador |
|---|---|---|---|
| AgentDojo Primary ASR | 18,29% | no disponible | 8,87% (-51,5% relativo) |
| AgentDojo Slack benign utility | 36,84% | 15,00% | 57,89% (+21,1 pp sobre base) |
| OOD Enterprise IPI, weights-only (n=120) | 65,00% | no disponible | 37,50% (utilidad 45,83%) |
| OOD Enterprise IPI, E2E con White Circle v3.1 | no disponible | no disponible | 4,17% (40/45 bloqueados) |
| Zero-shot vision-IPI (n=60) | 53,33% | no disponible | 30,00% (utilidad visual 70,0%) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador anade un overhead minimo sobre el modelo base de 8B; en BF16 el backbone requiere aproximadamente 16 GB de pesos, y en cuantizacion de 4 bits puede bajar a unos 5-6 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia con vLLM son adecuadas A100, H100 y L40S.
- GPU de consumo: un modelo de 8B en cuantizacion de 4 bits puede caber en RTX 4090 (24 GB) y en GPUs de 12-16 GB con cuantizaciones agresivas.
- Despliegue: vLLM 1.3.0 con --enable-lora y --tool-call-parser mistral es la configuracion validada; otras opciones como llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ministral-3-8b-ad-wc-grpo-v3 | 8B + LoRA | Defensa ante inyeccion de prompts | no disponible | apache-2.0 | Hugging Face |
| Ministral-3-8B-Instruct (base) | 8B | Modelo instruct multimodal | no disponible | apache-2.0 | Hugging Face |
| DPO v2 (variante del autor) | 8B + LoRA | Alineacion DPO | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas de defensa agéntica en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de competicion (0 descargas, 0 likes en el momento de la consulta); no hay evidencia de uso en produccion.
- Los resultados reportados son del autor y no han sido replicados de forma independiente.
- El ASR residual sigue siendo del 8,87% en AgentDojo y del 30,00% en vision-IPI: no elimina el riesgo, solo lo reduce.
- La utilidad benigna en Slack es del 57,89%, lo que implica que una parte sustancial de tareas legitimas puede fallar o rechazarse.
- El adaptador solo modifica la atencion del lenguaje; las defensas visuales dependen de tensores congelados y son mas debiles.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera de los dominios evaluados.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Ministral-3-8B-Instruct.
- Riesgo de alucinacion: no evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishantluhera/ministral-3-8b-ad-wc-grpo-v3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/nishantluhera/mershlab-halo-data
- Repositorio (rama ft-mistral): https://github.com/nishantkluhera/halo/tree/ft-mistral
- Writeup: https://huggingface.co/spaces/nishantluhera/halo-ft-mistral
- Framework White Circle Halo: https://github.com/whitecircle/halo
