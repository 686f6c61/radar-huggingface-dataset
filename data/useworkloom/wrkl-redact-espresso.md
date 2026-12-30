# useworkloom/wrkl-redact-espresso

## Resumen

`useworkloom/wrkl-redact-espresso` es un modelo de clasificacion de tokens (token classification) orientado a la deteccion y redaccion de informacion personal identificable (PII) en texto. Lo desarrolla Workloom Labs y forma parte de la familia Workloom Guard, junto a las variantes `tall`, `grande` y `venti`. Deriva del encoder `jhu-clsp/ettin-encoder-68m`, con 68,4 millones de parametros totales, y esta disenado para ejecutarse en CPU sin GPU.

Su relevancia radica en la combinacion de tamano reducido y despliegue en el borde: el artefacto INT8 ONNX ocupa 140,2 MB y reporta una latencia p50 de 23,28 ms por 64 tokens en CPU de 4 hilos. Esto lo hace apto para portatiles, CLIs, sidecars y microservicios sin acelerador, donde la redaccion de PII debe ocurrir localmente antes de que el texto salga del perimetro.

La licencia es Apache-2.0, lo que permite uso comercial, y el modelo se publica en formato safetensors y ONNX. La model card incluye resultados propios en el arnes PIIMB y en suites de estres, aunque el autor senala explicitamente que las cifras principales son autoinformadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (Ettin, base `jhu-clsp/ettin-encoder-68m`) |
| Parametros totales | 68.418.069 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos y mediciones usan hasta 512 tokens |
| Tipos de cuantizacion | INT8 (`int8_per_channel_matmul`) en ONNX; pesos FP32 en safetensors |
| Idiomas soportados | Ingles y multilingue (segun metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo Ettin de 68,4 millones de parametros, derivado de `jhu-clsp/ettin-encoder-68m`, adaptado a clasificacion de tokens con etiquetado BIO para entidades PII. La tarea es NER aplicada a datos personales: correos, tarjetas, telefonos, identificadores y secretos, entre otros.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documenta una innovacion arquitectonica mas alla de la cuantizacion INT8 por canal para despliegue en CPU. La model card reporta una paridad FP32 del 99,66 % en acuerdo binario de tokens PII y 99,47 % en etiquetas BIO exactas sobre 100 documentos de estres, lo que respalda la fidelidad de la version cuantizada.

## Capacidades

- Deteccion de PII mediante clasificacion de tokens con etiquetas BIO: correos, numeros de tarjeta, telefonos e identificadores.
- Redaccion de texto: sustitucion de entidades detectadas, con soporte de mecanica de boveda reversible documentada en las pruebas del autor.
- Procesamiento de JSON anidado: la model card reporta 3/3 JSON validos y preservacion de claves de esquema y direcciones loopback en las pruebas de humo.
- Soporte de offsets Unicode, emoji y texto RTL (13/13 en las pruebas de humo indicadas).
- Ejecucion local en CPU con ONNX Runtime (`CPUExecutionProvider`), sin GPU.
- Capacidad multilingue declarada en metadatos, aunque las pruebas y ejemplos publicados son principalmente en ingles.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Redaccion previa al envio en pipelines de soporte: el modelo procesa tickets y correos en CPU y elimina correos, tarjetas y telefonos antes de que el texto llegue a un proveedor externo o a un sistema de analitica.
- Sanitizacion de logs y trazas en sidecars: al ser un ONNX de 140 MB con 23,28 ms p50 a 64 tokens, puede desplegarse junto a un servicio para limpiar identificadores en tiempo casi real sin consumir GPU.
- Cumplimiento y privacidad en portatiles: util en herramientas de escritorio o CLIs que deben redactar documentos localmente, donde no hay GPU y el texto no puede salir de la maquina.
- Anonimizacion de datasets para entrenamiento o analisis: pasada por lotes sobre corpus para eliminar PII antes de compartir datos con equipos o terceros.
- Procesamiento de documentos JSON estructurados: las pruebas de humo indican que preserva claves de esquema y valores no sensibles, lo que permite usarlo sobre payloads de APIs antes de almacenarlos.
- Deteccion de secretos en texto libre: la model card reporta 3/4 en API secrets en pruebas de humo; puede combinarse con reglas regex para cubrir identificadores nacionales estrictos y dominios de pago sin TLD.
- Filtrado de contenido antes de la ingesta en sistemas RAG: redaccion de PII en documentos antes de indexarlos en una base vectorial para reducir exposicion de datos personales.

## Benchmarks y rendimiento

Las cifras de PIIMB son autoinformadas por el autor con la CLI oficial `piimb v0.3.0` sobre 150.022 frases. Las suites de estres son de creacion propia.

| Benchmark / metrica | wrkl-redact-espresso | Referencia citada |
|---|---|---|
| PIIMB Avg F1 (autoinformado) | 79,93 % | Nemotron-PII 96,30 %; Gretel 93,90 %; AI4Privacy-EN 92,80 % |
| PIIMB Main (F2) | 78,17 % | AI4Privacy-Multi 85,23 %; Privy 68,61 %; MAPA EUR-Lex 42,75 % |
| Core Stress Suite (660 docs) | 97,32 % Char F1 (94,9 % P / 99,9 % R) | — |
| Unseen OOD Suite (580 docs) | 95,70 % Char F1 (93,5 % P / 98,1 % R) | — |
| Paridad INT8 frente a FP32 | 99,66 % acuerdo binario; 99,47 % BIO exacto | — |

| Prueba de humo de integracion (CPU INT8 ONNX) | Resultado |
|---|---|
| Offsets Unicode/emoji/RTL | 13/13 |
| Restauracion exacta de boveda reversible | 4/4 (con 1 fuga de marcador `ABCDE1234F`: 3/4 recall) |
| JSON anidado | 3/3 JSON validos, 11/12 valores saneados, 7/7 claves preservadas |
| Corte en frontera de 900 tokens (`stride=64`) | 5/6 |
| IDs y telefonos globales | 12/12 |
| API secrets | 3/4 |
| Handles de pago regionales sin TLD (`user@bank`) | 0/4 |

## Requisitos de hardware

- Inferencia CPU: la version INT8 ONNX ocupa 140,2 MB y funciona en CPU con ONNX Runtime. No requiere GPU.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU. Cualquier GPU con capacidad de ejecutar transformers u ONNX Runtime puede ejecutarlo, pero no hay datos publicados.
- Cabe en cualquier portatil o microservicio moderna: 140 MB de pesos INT8 y latencias medidas en CPU de 4 hilos.
- Latencia reportada en AMD EPYC 7763 con 4 hilos: 23,28 ms p50 (p95 24,3 ms) a 64 tokens; 79,97 ms p50 (p95 86,15 ms) a 256 tokens; 151,68 ms p50 (p95 155,78 ms) a 512 tokens.
- Throughput: no disponible de forma explicita; a partir de la latencia a 512 tokens se situaria en torno a 6,6 documentos por segundo por hilo de ejecucion.
- Despliegue: transformers `pipeline("token-classification")`, ONNX Runtime (`CPUExecutionProvider`) con `onnx/model_int8.onnx`; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PIIMB (segun model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wrkl-redact-espresso | 68,4 M | hasta 512 en ejemplos | Avg F1 79,93 %; Main F2 78,17 % (autoinformado) | Apache-2.0 | Hugging Face, ONNX INT8 |
| AI4Privacy-EN | no disponible | no disponible | 92,80 % | no disponible | no disponible |
| AI4Privacy-Multi | no disponible | no disponible | 85,23 % | no disponible | no disponible |
| Nemotron-PII | no disponible | no disponible | 96,30 % | no disponible | no disponible |
| Privy | no disponible | no disponible | 68,61 % | no disponible | no disponible |

La comparativa solo dispone de las cifras que la propia model card cita como referencia; no se han podido verificar parametros, contexto ni licencias de los modelos alternativos en la informacion proporcionada. El diferenciador de `wrkl-redact-espresso` es el coste de despliegue (140 MB, CPU-only), no la precision maxima.

## Limitaciones y advertencias

- Los resultados principales de PIIMB son autoinformados y estan pendientes de revision publica del leaderboard; deben tratarse como cifras no verificadas de forma independiente.
- Rendimiento sensiblemente inferior a los referentes de mayor tamano en PIIMB (79,93 % frente a 92-96 % de AI4Privacy y Nemotron-PII).
- Fallos documentados por el propio autor: 0/4 en handles de pago regionales sin TLD, 1 fuga de marcador en la prueba de boveda reversible, 1 valor no saneado en JSON anidado y 1 fallo en el corte de 900 tokens.
- Recomendacion explicita de produccion del autor: combinar con reglas regex para identificadores nacionales estrictos y handles de pago sin TLD, mas una allowlist `sha256:`.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un clasificador de tokens, el riesgo se manifiesta como falsos positivos o falsos negativos de deteccion, no como generacion de contenido.
- Contexto maximo no documentado de forma explicita; las mediciones llegan a 512 tokens y las pruebas de humo detectan fallos en fronteras de 900 tokens.
- Idioma: aunque los metadatos declaran multilingue, los ejemplos y pruebas publicadas son en ingles; el rendimiento en espanol u otros idiomas no esta cuantificado.
- Cobertura de entidades limitada a las clases de PII entrenadas; no sustituye a un DLP completo ni a controles de acceso.
- No hay datos de sesgos demograficos ni de robustez frente a texto adversarial mas alla de la suite propia del autor.

## Enlaces

- Hugging Face: https://huggingface.co/useworkloom/wrkl-redact-espresso
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Workloom Labs: https://useworkloom.com
- wrkl.dev: https://wrkl.dev
- Suite de estres (repositorio): https://github.com/useworkloom/wrkl-guard-stress
