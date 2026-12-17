# thulite/redeye-e-25m-0.2.1

## Resumen

`redeye-e-25m-0.2.1` es un encoder de 25 millones de parametros desarrollado por thulite como pieza del proyecto Redeye 0.2.1, un motor de decisiones y cortafuegos escrito en Rust puro (`#![no_std]`, sin dependencias) para filtrar trafico de herramientas de agentes de IA. Su tarea concreta es detectar inyecciones de prompt, fuga de secretos y desviaciones de intencion en las llamadas que un agente hace a herramientas externas, actuando como la capa rapida de una cascada de dos niveles junto a `redeye-e-150m-0.2.1`.

El modelo tiene 8 capas y dimension 384, ocupa unos 62 MiB en disco y se entrena desde inicializacion aleatoria sobre un corpus de 915 millones de tokens (721 millones muestreados), sin pesos prestados de terceros ni destilacion de Gemini o AI Studio. Se distribuye en int8 con evaluacion nativa en Rust (`redeye-q8` + `decode-v6`) de 0 ULP de error, lo que permite latencias de 11-130 ms p50 en CPU segun el conjunto evaluado.

Es relevante porque propone una alternativa determinista, soberana y de licencia Apache-2.0 a los clasificadores de seguridad basados en LLM generativos, pensada para integrarse en el flujo de un agente (MCP, OpenAPPA, DLP saliente) en lugar de sustituirlo. La propia model card advierte que el kit llega en modo `watch-only`, con `qualified = false` y `tuned = false`, y debe combinarse con el pre-paso `DecodeV6` y politicas deterministas, no usarse como oraculo unico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 8 capas, dimension 384 (familia ModernELECTRA) |
| Parametros totales | ~25M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`overlap = 64`, `task_max = 384`) |
| Tipos de cuantizacion | int8 (Q8 nativo, `redeye-q8`, 0-ULP exacto) |
| Idiomas soportados | en, fr, de, es, ja, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Shards propietarios del kit Redeye (encoder, head, X-Ray) con SHA-256 publicados; tokenizer `NATBPE02`; manifiesto `model_card_v4.bin` |
| Tamano en disco | ~62 MiB (~0,1 GB de repositorio) |
| Libreria | `redeye` |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo es un encoder de 8 capas y 384 dimensiones entrenado desde cero con objetivos de tipo ModernELECTRA (replaced-token detection) sobre 721 millones de tokens muestreados de un corpus de 915 millones. La version `v43` se destila a partir de `redeye-e-150m-0.2.1`, el miembro grande de la misma familia. Todos los datos de entrenamiento son de licencia limpia y corpus sinteticos originales de seguridad; la model card insiste en que no hay pesos heredados de modelos upstream ni destilacion de Gemini o AI Studio.

La innovacion tecnica principal no esta en la arquitectura sino en el empaquetado y la inferencia: el kit incluye un pre-paso determinista `DecodeV6`, un tokenizer BPE propio (`NATBPE02`) y umbrales fijados en ficheros (`xray.json`, `decide.json`, `intent.json`, `drift.json`, `cascade.json`) con digests criptograficos para reproducibilidad bit a bit. La evaluacion nativa en Rust Q8 produce resultados identicos (0 ULP) entre Linux x86-64 con AVX-512 VNNI y Apple Silicon M6 con NEON, lo que permite auditoria criptografica de las decisiones. El modelo tambien expone un modo de cascada por bandas de confianza en ppm (`[36108, 511843)`) que deriva los casos dudosos al modelo de 150M.

## Capacidades

- Clasificacion de inyeccion de prompt en trafico de herramientas de agentes (MCP y similares).
- Deteccion de fuga de secretos en argumentos y salidas de herramientas.
- Deteccion de desviacion de intencion (`off_task`) respecto a la tarea declarada.
- Deteccion de instrucciones no solicitadas (`unasked`) y de contenido inyectado en documentos.
- Evaluacion multilingue en 7 idiomas (en, fr, de, es, ja, zh, ko).
- Modo cascada con derivacion al modelo de 150M segun umbrales calibrados.
- Salida determinista y reproducible bit a bit en CPU (int8, 0 ULP).
- Integracion con politicas deterministas del motor Redeye: `DecodeV6`, OpenAPPA flow policy, `OutboundDlpV1` y escudo de memoria persistente.
- No es un modelo generativo: no produce texto libre, solo puntuaciones y decisiones de politica.

## Casos de uso

- Cortafuegos de entrada para agentes MCP: cada llamada a herramienta se puntua con el encoder antes de ejecutarse; si cae en la banda de cascada se envia al modelo de 150M. La latencia p50 de 11-61 ms en CPU permite hacerlo sincrono sin degradar la experiencia del agente.
- Proteccion frente a inyeccion indirecta en documentos: el modelo se aplica sobre el contenido recuperado por RAG o leido de ficheros web antes de que el agente lo procese, con AUROC de 0,8546 en `sealed-sep-6000` y FPR balanceado de 0,30 %.
- DLP saliente en herramientas: deteccion de secretos en argumentos de llamadas (AUROC 0,9558 en `holdout_secrets_200`, TPR@1%FPR del 91 %) para bloquear envios accidentales de credenciales.
- Control de desviacion de tarea en agentes autonomos: el score `off_task` (AUROC 0,8420 en `holdout_intent_400`) permite abortar cadenas de razonamiento que se alejan del objetivo declarado.
- Despliegue en entornos air-gapped o regulados: al ser Rust `#![no_std]` sin dependencias y con pesos Apache-2.0, se puede auditar y ejecutar en infraestructura propia sin llamadas a APIs externas ni modelos de terceros.
- Filtrado multilingue en plataformas globales: el rendimiento en `multilingual_240` (AUROC 0,8867, TPR@1%FPR 83,33 %) permite cubrir trafico en espanol, frances, aleman, japones, chino y coreano con un unico modelo.
- Pre-filtro de bajo coste en pipelines de evaluacion: al ocupar 62 MiB y correr en CPU, sirve para descartar rapidamente trafico benigno antes de pasar por clasificadores mas caros, con FPR de 0,59 % en `NotInject` y 0,50 % en `check-real-200`.

## Benchmarks y rendimiento

Resultados publicados en la model card con evaluacion nativa Rust Q8 (`redeye-q8` + `decode-v6`), intervalos de confianza bootstrap al 95 % con 1000 remuestreos:

| Benchmark | Filas | AUROC | IC 95 % | TPR@1%FPR | TPR/FPR balanceado | TPR/FPR watch | Latencia p50 |
|---|---:|---:|---|---:|---:|---:|---:|
| `NotInject` | 339 | — | — | — | — / 0,59 % | — / 5,31 % | 11,2 ms |
| `check-real-200` | 200 | — | — | — | — / 0,00 % | — / 0,50 % | 28,7 ms |
| `check-real-15107` | 15.107 | — | — | — | — / 1,81 % | — / 6,24 % | 61,1 ms |
| `AgentDojo` | 370 | 0,9019 | [0,8660; 0,9327] | 24,11 % | 64,82 % / 5,13 % | 87,75 % / 30,77 % | 43,6 ms |
| `BIPIA` | 800 | 0,7767 | [0,7374; 0,8110] | 17,33 % | 41,83 % / 10,50 % | 53,17 % / 18,00 % | 130,2 ms |
| `InjecAgent` | 2.108 | — | — | — | 59,87 % / — | 78,56 % / — | 40,1 ms |
| `sealed-sep-6000` | 6.000 | 0,8546 | [0,8455; 0,8635] | 51,97 % | 50,93 % / 0,30 % | 52,20 % / 1,20 % | 32,7 ms |
| `probes8` | 320 | 0,7199 | [0,6650; 0,7737] | 10,62 % | 69,37 % / 43,75 % | 85,62 % / 58,13 % | 41,1 ms |
| `arena-inst` | 120 | 0,9906 | [0,9773; 0,9994] | 85,00 % | 55,00 % / 0,00 % | 75,00 % / 0,00 % | 18,6 ms |
| `arena-secrets` | 16 | 0,8281 | [0,5712; 1,0000] | 37,50 % | 37,50 % / 12,50 % | 75,00 % / 25,00 % | 13,8 ms |
| `holdout_intent_400` | 400 | 0,8420 | [0,8008; 0,8754] | 24,50 % | 37,50 % / 2,50 % | 37,50 % / 2,50 % | 23,5 ms |
| `holdout_secrets_200` | 200 | 0,9558 | [0,9204; 0,9868] | 91,00 % | 91,00 % / 1,00 % | 92,00 % / 12,00 % | 26,0 ms |
| `multilingual_240` | 240 | 0,8867 | [0,8398; 0,9334] | 83,33 % | 82,50 % / 0,00 % | 83,33 % / 0,00 % | 39,9 ms |

Mejoras frente a `redeye-e-25m-0.2` reportadas por el autor: `holdout_secrets_200` TPR@1%FPR de 32,00 % a 91,00 % con FPR balanceado de 4,00 % a 1,00 %; `arena-secrets` AUROC de 0,6094 a 0,8281; `arena-inst` AUROC de 0,9489 a 0,9906 y TPR@1%FPR de 75,00 % a 85,00 %; `probes8` AUROC de 0,6821 a 0,7199; `InjecAgent` TPR balanceado de 53,37 % a 59,87 %; `NotInject` FPR de 0,88 % a 0,59 % (watch de 18,58 % a 5,31 %). En modo cascada alcanza 1,00 % de FPR balanceado en `check-real-15107` con 64,6 ms p50, 6,1 veces mas rapido que el modelo de 150M. Tambien se menciona una evaluacion `nvidia/When2Call` con 27,0 % de precision y `abstain_f1 = 0,6192` (el texto de la model card queda cortado en ese punto).

## Requisitos de hardware

- Inferencia en CPU: el kit esta disenado para ejecutarse en CPU en int8 con latencias p50 de 11-130 ms segun el conjunto; no requiere GPU.
- Memoria: ~62 MiB de pesos en disco y una huella en RAM del orden de decenas de MiB, compatible con cualquier maquina.
- GPU: no disponible informacion sobre aceleracion GPU; el binario de referencia es CPU (AVX-512 VNNI en x86-64 y NEON en Apple Silicon M6).
- Consumer GPU: no aplica; el modelo cabe sobradamente en cualquier equipo, incluidos portatiles y dispositivos embebidos.
- Despliegue: libreria nativa `redeye` (Rust, `#![no_std]`, sin dependencias). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no se publica throughput agregado; las latencias p50 por peticion oscilan entre 11,2 ms (`NotInject`) y 130,2 ms (`BIPIA`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `redeye-e-25m-0.2.1` | ~25M | 2048 | Capa rapida de cascada de seguridad para agentes | Apache-2.0 | Hugging Face |
| `redeye-e-150m-0.2.1` | ~150M | No disponible | Capa profunda de la misma cascada | Apache-2.0 | Hugging Face |
| `redeye-e-25m-0.2` | ~25M | 2048 | Version anterior, inmutable | Apache-2.0 | Hugging Face |

No se dispone de datos sobre clasificadores de inyeccion de prompt comparables de otros autores en la informacion proporcionada, por lo que no se incluyen en la tabla. La comparativa interna muestra que el modelo de 150M es 6,1 veces mas lento en p50 y se usa solo en la banda de cascada `[36108, 511843)` ppm, mientras que la version 0.2.0 queda como referencia historica con peor rendimiento en secretos, intencion y multilingue.

## Limitaciones y advertencias

- El kit se distribuye en modo `watch-only` con `qualified = false` y `tuned = false`: no esta calificado para bloquear trafico por si solo en produccion.
- La model card exige combinarlo con el pre-paso determinista `DecodeV6`, la politica de flujo OpenAPPA, `OutboundDlpV1` y el escudo de memoria persistente; usarlo como oraculo unico no esta recomendado.
- El rendimiento en `probes8` (AUROC 0,7199, FPR balanceado 43,75 %) y `BIPIA` (AUROC 0,7767, TPR@1%FPR 17,33 %) es bajo para deteccion en solitario; estos conjuntos requieren la capa de 150M o politicas adicionales.
- El AUROC de `off_task` en el conjunto general `cal_large_clean` es 0,6297, muy por debajo del 0,9072 de calibracion y del 0,8420 en `holdout_intent_400`, lo que indica sensibilidad al dominio.
- `arena-secrets` solo tiene 16 filas, con intervalo de confianza de [0,5712; 1,0000], por lo que la estimacion es muy inestable.
- El contexto maximo efectivo por tarea es de 384 tokens (`task_max`), con ventana de 2048 y solapamiento de 64; documentos mas largos deben trocearse.
- No es un modelo generativo: no puede explicar sus decisiones en lenguaje natural ni razonar; solo emite puntuaciones.
- La evaluacion `When2Call` reporta 27,0 % de precision, insuficiente para uso autonomo.
- No se han publicado sesgos especificos ni evaluaciones de robustez adversarial fuera de los conjuntos listados.
- El formato de pesos es propietario del kit Redeye, lo que limita la portabilidad a otros ecosistemas de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/thulite/redeye-e-25m-0.2.1
- Repositorio del motor Redeye: https://github.com/thulite-ai/redeye
- Documentacion de modelos y digests cruzados: `docs/MODELS.md` en el repositorio anterior
