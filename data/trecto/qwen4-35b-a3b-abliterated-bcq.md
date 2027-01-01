# Trecto/Qwen4-35B-A3B-abliterated-BCQ

## Resumen
Qwen4-35B-A3B-abliterated-BCQ es una cuantizacion en formato BCQ (`short-v3`) del modelo abliterado orcarouter/Qwen4-35B-A3B-abliterated, publicada por Trecto. Se trata de un modelo Mixture-of-Experts de 35.000 millones de parametros con aproximadamente 3.000 millones activos por token, derivado de la familia Qwen4 y ajustado para eliminar mecanismos de rechazo (abliteracion), por lo que responde con menor censura que el modelo original.

La relevancia de esta publicacion es tecnica: no es un GGUF convencional, sino un contenedor nativo BCQ que solo se ejecuta en el motor PreonStar (`p36`) sobre GPU AMD BC-250 de 16 GB bajo Vulkan. El modelo mantiene un estado residente en GPU de unos 12,23 GiB y soporta contexto de hasta 192.000 tokens mediante atencion dispersa QSA, con velocidades de decodificacion en torno a 100 tokens por segundo en ese hardware.

Incluye pipeline `image-text-to-text` con un proyector de vision opcional descargable por separado, y tablas de embedding y PLE alojadas en host-mmap (fuera de VRAM). Los pesos se publican bajo licencia Apache 2.0 y en idiomas ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion lineal GatedDeltaNet, atencion dispersa QSA, hyper-connections, indexer y PLE (n-gram hash table) |
| Parametros totales | 35B (32,21B en expertos enrutados: 40 capas x 256 expertos) |
| Parametros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | Hasta 192K en BC-250 de 16 GB (QSA sparse attention); 64K configurados en el ejemplo de arranque |
| Tipos de cuantizacion | BCQ (`short-v3`) con codecs XCOAL: `pv2` (2,125 bpw), `pv25` (2,625 bpw), `nf4b` (4,125 bpw), `q8r` (8,125 bpw), `q6r` (6,125 bpw); media de 2,670 bpw en expertos enrutados |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (`short-v3`), safetensors por componentes (`trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, `experts/experts_00..39.safetensors`) y `ple/ple_ngram.bin` (Q4) |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura Mixture-of-Experts con 40 capas y 256 expertos por capa, con enrutado disperso y un experto compartido. Combina atencion lineal GatedDeltaNet con atencion dispersa QSA y un indexer dedicado, ademas de hyper-connections para las conexiones residuales y una tabla PLE (n-gram hash) de 160.003.584 filas que se aloja en host-mmap y no ocupa VRAM. Los pesos del trunk se mantienen en alta precision (`q8r`/`q6r`, f16/f32/bf16 en normas y parametros sensibles) mientras los expertos se cuantizan agresivamente.

La cuantizacion no es uniforme: aplica asignacion de bits ponderada por sensibilidad mediante Hessian (GPTQ secuencial con amortiguacion adaptativa por experto y refinado de escalas con 3 iteraciones de minimos cuadrados), codebooks vectoriales globales 2-D (`cb_gu`, `cb_dn`), rotaciones de signo WHT-32 Hadamard por capa y FlashHead para el `lm_head` (512 x 485 clusters esfericos de k-means, paridad bit-exacta en 248.320 filas). Se incluye una capa opcional de Multi-Token Prediction (`mtp.safetensors`, 259,7 MiB) para decodificacion especulativa.

Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada; el modelo deriva de un fine-tune abliterado (reduccion de rechazos) de la familia Qwen4. No se especifica composicion del dataset ni uso de RLHF/DPO en la informacion disponible.

## Capacidades
- Generacion de texto conversacional multilingue en ingles y chino.
- Razonamiento, documentacion y generacion de codigo (verificado en evaluaciones KLD por dominio: razonamiento 94,3% de acuerdo top-1, codigo 93,4%, docs 90,5%).
- Procesamiento de imagenes (pipeline `image-text-to-text`) mediante proyector de vision opcional `mmproj-Qwen4-35B-A3B` en `q6r` (338 MiB) o `q8r` (444 MiB).
- Contexto largo de hasta 192K tokens en hardware BC-250 mediante atencion dispersa QSA.
- Decodificacion especulativa con Multi-Token Prediction (MTP d5/m1) para mayor velocidad.
- Modo de respuesta sin censura (abliterated): rechazos reducidos frente al modelo original.

## Casos de uso
- Inferencia sobre GPU AMD BC-250 de 16 GB: el formato BCQ esta disenado para este hardware, con 12,23 GiB residentes y 107,8 t/s en rafagas de 48 tokens, lo que permite ejecutar un modelo de 35B en una GPU de gama economica.
- Contexto largo en analisis documental: con hasta 192K tokens y atencion QSA, es adecuado para resumir o consultar documentos extensos manteniendo calidad (Docs KLD 0,065, top-1 90,5%).
- Generacion de codigo asistida: el dominio de codigo muestra 93,4% de acuerdo top-1, y la ventana larga permite incluir varios ficheros de contexto.
- Tareas multilingues ingles-chino: evaluaciones de dominio multilingue con 79,9% de acuerdo top-1; util para traduccion y asistentes bilingues.
- Asistente de vision en local: con el proyector `q6r` (338 MiB) se pueden describir y analizar imagenes sin salir del equipo, a aproximadamente el doble de velocidad de codificacion que el equivalente GGUF de 586 MiB.
- Investigacion sobre modelos abliterated: permite estudiar el comportamiento de un modelo sin rechazos en entornos controlados, medir sesgos y riesgo de alucinacion, y comparar con el modelo base.
- Despliegue de servidor local via `p36-server` con Vulkan: el ejemplo de arranque expone un endpoint HTTP en `127.0.0.1:8080` con 64K de contexto, util para prototipos de aplicaciones conversacionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion es de calidad de cuantizacion frente al profesor FP32:

| Metrica | Valor |
|---|---:|
| KLD (eval all-32, `ref_top64`, profesor FP32) | 0,2025 (p99 3,324, acuerdo top-1 86,9%) |
| KLD (eval no-chat) | 0,1159 (acuerdo top-1 89,2%) |
| KLD / top-1 razonamiento | 0,055 / 94,3% |
| KLD / top-1 docs | 0,065 / 90,5% |
| KLD / top-1 codigo | 0,072 / 93,4% |
| KLD / top-1 wiki | 0,191 / 86,1% |
| KLD / top-1 multilingue | 0,208 / 79,9% |
| Verificacion `verify-pack` (40 capas) | PASS (max_abs_diff 4,77e-7 en 642 tensores trunk; 3,58e-7 en 560 matrices de expertos) |
| FlashHead `lm_head` | PASS, paridad bit-exacta (0 diferencias en 248.320 filas) |
| Decodificacion BC-250 | 93-103 t/s simple; 135-143 t/s con MTP d5/m1; 107,8 t/s rafaga fria 48 tok; 71,5 t/s a 123K QSA |

## Requisitos de hardware
- **VRAM residente:** 11,978 GiB de pesos en GPU (trunk 1,485 GiB + expertos 10,013 GiB + `lm_head` 0,481 GiB); 12,23 GiB residiendo el proceso completo con MTP (259,7 MiB adicionales en `mtp.safetensors`).
- **Memoria host adicional:** `embed_tokens` 970 MiB (BF16) + `ple/ple_ngram.bin` 10,13 GiB (Q4), ambos en host-mmap y fuera de VRAM.
- **GPU objetivo:** AMD BC-250 de 16 GB (Vulkan). No se indica compatibilidad con NVIDIA/AMD consumer ni con RTX 4090, A100 o H100.
- **Motor de ejecucion:** PreonStar (`p36-server`) con soporte BCQ (`feat/bcq` P9+ o `main`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- **Vision:** proyector `q6r` 338 MiB (recomendado) o `q8r` 444 MiB, descargable del directorio `vision/`.
- **Contexto:** hasta 192K tokens en BC-250 de 16 GB; 64K en el ejemplo (`-c 65536`).
- **Latencia/throughput:** 93-103 t/s en decodificacion simple en BC-250; 135-143 t/s con decodificacion especulativa MTP; 71,5 t/s a 123K tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato cuantizacion | Motor | Licencia | Estado |
|---|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-abliterated-BCQ | 35B (3B activos) | Hasta 192K en BC-250 | BCQ `short-v3` (2,670 bpw en expertos) | PreonStar | Apache 2.0 | Publicado (169 descargas) |
| Trecto/Qwen4-35B-A3B-BCQ | 35B (3B activos) | No disponible en la ficha | BCQ `short-v3` | PreonStar | No indicado | Mismo layout y codecs que la version abliterada |
| orcarouter/Qwen4-35B-A3B-abliterated (base) | 35B (3B activos) | No disponible | Pesos sin cuantizacion BCQ (no indicado) | No especificado | No indicado | Modelo base |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | No disponible | No indicado | No indicado | No indicado | Modelo original |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo abliterated (uncensored): presenta rechazos reducidos y puede generar contenido inapropiado. No debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion: no se dispone de evaluaciones de veracidad; el modelo es de generacion libre sin datos de calibracion de confianza.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Contexto reducido a 64K en el ejemplo de arranque; los 192K requieren la configuracion completa de QSA en BC-250 y degradan throughput (71,5 t/s a 123K).
- Licencia Apache 2.0, pero el modelo hereda las condiciones del modelo base Qwen4 y del fine-tune abliterated; conviene revisar las licencias originales antes de uso comercial.
- Dependencia estricta de PreonStar (`p36`): no funciona en los ecosistemas habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue a infraestructura con Vulkan y BC-250.
- Requiere 10,13 GiB de memoria host para la tabla PLE `ple_ngram.bin` en mmap; sin ese binario el modelo no arranca correctamente.
- La capa MTP de decodificacion especulativa es opcional pero necesaria para las velocidades mas altas; su ausencia reduce el throughput a la mitad aproximadamente.
- No se publican datos de sesgos demograficos ni evaluaciones de seguridad no relacionadas con la abliteracion.

## Enlaces
- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-abliterated-BCQ
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Version no abliterated BCQ: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Motor PreonStar (`p36`): https://github.com/Trecto34/PreonStar
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
