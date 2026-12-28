# WynnD/Qwen3.8-Flash-Next-exl3-1.32bpw-v2-EidoCal-QAD

## Resumen

WynnD/Qwen3.8-Flash-Next-exl3-1.32bpw-v2-EidoCal-QAD es una cuantización en formato ExLlamaV3 (EXL3, `MUL1`) del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario WynnD. El modelo base es un MoE híbrido con GDN (atención lineal con decaimiento) y QSA, de 125 000 millones de parámetros totales con 6 000 millones activos, más una tabla de embeddings n-gram de 51 000 millones de parámetros y una cabeza MTP de 4 000 millones para decodificación especulativa.

La cuantización se ha generado combinando calibración PTQ (EidoCal 55/20/25), destilación consciente de cuantización (QAD) con backbone en BF16 y una re-cuantización posterior con Hessian; el resultado comprime los expertos enrutados a 1,32 bits por peso (bpw) y el backbone denso a 5,0 bpw. El objetivo declarado es ejecutar el modelo completo en una única RTX 3090 de 24 GiB junto con `--int8-kv` y mapeo de expertos en host, o en tarjetas de 32 a 96 GiB a plena velocidad de VRAM. Es relevante ahora porque permite servir un MoE de 125B activando solo 6B de parámetros en hardware de consumo, con decodificación especulativa MTP y contexto efectivo de hasta 128K–512K tokens según el modo de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con GDN (atención lineal con decaimiento) y QSA; cuantizado en EXL3 (`MUL1`) |
| Parámetros totales | 125 000 millones (base Qwen3.8-Flash-Next); 24 576 expertos enrutados en 48 capas, tabla n-gram de 51 000 millones y MTP de 4 000 millones |
| Parámetros activos | 6 000 millones |
| Longitud de contexto | Hasta 120 960 tokens en VRAM (KV 8-bit, 2,01 GiB) o 512K en modo extendido (96 768 en VRAM + 415 232 en RAM host) |
| Tipos de cuantización | EXL3 1,32 bpw (`r0_100`/`r1_117`/`r2_150`/`r3_200`) en expertos enrutados; EXL3 5,0 bpw en backbone denso y `lm_head`; EXL3 4-bit en tabla n-gram; FP32 en estados de decaimiento GDN; BF16 en routers, indexers, normas, hiperconexiones, `embed_tokens` y proyecciones MTP |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura híbrida de mezcla de expertos: capas con atención lineal GDN (con estados de decaimiento `A_log` y `dt_bias` conservados en FP32) combinadas con atención QSA, 24 576 expertos enrutados repartidos en 48 capas y una tabla de embeddings n-gram de 51 000 millones de parámetros pensada para capturas de contexto largo. Incorpora además una cabeza MTP (multi-token prediction) de 4 000 millones que se usa como draft head para decodificación especulativa con ancho 6.

El proceso de cuantización se documenta en cuatro etapas: calibración PTQ EidoCal 55/20/25 sobre 933 secuencias (1 085 488 tokens activos, 56,61 % texto, 20,42 % asistente, 22,97 % razonamiento agéntico en 20 dominios); caché de profesor BF16 sin pérdida con 21,6 millones de tokens únicos distribuidos en 17 dominios (12,94 % prosa, `topk=128`); QAD con backbone BF16 en DDP, AdamW de 8 bits con maestro FP32, `prompt_loss_weight=1,0`, `router_kl_weight=0,02` y tasas diferenciadas para Hadamard, routers y decaimientos GDN; y conversión final con re-cuantización de backbone y `lm_head` a 5,0 bpw calibrada por Hessian más transplante de las 10 matrices MTP a BF16 sin pérdida. El checkpoint exportado corresponde al paso 250 (18,93 millones de tokens, 10 mejoras monótonas de evaluación).

## Capacidades

- Generación de texto y razonamiento de contexto largo, con cadena de decodificación especulativa MTP (ancho 6).
- Razonamiento de dominio científico verificado internamente: GPQA Diamond con 85,86 % de acierto en 198 ítems, con 95,3 % en Física y 80,6 % en Química.
- Uso de herramientas y razonamiento agéntico de varios pasos, con datos de entrenamiento específicos de `tool_use` (KLD 0,11530 en el panel OOD).
- Cadenas de contexto muy largo: la prueba interna Estonia 136K obtiene 30/30 en 30 ejecuciones.
- Capacidad de conteo y seguimiento exacto de elementos (LAVD: 10/10 recuento exacto de 72 tickets, 8/10 resultado EXACT).
- Razonamiento en código y matemáticas (panel OOD con KLD 0,02979 en `code` y 0,02955 en `reasoning` frente al profesor BF16).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta visión, audio ni modalidad distinta de texto.

## Casos de uso

- Atención al cliente automatizada: con hasta 120 960 tokens de contexto en VRAM y 512K en modo extendido, el modelo puede mantener conversaciones multi-turno con historial de cliente e itinerarios largos sin truncar, gestionando varios ítems de forma simultánea.
- Agente de herramientas en plataformas de tickets: el modelo tiene entrenamiento específico en `tool_use` y soporta razonamiento multi-paso; se pueden encadenar consultas a APIs de reserva, facturación o inventario manteniendo coherencia entre llamadas.
- Análisis de documentación extensa y auditoría de contratos: los 512K de contexto permiten alimentar informes o expedientes completos y hacer preguntas sobre su contenido sin troceo agresivo.
- Asistente de programación sobre repositorios: el KLD de código frente al profesor BF16 es 0,02979, por debajo del de prosa, lo que indica preservación fiable en tareas de código; encaja en revisiones de código y generación de parches asistida.
- Evaluación de razonamiento científico en entornos de investigación: con 85,86 % en GPQA Diamond (95,3 % en Física), el modelo sirve como sustituto práctico de un modelo cerrado en tareas de verificación de hipótesis y preguntas técnicas de nivel graduado.
- Prototipos y pruebas en hardware de consumo: al caber en una RTX 3090 de 24 GiB con KV 8-bit, es viable montar un stack completo en una estación local para experimentación con agentes y evaluación de prompts sin infraestructura de datacenter.
- Servicio de contexto largo en la nube con GPU de 32–96 GiB: el modelo se beneficia de velocidad plena en VRAM y ofrece contenidos de 128K sin penalización de rendimiento (2,92× más rápido que KV BF16 sin pérdida en prefill a 128K).

## Benchmarks y rendimiento

Datos internos del autor (no hay benchmarks externos publicados en la información disponible):

| Prueba | Versión V2 (este checkpoint) | Referencia | Variación |
|---|---:|---:|---:|
| GPQA Diamond (198 ítems, A/B emparejado) | 85,86 % (170/198) | V1 1,28 bpw: 82,32 % | +3,54 pp |
| Física GPQA Diamond | 95,3 % (82/86) | — | — |
| Química GPQA Diamond | 80,6 % (75/93) | — | — |
| LAVD (10 ejecuciones, EXACT) | 8/10 (80 %) | KIVI 3-bit: 6/10; FP8 KV nativo: 8/10 | +20 pp frente a KIVI |
| Estonia 136K (30 ejecuciones) | 30/30 (100 %) | — | 0 decoys, 0 fallos |
| KLD Asistente panel OOD 4K (4 dominios) | 0,05821 | V1 1,28 bpw: 0,06385 | −8,8 % |
| Top-1 panel OOD 4K | 92,43 % | V1: 91,86 % | +0,57 pp |
| KLD Asistente GPQA Diamond 24×4096 FP64 | 0,06331 | V1: 0,09920 | −36,2 % |
| Top-1 GPQA Diamond (KLD) | 89,87 % | V1: — | +1,62 pp |
| p99.9 KLD GPQA Diamond | 1,479 | V1: — | −38,8 % |

Rendimiento medido en RTX 3090 (24 GiB, SM86) con `--int8-kv`, `cold-100` y MTP (ancho 6):

| Métrica | Valor |
|---|---:|
| Decode, C=1, 0 contexto | 91,0 tok/s |
| Decode, C=1, 16K contexto | 88,9 tok/s |
| Decode, C=1, 64K contexto | 80,9 tok/s |
| Decode, C=1, 128K extendido | 75,9 tok/s |
| Decode, C=2 agregado, 16K contexto | 139,1 tok/s |
| Prefill 8K / 16K / 64K / 128K extendido | 1 632 / 1 645 / 1 657 / 1 411 tok/s |

## Requisitos de hardware

- VRAM: en la configuración de RTX 3090 el modelo ocupa 20,7 GiB de GPU más 4,2 GiB de host mapeado, con 2,01 GiB de KV a 8 bits y 24,4 GiB de tabla n-gram en RAM.
- Modelo en disco: 26,65 GB de pesos + 26,24 GB de tabla n-gram = 52,89 GB (49,26 GiB) en total.
- GPU de consumo: cabe en una RTX 3090 de 24 GiB con `--int8-kv`, `cold-100` y mapeo de expertos en host. En tarjetas de 32 a 96 GiB corre a plena velocidad de VRAM.
- GPU recomendadas: RTX 3090 (24 GiB) como mínimo verificado; el autor cita 32–96 GiB como rango de velocidad completa sin especificar modelos concretos.
- Despliegue: exclusivamente la librería `exllamav3` (formato EXL3 `MUL1`). No hay formato GGUF ni soporte documentado para vLLM, TGI o llama.cpp.
- Latencia y throughput: los valores de la tabla anterior (91 tok/s a C=1 sin contexto; 1 632–1 657 tok/s de prefill hasta 64K; 93,1 tok/s/req en LAVD con C=2).
- Memoria host: 4,2 GiB mapeados + 24,4 GiB de tabla n-gram en RAM; en modo contexto extendido, 5,6 GiB de RAM.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-exl3-1.32bpw-v2 (este) | 125B / 6B | hasta 128K en 3090; 512K extendido | EXL3 safetensors | qwen-community-1.0 | Hugging Face (1 descarga, 1 like) |
| Qwen3.8-Flash-Next EXL3 1.28 bpw V1 | 125B / 6B | hasta 128K | EXL3 safetensors | qwen-community-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | 125B / 6B | no disponible | safetensors | qwen-community-1.0 | Hugging Face |
| FP8 KV nativo (SM120) | mismo modelo | no disponible | EXL3 con KV FP8 | según proveedor | comparado solo en LAVD (8/10) |

## Limitaciones y advertencias

- La cuantización a 1,32 bpw introduce pérdida medible frente al profesor BF16: KLD Asistente de 0,05821 en panel OOD y 0,06331 en GPQA Diamond, con p99.9 de 1,479 en esta última.
- El backbone denso y `lm_head` están a 5,0 bpw, no en BF16; únicamente las proyecciones MTP se conservan en BF16 sin pérdida.
- Los estados de decaimiento GDN, routers, indexers, normas y `embed_tokens` deben mantenerse en la precisión indicada; convertirlos a formatos más agresivos puede degradar el comportamiento.
- Requiere la librería `exllamav3` y hardware compatible; la ruta de despliegue está limitada al ecosistema ExLlama.
- Las métricas de rendimiento y calidad proceden del autor, con evaluaciones internas y tamaños de muestra reducidos (198 ítems en GPQA, 10 ejecuciones en LAVD, 30 en Estonia 136K); no hay validación externa.
- Licencia qwen-community-1.0: hay que revisar sus términos antes de uso comercial.
- Repositorio con 1 descarga y 1 like en el momento de la consulta: sin adopción verificada ni soporte de la comunidad.
- No se documentan idiomas soportados ni capacidades multilingües.
- Los benchmarks de la model card mencionan "política de etiquetas think" solo de forma indirecta; el modelo no expone un modo de razonamiento separado documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WynnD/Qwen3.8-Flash-Next-exl3-1.32bpw-v2-EidoCal-QAD
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Hub de telemetría QAD: https://qad.wynndrahorad.com/qfn/
- Licencia (referencia `qwen-community-1.0`): no disponible como URL directa en la información proporcionada
- Repositorio de exllamav3: no disponible como URL en la información proporcionada
- Paper o documentación técnica del modelo base: no disponible en la información proporcionada
