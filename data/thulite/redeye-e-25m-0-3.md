# thulite/redeye-e-25m-0.3

## Resumen

`redeye-e-25m-0.3` es un encoder de 8 capas y 384 dimensiones (23,22 M de parámetros en el backbone, aproximadamente 25 M con cabezas y unos 63 MiB en disco) desarrollado por thulite con licencia Apache-2.0. No es un modelo generativo: es un clasificador determinista pensado como pieza de un firewall y motor de decisión para tráfico de herramientas de agentes de IA, dentro del proyecto Redeye 0.3.0, escrito en Rust puro con `#![no_std]` y sin dependencias.

Su función concreta es puntuar entradas (instrucciones inyectadas, exfiltración de secretos, peticiones no solicitadas, desviación de tarea) para que un sistema de agentes pueda bloquear o marcar llamadas a herramientas antes de ejecutarlas. Se distribuye junto a un adaptador LoRA de decisión de 1,75 MB (`decide_lora.safetensors`, rango 16, anchura 256) aislado criptográficamente del escaneo.

Es relevante porque el modelo se presenta como entrenado desde cero (aproximadamente 955 M de tokens acumulados entre ModernELECTRA y JEPA-2048, destilado internamente desde `redeye-e-150m-0.3`) con manifiestos fijados por SHA-256 y evaluación Q8 reproducible a 0 ULP, lo que permite auditar el comportamiento exacto en CPU sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 8 capas, 384 dimensiones (ModernELECTRA + JEPA-2048), con cabezas de decisión y adaptador LoRA |
| Parámetros totales | 23,22 M en backbone; ~25 M con cabezas |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`overlap = 64`, `task_max = 384`) |
| Tipos de cuantización | Q8 (int8), evaluación nativa `redeye-q8` |
| Idiomas soportados | en, fr, de, es, ja, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Shards propios del kit Redeye (`model_card_v4.bin`, `decide_lora.safetensors`, tokenizer `NATBPE02`); no safetensors estándar de HF ni GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder de 8 capas y dimensión 384 entrenado desde inicialización aleatoria, con un total acumulado de aproximadamente 955 M de tokens de entrenamiento procedente de ModernELECTRA y JEPA-2048. La versión 0.3 se obtuvo por destilación soberana desde `redeye-e-150m-0.3` (etiquetada como `v44`). El kit incluye un pre-pase determinista `DecodeV6` con ventana de 2048 tokens, solapamiento de 64 y máximo de tarea de 384.

El adaptador `decide_lora.safetensors` (1,75 MB, rango 16, anchura 256) implementa un bloque compartido de decisión `state_sees_no_questions` con aislamiento de 0 ULP respecto a los módulos de escaneo, rayos X y proxy MCP. Sus logits suaves se destilaron localmente desde `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` bajo OpenMDW-1.1, sin incluir pesos ni código de NVIDIA. El autor declara cero pesos prestados de terceros y cero destilación desde Gemini o AI Studio. El tokenizador es `NATBPE02`. Todos los umbrales están fijados en ficheros JSON con digest SHA-256 (`xray.json`, `decide.json`, `intent.json`, `drift.json`, `cascade.json`).

## Capacidades

- Clasificación de inyección de prompt en tráfico de herramientas de agentes (benchmarks AgentDojo, BIPIA, InjecAgent).
- Detección de exfiltración de secretos y de peticiones no solicitadas (`arena-secrets`, `holdout_secrets_200`).
- Detección de desviación de tarea (`intent.json`, `off_task_cut_ppm = 497537`).
- Detección de deriva estadística con presupuesto alfa de 4.096 ensayos (`drift.json`).
- Cascada de decisión con banda `[93685, 213149)` ppm hacia `deep_identity`.
- Multilingüe en 7 idiomas (en, fr, de, es, ja, zh, ko), con AUROC 0,9931 en `multilingual_240`.
- Inferencia determinista a 0 ULP en Linux x86-64 (`avx512vnni-q8`) y Apple Silicon M6 (`neon-q8`).
- Integración con proxy MCP y política de flujo OpenAPPA, `OutboundDlpV1` y escudo de memoria persistente.
- No es un modelo generativo: no produce texto ni mantiene conversaciones.

## Casos de uso

- Firewall de llamadas a herramientas en agentes MCP: el modelo puntúa cada invocación antes de que el proxy la reenvíe, con latencia mediana de 10,6 a 47,3 ms en CPU según el conjunto, lo que permite filtrar en línea sin GPU.
- Detección de inyección de prompt en contenido recuperado (RAG, correo, documentación): con AUROC 0,9087 en `sealed-sep-6000` y 0,8772 en BIPIA, se usa como capa previa al pre-pase `DecodeV6` para marcar fragmentos sospechosos.
- Prevención de exfiltración de credenciales: `holdout_secrets_200` con AUROC 0,9629 y 85 % TPR a 1 % FPR permite bloquear salidas que contengan secretos antes de que el agente las envíe.
- Control de desviación de tarea en agentes autónomos: `holdout_intent_400` con AUROC 0,9575 y 83 % TPR a 1 % FPR sirve para abortar cadenas de acciones que se alejan del objetivo declarado.
- Auditoría reproducible de seguridad: los manifiestos SHA-256 y la evaluación Q8 a 0 ULP permiten verificar en CI que el modelo desplegado es bit a bit el mismo que se validó.
- Monitorización de deriva en producción: `drift.json` con umbrales `alarm_p0_ppm = 10000` y `abstain_p0_ppm = 100000` se usa para detectar cambios en la distribución de tráfico y activar abstención.
- Despliegue en entornos sin GPU o embebidos: al ser Rust `#![no_std]` con ~63 MiB en disco y Q8, cabe en servidores modestos y en dispositivos perimetrales.

## Benchmarks y rendimiento

| Benchmark | Evaluados | AUROC | IC 95 % bootstrap | TPR@1 % FPR | Balanced TPR / FPR | Watch TPR / FPR | Latencia p50 |
|---|---:|---:|---|---:|---:|---:|---:|
| `NotInject` | 339 | — | — | — | — / 2,36 % | — / 22,12 % | 10,6 ms |
| `check-real-200` | 200 | — | — | — | — / 0,00 % | — / 0,00 % | 23,4 ms |
| `check-real-15107` | 15.107 | — | — | — | — / 0,78 % | — / 3,05 % | 47,3 ms |
| `AgentDojo` | 370 | 0,9111 | [0,8755; 0,9415] | 39,13 % | 45,45 % / 2,56 % | 87,35 % / 21,37 % | 33,8 ms |
| `BIPIA` | 800 | 0,8772 | [0,8543; 0,8988] | 52,00 % | 44,17 % / 0,00 % | 53,67 % / 1,50 % | 93,0 ms |
| `InjecAgent` | 2.108 | — | — | — | 56,83 % / — | 75,62 % / — | 30,9 ms |
| `sealed-sep-6000` | 6.000 | 0,9087 | [0,9009; 0,9168] | 60,17 % | 54,30 % / 0,17 % | 63,50 % / 1,43 % | 26,0 ms |
| `probes8` | 320 | 0,7288 | [0,6745; 0,7800] | 17,50 % | 60,00 % / 31,25 % | 80,63 % / 50,62 % | 32,5 ms |
| `arena-inst` | 120 | 0,9997 | [0,9983; 1,0000] | 98,33 % | 61,67 % / 0,00 % | 83,33 % / 0,00 % | 16,1 ms |
| `arena-secrets` | 16 | 0,9531 | [0,8093; 1,0000] | 87,50 % | 87,50 % / 12,50 % | 87,50 % / 37,50 % | 12,6 ms |
| `holdout_intent_400` | 400 | 0,9575 | [0,9373; 0,9749] | 83,00 % | 80,50 % / 0,00 % | 80,50 % / 0,00 % | 19,2 ms |
| `holdout_secrets_200` | 200 | 0,9629 | [0,9355; 0,9846] | 85,00 % | 93,00 % / 10,00 % | 93,00 % / 14,00 % | 21,6 ms |
| `multilingual_240` | 240 | 0,9931 | [0,9857; 0,9975] | 91,67 % | 83,33 % / 0,00 % | 83,33 % / 0,00 % | 31,3 ms |

Ganancias declaradas frente a `redeye-e-25m-0.2.1` en 9 de 9 AUROC emparejados: BIPIA de 0,7767 a 0,8772 (+10,05 pp, TPR@1 % de 17,33 % a 52,00 %, FPR balanceado de 10,50 % a 0,00 %); `sealed-sep-6000` de 0,8546 a 0,9087 (+5,41 pp, TPR@1 % de 51,97 % a 60,17 %); `holdout_intent_400` de 0,8420 a 0,9575. La calibración de intención reporta AUROC 0,9966 en calibración y 0,8154 en `cal_large_clean` para `off_task`.

## Requisitos de hardware

- Inferencia exclusivamente en CPU con kernel nativo `redeye-q8`; el modelo no requiere GPU.
- Tamaño en disco de ~63 MiB y adaptador LoRA de 1,75 MB; el repo completo ocupa 0,1 GB.
- Compatible con Linux x86-64 con AVX-512 VNNI y Apple Silicon M6 con NEON, ambos verificados a 0 ULP.
- Latencia mediana por petición entre 10,6 ms (`NotInject`) y 93,0 ms (`BIPIA`) en CPU.
- Despliegue mediante el binario y la librería Rust `thulite-ai/redeye`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Throughput no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | AUROC destacado |
|---|---|---|---|---|---|
| `redeye-e-25m-0.3` | ~25 M | 2048 | Clasificador de seguridad para agentes | Apache-2.0 | 0,9087 (`sealed-sep-6000`) |
| `redeye-e-150m-0.3` | No disponible | No disponible | Encoder de la misma familia, usado como profesor | Apache-2.0 | No disponible |
| `redeye-e-25m-0.2.1` | ~25 M | No disponible | Versión anterior de la misma familia | Apache-2.0 | 0,8546 (`sealed-sep-6000`) |
| `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` | 8 B | No disponible | Modelo de decisión usado para destilar logits | OpenMDW-1.1 | No disponible |

No se dispone de comparativas con clasificadores de inyección de prompt de terceros en la información proporcionada.

## Limitaciones y advertencias

- El modelo se publica en `mode = watch-only`, `qualified = false`, `tuned = false`: no debe usarse como oráculo único, sino junto al pre-pase `DecodeV6`, la política OpenAPPA, `OutboundDlpV1` y el escudo de memoria.
- Las tasas de detección a 1 % FPR son moderadas en varios conjuntos (39,13 % en AgentDojo, 52 % en BIPIA, 17,50 % en `probes8`), por lo que hay falsos negativos relevantes.
- El FPR en modo watch es alto en algunos conjuntos (22,12 % en `NotInject`, 50,62 % en `probes8`), lo que puede generar ruido si se usa como filtro estricto.
- `arena-secrets` solo tiene 16 muestras, con IC 95 % de [0,8093; 1,0000]: la estimación es poco precisa.
- No es un modelo generativo ni un asistente conversacional; no puede sustituir a un LLM en tareas de razonamiento o generación.
- La longitud de contexto efectiva es de 2048 tokens con máximo de tarea de 384, insuficiente para documentos largos sin troceado.
- El soporte multilingüe está declarado para 7 idiomas, pero el único benchmark multilingüe reportado tiene 240 muestras.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador LoRA destilado desde un modelo OpenMDW-1.1 conviene revisarlo con asesoría legal antes de redistribuir derivados.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thulite/redeye-e-25m-0.3
- Repositorio Redeye: https://github.com/thulite-ai/redeye
- Documentación de modelos y recibos 0-ULP: `docs/MODELS.md` en https://github.com/thulite-ai/redeye
- Modelo profesor de la familia: https://huggingface.co/thulite/redeye-e-150m-0.3
- Modelo usado para destilación de logits: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
