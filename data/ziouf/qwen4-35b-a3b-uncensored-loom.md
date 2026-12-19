# ziouf/Qwen4-35B-A3B-Uncensored-Loom

## Resumen

Qwen4-35B-A3B-Uncensored-Loom es un paquete de despliegue en formato Loom (`recipe`) para el modelo Qwen4-35B-A3B-Uncensored, publicado por el usuario ziouf. No es un modelo entrenado desde cero, sino una receta que contiene el programa Loom, la configuracion y el lock de origenes que permiten descargar los pesos desde el GGUF Q4_K_M del repositorio fuente OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF. El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, arquitectura `qwen4exp` de 40 capas.

Su relevancia radica en dos factores: por un lado, ofrece una ventana de contexto nativa de 1.048.576 tokens con decodificacion especulativa mediante un drafter MTP de profundidad 3 y soporte de vision con un proyector mmproj en BF16; por otro, la model card documenta mediciones empiricas detalladas de rendimiento en un Ryzen AI Max+ 395 (Strix Halo, gfx1151, 228 GB/s de ancho de banda), con cifras de prefill y decode, huella de memoria desglosada y comparativas entre builds. Es una ficha especialmente util para quienes despliegan modelos MoE grandes en hardware de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE), 40 capas, hidden 2048, 16/2 attention heads, head_dim 256, MoE ffn 512, vocab 248320 |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | Q4_K_M (pesos), mmproj BF16, MTP head Q4_0 (en build optimizado) |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | no disponible |
| Formato de pesos | Loom recipe; los pesos se adquieren desde GGUF Q4_K_M del repo fuente |
| Decodificacion especulativa | MTP drafter, profundidad 3 |
| Vision | mmproj BF16 projector (entrada de imagen) |
| SDK | hrx-loom 0.3.0 |
| Fuente GGUF | OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF @ 81a0b3d8 (Q4_K_M + mmproj + mtp) |

## Arquitectura y entrenamiento

La arquitectura `qwen4exp` es un transformer de mezcla de expertos (MoE) de 40 capas con dimension oculta 2048, 16 cabezas de atencion y 2 cabezas KV (atencion agrupada), head_dim 256, dimension de FFN MoE de 512 y vocabulario de 248.320 tokens. El modelo activa aproximadamente 3.000 millones de parametros de los 35.000 millones totales por token, lo que reduce el coste de inferencia respecto a un denso de tamano equivalente.

La model card no proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Si documenta innovaciones de despliegue: decodificacion especulativa con un drafter MTP de profundidad 3 (que permite que el decode supere el techo roofline de 79,7 tok/s en Strix Halo, alcanzando 89,4 tok/s), soporte de vision mediante un proyector mmproj en BF16, y un conjunto de optimizaciones de kernel para MoE (MOE_F16_CHAIN, MOE_ROUTE_GEMM, MOE_WS128, GDN_CHUNK11, QKVZ_SPLIT, HC_PF_REBUILD, QSA_COMPACT_CACHE, entre otras) que forman parte de un build optimizado distinto del paquete base publicado.

## Capacidades

- Generacion de texto en ingles y frances.
- Razonamiento y respuestas multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Capacidad de vision: acepta entrada de imagen mediante el proyector mmproj BF16.
- Decodificacion especulativa MTP para acelerar la generacion.
- Tool calling y agentes: la model card menciona una prueba de "agent tool-loop PASS (6 turns, golden_match)" en la validacion.
- Modo "uncensored" (sin filtros de contenido) heredado del modelo fuente OpenUncensored.
- Soporte de cuantizacion Q4_K_M con MTP head y mmproj.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana nativa, lo que permite mantener historicos extensos de cliente sin truncar.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto, puede procesar libros completos, expedientes legales o bases de codigo en una sola pasada, aunque la model card advierte que el rendimiento decae por debajo de 32k tokens por limitacion de memoria.
- Generacion de codigo asistida con vision: la combinacion de mmproj BF16 y contexto largo permite analizar capturas de pantalla o diagramas de arquitectura y generar codigo asociado.
- Agentes autonomos con tool calling: la validacion de agent tool-loop (6 turnos, golden_match) indica que el modelo puede encadenar llamadas a herramientas en flujos multi-paso.
- Despliegue en hardware de memoria unificada (Strix Halo): el paquete esta optimizado para Ryzen AI Max+ 395 con 122 GB de memoria unificada, donde la huella en caliente es de ~83 GiB y el decode alcanza 89,4 tok/s con contexto de 32k.
- Procesamiento por lotes de contenido multilingue (en/fr): util para pipelines de traduccion o generacion de contenido en ingles y frances con cuantizacion Q4_K_M.
- Investigacion sobre modelos sin censura: el modelo fuente esta orientado a escenarios donde se requiere ausencia de filtros de contenido, con las advertencias legales y de seguridad correspondientes.

## Benchmarks y rendimiento

La model card proporciona mediciones de rendimiento en Strix Halo (Ryzen AI Max+ 395, gfx1151, 228 GB/s), no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son de inferencia:

| Build | Prefill 1k / 2k (tok/s) | Prefill 8k / 16k (tok/s) | Decode corto (tok/s) | Decode 128k (tok/s) |
|---|---|---|---|---|
| Base (este paquete, 1M) | 2767 / 3015 | 3238,8 / 3073,2 | 86-87 | 42,0 (limitado por memoria) |
| Optimizado, ctx 32768 | 2945 / 3343 | 3519,8 / 3279,5 | 89,4 | n/a (limite 32k) |
| Optimizado, ctx 262144 | 2606,9 / 2820,2 | no disponible | 89,6 | 79,6 |

Techos roofline en el mismo equipo: decode 79,7 tok/s, prefill 16k 7319 tok/s. El decode supera el techo gracias a la especulacion. La brecha de prefill restante es estructural (ocupacion de expert-gather MoE 27 %, GEMM denso 26 %, QSA 15,5 %).

Huella de memoria medida: ~83 GiB en caliente / 63 GiB en frio, desglosada en pesos ~33 GiB, pool KV ~25 GiB a contexto 1M y workspace ~20 GiB.

## Requisitos de hardware

- VRAM/memoria estimada: ~83 GiB en caliente y ~63 GiB en frio en memoria unificada (Strix Halo). En GPU dedicada, los pesos Q4_K_M ocupan ~33 GiB, mas pool KV y workspace.
- GPU recomendadas: el paquete esta validado en Ryzen AI Max+ 395 (Strix Halo, gfx1151, 228 GB/s). No hay datos de rendimiento en A100, H100 ni RTX 4090 en la informacion disponible.
- GPU consumer: no cabe en RTX 4090 (24 GB) por el tamano de pesos (~33 GiB en Q4_K_M) ni en GPU consumer de 24 GB; requiere memoria unificada o GPU de 40+ GB.
- Opciones de despliegue: Loom (`loom-fetch` y `loom-serve`), con `--pool_backing=fixed` recomendado por un bug conocido de ROCm (`DATA_LOSS gpu.event_wait`, ROCm/hrx-system#3624). No hay builds de llama.cpp que carguen la arquitectura `qwen4exp` en este hardware (rocm-nightly, rocm-preview, b1400, b1406, cpu y vulkan fallan o se cuelgan).
- Latencia y throughput: prefill 2767-3520 tok/s segun contexto; decode 86-89,6 tok/s en contexto corto, 79,6 tok/s a 128k y 42,0 tok/s a 1M (limitado por memoria).
- Configuracion optima confirmada: `rows=4`, `prefill_capacity=4096`, `draft_depth=3`, `max_tokens=4096`. `prefill_capacity=8192` provoca crash.

## Comparativa con modelos similares

No se han publicado datos de benchmarks academicos ni comparativas con modelos similares en la informacion disponible. La model card indica que la comparacion con llama.cpp no esta disponible porque ningun build de llama.cpp carga la arquitectura `qwen4exp` en el hardware probado. No se dispone de datos de MMLU, HumanEval o GSM8K para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al ser un modelo "uncensored" sin filtros, el riesgo de generar contenido inapropiado o inexacto es mayor y requiere supervision.
- Limitaciones de contexto: aunque el contexto nativo es de 1.048.576 tokens, el rendimiento cae a 42,0 tok/s a 128k y el pool KV de 1M ocupa ~25 GiB; la model card recomienda usar contexto de 32768 para interactivo y 262144 para contexto largo, ya que el preset 1M es un compromiso de maximo contexto, no el optimo de rendimiento.
- Limitaciones de idioma: solo ingles y frances; no hay soporte documentado de espanol.
- Restricciones de licencia: no disponible; no se puede confirmar si permite uso comercial.
- Caveats de produccion: requiere `--pool_backing=fixed` por un bug de ROCm en Strix Halo; `prefill_capacity=8192` provoca crash; el workspace de ~20 GiB se asigna de forma perezosa en la primera peticion; los tests de kernel tienen 2 fallos de 54 por fallos de driver GPU (no de correctitud); la comparacion con llama.cpp no esta disponible.
- El paquete es una receta Loom que descarga pesos de un GGUF externo, no un modelo independiente; la disponibilidad depende del repositorio fuente OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/ziouf/Qwen4-35B-A3B-Uncensored-Loom
- Modelo fuente: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF fuente: OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF @ 81a0b3d8
- Issue de ROCm referenciado: ROCm/hrx-system#3624
