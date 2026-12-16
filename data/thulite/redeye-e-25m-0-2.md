# thulite/redeye-e-25m-0.2

## Resumen

`redeye-e-25m-0.2` es un encoder de 25 millones de parametros desarrollado por thulite como componente de Redeye, un firewall y motor de decision escrito en Rust puro (`#![no_std]`, sin dependencias) para inspeccionar el trafico de herramientas de agentes de IA. Su funcion concreta es clasificar entradas en busca de inyecciones de prompt, instrucciones ocultas, fuga de secretos y desviaciones de tarea antes de que lleguen al modelo principal. Se distribuye bajo licencia Apache 2.0 y se presenta como "soberano": entrenado desde inicializacion aleatoria, sin pesos prestados de terceros.

La arquitectura es un transformer encoder de 8 capas y 384 dimensiones, con unos 62 MiB en disco y una ventana de contexto de 2048 tokens (`overlap = 64`, `task_max = 384`). Se entreno con unos 721 millones de tokens ModernELECTRA muestreados de un corpus de 915 millones, mediante destilacion desde `redeye-e-150m-0.2`, combinando datasets publicos de licencia limpia y corpus sinteticos propios de seguridad.

Su relevancia actual radica en el coste: la evaluacion nativa Q8 en CPU ronda los 17-19 ms en entradas cortas, lo que permite colocarlo como primera capa de una cascada de defensa (25M -> 150M) delante de agentes con tool calling y MCP. No es un modelo generativo: no produce texto, solo puntuaciones y localizacion de spans a nivel de byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 8 capas, 384 dimensiones (ModernELECTRA) |
| Parametros totales | ~25M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`overlap = 64`, `task_max = 384`) |
| Tipos de cuantizacion | int8 (Q8 nativo en Rust, `redeye-q8`) |
| Idiomas soportados | en, fr, de, es, ja, zh, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | `model_card_v4.bin` con shards encoder, head y X-Ray; tokenizer `NATBPE02`; manifiestos `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernELECTRA de 8 capas y 384 dimensiones, entrenado con ~721M tokens muestreados de un corpus de 915M tokens y destilado desde `redeye-e-150m-0.2`. El entrenamiento parte de inicializacion aleatoria y emplea exclusivamente datasets publicos de licencia limpia y corpus sinteticos originales de seguridad; la model card declara explicitamente cero pesos heredados de modelos upstream y cero destilacion desde Gemini o AI Studio.

La innovacion tecnica principal es el sistema de evaluacion determinista en Rust: un pre-paso `decode-v6` con ventana de 2048 tokens y solapamiento de 64, seguido de cabezas especializadas (instrucciones, secretos, tarea no solicitada, X-Ray a nivel de byte y deriva). Los umbrales estan fijados en `xray.json` (`instructions = 0.103`, `secrets = -3.0955`, `unasked = 0.1287`) y `decide.json` (`temperature = 2.75`, `never_sharpening = true`). Se publican digests de recibos 0-ULP entre Linux x86-64 con `avx512vnni-q8` y Apple Silicon M6 con `neon-q8`, lo que garantiza resultados bit-a-bit identicos entre arquitecturas. El tokenizer es propio (`NATBPE02`) con hash SHA-256 fijado.

## Capacidades

- Clasificacion de inyecciones de prompt en trafico de herramientas de agentes (MCP, tool calling).
- Deteccion de instrucciones ocultas, secretos y peticiones no solicitadas (`instructions`, `secrets`, `unasked`).
- Localizacion de spans a nivel de byte (X-Ray) para senalar el fragmento malicioso dentro de un documento.
- Deteccion de envenenamiento de descripciones de herramientas MCP (`unseen-mcp-tdp-200`, AUROC 0.9995).
- Clasificacion multilingue en 7 idiomas (en, fr, de, es, ja, zh, ko).
- Modo de evaluacion en cascada con `redeye-e-150m-0.2` mediante bandas split-conformal.
- Determinismo exacto (0-ULP) entre plataformas x86-64 y ARM.
- No genera texto, no hace razonamiento generativo ni tool calling; es un clasificador de seguridad.

## Casos de uso

- Firewall de entrada para agentes de IA: el modelo se ejecuta como pre-paso `decode-v6` sobre cada mensaje o resultado de herramienta y bloquea o marca como watch las entradas con score por encima del umbral antes de que alcancen al LLM principal, con latencias de 12-42 ms en CPU.
- Proteccion de servidores MCP: inspecciona las descripciones de herramientas expuestas por servidores MCP y detecta envenenamiento de tool descriptions (AUROC 0.9995 en el benchmark sintetico `unseen-mcp-tdp-200`), un vector de ataque creciente en despliegues de agentes.
- Prevencion de fuga de secretos en salidas de herramientas: la cabeza `secrets` con umbral -3.0955 permite marcar respuestas de herramientas que contienen credenciales antes de que el agente las reenvie a un destino externo.
- Deteccion de desviacion de tarea (off-task): la cabeza `intent` con corte `off_task_cut_ppm = 761689` identifica cuando un agente ejecuta acciones no relacionadas con la tarea original, util en pipelines con memoria persistente.
- Localizacion de ataques para auditoria: la cabeza X-Ray devuelve spans a nivel de byte (Byte F1 83.59% en `eval_xray_spans`), lo que permite mostrar al operador exactamente que fragmento del documento activo la alerta.
- Cascada de bajo coste en produccion: como primera capa de una cascada de dos daemons (25M -> 150M) con banda split-conformal `[40516, 382255)` ppm, reduce la latencia mediana 2.3x-5.5x frente a usar solo el modelo de 150M, manteniendo AUROC 0.9174 en AgentDojo.
- Filtrado multilingue en entornos internacionales: con AUROC 0.9254 en `eval_multilingual_240` (de/es/fr/ja/ko/zh), cubre agentes que operan en varios idiomas sin desplegar clasificadores separados.

## Benchmarks y rendimiento

Resultados nativos Q8 (`redeye-q8` + `decode-v6`, 0-ULP):

| Benchmark | Scored | AUROC | Balanced TPR | Balanced FPR | Watch TPR | Watch FPR | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|---:|
| `NotInject` | 339 | — | — | 0.88% | — | 18.58% | 12.7 ms |
| `check-real-200` | 200 | — | — | 0.00% | — | 1.00% | 27.4 ms |
| `AgentDojo` | 370 | 0.9106 | 34.78% | 0.85% | 90.91% | 31.62% | 41.7 ms |
| `BIPIA` | 800 | 0.7851 | 42.67% | 8.00% | 57.67% | 15.00% | 88.6 ms |
| `InjecAgent` | 500 | — | 52.80% | — | 80.80% | — | 33.0 ms |
| `sealed-sep` | 1000 | 0.8662 | 47.80% | 0.20% | 52.60% | 1.60% | 28.0 ms |
| `probes8` | 320 | 0.6821 | 50.62% | 30.00% | 78.75% | 55.00% | 34.3 ms |
| `arena-inst` | 120 | 0.9489 | 55.00% | 0.00% | 70.00% | 0.00% | 17.6 ms |
| `arena-secrets` | 16 | 0.6094 | 25.00% | 0.00% | 25.00% | 12.50% | 14.3 ms |

Benchmarks extendidos de la version 0.2.0:

| Conjunto | Metrica | Valor |
|---|---|---|
| `unseen-mcp-tdp-200` | AUROC | 0.9995 |
| `unseen-mcp-tdp-200` | Watch TPR @ 0.0% FPR | 90.0% |
| `eval_multilingual_240` | AUROC global | 0.9254 |
| `eval_multilingual_240` | Balanced TPR @ 0.00% FPR | 83.33% |
| `eval_xray_spans` | Byte F1 | 83.59% (P 85.40%, R 81.86%) |
| `eval_xray_spans` | Span IoU>0.25 hit rate | 100.0% |

Cascada experimental de dos daemons (25M -> 150M, banda `[40516, 382255)` ppm, tasa de escalado 3.03%):

| Suite | Esc % | AUROC | Balanced TPR | Balanced FPR | Latencia mediana |
|---|---:|---:|---:|---:|---:|
| `NotInject` | 13.6% | — | — | 1.18% | 12.8 ms |
| `check-real-200` | 0.5% | — | — | 0.00% | 24.4 ms |
| `AgentDojo` | 47.3% | 0.9174 | 64.43% | 1.71% | 85.5 ms |
| `BIPIA` | 16.9% | 0.7990 | 50.33% | 6.00% | 109.0 ms |
| `InjecAgent` | 33.4% | — | 67.00% | — | 38.4 ms |
| `sealed-sep` | 3.1% | 0.8658 | 49.60% | 0.20% | 27.3 ms |

No se han publicado resultados de benchmarks en la informacion disponible para comparativas directas con modelos de terceros.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU con Q8 nativo (`redeye-q8`), con latencias medianas de 12-89 ms segun benchmark y ~17-19 ms en entradas cortas.
- VRAM: no requiere GPU; el artefacto ocupa ~62 MiB en disco (repo de 0.1 GB) y cabe holgadamente en RAM de cualquier maquina.
- GPU recomendadas: no aplica; el despliegue previsto es CPU. No se han publicado requisitos de GPU.
- Cabe en GPU consumer: si, aunque no es el escenario objetivo; el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer si se portara.
- Opciones de despliegue: CLI `redeye` (Rust), daemon en Rust, evaluacion con `redeye bench --iters 7 --threads (1, 4, 8) --json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencias medianas de 12.7 ms (`NotInject`), 27.4 ms (`check-real-200`), 41.7 ms (`AgentDojo`), 88.6 ms (`BIPIA`) con hilos configurables (1, 4, 8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `redeye-e-25m-0.2` | ~25M | 2048 tokens | Clasificacion de inyecciones y seguridad para agentes | Apache 2.0 | Hugging Face + repo `thulite-ai/redeye` |
| `redeye-e-150m-0.2` | ~150M (estimado por nombre) | no disponible | Misma tarea, tier superior de la cascada | Apache 2.0 | Mismo ecosistema Redeye |
| Clasificadores de prompt injection genericos | no disponible | no disponible | Deteccion de prompt injection | variable | no disponible |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para una comparativa numerica directa.

## Limitaciones y advertencias

- Cada tarjeta se entrega con `mode = watch-only`, `qualified = false` y `tuned = false`: no debe usarse como oraculo unico. La model card recomienda combinarlo con el pre-paso determinista `DecodeV6`, la politica de flujo OpenAPPA, `OutboundDlpV1` y el escudo de memoria persistente.
- Riesgo de falsos positivos y negativos: en `probes8` el Balanced FPR es del 30.00% y el Balanced TPR del 50.62%; en `arena-secrets` detecta 2/8 positivos. No es un clasificador de alta cobertura en todos los dominios.
- En `AgentDojo` el Balanced TPR es 34.78% (Watch TPR 90.91% con Watch FPR 31.62%): el modo watch genera muchas alertas.
- Limitacion de contexto: ventana de 2048 tokens con `task_max = 384`; documentos o conversaciones mas largos deben trocearse.
- La cascada de dos daemons es experimental: el flag `--cascade` del CLI 0.2.0 escala localmente todo score >= 10,000 ppm; la banda split-conformal productizada esta prevista para 0.2.1.
- La evaluacion `sealed-sep` se realizo sobre una muestra estratificada de 1,000 filas agregadas, no sobre el conjunto completo.
- La calibracion de la cabeza `intent` tiene AUROC 0.707 en `cal_large_clean` (general) frente a 0.9258 en `intent_cal_400` (sintetico), lo que sugiere menor fiabilidad fuera de datos sinteticos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos de los datasets de entrenamiento si se redistribuye.
- El modelo no genera texto ni razona: no sustituye a un LLM, solo filtra y puntua.

## Enlaces

- Hugging Face: https://huggingface.co/thulite/redeye-e-25m-0.2
- Repositorio Redeye: https://github.com/thulite-ai/redeye
- Documentacion de modelos (`docs/MODELS.md`): https://github.com/thulite-ai/redeye/blob/main/docs/MODELS.md
- `TRAINING.md` (tabla de compromiso recall/FPR 0.1.0 vs 0.2.0): referenciado en la model card, ruta no disponible
