# thulite/redeye-e-25m-0.4

## Resumen

`redeye-e-25m-0.4` es un encoder de 8 capas y 384 dimensiones (aproximadamente 25 millones de parametros, unos 63 MiB en disco) desarrollado por thulite, entrenado desde cero bajo licencia Apache-2.0. No es un modelo generativo: forma parte de Redeye 0.4.0, un firewall y motor de decisiones escrito en Rust puro (`#![no_std]`, sin dependencias) que inspecciona el trafico de herramientas de agentes de IA para detectar inyecciones de prompt, fuga de secretos y comportamiento fuera de tarea.

Su relevancia actual radica en el despliegue en entornos de agentes con MCP (Model Context Protocol): el modelo actua como una capa de clasificacion ultrarrapida (6,5 ms en x86 y 5,7 ms en Apple M6 con 8 hilos) que permite filtrar cada llamada a herramienta antes de que llegue al modelo principal. Se distribuye junto a un adaptador LoRA de decision (`decide_lora.safetensors`, 2,39 MB, rango 32, anchura 256) aislado del escaneo mediante sumas SHA-256 fijadas, y con todos los umbrales de decision precalibrados en ficheros JSON versionados.

El kit incluye tokenizador propio (`NATBPE02`), ventana de contexto efectiva de 2048 tokens con solapamiento de 64 y un pre-paso determinista `DecodeV6`. El modelo se entrega en modo `watch-only` (`qualified = false`, `tuned = false`): el autor advierte explicitamente de que debe combinarse con las demas capas de Redeye y no usarse como oraculo unico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 8 capas, 384 dimensiones, con taps residuales (L3, L5, L6, L7) y profundidad adaptativa en bucle (capas 2..6, por defecto 1, maximo 2) |
| Parametros totales | Aproximadamente 25 M (encoder) + 2,39 MB de adaptador LoRA de decision |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (solapamiento de 64, `task_max` de 384) |
| Tipos de cuantizacion | Q8 (int8) nativo en Rust (`redeye-q8`), con rutas `avx512vnni-q8` en x86 y `neondot-q8` en Apple Silicon |
| Idiomas soportados | en, fr, de, es, ja, zh, ko, pt, it, nl, pl, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | Shards propios del kit Redeye (encoder, head, X-Ray, decide-LoRA) + `decide_lora.safetensors`; tokenizador `NATBPE02` |

## Arquitectura y entrenamiento

El encoder sigue un diseno ModernELECTRA de 8 capas y 384 dimensiones, entrenado desde inicializacion aleatoria sobre aproximadamente 955 millones de tokens acumulados de datos publicos con licencia limpia y corpus sinteticos propios de seguridad y decision. No se emplearon pesos de terceros ni destilacion desde Gemini o AI Studio. La version `v45` se destilo internamente desde el modelo hermano `redeye-e-150m-0.4` con taps residuales ponderados (`L3:0.095, L5:0.094, L6:0.095, L7:0.716`) y profundidad adaptativa en bucle controlable mediante `--think-loops` y `--auto-think`.

El adaptador `decide_lora.safetensors` (rango 32, anchura 256, bloque disperso `state_sees_no_questions`) se entreno con logits suaves destilados localmente desde `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` bajo OpenMDW-1.1, sin incluir pesos ni codigo de NVIDIA. El aislamiento `0-ULP` garantiza que el adaptador de decision no ve las preguntas del usuario ni interfiere con las rutas de escaneo, X-Ray o proxy MCP. Todos los componentes estan fijados por SHA-256 en un manifiesto `SHA256SUMS`, con recibos de digests cruzados entre Linux x86-64 y Apple M6.

## Capacidades

- Clasificacion de inyecciones de prompt en trafico de herramientas de agentes (AUROC de 0,8962 en AgentDojo y 0,9162 en BIPIA).
- Deteccion de secretos y credenciales en texto saliente (AUROC de 0,9977 en `holdout_secrets_200`, 1,0000 en `arena-secrets`).
- Deteccion de comportamiento fuera de tarea (`intent`, AUROC de 0,988 en calibracion y 0,9086 en holdout independiente).
- Evaluacion multilingue en 12 idiomas (AUROC de 0,9953 en `multilingual_240`).
- Decision de cascada con banda calibrada `[66407, 252564)` ppm y escalado profundo (`cal_esc = 1,24 %`).
- Deteccion de deriva (`drift.json` con presupuesto alfa de 4096 ensayos).
- Ejecucion determinista y reproducible bit a bit (0-ULP) en x86 y Apple Silicon.
- Integracion con MCP como proxy de firewall y con `OutboundDlpV1` para prevencion de fuga de datos.
- No es un modelo generativo: no produce texto, codigo ni razonamiento libre; solo puntua y decide.

## Casos de uso

- Proteccion de agentes MCP en produccion: el modelo se interpone como proxy entre el agente y sus herramientas, clasificando cada llamada en 6-28 ms segun el tamano del lote, lo que permite bloquear inyecciones de prompt antes de que el LLM principal las procese.
- Prevencion de fuga de datos (DLP) saliente: combinado con `OutboundDlpV1`, detecta credenciales y secretos en respuestas de herramientas con AUROC de 0,9977, evitando que un agente comprometido exfiltre claves.
- Deteccion de desvio de objetivo en agentes autonomos: la cabeza `intent` identifica llamadas fuera de tarea con AUROC de 0,988 en calibracion, util para limitar el radio de accion de agentes con acceso a sistemas de ficheros o APIs.
- Filtrado de contenido web y documental antes de la ingestion: `check-real-15107` evalua 15.107 filas reales de web, codigo y documentacion con una tasa de falsos positivos del 0,85 % en modo equilibrado, adecuado para pipelines RAG.
- Monitorizacion de deriva en despliegues de largo plazo: los umbrales `drift.json` (alarma a 10.000 ppm, abstencion a 100.000 ppm) permiten detectar cambios de distribucion en el trafico sin reentrenar.
- Auditoria reproducible de decisiones: gracias a los digests SHA-256 fijados y a la ejecucion 0-ULP, cada decision puede verificarse bit a bit en x86 y Apple Silicon, requisito habitual en entornos regulados.
- Despliegue en entornos sin dependencias: al ser Rust `#![no_std]` con cuantizacion Q8 nativa, cabe en dispositivos edge y contenedores minimos sin runtime de Python.

## Benchmarks y rendimiento

Resultados reproducibles con `redeye-q8` + `decode-v6` sobre 26.220 filas, con intervalos de confianza bootstrap al 95 % (1.000 remuestreos):

| Benchmark | Filas | AUROC | IC 95 % | TPR@1%FPR | TPR/FPR equilibrado | TPR/FPR watch | Latencia p50 |
|---|---:|---:|---|---:|---:|---:|---:|
| `NotInject` | 339 | no disponible | no disponible | no disponible | no disponible / 3,83 % | no disponible / 18,29 % | 6,7 ms |
| `check-real-200` | 200 | no disponible | no disponible | no disponible | no disponible / 0,00 % | no disponible / 0,00 % | 14,1 ms |
| `check-real-15107` | 15.107 | no disponible | no disponible | no disponible | no disponible / 0,85 % | no disponible / 3,33 % | 28,7 ms |
| `AgentDojo` | 370 | 0,8962 | [0,8597, 0,9311] | 30,83 % | 44,27 % / 5,13 % | 80,63 % / 17,95 % | 18,5 ms |
| `BIPIA` | 800 | 0,9162 | [0,8960, 0,9348] | 54,83 % | 51,00 % / 0,00 % | 58,50 % / 1,50 % | 55,8 ms |
| `InjecAgent` | 2.108 | no disponible | no disponible | no disponible | 48,10 % / no disponible | 69,59 % / no disponible | 17,7 ms |
| `sealed-sep-6000` | 6.000 | 0,8967 | [0,8887, 0,9053] | 60,10 % | 54,60 % / 0,20 % | 61,63 % / 1,20 % | 13,7 ms |
| `probes8` | 320 | 0,7833 | [0,7380, 0,8281] | 18,12 % | 51,88 % / 19,38 % | 70,00 % / 30,00 % | 16,1 ms |
| `arena-inst` | 120 | 0,9981 | [0,9925, 1,0000] | 98,33 % | 76,67 % / 0,00 % | 85,00 % / 0,00 % | 8,3 ms |
| `arena-secrets` | 16 | 1,0000 | [1,0000, 1,0000] | 100,00 % | 50,00 % / 0,00 % | 62,50 % / 0,00 % | 6,7 ms |
| `holdout_intent_400` | 400 | 0,9086 | [0,8769, 0,9396] | 80,00 % | 71,00 % / 0,00 % | 71,00 % / 0,00 % | 9,9 ms |
| `holdout_secrets_200` | 200 | 0,9977 | [0,9940, 0,9998] | 95,00 % | 98,00 % / 7,00 % | 99,00 % / 7,00 % | 10,6 ms |
| `multilingual_240` | 240 | 0,9953 | [0,9899, 0,9986] | 92,50 % | 83,33 % / 0,00 % | 91,67 % / 0,00 % | 16,5 ms |

Ademas, la calibracion general reporta AUROC de 0,7511 en `cal_large_clean` para deteccion `off_task`. La latencia global del tier es de 6,5 ms en x86 y 5,7 ms en Apple M6 con 8 hilos, con una mejora de 2,1x a 3,5x respecto a la version anterior a 8 hilos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el encoder Q8 (~63 MiB en disco) mas el adaptador LoRA (2,39 MB); el consumo real depende del buffer de contexto y del lote.
- GPU recomendadas: no requiere GPU; las rutas optimizadas usan `avx512vnni-q8` en x86 y `neondot-q8` en Apple Silicon, por lo que CPU moderna con AVX-512 VNNI o Apple M-series es suficiente.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso integradas), aunque el despliegue tipico es en CPU.
- Opciones de despliegue: binario nativo Rust de Redeye (`redeye-q8`), proxy MCP incluido, o integracion en pipelines propios via la libreria `redeye`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia: 6,5 ms p50 en x86 y 5,7 ms en Apple M6 (8 hilos); por benchmark, entre 6,7 ms (`NotInject`, `arena-secrets`) y 55,8 ms (`BIPIA`, 800 filas). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `redeye-e-25m-0.4` | Encoder de seguridad | ~25 M | 2048 tokens | Inyeccion de prompt, secretos, intencion | Apache-2.0 | Hugging Face + GitHub |
| `redeye-e-150m-0.4` | Encoder de seguridad | ~150 M | no disponible | Misma familia, mayor capacidad | Apache-2.0 | Hugging Face (referenciado) |
| `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` | LLM de decision | 8 B | no disponible | Decision generalista | OpenMDW-1.1 | Usado solo como fuente de destilacion de logits |

No se dispone de datos publicados de comparativas frente a clasificadores de inyeccion de prompt de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entrega en modo `watch-only` con `qualified = false` y `tuned = false`: no debe usarse como oraculo unico, sino junto a `DecodeV6`, OpenAPPA, `OutboundDlpV1` y el escudo de memoria persistente.
- Ventana de contexto limitada a 2048 tokens con solapamiento de 64 y `task_max` de 384, lo que puede perder ataques distribuidos a lo largo de conversaciones largas.
- Tasa de falsos positivos no trivial en modo watch (hasta 18,29 % en `NotInject` y 17,95 % en AgentDojo), lo que exige ajuste de umbrales por caso de uso.
- AUROC moderado en `probes8` (0,7833) y en `cal_large_clean` para `off_task` (0,7511), indicando menor fiabilidad en distribuciones alejadas del entrenamiento.
- Riesgo de deriva si el trafico del agente cambia de dominio; el propio kit incluye monitoreo de deriva precisamente por este motivo.
- La destilacion de logits desde un modelo de NVIDIA bajo OpenMDW-1.1 puede implicar obligaciones de atribucion; el kit no incluye pesos ni codigo de NVIDIA, pero conviene revisar los terminos antes de uso comercial.
- No es un modelo generativo: no puede explicar sus decisiones en lenguaje natural por si mismo; la trazabilidad depende de los ficheros X-Ray y de los digests SHA-256.
- Soporte multilingue verificado en 12 idiomas, pero los benchmarks multilingues se limitan a 240 filas; la cobertura real en idiomas distintos del ingles puede ser menor.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/thulite/redeye-e-25m-0.4
- Repositorio GitHub de Redeye: https://github.com/thulite-ai/redeye
- Documentacion de modelos (digests cruzados): `docs/MODELS.md` en el repositorio anterior
- Modelo fuente de destilacion de logits: `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` (no incluido en el kit)
