# Trecto/Swift-Qwen4-35B-A3B-BCQ

## Resumen

Swift-Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino orientado a eficiencia de razonamiento sobre Qwen4-35B-A3B. El pack lo publica el usuario Trecto y no modifica los pesos en términos de conocimiento: solo cambia el formato de los pesos para que puedan ejecutarse de forma nativa en la GPU integrada AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). El modelo base es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, según la nomenclatura del nombre.

La relevancia de esta ficha es doble. Por un lado, documenta una receta de cuantización muy agresiva: 11,98 GiB de pesos residentes en GPU (expertos enrutados a 2,670 bpw, tronco de 1,49 GiB, cabeza bucketed de 0,48 GiB) más 10,13 GiB de tabla PLE n-gram en mmap de host y una cabeza MTP opcional de 259,7 MiB. Por otro, muestra que la pérdida de calidad frente al profesor BF16 es muy contenida: KL de 0,0576 y top-1 del 93,16 % sobre 47.398 tokens de asistente en el conjunto eval6.

El modelo solo se ejecuta en el runtime PreonStar (p36), commit 4882b3d o superior (tag bcq-v3.0). No es un GGUF y no es compatible con llama.cpp, Ollama, vLLM ni TGI. Está pensado para un hardware muy concreto y para usuarios que ya trabajan con el ecosistema BCQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, hyper-connections y cabeza MTP (según tensor diff del pack) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 65.536 tokens (ejemplo de arranque en `p36-server -c 65536`) |
| Tipos de cuantizacion | BCQ: expertos enrutados 2,670 bpw con escalas de grupo u8 y super-escalas f16 por fila; tronco q8r/q6r; cabeza `lm_head` con filas calientes q8r y frías nf4b; tabla PLE n-gram q4; MTP cuantizado |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BCQ, layout `xcoal`) + `ple_ngram.bin` binario + `bcq.json` como manifiesto |
| Tamano del repo | 24,9 GB |
| Runtime requerido | PreonStar (`p36`) commit `4882b3d` o superior |
| Hardware objetivo | AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada) |
| Pesos residentes en GPU | 11,98 GiB |
| Tabla PLE n-gram | 10,13 GiB en mmap de host (q4) |
| Cabeza MTP opcional | 259,7 MiB |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B (revision `b4be5d49`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con proyecciones GatedDeltaNet, hyper-connections y una cabeza MTP (multi-token prediction) para decodificación especulativa. El tensor diff frente a Qwen4-35B-A3B muestra que los shards 1-10 son idénticos al modelo original, mientras que los shards 11-33 difieren: expertos enrutados, routers, expertos compartidos, atención, proyecciones GatedDeltaNet y cabeza MTP fueron modificados por el ajuste fino de UkisAI. `lm_head`, `embed_tokens` y las tablas PLE n-gram permanecen idénticas, lo que explica que `ple_ngram.bin` se comparta con el pack base.

Esta ficha no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO): esa información corresponde a la model card de ukisai/Swift-Qwen4-35B-A3B y no se incluye aquí. Lo que sí se documenta es el proceso de cuantización: referencias de profesor BF16 de Swift (eval6 top-4096, cal4a top-64, multilingüe top-256), estadísticas P1 sobre el corpus cal4a, asignación P3 (2,67 bpw, escalas u8, λ 0,60, α 0,70), GPTQ en P4, empaquetado en P6, empaquetado MTP y cabeza bucketed mediante `bcq_pack_head_bucket.py`. La cabeza bucketed mantiene 73.005 filas calientes en q8r (28.716 filas que concentran el 99,5 % de la masa de eval6, más las necesarias para el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas); el resto de filas va a nf4b con un error de fila fría de 0,093.

## Capacidades

- Generación de texto multilingüe en en, zh, pt, es, ja, ko, ru y ar, con soporte declarado de "multilingual".
- Razonamiento y matemáticas: el conjunto de evaluación eval6 incluye dominios de math con PPL BF16 de 1,819 y KL de 0,0562, lo que indica que la cuantización preserva el comportamiento en este dominio.
- Generación de código y tareas agénticas: dominio agentic_code evaluado con 10.013 tokens, PPL 2,340, KL 0,0470, top-1 93,00 %.
- Uso de herramientas (tool calling): dominio tools evaluado con 5.389 tokens, PPL 1,426, KL 0,0274, top-1 97,11 %.
- Conversación multi-turno: dominio chat con 17.080 tokens, PPL 2,992, KL 0,0747, top-1 90,20 %.
- Decodificación especulativa mediante cabeza MTP opcional, activable con `--mtp-draft 5 --mtp-margin 1.0`.
- Modo de razonamiento eficiente: según la model card del base, Swift emite menos tokens de pensamiento que el modelo original (etiquetas think), lo que puede reducir el tiempo hasta la respuesta.
- No se documentan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Despliegue en hardware AMD BC-250: el pack está diseñado específicamente para esta GPU integrada, con 11,98 GiB de pesos residentes y 10,13 GiB de tabla PLE en mmap de host, lo que permite ejecutar un MoE de 35B en 15,34 GiB de memoria unificada. Es el caso de uso principal y el único soportado oficialmente.
- Asistente de código en local: el dominio agentic_code conserva top-1 del 93,00 % frente al profesor BF16, por lo que puede integrarse en flujos de autocompletado y generación de parches sobre una estación de trabajo con BC-250.
- Automatización de tool calling: con top-1 del 97,11 % en el dominio tools, es adecuado para pipelines que invocan funciones externas (APIs, consultas a bases de datos) en entornos con requisitos de privacidad que impiden usar la nube.
- Razonamiento matemático asistido: el dominio math mantiene KL de 0,0562 y top-1 del 95,22 %, útil para tutores o verificadores de cálculos en local.
- Atención al cliente multilingüe: soporta ocho idiomas declarados y contexto de hasta 65.536 tokens, lo que permite conversaciones multi-turno con historial largo en entornos con hardware BC-250.
- Evaluación de recetas de cuantización: investigadores que trabajan con BCQ pueden usar este pack como referencia de calidad (KL 0,0576, top-1 93,16 %) para comparar sus propias recetas sobre el mismo modelo base.
- Decodificación especulativa de alto throughput: con MTP activado alcanza 153,2–155,0 t/s en decodificación, adecuado para servir respuestas interactivas en un único nodo BC-250.

## Benchmarks y rendimiento

Calidad medida con el evaluador Torch `bcq_eval6.py` (sin cuantización de KV en runtime) sobre el pack antes de aplicar la cabeza bucketed, comparando contra el profesor BF16 de Swift:

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,419 | 1,426 | 0,0274 | 97,11 % | 99,94 % |
| agentic_code | 10.013 | 2,340 | 2,341 | 0,0470 | 93,00 % | 99,71 % |
| math | 14.916 | 1,819 | 1,803 | 0,0562 | 95,22 % | 99,91 % |
| chat | 17.080 | 2,992 | 3,022 | 0,0747 | 90,20 % | 99,79 % |
| Todos los tokens de asistente | 47.398 | 2,232 | 2,234 | 0,0576 | 93,16 % | 99,83 % |

Comparación de la receta:

| Modelo | KL (todos los tokens de asistente) | Top-1 |
|---|---:|---:|
| Swift BCQ | 0,0576 | 93,16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta, profesor propio) | 0,0671 | 92,79 % |

Verificación con GPTQ: 0,1440 KLD y 87,4 % top-1 (base: 0,1525 y 87,6 %). La model card indica que esta ejecución de eval6 no se repitió en el runtime p36 y que la cabeza bucketed no se re-puntuó en eval6; la cabeza se valida con el conjunto multilingüe y con la comprobación de filas calientes bit-idénticas.

Cabeza bucketed, KL frente al mismo pack con cabeza completa:

| Conjunto | KL | Acuerdo top-1 |
|---|---:|---:|
| Todos los 6 | 0,0021 | 99,13 % |

Desglose por idioma: pt 0,0015; es 0,0010; zh 0,0037; ja 0,0018; ru 0,0015; ar 0,0018; ko 0,0034.

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `de9ae39`, 2026-12-12, 3 repeticiones intercaladas):

| Decodificación | Qwen4-35B-A3B-BCQ v3.0 | Swift BCQ |
|---|---:|---:|
| MTP off | 96,8–97,6 t/s | 97,1–97,3 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 163,3–164,0 t/s | 153,2–155,0 t/s |

MTP añade aproximadamente un 59 % sobre la decodificación plana en Swift BCQ, algo menos que en el pack base porque el cuerpo ajustado selecciona los tokens de la cabeza draft con algo menos de frecuencia.

## Requisitos de hardware

- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). No se documenta soporte para otras GPU.
- VRAM residente: 11,98 GiB de pesos en GPU (expertos enrutados 2,670 bpw, tronco 1,49 GiB, cabeza bucketed 0,48 GiB).
- Memoria de host: 10,13 GiB para la tabla PLE n-gram q4 en mmap, más el espacio necesario para el proceso y el sistema operativo.
- Cabeza MTP opcional: 259,7 MiB adicionales.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) porque el formato BCQ solo lo ejecuta PreonStar sobre BC-250.
- Despliegue: exclusivamente mediante `p36-server` de PreonStar, commit `4882b3d` o superior. Ejemplo: `./PreonStar/p36-server -m Swift-Qwen4-35B-A3B-BCQ -c 65536 --host 0.0.0.0 --port 8080`.
- Decodificación especulativa: añadir `--mtp-draft 5 --mtp-margin 1.0`.
- Throughput medido: 97,1–97,3 t/s sin MTP y 153,2–155,0 t/s con MTP, en contexto 2K y 128 tokens generados.
- No compatible con vLLM, llama.cpp, Ollama, TGI ni ningún runtime que no sea PreonStar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL vs profesor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-BCQ (este) | 35B totales / 3B activos | 65.536 | 0,0576 KL, 93,16 % top-1 | Apache-2.0 | Solo runtime PreonStar, hardware BC-250 |
| Qwen4-35B-A3B-BCQ v3.0 (Trecto) | 35B totales / 3B activos | 65.536 | 0,0671 KL, 92,79 % top-1 | Apache-2.0 | Solo runtime PreonStar, hardware BC-250 |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 65.536 | Profesor de referencia | Apache-2.0 | Pesos BF16, requiere hardware con más memoria |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada para comparar con alternativas de otros formatos.

## Limitaciones y advertencias

- El modelo solo se ejecuta en PreonStar (p36) commit `4882b3d` o superior. Versiones anteriores rechazan la cabeza bucketed al cargar; según la model card, nunca la ejecutan de forma incorrecta, pero el modelo no arranca.
- No es un GGUF: no funciona con llama.cpp, Ollama, vLLM, TGI ni ningún runtime estándar. La portabilidad es nula fuera del ecosistema BCQ.
- El hardware objetivo es una única GPU integrada AMD BC-250; no se documenta funcionamiento en otras GPU.
- La evaluación eval6 se realizó con el evaluador Torch antes de aplicar la cabeza bucketed y no se repitió en el runtime p36. La cabeza bucketed no se re-puntuó en eval6; su validación se limita al conjunto multilingüe (KL 0,0021, acuerdo top-1 99,13 %) y a la comprobación de filas calientes bit-idénticas.
- La cuantización introduce un sesgo de cuantización medible (KL 0,0576 en tokens de asistente), mayor en el dominio chat (0,0747) que en tools (0,0274).
- El rendimiento con MTP es algo inferior al del pack base (153,2–155,0 t/s frente a 163,3–164,0 t/s), atribuido a que el cuerpo ajustado selecciona los tokens de la cabeza draft con menos frecuencia.
- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas específicas más allá de los idiomas declarados.
- Licencia Apache-2.0, la misma que el modelo base, sin restricciones adicionales documentadas para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-12; se trata de un artefacto reciente y poco validado por la comunidad.
- El tamaño del repo es de 24,9 GB, lo que exige espacio en disco suficiente para la descarga completa (aunque `ple_ngram.bin` puede excluirse si ya se dispone del pack base).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Pack BCQ del modelo original: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Herramienta de cuantización bcq-quant: https://github.com/Trecto34/bcq-quant
