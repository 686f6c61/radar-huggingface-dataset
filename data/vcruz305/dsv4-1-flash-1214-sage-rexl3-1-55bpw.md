# vcruz305/DSV4.1-Flash-1214-SAGE-REXL3-1.55bpw

## Resumen

DSV4.1-Flash-1214-SAGE-REXL3-1.55bpw es un empaquetado cuantizado del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario vcruz305. Se trata de una cuantización mixta de precisión (SAGE) en formato EXL3/REXL3 (trellis) pensada para cargarse con ExLlamaV3, con un perfil de 1,55 bits por peso (bpw). El modelo base es un MoE de DeepSeek con 256.622.402.002 parámetros totales, 40 capas, 384 expertos enrutados más 1 compartido, top-6 y una longitud de contexto máxima de 1.048.576 tokens.

La relevancia de este pack radica en que reduce el footprint residente en GPU a unos 108,5 GiB en modo texto y 109,4 GiB en modo VLM, permitiendo ejecutar el modelo completo en un único dispositivo de memoria unificada de clase 128 GB (por ejemplo, una DGX Spark con 119,55 GiB libres) manteniendo una ventana de 262.144 tokens con caché KV en `q4`. Según el autor, el pack conserva un 93,19 % de acuerdo Top-1 y un KLD medio de 0,0573 frente a la release oficial mixta FP8/FP4 de DeepSeek.

El pipeline declarado es image-text-to-text, por lo que el pack incluye torre de visión y aligner opcionales. La licencia del pack es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41), 40 capas, 384 expertos enrutados + 1 compartido, top-6 |
| Parametros totales | 256.622.402.002 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (máximo del modelo base); 262.144 tokens validados en el pack con caché KV `q4` |
| Tipos de cuantizacion | EXL3/REXL3 trellis, perfil SAGE mixed-K de 1,55 bpw; tablas Engram n-gram en FP8 nativo sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3/REXL3), 17 shards (`model-00001-of-00017.safetensors` a `model-00017-of-00017.safetensors`) con `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek denominado MIT CED MoE, con 40 capas, 384 expertos enrutados más un experto compartido y enrutamiento top-6. La arquitectura emplea MLA (Multi-head Latent Attention) con un latente de 512 dimensiones, lo que explica el bajo coste de la caché KV: 22.688 bytes por token en `q4` (21.872 B para las 40 capas del tronco más 816 B para 3 capas draft). El latente MLA se empaqueta a 272 B por capa-token, las entradas comprimidas pooled a 368 B por entrada (184 B por token a ratio 2) y las claves del indexer a 80 B. En `fp16` el mismo token cuesta 74.752 B, motivo por el que la ventana de 262K exige `q4`.

El pack aplica una cuantización mixta de precisión propietaria llamada SAGE, no publicada, en la que cada tensor EXL3 lleva su valor `K` autodescrito en el trellis y los kernels lo leen al cargar. Las tablas Engram n-gram de las capas 1 y 14 se distribuyen sin cuantizar en FP8 nativo en los dos últimos shards y se leen de almacenamiento bajo demanda, por lo que no forman parte del footprint residente en GPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) según la nomenclatura de la model card.
- Generación de código y parches de software (categoría SWE Patch evaluada en el pack).
- Razonamiento matemático y científico (categorías Math y GPQA/STEM evaluadas).
- Capacidades de visión: pipeline image-text-to-text con torre de visión y aligner opcionales.
- Soporte multilingüe (categoría Multilingual evaluada, con 88,47 % de acuerdo Top-1 frente a la release oficial).
- Cumplimiento de instrucciones (categoría IFEval evaluada).
- Ciberseguridad (categoría Cyber evaluada).
- Contexto largo de hasta 1.048.576 tokens en el modelo base; 262.144 tokens validados en el pack con caché KV `q4`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1.048.576 tokens (262.144 validados en el pack con `q4`), manteniendo el historial completo sin truncar.
- Generación de código en producción: la categoría Code del pack muestra un 96,50 % de acuerdo Top-1 frente a la release oficial, lo que lo hace adecuado para asistentes de código y generación de parches (SWE Patch, 94,95 % de acuerdo Top-1).
- Análisis de documentos extensos: con 262K tokens de contexto y caché KV `q4` cabiendo en un único dispositivo de 128 GB, se pueden procesar informes, contratos o bases de código completas en una sola pasada.
- Razonamiento matemático y científico: las categorías Math (95,61 % Top-1) y GPQA/STEM (99,48 % Top-1) indican que el pack preserva bien el rendimiento en tareas de razonamiento técnico.
- Asistente multimodal: al incluir torre de visión y aligner, el pack puede usarse para tareas image-text-to-text como descripción de imágenes, extracción de información de capturas o análisis de diagramas.
- Despliegue en hardware de memoria unificada: pensado para dispositivos de clase 128 GB como DGX Spark, donde el pack cabe con 4,59 GiB libres en modo VLM a 262K, lo que permite ejecutar el modelo completo en local sin infraestructura de datacenter.
- Evaluación de ciberseguridad: la categoría Cyber (86,08 % Top-1) sugiere uso en análisis de vulnerabilidades y revisión de código con fines defensivos.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente a la release oficial mixta FP8/FP4 de DeepSeek, no benchmarks de tareas estándar. Se midieron con KL por token en `float64` sobre secuencias held-out de una suite de 11 dominios (44.230 tokens de turno de asistente, de los cuales 34.429 son tokens de respuesta final).

| Categoría | KL medio vs FP8/FP4 oficial | KL p50 | Acuerdo Top-1 | Top-1 solo respuesta | Solapamiento Top-5 | Tokens (asistente / respuesta) |
|---|---|---|---|---|---|---|
| GPQA / STEM | 0,0105 | 0,000049 | 99,48 % | 99,48 % | 80,41 % | 194 / 194 |
| Code | 0,0230 | 0,001306 | 96,50 % | 96,50 % | 88,92 % | 3.460 / 3.460 |
| Reasoning | 0,0109 | 0,002622 | 96,22 % | 96,72 % | 93,10 % | 11.745 / 2.285 |
| Math | 0,0204 | 0,000639 | 95,61 % | 95,61 % | 88,05 % | 1.436 / 1.436 |
| SWE Patch | 0,0752 | 0,000368 | 94,95 % | 94,95 % | 79,81 % | 7.532 / 7.532 |
| General | 0,0511 | 0,007502 | 92,82 % | 92,35 % | 87,30 % | 4.707 / 4.366 |
| MMLU-Pro | 0,1275 | 0,000842 | 92,27 % | 92,27 % | 80,94 % | 233 / 233 |
| IFEval | 0,0962 | 0,007507 | 90,66 % | 90,66 % | 84,07 % | 7.356 / 7.356 |
| Multilingual | 0,1100 | 0,020711 | 88,47 % | 88,47 % | 80,11 % | 3.494 / 3.494 |
| Prose / Narrative | 0,0924 | 0,052974 | 86,36 % | 86,36 % | 84,89 % | 3.247 / 3.247 |
| Cyber | 0,0813 | 0,037381 | 86,08 % | 86,08 % | 85,62 % | 826 / 826 |

Global: 93,19 % de acuerdo Top-1, KLD medio 0,0573 y solapamiento Top-5 del 86,34 %. No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 108,52 GiB de pesos en modo texto y 109,42 GiB en modo VLM (torre de visión y aligner incluidos), ambos residentes en GPU.
- Caché KV: 5,54 GiB a 262.144 tokens en `q4` (con 3 capas draft), 2,77 GiB a 128K; en `fp16` a 262K serían 18,25 GiB, lo que no cabe en un dispositivo de 119,55 GiB libres.
- Footprint total residente: 114,06 GiB en texto a 262K (+5,49 GiB libres sobre 119,55 GiB) y 114,96 GiB en VLM a 262K (+4,59 GiB libres).
- GPU recomendadas: dispositivo de memoria unificada de clase 128 GB, como una DGX Spark (128 GB nominales, 119,55 GiB libres). No cabe en GPUs consumer de 24 GB ni en configuraciones de 80 GB.
- El motor reserva 5 GiB adicionales para activaciones; en texto a 262K se cumple, en VLM a 262K queda 0,41 GiB por debajo.
- Opciones de despliegue: ExLlamaV3 (librería declarada, formato EXL3/REXL3). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Muestreo recomendado por el upstream: `temperature=1.0`, `top_p=1.0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSV4.1-Flash-1214-SAGE-REXL3-1.55bpw (este pack) | 256.622.402.002 | 1.048.576 (262.144 validados en pack) | EXL3/REXL3 1,55 bpw SAGE | MIT | Hugging Face, 0 descargas, 0 likes |
| DeepSeek-V4.1-Flash-1214 (release oficial mixta FP8/FP4) | 256.622.402.002 | 1.048.576 | FP8/FP4 mixto nativo | MIT | Hugging Face (upstream) |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificable en la información proporcionada es la release oficial de DeepSeek, de la que este pack es una cuantización. No se dispone de datos de otros modelos de la misma categoría para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La cuantización a 1,55 bpw introduce degradación medible: el acuerdo Top-1 global es del 93,19 % frente a la release oficial, con categorías como Cyber (86,08 %) y Prose/Narrative (86,36 %) por debajo del 90 %.
- El método SAGE no está publicado, por lo que la reproducibilidad de la cuantización no está garantizada.
- El pack está diseñado específicamente para un dispositivo de 128 GB de memoria unificada; en GPUs de menor capacidad no es desplegable sin reducir contexto o recurrir a offloading no documentado.
- La ventana de 262K exige caché KV en `q4`; en `fp16` no cabe en el dispositivo objetivo.
- Las tablas Engram n-gram en FP8 nativo se leen de almacenamiento bajo demanda, lo que puede introducir latencia adicional no cuantificada.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni idiomas soportados del modelo base en la información proporcionada.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones de la release oficial de DeepSeek para el modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria.
- El pipeline declarado es image-text-to-text, pero no se detallan las capacidades de visión más allá de la existencia de torre de visión y aligner.

## Enlaces

- Hugging Face del pack: https://huggingface.co/vcruz305/DSV4.1-Flash-1214-SAGE-REXL3-1.55bpw
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Perfil del autor: https://huggingface.co/vcruz305
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
