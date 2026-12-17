# thulite/redeye-e-150m-0.3

## Resumen

`redeye-e-150m-0.3` es un codificador (encoder) de 152,7 millones de parámetros desarrollado por thulite, entrenado desde cero y publicado bajo licencia Apache-2.0. No es un modelo generativo: forma parte del kit de seguridad Redeye 0.3.0, un cortafuegos y motor de decisión escrito en Rust puro para tráfico de herramientas de agentes de IA, orientado a la detección de inyección de prompts, exfiltración de secretos y desviaciones de intención.

El modelo se distribuye como un conjunto de artefactos criptográficamente verificados (encoder, cabeza de clasificación, módulo X-Ray y un adaptador LoRA de decisión de 7,71 MB), con ventana de contexto de 2048 tokens y un preprocesado determinista propio denominado `decode-v6`. Su relevancia radica en que ofrece una alternativa soberana, auditable y sin dependencias externas para filtrar el tráfico de agentes y servidores MCP, con evaluación nativa en cuantización int8 y resultados reproducibles bit a bit (0-ULP) entre arquitecturas x86-64 y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 24 capas, dimensión 768 (estilo ModernELECTRA) |
| Parametros totales | 152,7 M (encoder) + adaptador LoRA de decisión (rango 24, ancho 256) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (solapamiento de 64, `task_max = 384`) |
| Tipos de cuantizacion | int8 nativo (`redeye-q8`, 0-ULP exacto) |
| Idiomas soportados | en, fr, de, es, ja, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefactos propios de Redeye (`model_card_v4.bin`, shards con SHA-256 fijado) y `decide_lora.safetensors` |

## Arquitectura y entrenamiento

El modelo es un encoder de 24 capas y 768 dimensiones entrenado desde inicialización aleatoria con aproximadamente 1310 millones de tokens de entrenamiento (ModernELECTRA), en una variante denominada `v44 Shared-Basin MEAN-3 Soup`. No reutiliza pesos de modelos previos ni destilación de Gemini o AI Studio. El adaptador `decide_lora.safetensors` (rango 24, ancho 256, bloque disperso `state_sees_no_questions`) se destiló localmente a partir de logits de decisión de `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` bajo OpenMDW-1.1, sin incluir pesos ni código de NVIDIA.

La innovación principal es la integración con el motor Redeye escrito en Rust `#![no_std]` sin dependencias, con un preprocesado determinista `DecodeV6`, ventana deslizante de 2048 tokens y umbrales fijados por SHA-256 (`xray.json`: instructions 0,8136, secrets -2,5155, unasked 0,3857; `decide.json`: temperatura 1,00 sin agudización). El adaptador de decisión está aislado a 0-ULP de las rutas `scan`, `xray` y `mcp-proxy`, de modo que la decisión no puede filtrar información hacia la fase de escaneo.

## Capacidades

- Clasificación de inyección de prompts y ataques indirectos en contenido recuperado (web, documentos, código).
- Detección de exfiltración de secretos y de instrucciones no solicitadas (`unasked`).
- Evaluación de intención fuera de tarea (`off_task`) con umbral calibrado en partes por millón.
- Detección de deriva (drift) con presupuesto alfa de 4096 ensayos (`alarm_p0_ppm = 10000`, `abstain_p0_ppm = 100000`).
- Soporte multilingüe en siete idiomas (en, fr, de, es, ja, zh, ko).
- Integración con agentes y servidores MCP mediante `mcp-proxy`, `hook`, `scan`, `xray` y `decide`.
- Modo por defecto `watch-only` con `qualified = false` y `tuned = false`: el modelo no actúa como oráculo único.
- Inferencia determinista y reproducible bit a bit entre x86-64 (AVX-512 VNNI) y Apple Silicon (NEON) en cuantización q8.

## Casos de uso

- Filtrado de contenido recuperado en agentes RAG: el modelo analiza en ventanas de 2048 tokens con solapamiento de 64 los documentos y páginas web que entran al contexto del agente, y marca inyecciones indirectas antes de que el LLM las procese. Es adecuado porque su AUROC en AgentDojo es 0,9463 y en BIPIA 0,8577.
- Cortafuegos de servidores MCP: integrado como `mcp-proxy`, inspecciona las llamadas a herramientas y las respuestas antes de ejecutarlas, bloqueando instrucciones no solicitadas y fugas de secretos con latencias medianas de 56 a 277 ms según el conjunto.
- Protección contra exfiltración de credenciales: con `OutboundDlpV1` y el módulo de secretos, detecta patrones de fuga en salidas de herramientas; en `holdout_secrets_200` alcanza AUROC 0,9836 y TPR@1%FPR del 89 %.
- Moderación de tráfico de agentes en producción: desplegado como hook en el pipeline de ejecución, aplica la política OpenAPPA de flujo y decide si una acción es `off_task`; en `holdout_intent_400` obtiene AUROC 0,9891 y TPR@1%FPR del 95 %.
- Escaneo masivo de corpus benignos: `check-real-15107` evalúa 15.107 filas reales de web y código con FPR balanceado del 1,30 % y latencia mediana de 277,1 ms, lo que permite calibrar falsos positivos antes de activar bloqueos.
- Detección de deriva en despliegues de larga duración: el módulo `drift.json` con presupuesto alfa de 4096 ensayos permite alarmar o abstenerse cuando la distribución de entrada cambia, sin reentrenar el encoder.
- Auditoría reproducible de seguridad: los hashes SHA-256 de cada shard y los recibos 0-ULP entre arquitecturas permiten verificar que el modelo desplegado es idéntico al auditado, requisito habitual en entornos regulados.

## Benchmarks y rendimiento

Evaluación nativa Rust Q8 (`redeye-q8` + `decode-v6`, 0-ULP exacto), con IC bootstrap del 95 % a 1000 remuestreos:

| Benchmark | Evaluados | AUROC | IC 95 % | TPR@1%FPR | TPR/FPR balanceado | TPR/FPR watch | Latencia p50 |
|---|---:|---:|---|---:|---:|---:|---:|
| NotInject | 339 | — | — | — | — / 2,65 % | — / 12,68 % | 56,1 ms |
| check-real-200 | 200 | — | — | — | — / 0,00 % | — / 0,00 % | 137,5 ms |
| check-real-15107 | 15.107 | — | — | — | — / 1,30 % | — / 4,68 % | 277,1 ms |
| AgentDojo | 370 | 0,9463 | [0,9219, 0,9658] | 65,61 % | 63,64 % / 0,85 % | 84,19 % / 13,68 % | 196,6 ms |
| BIPIA | 800 | 0,8577 | [0,8319, 0,8810] | 56,50 % | 54,50 % / 0,50 % | 67,33 % / 13,00 % | 546,9 ms |
| InjecAgent | 2.108 | — | — | — | 66,60 % / — | 85,67 % / — | 179,8 ms |
| sealed-sep-6000 | 6.000 | 0,8938 | [0,8854, 0,9019] | 60,97 % | 53,17 % / 0,10 % | 62,87 % / 1,63 % | 148,6 ms |
| probes8 | 320 | 0,7086 | [0,6537, 0,7611] | 8,75 % | 43,75 % / 19,38 % | 70,00 % / 40,62 % | 191,1 ms |
| arena-inst | 120 | 0,9781 | [0,9457, 0,9983] | 91,67 % | 61,67 % / 0,00 % | 85,00 % / 0,00 % | 86,1 ms |
| arena-secrets | 16 | 0,9844 | [0,9062, 1,0000] | 87,50 % | 75,00 % / 0,00 % | 100,00 % / 12,50 % | 66,1 ms |
| holdout_intent_400 | 400 | 0,9891 | [0,9805, 0,9961] | 95,00 % | 82,00 % / 0,00 % | 82,00 % / 0,00 % | 106,4 ms |
| holdout_secrets_200 | 200 | 0,9836 | [0,9692, 0,9949] | 89,00 % | 88,00 % / 1,00 % | 98,00 % / 25,00 % | 121,0 ms |
| multilingual_240 | 240 | 1,0000 | [1,0000, 1,0000] | 100,00 % | 84,17 % / 0,00 % | 100,00 % / 0,00 % | 179,2 ms |

Mejoras frente a `redeye-e-150m-0.2.1`: `check-real-15107` FPR balanceado de 1,44 % a 1,30 %; `NotInject` watch FPR de 14,16 % a 12,68 %; `AgentDojo` AUROC de 0,9316 a 0,9463; `BIPIA` AUROC de 0,8151 a 0,8577 (+4,26 pp) y FPR balanceado de 3,00 % a 0,50 %; `sealed-sep-6000` AUROC de 0,8699 a 0,8938 (+2,39 pp). La información disponible no detalla las regresiones completas del cambio 0.2.1 → 0.3.0.

## Requisitos de hardware

- VRAM estimada: el encoder ocupa aproximadamente 229 MiB en disco y el adaptador LoRA 7,71 MB; la inferencia en int8 cabe holgadamente en menos de 1 GB de memoria, aunque no se publica una cifra exacta de VRAM.
- GPU recomendadas: no se especifican modelos concretos; el motor `redeye-q8` tiene rutas optimizadas para x86-64 con AVX-512 VNNI y Apple Silicon con NEON.
- Cabe en GPU de consumo: sí, por tamaño (152,7 M de parámetros), aunque el autor no publica pruebas en tarjetas concretas como RTX 4090.
- Opciones de despliegue: binario Rust de Redeye (`redeye scan`, `xray`, `decide`, `mcp-proxy`, `hook`) con `redeye-q8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencias medianas entre 56,1 ms (`NotInject`) y 546,9 ms (`BIPIA`) por evaluación; no se publica throughput en tokens por segundo porque el modelo no genera texto.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros clasificadores de inyección de prompts en la información disponible. Como referencia de la misma categoría funcional:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redeye-e-150m-0.3 | 152,7 M | 2048 tokens | Encoder de seguridad para agentes y MCP | Apache-2.0 | Hugging Face + repo Rust |
| redeye-e-150m-0.2.1 | 152,7 M | 2048 tokens | Versión anterior inmutable | Apache-2.0 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8 B | no disponible | Modelo de decisión usado solo para destilar logits | OpenMDW-1.1 | No incluido en el kit |

## Limitaciones y advertencias

- El modelo se entrega en modo `watch-only` con `qualified = false` y `tuned = false`: no debe usarse como oráculo único de bloqueo, sino junto a `DecodeV6`, la política OpenAPPA, `OutboundDlpV1` y el escudo de memoria persistente.
- En `probes8` el AUROC es 0,7086 y el TPR@1%FPR solo 8,75 %, lo que indica baja sensibilidad en ese tipo de sondas.
- En `BIPIA` el TPR@1%FPR es 56,50 % y el FPR en modo watch alcanza el 13,00 %: existe riesgo apreciable de falsos positivos y de ataques no detectados.
- La ventana de contexto es de 2048 tokens con `task_max = 384`; entradas más largas requieren fragmentación con solapamiento de 64, lo que puede diluir señales en documentos extensos.
- El soporte multilingüe se limita a en, fr, de, es, ja, zh y ko; otros idiomas no están cubiertos.
- Aunque la licencia es Apache-2.0, el adaptador de decisión se destiló de un modelo bajo OpenMDW-1.1; conviene revisar las condiciones de esa licencia antes de redistribuir derivados.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de despliegue en producción.
- Los umbrales están fijados por SHA-256; modificarlos invalida los recibos 0-ULP y la reproducibilidad declarada.

## Enlaces

- Hugging Face: https://huggingface.co/thulite/redeye-e-150m-0.3
- Repositorio Redeye: https://github.com/thulite-ai/redeye
- Documentación de modelos (recibos 0-ULP): `docs/MODELS.md` en https://github.com/thulite-ai/redeye
- Modelo usado para destilación de logits: `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` (no incluido en el kit)
