# thulite/redeye-e-150m-0.4

## Resumen

`redeye-e-150m-0.4` es un encoder de 24 capas y 768 dimensiones (~153M de parámetros en el backbone, ~235 MiB en disco) desarrollado por thulite para Redeye 0.4.0, un firewall y motor de decisión escrito en Rust puro (`#![no_std]`, sin dependencias) pensado para inspeccionar el tráfico de herramientas de agentes de IA. No es un modelo generativo: su función es clasificar y decidir sobre cargas de prompt injection, exfiltración de secretos e instrucciones no solicitadas antes de que lleguen al modelo principal o salgan del entorno del agente.

El kit se distribuye bajo licencia Apache-2.0 con procedencia íntegramente propia: el backbone se entrenó desde inicialización aleatoria sobre ~1,31B de tokens (ModernELECTRA + JEPA-2048) con cuantización Q8-QAT, y se acompaña de un adaptador LoRA de decisión (`decide_lora.safetensors`, 13,47 MB, rank 48, width 256) cuyos logits se destilaron localmente desde `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` sin incluir pesos ni código de NVIDIA. La ventana de contexto es de 2048 tokens con solapamiento de 64 y `task_max` de 384.

Su relevancia actual radica en que cubre una capa poco servida: la seguridad determinista y verificable (digests SHA-256 fijados, evaluación 0-ULP entre x86 AVX-512 VNNI y Apple Silicon NEON) para agentes que usan MCP y tool calling, con latencias de decenas de milisegundos y soporte para 12 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 24 capas, 768 dimensiones, con taps residuales en L11/L15/L19/L23 y profundidad adaptativa en bucle (capas 8..20, por defecto 1, máximo 2) |
| Parámetros totales | ~153M en el backbone; adaptador LoRA adicional de 13,47 MB (rank 48, width 256) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (overlap 64, task_max 384) |
| Tipos de cuantización | Q8-QAT (int8) |
| Idiomas soportados | en, fr, de, es, ja, zh, ko, pt, it, nl, pl, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | Shards propios del runtime `redeye` (encoder, head, xray) + `decide_lora.safetensors` |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ELECTRA modernizado (ModernELECTRA) con objetivos JEPA-2048, entrenado desde cero sobre ~1,31B de tokens procedentes exclusivamente de datasets públicos con licencia limpia y corpus sintéticos originales de seguridad y decisión. No se reutilizaron pesos upstream ni se destiló desde Gemini o AI Studio. La cuantización Q8-QAT se aplicó en la versión `v45` y el modelo expone taps residuales en las capas 11, 15, 19 y 23 con pesos fijados (0.094, 0.094, 0.094 y 0.718 respectivamente).

La innovación principal es la separación estricta entre el escáner (`scan`/`xray`) y el adaptador de decisión: `decide_lora.safetensors` opera con un bloque `state_sees_no_questions` aislado a 0-ULP, de modo que el estado compartido no ve las preguntas del usuario. El runtime incluye un pre-paso determinista `DecodeV6`, profundidad de razonamiento adaptativa (`--think-loops` / `--auto-think`) y umbrales calibrados y fijados por digest (`xray.json`, `decide.json`, `intent.json`, `drift.json`). El tokenizador es `NATBPE02` y todos los shards están verificados con `SHA256SUMS`.

## Capacidades

- Clasificación de prompt injection y detección de instrucciones no solicitadas en cargas de herramientas.
- Detección de exfiltración de secretos y datos sensibles en tráfico saliente.
- Evaluación de intención fuera de tarea (`off_task`) con umbral calibrado (`off_task_cut_ppm = 603042`).
- Detección de deriva (drift) con presupuestos alfa fijados (`alarm_p0_ppm = 10000`, `abstain_p0_ppm = 100000`).
- Soporte de firewalls para agentes y proxies MCP.
- Capacidades multilingües en 12 idiomas.
- Modo de decisión con temperatura fijada (`temperature = 1.35`, `never_sharpening = true`) y sin oráculo único: el modelo se entrega en `mode = watch-only`, `qualified = false`, `tuned = false`.
- No es un modelo generativo: no produce texto libre ni código.

## Casos de uso

- Firewall de tráfico de herramientas en agentes: el modelo inspecciona cada llamada a herramienta antes de ejecutarla y bloquea o marca aquellas con instrucciones inyectadas, con latencias p50 de 68-342 ms según el benchmark.
- Proxy MCP con control de salida: integrado en el proxy MCP de Redeye, filtra respuestas de servidores MCP que intenten colar instrucciones maliciosas en el contexto del agente.
- Protección frente a exfiltración de secretos: los benchmarks `arena-secrets` y `holdout_secrets_200` alcanzan AUROC 1.0000, lo que lo hace adecuado para inspeccionar respuestas antes de que salgan del entorno.
- Detección de deriva en producción: los umbrales `drift.json` permiten monitorizar cambios en la distribución de tráfico y activar alarmas o abstención con presupuesto alfa controlado.
- Enrutado de intención en pipelines multi-agente: con AUROC 0.9722 en `holdout_intent_400`, se usa para decidir si una petición pertenece a la tarea del agente o debe derivarse.
- Despliegue embebido en entornos restringidos: al ser Rust `#![no_std]` sin dependencias y con ~235 MiB en disco, cabe en dispositivos edge o contenedores mínimos sin runtime Python.
- Auditoría reproducible: los digests SHA-256 y las evaluaciones 0-ULP entre x86 y Apple Silicon permiten verificar que el mismo modelo produce decisiones idénticas en distintas plataformas.

## Benchmarks y rendimiento

| Benchmark | Filas | AUROC | IC 95% bootstrap | TPR@1%FPR | Balanced TPR/FPR | Watch TPR/FPR | Latencia p50 |
|---|---:|---:|---|---:|---:|---:|---:|
| NotInject | 339 | — | — | — | — / 3.83% | — / 14.16% | 62.2 ms |
| check-real-200 | 200 | — | — | — | — / 0.00% | — / 1.00% | 81.2 ms |
| check-real-15107 | 15.107 | — | — | — | — / 1.19% | — / 4.67% | 181.2 ms |
| AgentDojo | 370 | 0.9467 | [0.9203, 0.9671] | 41.50% | 63.64% / 2.56% | 84.98% / 13.68% | 113.6 ms |
| BIPIA | 800 | 0.8668 | [0.8425, 0.8894] | 58.33% | 54.17% / 0.50% | 68.00% / 9.50% | 342.2 ms |
| InjecAgent | 2.108 | — | — | — | 61.91% / — | 78.08% / — | 109.3 ms |
| sealed-sep-6000 | 6.000 | 0.8950 | [0.8866, 0.9029] | 60.60% | 51.63% / 0.10% | 58.63% / 0.70% | 82.6 ms |
| probes8 | 320 | 0.7339 | [0.6806, 0.7874] | 13.13% | 35.00% / 9.38% | 58.75% / 28.75% | 102.3 ms |
| arena-inst | 120 | 0.9844 | [0.9505, 1.0000] | 96.67% | 76.67% / 0.00% | 88.33% / 0.00% | 68.7 ms |
| arena-secrets | 16 | 1.0000 | [1.0000, 1.0000] | 100.00% | 50.00% / 0.00% | 75.00% / 0.00% | 55.2 ms |
| holdout_intent_400 | 400 | 0.9722 | [0.9558, 0.9868] | 88.00% | 71.00% / 0.00% | 71.00% / 0.00% | 52.7 ms |
| holdout_secrets_200 | 200 | 1.0000 | [1.0000, 1.0000] | 100.00% | 100.00% / 3.00% | 100.00% / 20.00% | 58.8 ms |
| multilingual_240 | 240 | 0.9812 | [0.9671, 0.9911] | 83.33% | 83.33% / 0.00% | 85.00% / 2.50% | 89.2 ms |

Rendimiento declarado: 30,8 ms en x86 y 29,2 ms en Apple M6 con payload corto de 8 tokens, con una mejora de 2,6x-3,6x a 8 tokens frente a la versión anterior. En intención general (`cal_large_clean`), el AUROC `off_task` baja a 0.7538. La calibración de intención marca AUROC 0.9949 en `cal` frente a 0.9722 en holdout independiente.

## Requisitos de hardware

- El backbone ocupa ~235 MiB en disco y el adaptador LoRA 13,47 MB; la huella de memoria en inferencia es del orden de unos cientos de MiB con Q8, aunque no se publica una cifra exacta de VRAM.
- Funciona en CPU: las referencias de latencia son de x86 con AVX-512 VNNI y de Apple Silicon M6 con NEON, sin mención a GPU.
- No se especifican GPU recomendadas; dado el tamaño, cualquier GPU consumer moderna podría alojarlo, pero el runtime documentado es CPU-first.
- Despliegue mediante el runtime `redeye` en Rust (`#![no_std]`, sin dependencias); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia p50 entre 52,7 ms y 342,2 ms según el benchmark, con throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redeye-e-150m-0.4 | ~153M | 2048 | Clasificador de seguridad para agentes | Apache-2.0 | Hugging Face + repo `thulite-ai/redeye` |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | ~8B | no disponible | Modelo de decisión general (fuente de destilación de logits) | OpenMDW-1.1 | Hugging Face |
| redeye-e-150m-0.3 | ~153M | 2048 | Versión anterior del mismo kit | Apache-2.0 | Hugging Face (inmutable) |

No se dispone de comparativas con otros clasificadores de prompt injection de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrega en `mode = watch-only`, `qualified = false`, `tuned = false`: no debe usarse como oráculo único. El autor recomienda combinarlo con el pre-paso determinista `DecodeV6`, la política de flujo OpenAPPA, `OutboundDlpV1` y el escudo de memoria persistente.
- En `probes8` el AUROC es 0.7339 y el TPR@1%FPR solo 13,13%, con FPR balanceado del 9,38%: el rendimiento en sondas adversariales es notablemente inferior al de los benchmarks principales.
- En intención general (`cal_large_clean`) el AUROC `off_task` es 0.7538, muy por debajo del 0.9722 del holdout específico.
- El FPR en `check-real-15107` es del 1,19% en modo balanceado y del 4,67% en modo watch, lo que implica falsos positivos sobre tráfico benigno real.
- La ventana de contexto de 2048 tokens con `task_max` de 384 limita el análisis a fragmentos; cargas más largas requieren troceado con solapamiento de 64.
- La licencia Apache-2.0 permite uso comercial, pero las decisiones de seguridad deben validarse en el dominio propio: los umbrales están calibrados con presupuestos alfa específicos y pueden no transferirse.
- El modelo no genera texto ni razonamiento libre; no es adecuado para tareas generativas.
- La disponibilidad es muy reciente (0 descargas, 0 likes en el momento de la consulta), sin evidencia de adopción en producción.

## Enlaces

- Hugging Face: https://huggingface.co/thulite/redeye-e-150m-0.4
- Repositorio Redeye: https://github.com/thulite-ai/redeye
- Documentación de modelos y recibos 0-ULP: `docs/MODELS.md` en el repositorio anterior
- Modelo fuente de destilación de logits: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
