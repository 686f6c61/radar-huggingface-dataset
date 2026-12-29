# sonivalabs/Qwen3.8-Flash-Next-W3W4-RDNA4

## Resumen
Qwen3.8-Flash-Next-W3W4-RDNA4 es una cuantizacion del modelo base Qwen/Qwen3.8-Flash-Next realizada por Soniva Labs, orientada a inferencia en GPU AMD RDNA4 (gfx1201) mediante su motor propio soniva-infer sobre ROCm 7.2.4. El checkpoint original en BF16 se ha reempaquetado a un esquema mixto W3G32 (expertos enrutados a 3 bits, grupo 32) y W4G32 (drafter MTP a 4 bits), con proyecciones densas en FP8 E4M3 y el embedding PLE de 3-gramas en FP8.

Arquitectura qwen4_exp de 48 capas: 36 Gated DeltaNet y 12 de atencion completa con intervalo 4, hidden 2560, 24 cabezas Q y 2 KV de 256 dimensiones, un indexador QSA y un MoE con 512 expertos enrutados top-10 mas un experto compartido. Suma 123,96 mil millones de parametros totales con ~5,52 mil millones activos por token, lo que lo sitúa en la categoria de modelos MoE de gran escala pensados para ejecutarse en consumos de memoria y computo reducidos frente a un denso equivalente.

Su interes para desarrolladores es doble: permite servir a 96K de contexto en TP2 y hasta 262K en TP4 sobre cuatro Radeon AI PRO R9700 de 32 GB, y viene acompañado de una auditoria de calidad frente a un control FP8-W4G32 con delta de perplexidad de +0,0614, acuerdo top-1 del 97,17% y pruebas de recuperacion en contexto largo (NIAH) hasta 204.800 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (qwen4_exp): hibrida MoE con 36 capas Gated DeltaNet + 12 de atencion completa (intervalo 4), HC 4x2560 (rango bajo 320), QSA indexer, PLE 3-grama en capa 2 |
| Parametros totales | 123,96 B (backbone de texto) |
| Parametros activos | ~5,52 B por token (top-10 de 512 expertos enrutados + experto compartido) |
| Longitud de contexto | 98.304 tokens en TP2 (96K); 262.144 tokens en TP4 (256K nativo o superior) |
| Tipos de cuantizacion | W3G32 en expertos enrutados (3 bits, grupo 32, zero point 4), W4G32 en drafter MTP (4 bits, grupo 32, zero point 8), FP8 E4M3 en proyecciones densas de atencion/GDN/hyper-connection, FP8 n-gram en PLE |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (heredada del modelo base, archivo LICENSE en el repositorio) |
| Formato de pesos | safetensors (134 shards, 152.517 tensores, ~106 GB en exportacion W3W4 completa) |

## Arquitectura y entrenamiento
El backbone combina capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y capas de atencion completa cada cuatro capas, lo que reduce el coste de atencion en contextos muy largos mientras mantiene acceso global periodico. La capa MoE tiene 512 expertos enrutados con dimension intermedia 640 y top-10 activos, mas un experto compartido siempre activo. Las proyecciones de hyper-connection (HC) usan un desdoblamiento de rango bajo (320) sobre cuatro flujos de 2560. En la capa 2 se incorpora un PLE de 3-gramas de 51,20 GB almacenado en FP8 con una unica escala global, pensado para fijarse en RAM del host.

La cuantizacion de Soniva Labs no reutiliza tensores de terceros: el export W3W4 se ha generado desde el checkpoint BF16 oficial (revision 812d96e10a0dd82b69d749e68693698cf6c36daa). El empaquetado W3G32 usa un esquema de 3 palabras I32 por grupo de 32 elementos K con 2 bits bajos por mitad y bits altos compartidos, mas una escala BF16 por grupo de 32 y un zero point fijo de 4 obtenido con rejilla de clipping MSE. Para los expertos enrutados del drafter MTP se usa int4 W4G32 con zero point 8. El motor soniva-infer aplica ROCm 7.2.4, HIP graphs, decodificacion especulativa MTP, prefill por chunks y sesiones persistentes, y cuantiza a FP8 las capas que carga en tiempo de ejecucion igual que el control FP8-W4G32. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO).

## Capacidades
- Generacion de texto conversacional y de instrucciones (pipeline text-generation, tags text-generation y conversational).
- Razonamiento de multiples pasos en modo thinking; el modo puede desactivarse (`enable_thinking=false`) y las pruebas de calidad se han hecho con ese ajuste.
- Generacion de codigo; el evaluo demuestra rendimiento en HumanEval con pass@1 de 0,9267 sobre 150 prompts.
- Matematicas y resolucion de problemas aritmeticos; GSM8K con extract flexible alcanza 0,9350 en un slice de 200.
- Conocimiento general multitarea (MMLU-Pro) con 0,6429 en un slice de 7 materias.
- Recuperacion de informacion en contexto largo (NIAH con passphrase) hasta 204.800 tokens en TP4, con acierto en profundidades 0,5 y 0,95.
- Soporte de decodificacion especulativa mediante un drafter MTP integrado en la arquitectura.
- Procesamiento multimodal no disponible; el README menciona tensores visuales copiados sin cuantizar, pero no detalla capacidades de vision.
- Tool calling, function calling y uso de agentes: no disponibles en la documentacion consultada.

## Casos de uso
- RAG de documentos largos en produccion: con 96K de contexto en TP2 y NIAH confirmado hasta 81.920 tokens, se puede alimentar el modelo con libros tecnicos o expedientes completos sin troceo agresivo.
- Analisis de repositorios o corpus extensos en TP4: los 262.144 tokens permiten pasar un codigo fuente completo o varios ficheros grandes en una sola peticion y mantener coherencia global.
- Atendimiento de codigo asistido con human-in-the-loop: HumanEval pass@1 de 0,9267 y tiempos de decodificacion de 120-150 tok/s en 4K hacen viable la autocompletacion interactiva en IDE.
- Generacion de soluciones matematicas y tutorizacion: el rendimiento en GSM8K (0,9350) es adecuado para resolver problemas paso a paso sin perder precision frente al control FP8.
- Clasificacion y resumen de documentos extensos: 96K de ventana y reutilizacion de prefijos (TTFT de 0,37 s en turno caliente con 96,6% de hit) permiten resumir documentos repetidamente con coste de prefill amortizado.
- Despliegue en infraestructura AMD sin Tensor Core: el motor soniva-infer y los kernels W3G32/RDNA4 permiten servir el modelo en nodos con 4x Radeon AI PRO R9700 32 GB, ampliando el pool de coste frente a NVIDIA exclusivamente.
- Evaluacion comparativa de cuantizaciones: el export sirve como referencia reproducible de calidad W3W4 frente a FP8-W4G32 con metricas de delta PPL, KLD y agreement top-1 documentadas.

## Benchmarks y rendimiento

| Tarea o metrica | Control FP8-W4G32 | W3W4 TP2 (96K) | Delta |
|---|---:|---:|---:|
| Delta PPL (16 x 1024 tokens) | referencia 2,777652 | 2,839096 | +0,0614 |
| Top-1 agreement (2048 posiciones) | 97,17% (ref. TP4) | 97,17% | 0 |
| KLD mediana | 0,00111 (ref. TP4) | 0,00130 | +0,00019 |
| KLD media cruda | 0,02311 (overlay W4) | 0,06076 | ruido de ejecucion ~0,02 |
| GSM8K flex-extract (slice 200) | 0,9250 ± 0,0187 | 0,9350 ± 0,0175 | +1,0 pp |
| MMLU-Pro (7 materias x 30 = 210) | 0,6857 | 0,6429 (~0,07-0,09 stderr) | -4,3 pp (~1,3 sigma) |
| HumanEval pass@1 (slice 150) | 0,9467 ± 0,0184 | 0,9267 ± 0,0214 | -2,0 pp (~0,7 sigma) |

### NIAH (passphrase, profundidad 0,5 y 0,95)

| Arm | Contexto | 0,5 | 0,95 |
|---|---:|---|---|
| W3W4 TP2 (96K) | 65.536 | encontrado | encontrado |
| W3W4 TP2 (96K) | 81.920 | encontrado | encontrado |
| W3W4 TP4 (262K) | 131.072 | encontrado | encontrado |
| W3W4 TP4 (262K) | 204.800 | encontrado | encontrado |
| FP8-W4G32 TP4 control | 131.072 / 204.800 | encontrado / encontrado | encontrado / inestable y finalmente encontrado |

### Throughput y VRAM (thinking off, max_tokens 128, medianas)

| Celda | FP8-W4G32 TP4 | W3W4 TP2 (96K) | W3W4 TP4 (262K) |
|---|---:|---:|---:|
| 4K greedy TTFT / decode | 3,27 s / 137,7 tok/s | 3,65 s / 121,0 tok/s | 3,25 s / 149,4 tok/s |
| 4K chat/code muestreado | 143,8 / 134,9 tok/s | 108,9 / 120,0 tok/s | 148,7 / 123,0 tok/s |
| 64K frio TTFT / decode | 53,78 s / 130,3 tok/s | 64,48 s / 102,3 tok/s | 53,90 s / 133,7 tok/s |
| 128K frio TTFT / decode | 119,41 s / 106,0 tok/s | no aplica (max 96K) | 120,57 s / 95,4 tok/s |
| Turno calido TTFT (hit de prefijo) | 0,359 s (96,6%) | 0,379 s (96,6%) | 0,355 s (96,6%) |
| VRAM ociosa por tarjeta | 23,49 GiB | 31,44 GiB (0,42 libres) | 20,02 GiB (11,84 libres) |
| VRAM pico por tarjeta | 27,15 GiB | 31,45 GiB | 24,69 GiB |
| RSS host / PLE FP8 fijado | no disponible | 50,58 GB / 51,20 GB | 50,87 GB / 51,20 GB |

## Requisitos de hardware
- GPU objetivo: AMD RDNA4 (gfx1201); las mediciones se han hecho con 4x AMD Radeon AI PRO R9700 de 32 GB.
- Configuracion TP4: VRAM ociosa 20,02 GiB por tarjeta (11,84 GiB libres), pico 24,69 GiB en NIAH de 200K. Recomendada para contexto maximo de 262,144 tokens.
- Configuracion TP2: VRAM ociosa 31,44 GiB por tarjeta, con 0,42 GiB libres y un unico slot de sesion (`max_sessions=1`, `kv_pool_gb=1.0`); sirve 96K tokens.
- No cabe en GPU de consumo estandar: las pruebas son en cuatro tarjetas de 32 GB de gama profesional, y las tarjetas de 24 GB no pueden sostener el peso completo aun en W3W4.
- Requiere ~51 GB de RAM del host para fijar el embedding PLE FP8 (plus ~50,6 GB de RSS adicional segun la medicion del motor).
- Motor de ejecucion: soniva-infer sobre ROCm 7.2.4 con HIP graphs, MTP spec decode y prefill por chunks. vLLM, llama.cpp, Ollama o TGI no estan documentados como soportados por el export W3W4/RDNA4.
- Latencia: TTFT de ~3,2-3,7 s en 4K y decode de 108-149 tok/s; el TTFT frio escala a ~54 s en 64K y ~120 s en 128K. El turno calido con hit de prefijo baja a ~0,36-0,38 s.
- TP4 libera ~3,47 GiB por tarjeta en VRAM ociosa frente al control FP8-W4G32, redirigibles a KV pool.

## Comparativa con modelos similares

| Modelo | Parametros (total / activo) | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-W3W4-RDNA4 | 123,96 B / ~5,52 B | 96K (TP2) o 262K (TP4) | GSM8K 0,9350, HumanEval 0,9267, MMLU-Pro 0,6429 | qwen-community-1.0 | Hugging Face, 0 descargas al redactar |
| Qwen3.8-Flash-Next-FP8-W4G32-RDNA4 (control) | 123,96 B / ~5,52 B | 96K / 262K | GSM8K 0,9250, HumanEval 0,9467, MMLU-Pro 0,6857, delta PPL 0 | qwen-community-1.0 | Hugging Face, checkpoint de Soniva Labs |
| Qwen/Qwen3.8-Flash-Next (BF16 upstream) | 123,96 B / ~5,52 B | 256K nativo (segun model card del export) | no disponible en la informacion | qwen-community-1.0 | Hugging Face, checkpoint oficial |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria y mismo esquema de cuantizacion RDNA4.

## Limitaciones y advertencias
- Repositorio recien publicado (0 descargas, 0 likes, actualizacion del 2026-12-29): no hay validacion independiente de terceros y la auditoria de calidad es del propio autor.
- El control-vs-control presenta un ruido de ejecucion de ~0,02 en KLD media; diferencias de KLD inferiores a ese umbral no son significativas.
- Los slices de evaluacion son pequenos (200 para GSM8K, 210 para MMLU-Pro, 150 para HumanEval), con intervalos de confianza de ~±0,02 en razonamiento y codigo, y stderr de ~0,07-0,09 en MMLU-Pro. Las caidas observadas (MMLU-Pro -4,3 pp, HumanEval -2,0 pp) son compatibles con ruido binomial.
- Los idiomas soportados no estan documentados en la ficha; no se garantiza calidad fuera del ingles o chino sin validacion propia.
- La ventana de 96K en TP2 deja apenas 0,42 GiB de VRAM libre por tarjeta y limita a una sesion concurrente; el uso en produccion con concurrencia exige TP4.
- La cuantizacion W3G32 a 3 bits con zero point fijo 4 y rejilla de clipping MSE no garantiza comportamiento identico en prompts adversariales o fuera de la distribucion de las pruebas.
- El checkpoint requiere ~51 GB de RAM del host con PLE fijado, lo que eleva el coste de infraestructura mas alla de la VRAM.
- La licencia qwen-community-1.0 puede imponer restricciones adicionales al uso comercial o a redistribuciones; conviene leer el archivo LICENSE del repositorio antes de desplegar.
- Riesgo de alucinacion no cuantificado: la auditoria se centra en PPL, KLD, NIAH y tres benchmarks cerrados, no en tasas de alucinacion.
- El uso de tool calling y agentes no esta documentado; cualquier integracion en pipelines que dependan de function calling exige evaluacion propia.
- La arquitectura hibrida Gated DeltaNet + atencion completa con indexador QSA puede no estar soportada por motores genericos (vLLM, llama.cpp), limitando el despliegue al ecosistema soniva-infer y ROCm 7.2.4.

## Enlaces
- Hugging Face: https://huggingface.co/sonivalabs/Qwen3.8-Flash-Next-W3W4-RDNA4
- Modelo base Qwen/Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Revision base BF16: 812d96e10a0dd82b69d749e68693698cf6c36daa
- Checkpoint control FP8-W4G32-RDNA4: Qwen3.8-Flash-Next-FP8-W4G32-RDNA4 (referenciado en la model card; no se proporciona URL completa)
- Licencia: archivo LICENSE en el directorio del repositorio (qwen-community-1.0)
- Motor soniva-infer: referenciado en la model card (ROCm 7.2.4); no se proporciona URL en la informacion disponible
- No se han encontrado otros enlaces (paper, blog, demo) en la busqueda web proporcionada.
