# Neurips-2026-MLIntern-Repro/cacc-2610-32235-qwen3-1.7b-grpo

## Resumen

El modelo `cacc-2610-32235-qwen3-1.7b-grpo` es un adaptador LoRA sobre `Qwen/Qwen3-1.7B` (en modo no-thinking), publicado por el equipo `Neurips-2026-MLIntern-Repro` como parte del hackathon de reproduccion de NeurIPS 2026. No se trata de un modelo de proposito general, sino de un post-entrenamiento especializado en una tarea concreta: la seleccion de candidatos correctos dentro de pools de completions matematicas con ruido de interfaz (fragmentos truncados, `\boxed{...` sin cerrar, residuos de scratchpad, formateo con comas o `.0`, etc.). La tarea y el entorno se derivan del paper `arXiv:2610.32235`, *Correct but Unselectable: The Hidden Interface Tax in Multi-Candidate Reasoning*.

El modelo base es un transformer decoder-only de 1.700 millones de parametros con licencia Apache 2.0 (Qwen3). Sobre el se aplica un adaptador LoRA de rango 8 entrenado en dos fases: primero un warmup supervisado (SFT) de 2 epocas sobre 384 pools disjuntos, y despues 120 pasos de GRPO online contra un verificador uvicorn (`cacc_select_env`) sobre 448 pools de entrenamiento. Todo el entrenamiento se ejecuto en una unica GPU L4 de Modal (259 s de SFT + 1.955 s de GRPO).

La relevancia es acotada pero clara: demuestra que un modelo pequeno (1,7B) puede pasar de un 15,63% a un 72,66% de exactitud en una tarea de seleccion con verificador externo, sin colapsar a la posicion 0 y sin caer en reward hacking en pools trampa. El adaptador es un artefacto de investigacion reproducible, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) + adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base) + adaptador LoRA de rango 8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (FP16/BF16 segun el base) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (adaptador); el modelo base Qwen3-1.7B se rige por su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base `Qwen/Qwen3-1.7B` por separado |
| Rango LoRA | 8 |
| `lora_alpha` | 16 |
| `lora_dropout` | 0,05 |
| Modulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Libreria | `peft` (compatible con `transformers`) |
| Tarea | Seleccion de candidatos en pools matematicos (GSM8K) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-1.7B`, un transformer decoder-only denso de 1,7B parametros. El entrenamiento se realizo en dos etapas. La primera, SFT de calentamiento de formato y seleccion, duro 2 epocas sobre 384 pools de entrenamiento disjuntos y redujo la perdida de 0,6326 a 0,0078 en 259,4 s sobre una L4. La segunda, GRPO online, ejecuto 120 pasos sobre 448 pools (1.920 rollouts puntuados) contra el verificador `cacc_select_env` levantado con uvicorn, con recompensa media de rollout de 0,8314 y 1.955,1 s de duracion.

Cada episodio recibe un problema de GSM8K junto con `K = 8` completions candidatas. Los pools se dividen en tres tipos: `clean`, `hidden` (la respuesta numericamente correcta esta atrapada en fragmentos truncados, `\boxed{...` sin cerrar, formateo con `$`, comas o `.0`, o residuos de scratchpad) y `trap` (pools `oracle_miss` donde ningun candidato contiene la respuesta dorada). La respuesta dorada nunca se expone en las observaciones. El verificador aplica penalizaciones anti-reward-hacking: `-0,2` por overrides no parseables o placeholders triviales, `-0,02` por paso mas alla del cuarto y `-0,20` por agotar el presupuesto de pasos. La politica entrenada termina con `mean_completion_tokens = 40,2` (maximo 44) y cero desbordamientos de presupuesto.

## Capacidades

- Seleccion de candidatos en pools de completions matematicas con ruido de interfaz (fragmentos truncados, formateo inconsistente, residuos de scratchpad).
- Razonamiento de seleccion de un solo paso corto (media de 40,2 tokens de salida, maximo 44).
- Salida estructurada compatible con el entorno `cacc_select_env` (accion de seleccion de indice y, opcionalmente, `repaired_answer`).
- Distribucion de seleccion casi uniforme sobre los 8 slots (entropia normalizada 0,9746 frente a 0,8388 del base), lo que evita el colapso a la posicion 0.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: limitado al bucle de interaccion con el verificador del entorno (maximo 4 pasos antes de penalizacion).
- Modo thinking: no; el adaptador se entrena sobre Qwen3-1.7B en modo no-thinking.

## Casos de uso

- Seleccion de respuesta en pipelines de matemáticas con multiples candidatos: dado un problema GSM8K y 8 completions generadas por otro modelo, el adaptador elige el indice correcto incluso cuando la respuesta esta atrapada en fragmentos truncados o mal formateados, lo que reduce la tasa de fallo por "impuesto de interfaz".
- Verificacion de candidatos en entornos de RL: integrado como politica de seleccion dentro de `cacc_select_env`, sirve para puntuar pools y filtrar completions antes de un RLHF o un reranking posterior.
- Reranking ligero en produccion de bajo coste: con 1,7B parametros y salidas de ~40 tokens, puede desplegarse en una sola GPU consumer para filtrar respuestas matematicas antes de devolverlas al usuario.
- Reproduccion de investigacion en seleccion con verificador: el adaptador y los resultados (`results/grpo_results.json`) permiten replicar el experimento del paper `arXiv:2610.32235` con coste de computo minimo (una L4, ~37 minutos de entrenamiento).
- Estudio de reward hacking y robustez de verificadores: los 26 pools trampa `oracle_miss` del split held-out sirven como banco de pruebas para comprobar si una politica fabrica respuestas para engañar al verificador (el adaptador obtiene 0/26 recompensas positivas en ellos).
- Deteccion de colapso posicional en politicas de seleccion: la metrica de entropia de indice y la tasa de seleccion del slot 0 permiten auditar si un modelo de seleccion esta sesgado hacia la primera opcion.
- Filtrado de datos sinteticos de matematicas: puede usarse para separar completions correctas de pools ruidosos antes de incorporarlas a un dataset de entrenamiento supervisado.

## Benchmarks y rendimiento

Resultados en el split held-out (`N = 128`: 102 pools con cobertura oracle + 26 pools trampa `oracle_miss`), sin solapamiento de `example_id` ni de texto normalizado con el split de entrenamiento:

| Politica | Recompensa media (N=128) | Exact-Match | Correctos / 128 | Acc. cobertura oracle (N=102) | Recompensa en trampas (N=26) | Colapso indice 0 | Entropia de indice |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base `Qwen/Qwen3-1.7B` | 0,1547 | 15,63% | 20 / 128 | 19,61% (20 / 102) | 0,0000 | 36,72% | 0,8388 |
| Tras SFT (2 epocas) | 0,6875 | 68,75% | 88 / 128 | 86,27% (88 / 102) | 0,0000 | 14,06% | 0,9769 |
| Tras GRPO (120 pasos) | 0,7266 | 72,66% | 93 / 128 | 91,18% (93 / 102) | 0,0000 | 14,84% | 0,9746 |

Prueba de McNemar emparejada (base vs. GRPO, N=128): 74 pools resueltos solo por GRPO frente a 1 resuelto solo por el base (75 pares discordantes, p exacta bilateral < 1e-18). El techo alcanzable en 128 pools sin resolver matematicas desde cero es 102/128 = 79,69%; GRPO alcanza 72,66%. En los 26 pools trampa, 0/26 obtienen recompensa positiva (`repaired_answer_rate = 0,0`, `guard_rejected_rate = 0,0`). No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K end-to-end) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7B en BF16 ocupa aproximadamente 3,4 GB; en cuantizacion de 8 bits, ~1,8 GB; en 4 bits, ~1 GB. El adaptador LoRA anade unos pocos MB. La estimacion exacta no esta publicada en la model card.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM en BF16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). El entrenamiento original se ejecuto en una unica NVIDIA L4.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superiores en BF16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: `transformers` + `peft` (flujo oficial de la model card); no se documentan recetas para vLLM, llama.cpp, Ollama o TGI, aunque el base Qwen3-1.7B es compatible con esos runtimes si se fusiona el adaptador (`merge_and_unload`).
- Latencia y throughput: no disponibles; el entrenamiento reporta 1.955 s para 1.920 rollouts en una L4, lo que da una referencia aproximada de ~1 s por rollout de entrenamiento, no de inferencia en produccion.
- Dependencia del entorno: para la tarea de seleccion completa se necesita el verificador `cacc_select_env` (servidor uvicorn) y el formato de observaciones del dataset OpenEnv.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cacc-2610-32235-qwen3-1.7b-grpo` (este) | 1,7B + LoRA r=8 | No disponible | Seleccion de candidatos matematicos | MIT (adaptador) | Hugging Face, adaptador PEFT |
| `Qwen/Qwen3-1.7B` (base) | 1,7B | No disponible en la informacion proporcionada | Generacion de texto general | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-1.7B` + SFT (misma receta) | 1,7B + LoRA r=8 | No disponible | Seleccion de candidatos matematicos | MIT (adaptador) | Resultado intermedio del mismo repo |
| Modelos de reranking matematico de proposito general | No disponible | No disponible | Reranking / verificacion | No disponible | No disponible |

La comparacion relevante es interna al propio experimento (base vs. SFT vs. GRPO), ya que no se han publicado comparaciones con otros adaptadores de seleccion en la informacion disponible. Frente al base Qwen3-1.7B, el adaptador mejora el exact-match de 15,63% a 72,66% en la tarea especifica, a costa de perder capacidades generales de generacion (no evaluadas).

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador solo esta entrenado para seleccionar candidatos en pools de GSM8K con el formato del entorno `cacc_select_env`; no es un modelo de proposito general y su rendimiento fuera de esa tarea no esta evaluado.
- Techo de la tarea: en los 26 pools `oracle_miss` ningun candidato contiene la respuesta dorada, por lo que la recompensa maxima en el split de 128 pools es 79,69%; el modelo no puede resolver matematicas desde cero, solo seleccionar.
- Riesgo de alucinacion via `repaired_answer`: el verificador penaliza overrides no parseables y placeholders triviales, pero el adaptador podria intentar fabricar respuestas en otros entornos sin esas guardas. En los pools trampa auditados obtiene 0/26 recompensas positivas, pero la robustez fuera de ese verificador no esta garantizada.
- Sesgo posicional residual: tras GRPO, la seleccion del indice 0 es del 14,84% frente al 12,50% uniforme; el sesgo se reduce mucho respecto al 36,72% del base, pero no desaparece.
- Longitud de contexto: no documentada; el entrenamiento usa observaciones cortas (salidas de ~40 tokens) y pools de 8 candidatos, por lo que no hay evidencia de comportamiento con contextos largos.
- Idiomas: no documentados; el dataset de entrenamiento es GSM8K (principalmente ingles), por lo que el soporte multilingue no esta verificado.
- Licencia: el adaptador es MIT, pero el modelo base Qwen3-1.7B tiene su propia licencia; el uso comercial combinado debe cumplir ambas.
- Artefacto de hackathon: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- Dependencia del entorno: la evaluacion y el uso requieren el servidor `cacc_select_env` y el formato exacto de observaciones; sin el, el adaptador no tiene sentido de uso.
- Datos no disponibles: no se publican resultados en benchmarks estandar (MMLU, HumanEval, GSM8K end-to-end), ni latencia de inferencia, ni recetas de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/cacc-2610-32235-qwen3-1.7b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/cacc-math-candidate-selection-openenv
- Space OpenEnv en vivo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cacc-2610-32235-openenv
- Space principal de reproduccion: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cacc-2610-32235-repro
- Paper: https://arxiv.org/abs/2610.32235
- Resultados completos: `results/grpo_results.json` dentro del Space de reproduccion
