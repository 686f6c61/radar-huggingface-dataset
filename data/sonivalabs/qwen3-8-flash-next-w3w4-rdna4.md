# sonivalabs/Qwen3.8-Flash-Next-W3W4-RDNA4

## Resumen

Qwen3.8-Flash-Next-W3W4-RDNA4 es una compilacion cuantizada del modelo Qwen/Qwen3.8-Flash-Next, publicada por Soniva Labs el 29 de diciembre de 2026 y optimizada para inferencia en GPU AMD RDNA4 (gfx1201) mediante su motor `soniva-infer` sobre ROCm 7.2.4. El modelo base es un transformer hibrido MoE de la familia Qwen con arquitectura `Qwen4ExpForConditionalGeneration` (`qwen4_exp`), que combina 36 capas Gated DeltaNet y 12 capas de atencion completa.

La publicacion es relevante porque demuestra una cuantizacion agresiva W3W4 (3 bits en los expertos enrutados del backbone, 4 bits en el drafter MTP, FP8 en proyecciones densas) que reduce el peso de 123,96 mil millones de parametros a 113,1 GB de repositorio, manteniendo la calidad del control FP8-W4G32 con una diferencia de perplejidad de +0,0614 y un 97,17% de acuerdo top-1. Con 5,52 B de parametros activos por token, el modelo ofrece 96K de contexto en TP2 y 262K en TP4 sobre nodos de 4x AMD Radeon AI PRO R9700 de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (`qwen4_exp`): 48 capas (36 Gated DeltaNet + 12 atencion completa, intervalo 4), hidden 2560, HC 4x2560 (low-rank 320), 24 cabezas Q / 2 KV x 256 con indexer QSA, 512 expertos enrutados top-10 (intermedio 640) + experto compartido, PLE 3-gram en capa 2 |
| Parametros totales | 123,96 B (metadatos Hub: 68.326.637.459 pesos; backbone de texto 123,96 B por model card) |
| Parametros activos | ~5,52 B por token (backbone de texto) |
| Longitud de contexto | 98.304 tokens (96K) en TP2; 262.144 tokens en TP4 (nativo 256K+) |
| Tipos de cuantizacion | W3G32 (3-bit, grupo 32) en expertos enrutados; W4G32 (int4, grupo 32) en drafter MTP; FP8 E4M3 en proyecciones densas de atencion/GDN/hyper-connection; FP8 n-gram en PLE; BF16 en router, experto compartido, embed, lm_head, normas, conv, visual |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (otra, con nombre de licencia `qwen-community-license-1.0`; sigue la licencia del modelo upstream) |
| Formato de pesos | safetensors (106 GB, 134 shards, 152.517 tensores; export puro W3W4); requiere el motor `soniva-infer` |

## Arquitectura y entrenamiento

El modelo base presenta una arquitectura hibrida con 48 capas, de las cuales 36 son Gated DeltaNet y 12 son capas de atencion completa con intervalo 4. El bloque MoE contiene 512 expertos enrutados con top-10 y un experto compartido, con dimension intermedia 640. La cabeza PLE de 3-gram (51,20 GB) se almacena en FP8 con escala global y se fija en RAM del host, un detalle que condiciona los requisitos de memoria.

La cuantizacion W3W4-RDNA4 ha sido producida integramente por Soniva Labs a partir del checkpoint oficial BF16 upstream (revision `812d96e10a0dd82b69d749e68693698cf6c36daa`), sin reutilizar tensores cuantizados ni metadatos de terceros. Los expertos del backbone usan W3G32 con packing `weight_packed` I32 `[N, 3*K/32]` y escala BF16 por grupo de 32; el drafter MTP (1 capa x 512 expertos) usa W4G32. El motor de inferencia cuantiza a FP8 en tiempo de carga los tensores que quedan en BF16, siguiendo el mismo esquema que la linea base FP8-W4G32.

## Capacidades

- Generacion de texto conversacional y tareas de generacion en el pipeline text-generation, en modo greedy y muestreado (chat y codigo).
- Razonamiento matematico (GSM8K con extractor flexible) y resolucion de problemas con modo de pensamiento (thinking mode), que el autor puede desactivar.
- Generacion de codigo (HumanEval pass@1) y respuesta a preguntas de conocimiento general (MMLU-Pro).
- Decodificacion especulativa mediante MTP (multi-token prediction) implementada en el motor, ademas de chunked prefill y sesiones.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada; la arquitectura y el tokenizer son los del backbone Qwen3.8-Flash-Next, pero la model card no documenta capacidades de llamadas a herramientas.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (campo de idiomas vacio en el Hub).
- Retrieval en contexto largo verificado por NIAH (passphrase retrieval a profundidades 0,5 y 0,95) hasta 81.920 tokens en TP2 y 204.800 en TP4.
- Capacidades visuales: la arquitectura incluye tensores `visual` pasados en BF16, pero la model card no describe uso multimodal.

## Casos de uso

- Atencion al cliente automatizada: el modelo sostiene conversaciones multi-turno con hasta 96K de contexto en TP2 o 262K en TP4, y el reenvio de prefijos permite TTFT en caliente de 0,355-0,379 s con un 96,6% de acierto de prefijo, adecuado para hilos de soporte largos.
- Asistencia a la programacion en produccion: con HumanEval pass@1 del 92,67% ± 2,14 pp en su rebanada de prueba, puede integrarse en editores o pipelines de revision de codigo con decodificacion especulativa MTP para reducir latencia.
- Procesamiento de documentos extensos: NIAH validado a 81.920 (TP2) y 204.800 (TP4) tokens permite extraer respuestas concretas de manuales, contratos o informes de auditoria sin trocear el documento.
- Despliegue en infraestructura AMD: es una de las pocas compilaciones cuantizadas de este tamano especificamente empaquetadas para RDNA4 (gfx1201) con ROCm 7.2.4 y kernels HIP, util para equipos con Radeon AI PRO R9700 que no quieren recurrir a CUDA.
- Evaluacion y experimentacion en MoE cuantizado: util como referencia reproducible de la degradacion entre W4 y W3 con grupo 32 en un MoE de 512 expertos, con metricas de perplexidad, KLD y acuerdo top-1 documentadas.
- Razonamiento matematico en lote: GSM8K del 93,50% ± 1,75 pp en 200 ejemplos permite procesar ejercicios y comprobaciones aritmeticas en modo no-thinking con T=0 para reproducibilidad.
- Generacion de codigo en entorno de memoria contenida: con 31,45 GiB pico en TP2 sobre Radeon AI PRO R9700 de 32 GB, es viable ejecutarlo en un nodo de 2 GPU sin hardware de datacenter.

## Benchmarks y rendimiento

Evaluaciones de la rebanada downstream (W3W4 TP2, contexto 96K, seed 1234, comparado con el control FP8-W4G32):

| Tarea | Rebanada | Control FP8-W4G32 | W3W4 TP2 | Delta |
|---|---:|---:|---:|---:|
| GSM8K (flexible-extract) | 200 | 0,9250 ± 0,0187 | 0,9350 ± 0,0175 | +1,0 pp |
| MMLU-Pro (7 materias) | 7 x 30 = 210 | 0,6857 | 0,6429 (error estandar por sub-tarea ~0,07-0,09) | -4,3 pp (~1,3 sigma) |
| HumanEval (pass@1) | 150 | 0,9467 ± 0,0184 | 0,9267 ± 0,0214 | -2,0 pp (~0,7 sigma) |

Metricas de fidelidad frente al control:

| Metrica | Valor | Nota |
|---|---:|---|
| Delta de perplejidad (16 ventanas de 1024 tokens) | +0,0614 | TP2 W3W4 2,839096 vs control 2,777652; referencia TP4 +0,0504 |
| Acuerdo top-1 (2048 posiciones) | 97,17% | igual que la referencia TP4 |
| KLD mediana | 0,00130 | referencia TP4 0,00111 |
| KLD media bruta | 0,06076 | ejecucion unica |
| Ruido control contra control | 0,0197 | diferencias medias por debajo de ~0,02 son ruido del motor |

Rendimiento (bench_shared.py, thinking off, max_tokens 128; medianas):

| Celda | FP8-W4G32 TP4 | W3W4 TP2 (96K) | W3W4 TP4 (262K) |
|---|---:|---:|---:|
| 4K greedy TTFT / decode | 3,27 s / 137,7 tok/s | 3,65 s / 121,0 tok/s | 3,25 s / 149,4 tok/s |
| 4K chat muestreado | 3,27 s / 143,8 tok/s | 3,67 s / 108,9 tok/s | 3,26 s / 148,7 tok/s |
| 4K codigo muestreado | 3,41 s / 134,9 tok/s | 3,75 s / 120,0 tok/s | 3,23 s / 123,0 tok/s |
| 64K frio TTFT / decode | 53,78 s / 130,3 tok/s | 64,48 s / 102,3 tok/s | 53,90 s / 133,7 tok/s |
| 128K frio TTFT / decode | 119,41 s / 106,0 tok/s | — (maximo 96K) | 120,57 s / 95,4 tok/s |
| Turno 2 en caliente TTFT | 0,359 s (96,6%) | 0,379 s (96,6%) | 0,355 s (96,6%) |

NIAH (needle depth 0,5 / 0,95, 64 tokens greedy): hallazgo correcto en 65.536 y 81.920 tokens (TP2) y en 131.072 y 204.800 tokens (TP4); el control FP8-W4G32 TP4 a 204.800 mostro resultado intermitente a profundidad 0,95.

## Requisitos de hardware

- Hardware de referencia: nodo de 4x AMD Radeon AI PRO R9700 de 32 GB (gfx1201, RDNA4) con ROCm 7.2.4.
- VRAM en TP2 (contexto servido 96K): pesos + scaffold + KV en reposo 31,44 GiB por tarjeta (0,42 GiB libres); pico de 31,45 GiB. Requiere `max_sessions=1` y `kv_pool_gb=1.0` por el margen tan ajustado.
- VRAM en TP4 (contexto servido 262K): 20,02 GiB en reposo (11,84 GiB libres), pico de 24,69 GiB en NIAH a 200K; margen adicional de KV-pool de +3,72 GB por tarjeta frente al control.
- Memoria del host: RSS de aproximadamente 50,58-50,87 GB, con 51,20 GB de embeddings PLE fijados en RAM.
- GPU recomendadas: minimo 2x Radeon AI PRO R9700 para 96K; 4x para 262K. No se documenta compatibilidad con otras GPU AMD, anteriores a RDNA4 ni con NVIDIA.
- Cabida en GPU de consumo: no disponible; la variante esta empaquetada para gfx1201 y el margen de 0,42 GiB en TP2 no deja espacio para tarjetas de menor VRAM.
- Opciones de despliegue: exclusivamente el motor `soniva-infer` (ROCm 7.2.4, HIP graphs, MTP spec decode, chunked prefill + sesiones). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; los tensores W3G32 con packing I32 requieren los kernels especificos del motor.
- Latencia y throughput: TTFT frio de 3,25-3,75 s en 4K; TTFT frio de 53,9-64,5 s en 64K y 120,6 s en 128K (TP4); decodificacion de 95-150 tok/s segun longitud de contexto y modo; TTFT en caliente de 0,355-0,379 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a este | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3.8-Flash-Next (BF16) | 123,96 B (5,52 B activos) | nativo 256K+ | Referencia sin cuantizar; no hay metricas publicadas en la ficha | qwen-community-license-1.0 | Hub (base model) |
| Qwen3.8-Flash-Next-FP8-W4G32-RDNA4 (control) | 123,96 B (5,52 B activos) | 96K TP2 / 262K TP4 | W3W4 pierde +0,0614 de PPL; MMLU-Pro -4,3 pp; HumanEval -2,0 pp; GSM8K +1,0 pp | qwen-community-license-1.0 | Hub (misma casa) |
| Otros MoE cuantizados de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits en los expertos enrutados anade +0,0614 de perplejidad y una KLD media de 0,06076, por encima del ruido control contra control (0,0197); el autor atribuye las diferencias de las rebanadas a ruido binomial con tamanos de 150-210 ejemplos.
- Riesgo de alucinacion en tareas de conocimiento: MMLU-Pro cae hasta 0,6429 sobre 7 materias, con error estandar de 0,07-0,09, lo que deja el modelo por debajo del control en esta tarea.
- En TP2 el contexto maximo es 96K (no 262K) y la VRAM libre es de apenas 0,42 GiB por tarjeta, con una unica sesion concurrente; cualquier incremento de KV-pool o concurrencia exige TP4.
- Los embeddings PLE de 51,20 GB se fijan en RAM del host: el nodo necesita unos 51 GB de memoria libre adicionales a la VRAM de las GPU.
- La inferencia solo es viable con `soniva-infer` y ROCm 7.2.4 sobre gfx1201; no se documenta portabilidad a otros motores ni a GPU no RDNA4.
- Idiomas soportados: no disponibles; la model card no declara cobertura multilingue.
- Licencia `qwen-community-license-1.0`: no es una licencia abierta estandar; las condiciones de uso comercial, redistribucion y modificacion dependen del texto de `LICENSE` del directorio y de la licencia upstream, que no se detallan en la ficha. Es imprescindible revisarla antes de usar el modelo en produccion.
- No se documenta soporte de tool calling, agentes ni multimodalidad, pese a incluir tensores `visual` en BF16.
- La revision del modelo base esta fijada a `812d96e10a0dd82b69d749e68693698cf6c36daa`; cambios upstream no se reflejaran en esta compilacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sonivalabs/Qwen3.8-Flash-Next-W3W4-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/sonivalabs/Qwen3.8-Flash-Next-W3W4-RDNA4/blob/main/LICENSE
- Repositorio del modelo base (revision): `812d96e10a0dd82b69d749e68693698cf6c36daa`
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
