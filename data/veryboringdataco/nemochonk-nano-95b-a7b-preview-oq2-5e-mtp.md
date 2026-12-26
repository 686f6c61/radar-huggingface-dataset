# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp es una cuantizacion MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, realizada por VeryBoringDataCo con el cuantizador de precision mixta oQ de oMLX en el nivel oQ2.5e. El modelo base pertenece a Mistral AI y esta disenado para tareas de image-text-to-text, es decir, entrada combinada de imagen y texto con generacion de texto, con soporte conversacional y una ventana de contexto de 32.768 tokens en la evaluacion publicada.

La relevancia de esta version radica en que comprime un modelo de 100.162B parametros logicos a 39,423 GiB de almacenamiento (3,381 bits por peso efectivos), preservando la cabeza de prediccion multi-token (MTP) y la torre de vision. Esto permite ejecutar un modelo de gran escala en hardware Apple Silicon con memoria unificada, manteniendo un rendimiento competitivo en LiveCodeBench v6 (72,6% de mediana en tres ejecuciones).

El modelo esta orientado a desarrolladores que necesitan desplegar modelos de razonamiento y codigo de gran tamano en entornos locales con restricciones de memoria, aprovechando la cuantizacion mixta por importancia para asignar mas bits a las capas criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision) con cabeza MTP; no disponible el detalle exacto del backbone |
| Parametros totales | 100.162B logicos (95.192B lenguaje, 1.670B vision, 3.300B cabeza MTP) |
| Parametros activos | 7B (segun la nomenclatura A7B; no disponible el desglose oficial de expertos) |
| Longitud de contexto | 32.768 tokens (usado como limite de salida en evaluacion); no disponible la longitud maxima de contexto de entrada |
| Tipos de cuantizacion | oQ2.5e (precision mixta por importancia): affine 2-bit grupo 64, affine 3-bit grupo 64, MXFP4 grupo 32, affine 8-bit grupo 64, BF16 y FP32 residual; media efectiva de 3,381 bits/peso |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" en Hugging Face) |
| Formato de pesos | MLX safetensors (Apple silicon) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo multimodal de arquitectura transformer con aproximadamente 100.162B parametros logicos, de los cuales 95.192B corresponden al modelo de lenguaje, 1.670B a la torre de vision y 3.300B a la cabeza de prediccion multi-token (MTP). La nomenclatura A7B indica que se activan aproximadamente 7B parametros por token, lo que sugiere una arquitectura de mezcla de expertos (MoE), aunque la model card no detalla el numero ni la configuracion exacta de expertos.

La cuantizacion oQ2.5e se realizo con oMLX v0.8.6rc2 en modo "enhanced", que emplea una matriz de importancia para decidir que pesos conservan mayor precision. Se uso el conjunto de calibracion integrado `oqe_code_multilingual` con 128 muestras de 512 tokens y una semilla por defecto. El grupo de cuantizacion es de 64 (32 en MXFP4) y la asignacion de bits por tensor esta registrada en `config.json`. La cuantizacion es determinista: reconstruir el nivel oQ2.7e-mtp con los mismos ajustes produjo pesos identicos bit a bit. La model card no aporta informacion sobre los datos de entrenamiento del modelo base, si hubo RLHF/DPO ni detalles del dataset original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo, evaluada en LiveCodeBench v6 con resultados medidos (72,6% de mediana).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) con torre de vision incluida.
- Modo de razonamiento extendido ("thinking on"), usado en la evaluacion publicada.
- Soporte de 50 idiomas, incluidos espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi, turco, vietnamita y muchos otros.
- Cabeza de prediccion multi-token (MTP) preservada, orientada a decodificacion especulativa o aceleracion de generacion.
- No hay informacion disponible sobre soporte de tool calling, function calling o capacidades de agentes en la informacion proporcionada.

## Casos de uso

- Generacion de codigo asistida en entornos locales: con un 72,6% en LiveCodeBench v6, el modelo puede resolver problemas de programacion competitiva y tareas de generacion de codigo en un Mac con memoria unificada, sin depender de la nube.
- Razonamiento en modo thinking para depuracion de codigo: el modo de razonamiento extendido permite analizar trazas de error y proponer correcciones en pipelines de desarrollo local.
- Analisis de imagenes con descripcion textual: al incluir torre de vision, puede procesar capturas de pantalla, diagramas o documentos escaneados y generar descripciones o extraer informacion en texto.
- Asistentes conversacionales multilingues: los 50 idiomas soportados permiten desplegar atencion al cliente o asistentes internos en castellano y otras lenguas europeas y asiaticas.
- Prototipado de aplicaciones de IA en Apple Silicon: al estar en formato MLX safetensors, se integra directamente en el ecosistema de Apple para experimentacion e investigacion local.
- Evaluacion de tecnicas de decodificacion especulativa: la preservacion de la cabeza MTP permite investigar y medir aceleraciones de generacion en entornos controlados.
- Procesamiento de documentacion tecnica multilingue: con 32.768 tokens de salida y contexto amplio, puede resumir o traducir documentacion extensa en varios idiomas.

## Benchmarks y rendimiento

Los datos publicados corresponden a una evaluacion local propia con LiveCodeBench v6 (175 problemas), puntuados ejecutando cada programa contra pruebas publicas y ocultas. No es una entrada oficial de leaderboard.

| Nivel | Tamano | LiveCodeBench v6 | Cortes por limite | Minutos/ejecucion | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|---|
| oQ2e-mtp | 38,7 GB | 69,1% | 46 de 175 | 184 | 45,0 GB | 2.603.539 |
| oQ2.5e-mtp (este repo) | 42,4 GB | 72,6% | 35 de 175 | 162 | 48,0 GB | 2.278.574 |
| oQ2.7e-mtp | 44,0 GB | 72,0% | 35 de 175 | 159 | 49,4 GB | 2.209.259 |
| oQ3e-mtp | 50,0 GB | 73,7% | 35 de 175 | 152 | 55,2 GB | 2.222.377 |
| oQ3.5e-mtp | 52,4 GB | 72,6% | 39 de 175 | 151 | 55,1 GB | 2.265.703 |
| oQ4e-mtp | 58,5 GB | 73,7% | 35 de 175 | 152 | 60,5 GB | 2.121.184 |

Las tres ejecuciones de este repo obtuvieron 73,1%, 72,6% y 72,6%. La model card advierte que diferencias de pocos puntos entre niveles estan dentro de la variacion entre builds (reconstruir oQ2.7e-mtp con otras semillas dio 76,0%, 73,1%, 76,0% y 76,6% frente al 72,0% del build por defecto); solo oQ2e-mtp es claramente inferior. No se han publicado resultados de MMLU, GSM8K ni HumanEval en la informacion disponible.

Metricas de velocidad en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, prompt de 8K y generacion de 1.024 tokens:

| Prompt | Solicitudes paralelas | Prefill (tok/s) | Salida (tok/s) | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.440 | 104 | 9,9 s | 47,7 GB |
| 8K | 2 | 4.040 | 118 | 17,4 s | 48,8 GB |
| 8K | 4 | 4.035 | 171 | 23,9 s | 53,4 GB |
| 8K | 8 | ~3.900 (dato truncado en la fuente) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 42,4 GB en disco y entre 47,7 GB y 53,4 GB de memoria pico en inferencia segun la model card.
- Hardware de referencia: Mac Studio con M5 Ultra y 256 GB de memoria unificada.
- Formato MLX safetensors, disenado para Apple silicon; no hay informacion sobre ejecucion en GPUs NVIDIA o AMD.
- Opciones de despliegue mencionadas: oMLX v0.8.6rc2 como servidor. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento observado: prefill de 3.900-4.440 tok/s con prompt de 8K, salida de 104-171 tok/s segun paralelismo, con 47,7-53,4 GB de pico de memoria.
- No cabe en GPUs de consumo convencionales de 24 GB; requiere equipos Apple con memoria unificada de al menos 64 GB (48 GB de pico observado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oQ2.5e-mtp (este repo) | 100,162B logicos, ~7B activos | 32.768 tokens (salida evaluada) | LiveCodeBench v6: 72,6% | Mistral 5 Ecosystem Open-Weight License | MLX safetensors, 42,4 GB |
| oQ2e-mtp | 100,162B logicos | igual | LiveCodeBench v6: 69,1% | igual | MLX safetensors, 38,7 GB |
| oQ3e-mtp | 100,162B logicos | igual | LiveCodeBench v6: 73,7% | igual | MLX safetensors, 50,0 GB |
| oQ4e-mtp | 100,162B logicos | igual | LiveCodeBench v6: 73,7% | igual | MLX safetensors, 58,5 GB |

No hay informacion disponible sobre comparativas con modelos de otros autores o familias.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits en la mayoria de pesos introduce perdida de precision frente al modelo base sin cuantizar; el propio autor senala variacion entre builds de hasta varios puntos en LiveCodeBench v6 segun las semillas de calibracion.
- La evaluacion es local con un harness independiente, no una entrada oficial de leaderboard; los resultados no son directamente comparables con puntuaciones publicadas de terceros.
- El modelo esta empaquetado en formato MLX safetensors para Apple silicon; su uso en GPUs NVIDIA u otros entornos puede requerir conversion y no esta documentado.
- La licencia Mistral 5 Ecosystem Open-Weight License ("other") impone restricciones que deben revisarse en LICENSE.md antes de uso comercial; no se detallan en la informacion disponible los terminos concretos.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento en dominios fuera de codigo y multimodalidad.
- La cabeza MTP preservada incrementa el tamano del checkpoint (3.300B parametros adicionales); si no se usa para decodificacion especulativa, representa un coste de memoria adicional.
- La model card no documenta soporte de tool calling ni capacidades de agentes, por lo que no deben asumirse en produccion sin verificacion previa.
- El benchmark de velocidad se midio con una configuracion concreta (M5 Ultra, 256 GB, oMLX v0.8.6rc2); el rendimiento en otros equipos Apple puede ser inferior.

## Enlaces

- Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Hermano oQ2e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Hermano oQ2.7e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
- Hermano oQ3e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Hermano oQ3.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Hermano oQ4e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Licencia: LICENSE.md en el repositorio del modelo
