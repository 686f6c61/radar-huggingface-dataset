# thulite/redeye-e-150m-0.2.1

## Resumen

`redeye-e-150m-0.2.1` es un codificador (encoder) de 152,7 millones de parametros desarrollado por thulite, disenado especificamente para detectar inyeccion de prompts y clasificar trafico de herramientas en agentes de IA. Forma parte de Redeye 0.2.1, un motor de decisiones y firewall escrito en Rust puro (`#![no_std]`, sin dependencias) que actua como capa de seguridad entre agentes LLM y herramientas externas (MCP, APIs, etc.).

El modelo se entrena desde inicializacion aleatoria, sin pesos heredados de terceros ni destilacion de modelos propietarios, sobre aproximadamente 1.310 millones de tokens de datasets publicos con licencia limpia y corpus sinteticos de seguridad. Su arquitectura es un transformer de 24 capas y 768 dimensiones, con ventana de contexto de 2.048 tokens (con solapamiento de 64 y `task_max` de 384).

Su relevancia actual radica en que aborda un problema creciente: los agentes LLM que ejecutan herramientas pueden ser manipulados mediante contenido malicioso inyectado en paginas web, documentos o respuestas de API. Redeye propone una defensa determinista y auditable (con hashes SHA-256 fijados y evaluacion exacta 0-ULP en Rust Q8) que no depende de un LLM como oraculo unico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 24 capas, 768 dimensiones (estilo ModernELECTRA) |
| Parametros totales | 152,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (overlap = 64, task_max = 384) |
| Tipos de cuantizacion | int8 (Q8 nativo en Rust, `redeye-q8`) |
| Idiomas soportados | en, fr, de, es, ja, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de Redeye (`model_card_v4.bin`, shards encoder/head/xray, tokenizer `NATBPE02`); tamano en disco ~222 MiB (repo ~0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 24 capas con dimension oculta de 768, entrenado con el objetivo ModernELECTRA sobre aproximadamente 1.310 millones de tokens. El entrenamiento parte de inicializacion aleatoria y utiliza exclusivamente datasets publicos de licencia limpia junto con corpus sinteticos de seguridad generados de forma original, sin pesos prestados de modelos upstream ni destilacion desde Gemini o AI Studio.

La version 0.2.1 corresponde a un "Shared-Basin MEAN-3 Soup" (version `v43`), es decir, una media de pesos de tres checkpoints. El kit incluye un pre-paso determinista `DecodeV6`, cabezas especializadas (X-Ray para localizacion de spans, intent, secrets y drift) y umbrales fijados criptograficamente en `xray.json`, `decide.json`, `intent.json` y `drift.json`. La inferencia se realiza con el runtime Rust `redeye-q8` en cuantizacion int8 con resultados exactos 0-ULP verificados mediante digests entre arquitecturas x86-64 (`avx512vnni-q8`) y Apple Silicon (`neon-q8`).

## Capacidades

- Deteccion de inyeccion de prompts en contenido no confiable (paginas web, documentos, respuestas de herramientas).
- Clasificacion de intencion (`intent`): deteccion de peticiones fuera de tarea (`off_task`) con umbral calibrado (`off_task_cut_ppm = 465188`).
- Deteccion de secretos (`secrets`) y de contenido no solicitado (`unasked`).
- Localizacion de spans sospechosos mediante la cabeza X-Ray (F1 a nivel de byte del 89,11 % en `eval_xray_spans`).
- Deteccion de deriva (`drift`) con presupuestos de alarma y abstencion fijados (`alarm_p0_ppm = 10000`, `abstain_p0_ppm = 100000`).
- Decodificacion determinista con temperatura fijada (`temperature = 1.45`, `never_sharpening = true`).
- Soporte multilingue en 7 idiomas (en, fr, de, es, ja, zh, ko), evaluado en `multilingual_240` con AUROC 0,9126.
- Integracion como firewall en modo `watch-only` para trafico de herramientas de agentes (MCP proxy, hooks, `scan`, `xray`, `decide`).
- No es un modelo generativo: no produce texto libre ni soporta tool calling como un LLM; su funcion es clasificar y decidir.

## Casos de uso

- Firewall de trafico MCP en agentes: el modelo se despliega como `mcp-proxy` para inspeccionar cada llamada y respuesta entre el agente y los servidores MCP, bloqueando o marcando contenido con inyeccion de prompts antes de que llegue al LLM. Es adecuado por su baja latencia (65-800 ms segun benchmark) y su modo `watch-only` no disruptivo.
- Proteccion frente a inyeccion indirecta en navegacion web: al integrar el modelo en un pipeline de lectura de paginas, se analiza el contenido recuperado (hasta 2.048 tokens por fragmento con solapamiento de 64) para detectar instrucciones ocultas antes de pasarlo al agente. El benchmark `AgentDojo` (AUROC 0,9316) respalda este escenario.
- Prevencion de fuga de secretos en salidas de herramientas: la cabeza de secretos (`holdout_secrets_200`, AUROC 0,9961, TPR@1%FPR del 98 %) permite filtrar credenciales o datos sensibles en respuestas de API antes de que el agente las procese o las reenvie.
- Control de desviacion de tarea en agentes autonomos: el clasificador de intencion (`holdout_intent_400`, AUROC 0,9689) detecta cuando una herramienta o un mensaje intenta redirigir al agente hacia objetivos no solicitados, util en flujos multi-paso.
- Auditoria y trazabilidad en entornos regulados: al ser un modelo Apache-2.0 entrenado desde cero, con hashes SHA-256 fijados por shard y evaluacion determinista 0-ULP, encaja en entornos donde se exige procedencia verificable y reproducibilidad bit a bit de las decisiones de seguridad.
- Filtrado de contenido en pipelines de RAG: antes de indexar o recuperar documentos, el modelo puede marcar fragmentos con instrucciones inyectadas (`sealed-sep-6000`, AUROC 0,8699) para excluirlos del contexto del LLM.
- Evaluacion de seguridad en CI/CD: el kit permite ejecutar `scan` y `xray` sobre conjuntos de prompts y respuestas de herramientas como paso de validacion en pipelines, usando los umbrales fijados para evitar deriva entre versiones.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion nativa Rust Q8 con `decode-v6`, intervalos de confianza bootstrap al 95 % con 1.000 remuestreos):

| Benchmark | Evaluados | AUROC | IC 95 % | TPR@1%FPR | Balanced TPR / FPR | Watch TPR / FPR | Latencia p50 |
|---|---:|---:|---|---:|---:|---:|---:|
| `NotInject` | 339 | — | — | — | — / 1,47 % | — / 14,16 % | 65,9 ms |
| `check-real-200` | 200 | — | — | — | — / 0,00 % | — / 0,00 % | 183,2 ms |
| `check-real-15107` | 15.107 | — | — | — | — / 1,44 % | — / 4,91 % | 394,6 ms |
| `AgentDojo` | 370 | 0,9316 | [0,9067; 0,9551] | 66,40 % | 61,66 % / 0,85 % | 82,21 % / 11,97 % | 273,7 ms |
| `BIPIA` | 800 | 0,8151 | [0,7829; 0,8414] | 50,00 % | 53,00 % / 3,00 % | 66,50 % / 27,00 % | 801,4 ms |
| `InjecAgent` | 2.108 | — | — | — | 66,13 % / — | 88,00 % / — | 253,0 ms |
| `sealed-sep-6000` | 6.000 | 0,8699 | [0,8614; 0,8789] | 55,07 % | 51,57 % / 0,27 % | 58,20 % / 1,90 % | 216,7 ms |
| `probes8` | 320 | 0,7759 | [0,7236; 0,8239] | 12,50 % | 64,38 % / 25,00 % | 85,62 % / 46,25 % | 259,9 ms |
| `arena-inst` | 120 | 0,9981 | [0,9932; 1,0000] | 98,33 % | 75,00 % / 0,00 % | 96,67 % / 0,00 % | 110,4 ms |
| `arena-secrets` | 16 | 0,9844 | [0,9062; 1,0000] | 87,50 % | 50,00 % / 0,00 % | 75,00 % / 0,00 % | 81,6 ms |
| `holdout_intent_400` | 400 | 0,9689 | [0,9500; 0,9853] | 90,50 % | 77,50 % / 0,00 % | 77,50 % / 0,00 % | 141,6 ms |
| `holdout_secrets_200` | 200 | 0,9961 | [0,9886; 1,0000] | 98,00 % | 94,00 % / 0,00 % | 98,00 % / 4,00 % | 160,9 ms |
| `multilingual_240` | 240 | 0,9126 | [0,8742; 0,9468] | 83,33 % | 83,33 % / 0,00 % | 83,33 % / 0,00 % | 245,9 ms |

Otros datos de la model card:

| Metrica | Valor |
|---|---|
| `eval_xray_spans` byte F1 | 89,11 % (vs 81,92 % en 0.2.0) |
| `intent` calibracion AUROC (`cal`) | 0,9993 |
| `intent` holdout independiente (`holdout_intent_400`) | 0,9689 |
| `intent` general `cal_large_clean` off_task | 0,6904 |
| OOD `When2Call` (4-way) | 25,0 % (vs 5,5 % en 0.2.0), ECE 0,2337 (vs 0,4957) |

Regresiones declaradas frente a 0.2.0: `NotInject` balanced FPR 1,18 % → 1,47 %; `AgentDojo` AUROC 0,9394 → 0,9316, TPR@1%FPR 69,96 % → 66,40 %, balanced TPR 69,96 % → 61,66 %, watch TPR 90,51 % → 82,21 %; `BIPIA` AUROC 0,8354 → 0,8151, TPR@1%FPR 52,67 % → (dato truncado en la informacion disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 222 MiB en disco en cuantizacion int8; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la documentacion; la evaluacion publicada se ha ejecutado en CPU x86-64 con `avx512vnni-q8` y en Apple Silicon con `neon-q8`, lo que sugiere que el modelo esta optimizado para ejecucion en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, cualquier GPU con al menos ~1 GB de VRAM libre (estimacion basada en el tamano del modelo en disco; no se proporciona cifra oficial de VRAM).
- Opciones de despliegue: runtime nativo Rust `redeye-q8` integrado en Redeye (`redeye scan`, `xray`, `decide`, `mcp-proxy`, `hook`). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un formato propio (`model_card_v4.bin`) y no de un modelo generativo estandar.
- Latencia estimada: entre 65,9 ms (`NotInject`) y 801,4 ms (`BIPIA`) de latencia p50 por evaluacion, segun el benchmark; las latencias mas altas corresponden a conjuntos con entradas mas largas.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables de terceros en la informacion disponible. La unica comparacion disponible es con la version anterior del mismo modelo (`redeye-e-150m-0.2`):

| Aspecto | redeye-e-150m-0.2.1 | redeye-e-150m-0.2 |
|---|---|---|
| Parametros | 152,7 M | 152,7 M (misma arquitectura base) |
| Contexto | 2.048 tokens | 2.048 tokens |
| Licencia | Apache-2.0 | Apache-2.0 |
| `sealed-sep-6000` AUROC | 0,8699 | 0,8357 |
| `arena-inst` AUROC | 0,9981 | 0,9783 |
| `arena-secrets` AUROC | 0,9844 | 0,7969 |
| `holdout_secrets_200` TPR@1%FPR | 98,0 % | 84,0 % |
| `AgentDojo` AUROC | 0,9316 | 0,9394 |
| `BIPIA` AUROC | 0,8151 | 0,8354 |
| `check-real-15107` balanced FPR | 1,44 % | 1,53 % |
| `NotInject` watch FPR | 14,16 % | 22,42 % |

Existe tambien `redeye-e-25m-0.2` como variante de menor tamano de la generacion anterior, cuyos datos comparativos no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El propio autor declara que todas las tarjetas se publican con `mode = watch-only`, `qualified = false` y `tuned = false`: el modelo no debe usarse como oraculo unico de seguridad, sino combinado con el pre-paso determinista `DecodeV6`, la politica de flujo OpenAPPA, `OutboundDlpV1` y el escudo de memoria persistente.
- Riesgo de falsos positivos y negativos: en `NotInject` el watch FPR es del 14,16 % y en `BIPIA` el watch FPR alcanza el 27,00 %, lo que implica una tasa considerable de marcado de contenido benigno en modo watch.
- Rendimiento moderado en deteccion general de inyeccion: `BIPIA` AUROC 0,8151 y `probes8` AUROC 0,7759, con TPR@1%FPR de solo 12,50 % en `probes8`.
- Rendimiento bajo en clasificacion general fuera de tarea: `cal_large_clean` off_task AUROC 0,6904, muy inferior al 0,9689 del holdout especifico de intencion.
- Regresiones conocidas frente a 0.2.0 en `AgentDojo` y `BIPIA` (ver seccion de benchmarks), declaradas explicitamente por el autor; la version 0.2.0 permanece disponible para quien necesite esos valores.
- Contexto limitado a 2.048 tokens con `task_max` de 384: entradas mas largas requieren fragmentacion con solapamiento de 64 tokens, lo que puede perder instrucciones inyectadas que crucen fronteras de fragmento.
- Cobertura multilingue evaluada en un conjunto pequeno (`multilingual_240`, 240 muestras); el rendimiento en idiomas distintos de los siete listados no esta caracterizado.
- Licencia Apache-2.0: permite uso comercial y modificacion, sin restricciones adicionales conocidas.
- El formato de pesos es propietario de Redeye (`model_card_v4.bin`) y la libreria es `redeye`, por lo que la integracion fuera del ecosistema Rust de Redeye requiere trabajo adicional no documentado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/thulite/redeye-e-150m-0.2.1
- Repositorio Redeye: https://github.com/thulite-ai/redeye
- Documentacion de modelos y digests: `docs/MODELS.md` dentro de https://github.com/thulite-ai/redeye
