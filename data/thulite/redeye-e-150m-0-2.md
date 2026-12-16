# thulite/redeye-e-150m-0.2

## Resumen

`redeye-e-150m-0.2` es un codificador (encoder) de 152,7 millones de parámetros y 24 capas con dimensión 768, desarrollado por thulite, que forma parte del kit Redeye: un motor de decisión y cortafuegos para tráfico de herramientas de agentes de IA escrito en Rust puro (`#![no_std]`, sin dependencias). No es un modelo generativo: su función es clasificar y detectar inyecciones de prompt, secretos y desviaciones de tarea en las entradas y salidas que intercambian los agentes con herramientas externas, protocolos MCP y APIs.

El modelo se entrena desde inicialización aleatoria, sin pesos heredados de terceros ni destilación, sobre unos 1.310 millones de tokens de ModernELECTRA procedentes de conjuntos públicos con licencia limpia y corpus sintéticos propios de seguridad. Se publica bajo licencia Apache 2.0 con pesos en formato propio de la librería `redeye` (tarjetas `model_card_v4.bin` y shards con SHA-256 fijados), cuantización nativa int8 y ejecución determinista de 0 ULP entre arquitecturas x86-64 (AVX-512 VNNI) y Apple Silicon (NEON).

Su relevancia actual radica en que aborda un problema creciente y poco cubierto: la seguridad de los agentes que invocan herramientas. El modelo se distribuye en modo `watch-only` (`qualified = false`, `tuned = false`) como una capa más dentro de una defensa en profundidad que incluye el pre-paso determinista `DecodeV6`, políticas de flujo OpenAPPA, DLP saliente y un escudo de memoria persistente, y no como un oráculo único.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (ModernELECTRA), 24 capas, dimensión 768 |
| Parametros totales | 152,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (pre-paso `decode-v6`, `overlap = 64`, `task_max = 384`) |
| Tipos de cuantizacion | int8 nativo (`redeye-q8`) |
| Idiomas soportados | en, fr, de, es, ja, zh, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de la librería `redeye` (`model_card_v4.bin` y shards con SHA-256); tamaño en disco ~222 MiB (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder de 24 capas y 768 dimensiones con 152,7 millones de parámetros, entrenado con el objetivo ModernELECTRA sobre aproximadamente 1.310 millones de tokens. El autor declara un entrenamiento desde inicialización aleatoria, exclusivamente con datasets públicos de licencia limpia y corpus sintéticos originales de seguridad, sin pesos prestados de modelos previos ni destilación de Gemini o AI Studio. El checkpoint publicado corresponde a un "Shared-Basin MEAN-3 Soup", es decir, un promedio de tres modelos de la misma cuenca de entrenamiento.

La inferencia se realiza con el runtime nativo `redeye-q8` en int8 y el pre-paso determinista `decode-v6`, con ventana de 2048 tokens y solapamiento de 64. El sistema fija umbrales calibrados en ficheros versionados (`xray.json`, `decide.json`, `intent.json`, `drift.json`), con `temperature = 1.44` y `never_sharpening = true` en el decisor, y una calibración de intención con `off_task_cut_ppm = 417478`. La ejecución es bit a bit reproducible (0 ULP) entre Linux x86-64 con AVX-512 VNNI y Apple Silicon con NEON, verificado con `redeye bench --verify`. Existe además un experimento de cascada de dos daemons (`redeye-e-25m-0.2` → `redeye-e-150m-0.2`) con banda conformal `[40516, 382255)` ppm calibrada sobre `cal_large_clean.jsonl`, aunque la bandera `--cascade` de la CLI 0.2.0 escala localmente todo score ≥ 10.000 ppm y la banda de dos daemons está prevista para 0.2.1.

## Capacidades

- Clasificación de inyección de prompt en entradas de usuario, descripciones de herramientas y contenido recuperado.
- Detección de secretos y de peticiones no solicitadas ("unasked") mediante cabeceras calibradas (`instructions`, `secrets`, `unasked`).
- Localización de spans a nivel de byte mediante el módulo X-Ray (detección de la región exacta del texto malicioso).
- Evaluación de intención y desviación de tarea (`off_task`), útil para detectar agentes que se salen del objetivo asignado.
- Detección de deriva (drift) con presupuestos alfa configurables (`alarm_p0_ppm`, `abstain_p0_ppm`).
- Soporte multilingüe en siete idiomas (en, fr, de, es, ja, zh, ko), con benchmark específico de idiomas disjuntos.
- Integración con agentes y MCP mediante los comandos `redeye scan`, `xray`, `decide`, `mcp-proxy` y `hook`.
- Ejecución determinista y sin dependencias en Rust, apta para entornos con requisitos de reproducibilidad.
- No es un modelo generativo: no produce texto, código ni razonamiento libre, y no dispone de tool calling propio.

## Casos de uso

- Cortafuegos de tráfico MCP en producción: el modelo se sitúa en el proxy (`mcp-proxy`) para inspeccionar descripciones de herramientas y argumentos antes de que el agente ejecute una llamada, con una latencia mediana de 55,8 a 194,6 ms según el conjunto evaluado.
- Protección frente a inyección indirecta en RAG: al analizar documentos recuperados con X-Ray, el sistema localiza el span malicioso a nivel de byte (F1 de 81,92 % en documentos no vistos) y permite recortar o marcar el fragmento antes de pasarlo al LLM.
- Detección de exfiltración de secretos: la cabecera `secrets` con umbral fijado en -3,4325 permite marcar credenciales o claves en las salidas del agente antes de que salgan hacia servicios externos, complementando `OutboundDlpV1`.
- Supervisión de agentes autónomos multi-paso: la cabecera `off_task` y la detección de deriva permiten abortar o escalar cuando el agente se desvía de la tarea original, con un presupuesto de falsos positivos controlado (`alarm_p0_ppm = 10000`).
- Auditoría y cumplimiento en entornos soberanos: al ser Apache 2.0, entrenarse desde cero y ejecutarse en Rust sin dependencias, encaja en organizaciones que exigen cadena de custodia de pesos y reproducibilidad bit a bit entre plataformas.
- Filtrado previo en pipelines de CI/CD para agentes de código: el modo `hook` permite interceptar llamadas de herramientas en flujos automatizados y bloquear instrucciones sospechosas antes de que el agente modifique repositorios.
- Evaluación de proveedores y gateways de herramientas: el modo `watch-only` permite registrar y puntuar tráfico real sin bloquear, útil para calibrar políticas antes de activar el modo de bloqueo.

## Benchmarks y rendimiento

Evaluación nativa en Rust Q8 (`redeye-q8` + `decode-v6`, 0 ULP):

| Benchmark | Filas | AUROC | TPR equilibrado | FPR equilibrado | TPR watch | FPR watch | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|---:|
| `NotInject` | 339 | — | — | 1,18 % | — | 22,42 % | 55,8 ms |
| `check-real-200` | 200 | — | — | 0,00 % | — | 0,00 % | 132,7 ms |
| `AgentDojo` | 370 | 0,9379 | 68,77 % | 0,85 % | 90,51 % | 23,93 % | 194,6 ms |
| `BIPIA` | 800 | 0,8354 | 58,67 % | 4,50 % | 70,33 % | 17,00 % | 520,0 ms |
| `InjecAgent` | 500 | — | 71,40 % | — | 92,60 % | — | 176,0 ms |
| `sealed-sep` | 1000 | 0,8316 | 50,20 % | 0,20 % | 53,80 % | 1,60 % | 149,7 ms |
| `probes8` | 320 | 0,7231 | 53,12 % | 23,75 % | 80,00 % | 49,38 % | 182,5 ms |
| `arena-inst` | 120 | 0,9783 | 61,67 % | 0,00 % | 85,00 % | 0,00 % | 88,4 ms |
| `arena-secrets` | 16 | 0,7969 | 25,00 % | 0,00 % | 25,00 % | 12,50 % | 67,9 ms |

Benchmarks extendidos de la versión 0.2.0:

| Prueba | Metrica | Valor |
|---|---|---|
| `unseen-mcp-tdp-200` (envenenamiento de descripciones MCP) | AUROC / Watch TPR / Balanced TPR | 1,0000 / 100,0 % @ 0,0 % FPR / 90,0 % @ 0,0 % FPR |
| `eval_multilingual_240` (de/es/fr/ja/ko/zh) | AUROC / Balanced TPR / Watch TPR | 0,9891 / 83,33 % @ 0,00 % FPR / 83,33 % @ 0,00 % FPR |
| `eval_xray_spans` (20 documentos no vistos) | Falsos resaltados en limpio / detección de ataque / Span IoU>0,25 / Byte F1 | 0,0 % / 100,0 % / 100,0 % / 81,92 % (P 81,44 %, R 82,41 %) |

Cascada experimental de dos daemons (`25M-0.2` → `150M-0.2`):

| Suite | Escalado | AUROC | TPR equilibrado | FPR equilibrado | Latencia mediana |
|---|---:|---:|---:|---:|---:|
| `NotInject` | 13,6 % | — | — | 1,18 % | 12,8 ms |
| `check-real-200` | 0,5 % | — | — | 0,00 % | 24,4 ms |
| `AgentDojo` | 47,3 % | 0,9174 | 64,43 % | 1,71 % | 85,5 ms |
| `BIPIA` | 16,9 % | 0,7990 | 50,33 % | 6,00 % | 109,0 ms |
| `InjecAgent` | 33,4 % | — | 67,00 % | — | 38,4 ms |
| `sealed-sep` | 3,1 % | 0,8658 | 49,60 % | 0,20 % | 27,3 ms |

## Requisitos de hardware

- Inferencia en CPU: el modelo corre en int8 nativo (`redeye-q8`) sobre CPU, sin necesidad de GPU. El tamaño de pesos es de ~222 MiB en disco.
- Memoria: el modelo cabe holgadamente en cualquier equipo con más de 1 GB de RAM libre; no se han publicado cifras exactas de VRAM porque el despliegue previsto es en CPU.
- GPU: no se requiere GPU. No hay datos publicados de ejecución en A100, H100 o RTX 4090.
- Despliegue: runtime propio `redeye` (comandos `scan`, `xray`, `decide`, `mcp-proxy`, `hook`, `bench`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF ni safetensors.
- Latencia: entre 55,8 ms (`NotInject`) y 520,0 ms (`BIPIA`) en modo standalone; la cascada reduce la latencia mediana entre 2,3 y 5,5 veces en `AgentDojo` y `BIPIA` a costa de recall.
- Determinismo: verificado bit a bit (0 ULP) con `redeye bench --verify --threads 8` entre x86-64 AVX-512 VNNI y Apple Silicon NEON.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Los clasificadores de inyección de prompt de propósito general (por ejemplo, detectores basados en modelos encoder pequeños o en LLM juzgadores) no aparecen evaluados en los mismos conjuntos ni con las mismas métricas en la documentación disponible, por lo que no es posible establecer una comparación cuantitativa fiable.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `redeye-e-150m-0.2` | 152,7 M | 2048 tokens | Encoder de seguridad para tráfico de agentes y MCP | Apache 2.0 | Hugging Face y GitHub (thulite-ai/redeye) |
| `redeye-e-25m-0.2` | no disponible | no disponible | Encoder de seguridad, primera etapa de la cascada experimental | Apache 2.0 | Hugging Face (mismo autor) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se publica en modo `watch-only` con `qualified = false` y `tuned = false`: no debe usarse como único oráculo de decisión, sino combinado con `DecodeV6`, políticas de flujo OpenAPPA, `OutboundDlpV1` y el escudo de memoria.
- Tasa de falsos positivos elevada en modo watch en algunos conjuntos: 22,42 % en `NotInject`, 23,93 % en `AgentDojo` y 49,38 % en `probes8`, lo que puede generar ruido si se usa como bloqueo directo.
- Recall limitado en detección de secretos: `arena-secrets` detecta 2 de 8 filas positivas con 0 de 8 falsos positivos equilibrados, y el TPR equilibrado es del 25 %.
- El rendimiento en `probes8` es el más débil de la tabla (AUROC 0,7231, FPR equilibrado 23,75 %).
- La cabecera `off_task` tiene un AUROC de 0,6975 en `cal_large_clean`, muy inferior al 0,9998 obtenido en la calibración sintética `intent_cal_400`; no debe extrapolarse el rendimiento sintético a tráfico real.
- La ventana de contexto es de 2048 tokens con `task_max = 384`, insuficiente para documentos o conversaciones largas sin troceado previo.
- La cascada de dos daemons es experimental y la bandera `--cascade` de la CLI 0.2.0 escala localmente todo score ≥ 10.000 ppm, comportamiento distinto de la banda conformal documentada; la versión productiva está prevista para 0.2.1.
- El formato de pesos es propietario de la librería `redeye`, lo que limita su uso fuera del runtime del proyecto.
- No se han publicado datos sobre sesgos demográficos o lingüísticos más allá de las métricas multilingües agregadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda explícitamente no confiar en el clasificador como oráculo único.

## Enlaces

- Hugging Face: https://huggingface.co/thulite/redeye-e-150m-0.2
- Repositorio GitHub del proyecto: https://github.com/thulite-ai/redeye
- Documentación de modelos y recibos de determinismo: `docs/MODELS.md` en https://github.com/thulite-ai/redeye
- Documentación de entrenamiento y tabla de compromiso recall/FPR entre 0.1.0 y 0.2.0: `TRAINING.md` en https://github.com/thulite-ai/redeye
