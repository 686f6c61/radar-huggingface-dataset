# useworkloom/wrkl-redact-grande

## Resumen

`useworkloom/wrkl-redact-grande` es un modelo de clasificación de tokens (token-classification) especializado en detección y redacción de datos personales (PII) en textos multilingües. Lo desarrolla Workloom Labs dentro de la familia Workloom Guard, y se apoya en el modelo base `jhu-clsp/mmBERT-base`, una arquitectura ModernBERT multilingüe de 307,5 millones de parámetros.

El modelo cubre 10 familias universales de entidades (`PERSON`, `CONTACT`, `LOC`, `ORG`, `ID`, `FIN`, `DATETIME`, `TECH`, `DEMO`, `MISC`) en 14 idiomas, entre ellos español, inglés, hindi, francés, alemán, árabe, japonés, portugués, italiano, neerlandés, turco, polaco, vietnamita e indonesio. Su objetivo es servir como pieza de anonimización en pipelines que procesen datos sujetos al RGPD u otras normativas de privacidad.

Es relevante ahora por su posicionamiento como "Server CPU/GPU Tier" con una versión ONNX INT8 de 857 MB que, según el autor, procesa 512 tokens en 285 ms de mediana en CPU de servidor sin GPU. La licencia Apache-2.0 facilita la integración comercial, aunque las métricas publicadas son autoinformadas y la propia model card señala la necesidad de combinarlo con reglas regex para identificadores nacionales y detalles técnicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) sobre base `jhu-clsp/mmBERT-base` |
| Parametros totales | 307.546.389 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en los ejemplos de inferencia publicados; longitud máxima del base ModernBERT no indicada en la model card |
| Tipos de cuantizacion | ONNX INT8 per-channel matmul (archivo `onnx/model_int8.onnx`, 857,4 MB); safetensors en precisión completa |
| Idiomas soportados | multilingual, en, hi, es, fr, de, ar, ja, pt, it, nl, tr, pl, vi, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo se construye sobre `jhu-clsp/mmBERT-base`, un encoder transformer de la familia ModernBERT afinado para la tarea de clasificación de tokens con etiquetas BIO sobre 10 familias de entidades PII. El pipeline declarado es `token-classification` y el uso consiste en extraer spans de PII para sustituirlos, enmascararlos o almacenarlos en un vault reversible.

La model card no detalla el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset ni si hubo etapas de ajuste por preferencias (RLHF/DPO), por lo que esos datos no están disponibles. Sí se documenta la evaluación sobre el arnés oficial `PIIMB` (`piimb evaluate` v0.3.0, 150.022 frases de test, resultados autoinformados) y sobre suites de estrés propias (`wrkl-guard-stress`, publicadas en GitHub bajo Apache-2.0 para reproducibilidad independiente). También se reporta una prueba de paridad FP32 frente a INT8 con 99,98 % de acuerdo binario en tokens PII y 99,93 % de etiquetas BIO exactas sobre 100 documentos de estrés.

## Capacidades

- Detección de PII multilingüe en 10 familias universales de entidades: `PERSON`, `CONTACT`, `LOC`, `ORG`, `ID`, `FIN`, `DATETIME`, `TECH`, `DEMO`, `MISC`.
- Clasificación de tokens con etiquetas BIO, apta para extracción de spans y redacción reversible mediante vault.
- Manejo de offsets con caracteres Unicode, emojis, devanagari y árabe (según los smoke tests reportados por el autor: 13/13 correctos).
- Procesamiento de documentos largos mediante división en ventanas con `stride=64` a partir de los 512 tokens (6/6 en la prueba reportada).
- Procesamiento de JSON anidado: los smoke tests reportan 3/3 instancias con JSON válido, 11/12 valores redactados y 6/7 claves/metadatos intactos.
- Detección de secretos de API (4/4 en smoke test) y de identificadores/global IDs y teléfonos (11/12).
- Ejecución en CPU con ONNX Runtime INT8 sin necesidad de GPU.
- No se declaran capacidades de tool calling, agentes, generación de texto, razonamiento, visión ni audio: es un modelo de etiquetado de tokens, no un modelo generativo.

## Casos de uso

- Anonimización de expedientes clínicos o de RRHH antes de alimentar un LLM: el modelo marca nombres, contactos, identificadores y localizaciones y permite sustituirlos por placeholders antes de enviar el texto a un proveedor externo, cumpliendo minimización de datos bajo RGPD.
- Cumplimiento de obligaciones de tratamiento de datos personales en bases documentales: clasificación automática de documentos con PII para marcar cuáles requieren redacción antes de almacenamiento o cesión a terceros.
- Preprocesado de tickets y conversaciones de atención al cliente: detección de emails, teléfonos, IBAN y direcciones antes de guardar transcripciones en logs o en sistemas analíticos.
- Redacción de logs y trazas de aplicación: detección de secretos de API, coordenadas GPS, emails y handles de pago en payloads JSON; el autor recomienda combinar con una lista blanca técnica (`127.0.0.1`, `sha256:`) y reglas regex para identificadores nacionales y handles de pago sin TLD.
- Enmascaramiento reversible con vault en pipelines ETL: sustitución por tokens y restauración exacta mediante clave; los smoke tests reportan 4/4 restauraciones exactas, con una fuga registrada de un placeholder `ABCDE1234F` no etiquetado.
- Filtrado previo en ingesta de datasets para investigación: identificación de PII en corpus multilingües antes de su publicación o redistribución.
- Detección en contextos de cumplimiento como SEPA/IBAN y direcciones en documentos financieros europeos, apoyada en la cobertura de entidades `FIN` y `CONTACT`.
- Despliegue en entornos con CPU de servidor sin GPU: el autor reporta 35 ms p50 para 64 tokens y 122 ms p50 para 256 tokens en AMD EPYC 7763 de 4 hilos con ONNX Runtime.

## Benchmarks y rendimiento

Los datos publicados están autoinformados por el autor (ejecución con `piimb v0.3.0` sobre 150.022 frases).

| Modelo | Average F1 (PIIMB, autoinformado) |
|---|---|
| Nemotron-PII | 96,50 % |
| Gretel | 93,68 % |
| AI4Privacy-EN | 92,40 % |
| AI4Privacy-Multi | 88,38 % |
| **wrkl-redact-grande** | **82,78 %** |
| Privy | 68,80 % |
| MAPA EUR-Lex | 56,91 % |

Además, el modelo reporta un 82,13 % de Main F2 en el mismo arnés. En las suites de estrés propias (`wrkl-guard-stress`) el autor declara:

| Suite | Char F1 | Precisión | Recall | CleanFP document-level |
|---|---|---|---|---|
| Core Stress (660 docs, 2.610 spans) | 98,35 % | 96,8 % | 99,9 % | 16,7 % en N=120 trampas adversariales |
| Unseen OOD (580 docs, 2.080 spans) | 96,90 % | 94,4 % | 99,5 % | 40,0 % en N=100 trampas extremas |

Métricas de despliegue en CPU INT8 ONNX (AMD EPYC 7763, 4 hilos, `CPUExecutionProvider`):

| Longitud | Latencia p50 | p95 |
|---|---|---|
| 64 tokens | 35,05 ms | 36,62 ms |
| 256 tokens | 122,39 ms | 157,68 ms |
| 512 tokens | 285,27 ms | 331,33 ms |

Paridad FP32/INT8: 99,98 % de acuerdo binario en tokens PII y 99,93 % de etiquetas BIO exactas sobre 100 documentos de estrés.

## Requisitos de hardware

- Tamaño de pesos en precisión completa: 307,5 M de parámetros, con repositorio de 2,2 GB (incluye safetensors y ONNX).
- Versión ONNX INT8: archivo `onnx/model_int8.onnx` de 857,4 MB; ejecutable en CPU de servidor sin GPU mediante `onnxruntime` con `CPUExecutionProvider`.
- No se publican requisitos de VRAM para GPU ni pruebas en tarjetas concretas (A100, H100, RTX 4090, etc.); con 307 M de parámetros cabe previsiblemente en GPUs de consumo, pero el dato no está confirmado en la información disponible.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), ONNX Runtime, con división en ventanas con `stride=64` para textos superiores a 512 tokens.
- Latencia reportada en CPU: 35 ms p50 (64 tokens), 122 ms p50 (256 tokens), 285 ms p50 (512 tokens) en AMD EPYC 7763 de 4 hilos.
- Throughput y latencia en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | PIIMB Average F1 (autoinformado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wrkl-redact-grande | 307,5 M | 512 tokens en inferencia | 82,78 % | Apache-2.0 | Hugging Face |
| Nemotron-PII | no disponible | no disponible | 96,50 % | no disponible | no disponible en la información |
| Gretel | no disponible | no disponible | 93,68 % | no disponible | no disponible en la información |
| AI4Privacy-Multi | no disponible | no disponible | 88,38 % | no disponible | no disponible en la información |
| Privy | no disponible | no disponible | 68,80 % | no disponible | no disponible en la información |

Los tamaños, contextos y licencias de los modelos comparados no se detallan en la información proporcionada; las cifras de F1 proceden del propio informe del autor sobre el arnés PIIMB.

## Limitaciones y advertencias

- Todos los resultados de PIIMB son autoinformados por el autor y estaban pendientes de revisión del leaderboard público en el momento de la publicación; no son mediciones independientes.
- En la suite Unseen OOD, el 40 % de los documentos con trampas extremas presentan falsos positivos a nivel de documento; de ellos, el 30 % corresponden a entidades con nombre reales y públicas (por ejemplo, *Marie Curie*, *O'Reilly*, coordenadas GPS) y el 10 % a falsos positivos técnicos (`sha256:` de digest de Docker).
- Los smoke tests de integración son pequeñas pruebas de ingeniería, no evidencia estadística. Se detectó una fuga de placeholder `ABCDE1234F` en una prueba de restauración (3/4 recall), una coincidencia parcial de `127.0.0.1` como `1[TECH].0.0.1` y baja tasa en handles de pago sin TLD (`user@bank`: 1/4).
- El autor recomienda explícitamente combinar con reglas regex para identificadores nacionales estrictos y handles de pago sin TLD, además de una lista blanca técnica (`127.0.0.1`, `sha256:`), lo que implica que el modelo sólo no es suficiente para producción.
- Ventana efectiva de 512 tokens en los ejemplos publicados; textos más largos dependen de la división en ventanas y del `stride=64`.
- Riesgo de alucinación no aplicable como tal al ser un modelo extractivo, pero sí de falsos positivos y falsos negativos en spans de PII.
- Sesgos específicos por idioma, género o familia de entidad no documentados en la información disponible.
- No se documentan restricciones comerciales adicionales a la licencia Apache-2.0, pero el uso en producción exige validación propia porque las métricas son autoinformadas.
- El modelo se ha publicado con 0 descargas y 0 likes en el Hub en el momento de la ficha, lo que reduce la evidencia externa sobre su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/useworkloom/wrkl-redact-grande
- Sitio del autor (Workloom Labs): https://useworkloom.com
- Portal del autor: https://wrkl.dev
- Suite de estrés (GitHub): https://github.com/useworkloom/wrkl-guard-stress
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper de ModernBERT/mmBERT y arnés PIIMB: no disponible en la información proporcionada.
