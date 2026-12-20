# thestashthai/BrackWhale-Tiny-Preview

## Resumen

BrackWhale-Tiny Preview es un derivado de cuantización y optimización de inferencia del modelo `inclusionAI/Ling-3.0-tiny`, desarrollado por el usuario thestashthai. Se trata de una arquitectura híbrida `bailing_hybrid` de tipo MoE con 7.900 millones de parámetros totales y 1.300 millones activos por token, adaptada específicamente para ejecutarse en la NVIDIA RTX 5070 (12 GB GDDR7, arquitectura Blackwell `sm_120`) mediante un fork del motor de inferencia Basalt.

El modelo combina cuantización NVFP4 en los expertos MoE enrutados, FP8 E4M3FN en el tronco denso sensible y BF16/F32 en embeddings, proyecciones MLA, normalizaciones y routers. Sobre esa base se aplica un proceso de curación QAT con 2 millones de tokens etiquetados para reducir la degradación introducida por la cuantización. El repositorio incluye dos variantes de decodificación especulativa: un drafter desacoplado de autodifusión y un sidecar denso DFlash 2 con selector bilineal rank-256.

Es relevante ahora porque demuestra una co-diseño hardware/runtime orientado a ejecutar un modelo MoE de 7,9B con contexto de 131.072 tokens en una GPU de consumo de 12 GB, alcanzando velocidades de decodificación muy superiores a `llama.cpp` con cuantización UDx-Q3 y manteniendo exactitud token a token frente a la generación autoregresiva sin especulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid`: 24 capas (18 KDA de atención recurrente lineal delta + 6 Gated MLA en capas 3, 7, 11, 15, 19, 23); capa 0 MLP denso SwiGLU (I=4608); capas 1-23 MoE con 128 expertos enrutados top-8 (`noaux_tc` sigmoid) + 1 experto compartido (I=512) |
| Parametros totales | 7,9B |
| Parametros activos | 1,3B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (E2M1 con escalas de bloque UE4M3 de 16 elementos + escala global FP32) en expertos MoE enrutados; FP8 E4M3FN por fila en tronco denso; BF16/F32 en embeddings, MLA, normas y routers; KV cache NVFP4 nativo en Basalt |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor `.basalt` v2 (blobs de experto v6); repositorio de 13,4 GB |

## Arquitectura y entrenamiento

El modelo base es `inclusionAI/Ling-3.0-tiny` con arquitectura `bailing_hybrid`: 24 capas, de las cuales 18 son KDA (atención recurrente lineal delta) y 6 son Gated MLA. La capa 0 es un MLP denso SwiGLU con dimensión intermedia 4608; las capas 1 a 23 son MoE con 128 expertos enrutados top-8 mediante router sigmoide `noaux_tc` (I=512) más un experto compartido (I=512). La dimensión oculta es H=1536 y el vocabulario V=157.184. El contexto máximo es de 131.072 tokens.

La cuantización aplica NVFP4 a los 2.944 expertos enrutados (8.832 matrices, 3,91 GB) con escalas de bloque UE4M3 de 16 elementos y escala global FP32. El tronco denso sensible (proyecciones KDA, MLP denso de capa 0, expertos compartidos y `lm_head`, 181 matrices) usa FP8 E4M3FN por fila con escalas FP32. Embeddings, proyecciones MLA, normas y routers permanecen en BF16/F32. La curación QAT (`runs/nvfp4-heal-2m`, fusionada a escala 1,0) entrenó 2 millones de tokens etiquetados procedentes de trazas de `Ling-3.0-flash` contra los expertos NVFP4 congelados, usando kernels MoE fusionados de Blackwell `sm_120`, LoRAs rank-64 en MLA y expertos compartidos y LoRAs rank-16 en routers (15,6 millones de parámetros entrenables), con destilación Top-20 K3 fusionada más entropía cruzada y anclaje KL neutro BF16 (`anchor_w=0.1` cada 5 pasos, pico de 7,96 GB de VRAM).

El repositorio incluye dos aproximaciones de decodificación especulativa: (A) un drafter de autodifusión LoRA Pass-0 con tabla de donantes BWDN v1 de 2/3-gramos en RAM de host (2,72 GB) y (B) un sidecar denso de 5 capas Lite DFlash 2 con anillo KV deslizante de 2080 celdas y selector bilineal rank-256 (24M), con latencia de borrador de 0,450 ms y 5,08 GiB de tamaño total del paquete.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 131.072 tokens.
- Razonamiento y matemáticas: el autor reporta rendimiento en tareas de matemáticas con 859,5 tok/s de media en decodificación especulativa.
- Generación de código: reportado con 828,5 tok/s de media y pico de 927,2 tok/s en el conjunto de evaluación del autor.
- Decodificación especulativa integrada con dos arquitecturas de borrador (autodifusión desacoplada y sidecar DFlash 2).
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada; el autor menciona evaluación en categoría `tools` en las tablas de KLD.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (thinking): no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Inferencia local de alta velocidad en GPU de consumo: el modelo está diseñado para caber en una RTX 5070 de 12 GB con 6,18 GiB de VRAM a 128K de contexto, lo que permite desplegar un MoE de 7,9B con contexto largo en un equipo de escritorio.
- Generación de código asistida en editor o IDE: con 828,5 tok/s de media en tareas de código y decodificación especulativa exacta (sin deriva autoregresiva), es adecuado para autocompletado y generación de bloques de código con baja latencia percibida.
- Procesamiento de documentos largos: los 131.072 tokens de contexto y el KV cache NVFP4 (+304 MiB de 8K a 128K frente a +930 MiB en `llama.cpp` f16) permiten resumir, extraer y responder preguntas sobre documentos extensos sin truncar.
- Razonamiento matemático y resolución de problemas: el rendimiento reportado en matemáticas (859,5 tok/s de media, pico de 953,1 tok/s) lo hace apto para pipelines de resolución paso a paso con presupuesto de latencia ajustado.
- Servicio de chat multi-turno con contexto largo: la ventana de 128K y el prefill de 6,6K tok/s a 128K (19,9 s frente a 45,7 s en `llama.cpp`) permiten mantener conversaciones extensas con historial completo.
- Evaluación e investigación de cuantización: el repositorio incluye tablas de KLD frente a BF16 y frente a `Ling-3.0-flash`, lo que lo convierte en un banco de pruebas para estudiar el impacto de NVFP4 + QAT en modelos MoE híbridos.
- Despliegue en entornos con restricciones de memoria: el paquete recomendado ocupa 5,08 GiB en disco y 6,18 GiB de VRAM a 128K, adecuado para servidores con GPUs de 12 GB o para inferencia en estaciones de trabajo compartidas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Decodificación código (4×256 avg) | 828,5 tok/s (pico 927,2 tok/s; 3,69× avg / 4,13× pico vs `llama.cpp` UDx-Q3 ~224 tok/s) |
| Decodificación matemáticas (4×256 avg) | 859,5 tok/s neural / 851,7 tok/s +suffix (pico 953,1 tok/s; 3,83× avg) |
| Decodificación prosa (4×256 avg) | 519,5 tok/s neural / 509,3 tok/s +suffix (pico 686,7 tok/s; 2,32× avg) |
| Barrido de contexto largo (1K → 128K, `--kv nvfp4`) | 533,4 → 560,2 (8K) → 432,9 (64K) → 355,7 tok/s (128K); 2,14–2,56× vs `llama.cpp` UDx-Q3 |
| Prefill (1K → 128K) | 21,4K → 6,6K tok/s (19,9 s a 128K vs 45,7 s en `llama.cpp`; 2,09–2,30× más rápido) |
| VRAM a 128K | 6.333 MiB (6,18 GiB) |
| Exactitud especulativa | 25/25 Gate A/B sin deriva autoregresiva (`--spec 8` idéntico token a token a `--spec 0`); 0 errores en Compute Sanitizer `memcheck`/`synccheck` |
| KLD vs BF16, stock PTQ NVFP4-FP8 | 0,0433 (code) / 0,0640 (wiki) / 0,1110 (tools) / media 0,0728 |
| KLD vs BF16, healed NVFP4-FP8 (2M QAT) | 0,0590 (code) / 0,0920 (wiki) / 0,1134 (tools) / media 0,0881 |
| Eval vs `Ling-3.0-flash` (240 items), stock PTQ | NLL 0,4155 · KL 0,3071 · Top-1 Acc 86,93% |
| Eval vs `Ling-3.0-flash` (240 items), healed QAT | NLL 0,3875 · KL 0,2725 (600 items: 0,3830 / 0,2628) |

## Requisitos de hardware

- VRAM estimada: 6,18 GiB (6.333 MiB) a 128K de contexto con el paquete recomendado DFlash 2; 5,95 GiB (6.097 MiB) con el paquete Draft desacoplado.
- GPU objetivo: NVIDIA RTX 5070 (12 GB GDDR7, Blackwell `sm_120`). El modelo está co-diseñado para esta arquitectura.
- Cabe en GPU de consumo: sí, en RTX 5070 de 12 GB; no se dispone de datos para otras GPU de consumo.
- Opciones de despliegue: motor Basalt (fork `tyoung515-svg/BrackWhale` sobre `jesdga95/basalt`), con contenedor `.basalt` v2; no se dispone de soporte documentado para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: borrador DFlash 2 con 0,450 ms de latencia plana; decodificación de 355,7 tok/s a 128K y 560,2 tok/s a 8K; prefill de 6,6K tok/s a 128K; tiempo de arranque `READY ~1,2 s`.
- Memoria de host: el paquete Draft requiere 2,72 GB de tabla de donantes mapeada en RAM (`mmap`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrackWhale-Tiny Preview | 7,9B totales / 1,3B activos | 131.072 | NVFP4 + FP8 + BF16/F32 | MIT | Hugging Face (preview) |
| `inclusionAI/Ling-3.0-tiny` (base) | 7,9B totales / 1,3B activos | 131.072 | BF16 (modelo original) | no disponible | Hugging Face |
| `Ling-3.0-flash` (referencia de destilación) | no disponible | no disponible | no disponible | no disponible | no disponible |
| `thestashthai/Ling-3.0-tiny-NVFP4-Basalt` | 7,9B totales / 1,3B activos | 131.072 | NVFP4 + FP8 (PTQ y QAT 2M) | MIT | Hugging Face |

## Limitaciones y advertencias

- Estado preview: el autor lo etiqueta como "End-of-Day Snapshot" del 20-21 de diciembre de 2026; no es una versión estable ni validada en producción.
- Dependencia de hardware: requiere arquitectura Blackwell `sm_120` y el motor Basalt; no es portable a GPUs Ampere, Ada ni a runtimes estándar sin adaptación.
- Degradación por cuantización: la curación QAT reduce la KLD frente a BF16 en evaluación (NLL 0,3875 frente a 0,4155; KL 0,2725 frente a 0,3071), pero la KLD media frente a BF16 empeora ligeramente en la variante curada (0,0881 frente a 0,0728 en stock PTQ) en las categorías code, wiki y tools.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin verificación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación.
- Sesgos: no se han publicado análisis de sesgos en la información disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `inclusionAI/Ling-3.0-tiny` tiene licencia no disponible en la información proporcionada, por lo que conviene verificar la compatibilidad antes de uso comercial.
- Los benchmarks reportados proceden del autor y están orientados a throughput en una GPU concreta; no sustituyen a evaluaciones independientes de calidad.
- El paquete Draft desacoplado tiene latencia de borrador variable (3,3–8,65 ms) y requiere 2,72 GB de RAM de host adicional.

## Enlaces

- Hugging Face: https://huggingface.co/thestashthai/BrackWhale-Tiny-Preview
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio hermano NVFP4-Basalt: https://huggingface.co/thestashthai/Ling-3.0-tiny-NVFP4-Basalt
- Colección BrackWhale 1.0: https://huggingface.co/collections/thestashthai/brackwhale-10-6b281ce78ba8e5954265a5a6
- Motor BrackWhale (fork Blackwell): https://github.com/tyoung515-svg/BrackWhale
- Motor Basalt original: https://github.com/jesdga95/basalt
- Documentación de la arquitectura `bailing_hybrid`: https://github.com/tyoung515-svg/BrackWhale/blob/main/docs/models/bailing_hybrid.md
