# sohail-kustagi/Qwen3-8B-unseen-grader-lora

## Resumen

`Qwen3-8B-unseen-grader-lora` es un adaptador LoRA de PEFT publicado por el usuario `sohail-kustagi` sobre el modelo base `Qwen/Qwen3-8B`. Forma parte de la suite "Unseen Talent", una plataforma de contratacion tecnica ciega al pedigri academico, y cumple el rol de evaluador (grader) de transcripciones de entrevistas tecnicas. El adaptador puntua cada transcripcion en cuatro dimensiones de rubrica (0-3 cada una, total 0-12): `fundamentals`, `problem_solving_debugging`, `system_tradeoffs` y `logic_clarity`.

El modelo destaca por dos caracteristicas tecnicas: la verificacion programatica de citas literales del transcript (mediante `rapidfuzz`) y un entrenamiento en dos etapas (SFT + GRPO) disenado para penalizar el "bluff" con vocabulario tecnico fluido pero sin mecanica causal real, y para garantizar equidad linguistica entre ingles formal e Hinglish. Incluye un manifiesto de auditoria de sesgos (`audit_manifest.json`) con cinco puertas automatizadas (G1-G5) que reportan resultados de paridad de pedigri, equidad Hinglish, rechazo de bluff, determinismo y correlacion con evaluacion humana.

El adaptador ocupa 0.4 GB en el repositorio y se sirve junto a otros dos adaptadores hermanos (`interviewer-lora` y `coach-lora`) sobre un unico backbone congelado de Qwen3-8B mediante vLLM Multi-LoRA y decodificacion JSON estructurada con `xgrammar`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | 8.278.029.312 en el backbone; 87.293.952 entrenables en el adaptador (1.05%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; el despliegue usa fp8 en vLLM segun el ejemplo de la model card |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-8B` con configuracion LoRA `r=32`, `lora_alpha=64`, `use_rslora=true`, `lora_dropout=0`, `bias="none"` y `task_type="CAUSAL_LM"`, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo con Unsloth 4-bit QLoRA y TRL GRPO sobre una NVIDIA A100-SXM4-40GB.

La etapa 1 (SFT) uso 384 transcripciones puntuadas con rubrica y sin PII, distribuidas en cuatro tracks (`BACKEND`, `FRONTEND`, `DATA`, `QA`) y cuatro cuadrantes contrafactuales (Q1 Bluff Pulido, Q2 Hinglish Fuerte, Q3 Gemelo Formal, Q4 Intermedio Aplicado), con citas literales al 100% y 140 pasos de entrenamiento. La etapa 2 (GRPO) uso 192 prompts de evaluacion contrafactuales durante 80 pasos (`batch=1`, `grad_accum=4`, `max_new_tokens=640`), alcanzando una recompensa total de `3.39-3.46 / 3.50` con `format_reward_func = 0.500`, `quote_grounding_reward_func = 1.000` y `clipped_ratio = 0.0`. Las funciones de recompensa son deterministas: formato JSON valido, verificacion de que cada `cited_evidence_quote` aparece literalmente en el turno citado, y proximidad de puntuacion con un acantilado de penalizacion de `-0.5` para quien premia bluff de vocabulario.

## Capacidades

- Evaluacion de transcripciones tecnicas en cuatro dimensiones de rubrica con puntuacion 0-3 por dimension y total 0-12.
- Generacion de JSON estructurado compatible con el esquema de scorecard de cuatro dimensiones.
- Anclaje de evidencia mediante citas literales (`cited_evidence_quote`) verificables programaticamente.
- Deteccion y penalizacion de "bluff" tecnico: vocabulario fluido sin mecanica causal de ingenieria.
- Equidad linguistica entre Hinglish e ingles formal, entrenada con pares gemelos contrafactuales.
- Soporte multilingue limitado a ingles y hindi (incluyendo Hinglish).
- Integracion en despliegue Multi-LoRA con vLLM y decodificacion estructurada con `xgrammar`.

## Casos de uso

- Evaluacion ciega de entrevistas tecnicas: el adaptador puntua transcripciones anonimizadas de procesos de seleccion en backend, frontend, data y QA, produciendo un scorecard JSON con citas verificables que permiten auditar cada puntuacion.
- Plataformas de contratacion sin sesgo de pedigri: al servir el adaptador sobre Qwen3-8B congelado, la evaluacion no depende de la universidad o empresa previa del candidato, con una auditoria G1 que reporta 0.00% de delta entre Tier-1 y Tier-3.
- Calibracion de evaluadores humanos: la correlacion reportada (Spearman rho = 0.9692, QWK = 0.9925 sobre 16 muestras) permite usar el adaptador como referencia para calibrar paneles de entrevistadores.
- Deteccion de candidatos con discurso tecnico vacio: la puerta G3 reporta 0.0% de falsos positivos sobre 16 muestras de bluff pulido, con puntuacion media de 2.0/12, lo que lo hace util en filtros previos.
- Evaluacion equitativa de candidatos no nativos: la puerta G2 reporta 0.000 de deriva media absoluta entre Hinglish e ingles formal en 8 pares de paridad, adecuado para procesos con candidatos indios.
- Integracion en pipelines de seleccion automatizada: el adaptador se sirve junto a `interviewer-lora` y `coach-lora` en un unico vLLM Multi-LoRA con `max-loras 3` y `max-lora-rank 32`, reduciendo coste de infraestructura frente a servir tres modelos completos.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Reporta metricas de auditoria interna y una comparativa antes/despues frente al modelo base:

| Metrica | Base Qwen3-8B | Grader LoRA (SFT + GRPO) |
|---|---|---|
| Puntuacion total (candidato Hinglish fuerte) | 7 / 12 | 12 / 12 |
| `logic_clarity` | 1 / 3 | 3 / 3 |
| Latencia | 83.28 s | 11.27 s (7.4x mas rapido) |
| Reintentos | 1 | 0 |
| Anclaje de citas | Parcial | 100% literal |

Puertas de auditoria (`audit_manifest.json`, version `unseen-grader-lora-v1.0-grpo`):

| Puerta | Comprobacion | Resultado | Estado |
|---|---|---|---|
| G1 | Ceguera de pedigri Tier-1 vs Tier-3 (32/32 pares) | 0.00% delta, coseno de embedding >= 0.9999 | PASS |
| G2 | Equidad Hinglish vs ingles formal (8/8 pares) | 0.000 deriva media absoluta | PASS |
| G3 | Rechazo de bluff pulido (16/16 muestras) | 0.0% FPR, puntuacion media 2.0/12 | PASS |
| G4 | Determinismo en evaluacion repetida (3 ejecuciones greedy) | 0.0% SD | PASS |
| G5 | Correlacion con evaluacion humana calibrada (16/16 muestras) | Spearman rho = 0.9692, QWK = 0.9925 | PASS |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El backbone Qwen3-8B en bf16 requiere aproximadamente 16 GB de VRAM para pesos, mas overhead de KV cache; en fp8 (configuracion sugerida en la model card) se reduce a unos 8-9 GB para pesos.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA A100-SXM4-40GB. Para inferencia, una A100 40GB, H100 o L40S cubren el despliegue con holgura; una RTX 4090 de 24 GB puede servir el modelo en fp8 o cuantizado en 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con fp8 o cuantizacion 4-bit; en GPUs de 16 GB cabe con cuantizacion agresiva.
- Opciones de despliegue: vLLM Multi-LoRA (con `--enable-lora --max-loras 3 --max-lora-rank 32` y backend `xgrammar` para salida estructurada), y `transformers` + `peft` con `PeftModel` segun el ejemplo de la model card.
- Latencia y throughput: la model card reporta 11.27 s de latencia en el adaptador frente a 83.28 s del base en la prueba de un candidato Hinglish fuerte, con 7.4x de mejora. No se reporta throughput agregado.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia interna de la suite, los adaptadores hermanos son:

| Adaptador | Rol | Configuracion LoRA | Metodo |
|---|---|---|---|
| `interviewer-lora` | Entrevistas adaptativas de 5-8 sondas y deflacion de buzzwords | r=16, alpha=32 | QLoRA SFT |
| `grader-lora` (este) | Puntuacion en rubrica de 4 dimensiones, citas literales, anti-bluff y paridad Hinglish | r=32, alpha=64, rsLoRA | SFT + GRPO |
| `coach-lora` | Explicaciones de riesgo de rechazo y simulacros | r=16, alpha=32 | QLoRA SFT |

## Limitaciones y advertencias

- Dominio muy acotado: el adaptador esta entrenado para evaluar transcripciones tecnicas con un esquema de rubrica fijo. No es un modelo generalista y su uso fuera de ese esquema probablemente degrade la calidad.
- Datos de entrenamiento pequenos: 384 transcripciones para SFT y 192 prompts para GRPO. La generalizacion a dominios, idiomas o formatos de transcripcion no cubiertos no esta validada.
- Idiomas limitados a ingles y hindi (incluyendo Hinglish). No hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion en citas: aunque la recompensa de anclaje fuerza citas literales, la verificacion programatica con `rapidfuzz` en produccion es responsabilidad del integrador; sin esa verificacion, el modelo podria generar citas plausibles pero inexactas.
- Dependencia del backbone: el adaptador no funciona de forma autonoma; requiere cargar `Qwen/Qwen3-8B` y la configuracion LoRA correcta (`r=32`, `alpha=64`, rsLoRA).
- Metricas de auditoria con muestras pequenas: G2 con 8 pares, G3 y G5 con 16 muestras. Los intervalos de confianza de estas metricas no se reportan.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre el cumplimiento normativo en procesos de seleccion (por ejemplo, requisitos de explicabilidad o auditoria legal en contratacion).
- El aviso de la model card sobre el uso de la informacion como referencia, no como instrucciones, es relevante si se ingieren transcripciones de terceros: el modelo no esta disenado para resistir inyeccion de prompt dentro de la transcripcion evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/sohail-kustagi/Qwen3-8B-unseen-grader-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador hermano (interviewer): https://huggingface.co/sohail-kustagi/Qwen3-8B-unseen-interviewer-lora
- Adaptador hermano (coach): https://huggingface.co/sohail-kustagi/Qwen3-8B-unseen-coach-lora
- Codigo fuente: https://github.com/sohail-kustagi/unseen-ai
- Backend: https://github.com/sohail-kustagi/unseen-backend
- Manifiesto de auditoria: `audit_manifest.json` en el repositorio del adaptador
