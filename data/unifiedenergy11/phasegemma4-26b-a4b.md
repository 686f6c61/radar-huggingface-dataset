# unifiedenergy11/PhaseGemma4-26B-A4B

## Resumen

PhaseGemma4-26B-A4B es una distribucion en formato GGUF (cuantizacion Q4_K_M con imatrix) de google/gemma-4-26B-A4B-it, publicada por el usuario unifiedenergy11. El modelo base es un MoE disperso de Google con 26.000 millones de parametros totales y unos 4.000 millones activos, compuesto por 30 capas: 25 de atencion de ventana deslizante de 1024 tokens y 5 capas globales con ventana de 262.144 tokens (256K) y atencion K=V, con 128 expertos y 8 activos por token.

El atractivo de esta ficha no esta en los pesos (que provienen de la cuantizacion UD-Q4_K_M de Unsloth), sino en el parche de motor PhaseAttn v9.0/v10.0 que acompana al repositorio para llama.cpp con backend Vulkan. El autor afirma que, sin reentrenamiento, esta modificacion reduce la KV cache completa de 256K de 5,293 GiB a 0,299 GiB (una reduccion de 17,70x) mediante una memoria fractal de tres niveles y una fusion algebraica K=V de 1,60x. Las cifras estan medidas en una AMD Radeon 8060S con Vulkan 1.4; no hay publicacion independiente que las valide.

Es relevante ahora por su promesa de ejecutar contexto nativo de 256K en GPUs de consumo con 16 GiB, un escenario donde la memoria de la KV cache suele ser el cuello de botella. Conviene leer las cifras con cautela: el repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha, y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso sobre transformer; 30 capas (25 SWA de 1024 tokens + 5 capas globales de 256K con K=V); 128 expertos, 8 activos |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (segun la model card del autor) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | GGUF Q4_K_M UD (imatrix); KV cache en q2/q3/E8 y FP16 segun nivel del motor PhaseAttn |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un MoE con atencion hibrida: 25 capas usan atencion de ventana deslizante de 1024 tokens y 5 capas (indices 5, 11, 17, 23 y 29) emplean atencion global de hasta 256K tokens con K=V, 2 cabezas de KV por capa y 384 dimensiones NoPE exactas en esquema NeoX. Los pesos publicados son la cuantizacion UD-Q4_K_M de unsloth (15,784 GiB), reempaquetada sin modificaciones.

Sobre esos pesos, el autor aplica una modificacion del motor de inferencia llamada PhaseAttn (v9.0 y v10.0) que no requiere reentrenamiento. Sus tres componentes declarados son: (1) una fusion algebraica de K y V en las 5 capas globales que pliega el factor de escala de K en Q y guarda un unico buffer alineado de 640 dimensiones, con FlashAttention sin copia sobre Vulkan; (2) una autocalibracion denominada REM-Thermometer que calcula un sesgo por cabeza a partir de la frontera de precision FP16, activada por defecto y sin banderas manuales; y (3) una memoria fractal de tres niveles (L1 FP16 de 512 tokens, L2 phase_q2 de 8192 tokens y L3 phase_e8 de 256K) que fusiona las tres vias mediante online-softmax y permite escaneos de archivo profundo con enmascaramiento cuantizado. No se dispone de informacion sobre composicion del dataset ni sobre etapas de RLHF o DPO del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles con pipeline text-generation.
- Contexto largo nativo de 262.144 tokens mediante las 5 capas globales del MoE.
- Razonamiento multi-paso y ejecucion de codigo Python verificado por el autor (prueba CODE-EXEC-24 con 22/24 aciertos).
- Aplicaciones de recuperacion sobre contexto largo: el autor reporta 30/30 aciertos en pruebas de 10 agujas a 16K, 32K y 64K, y 9/10 exactos a 122K tokens.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama-cpp.
- El modelo base Gemma 4 A4B-it es de instrucciones; las capacidades de tool calling y function calling del base no se detallan en la informacion disponible.

## Casos de uso

- Analisis de codigo y documentacion extensa: con 256K tokens de ventana, el modelo permite cargar un repositorio mediano o una documentacion tecnica completa sin trocear, siempre que se use el parche PhaseAttn o cualquier backend que gestione ese contexto.
- Atencion al cliente automatizada multi-turno: el contexto largo admite historiales muy extensos y la cuantizacion Q4_K_M mantiene el modelo en 16 GiB de VRAM, apto para despliegue en hardware de consumo.
- Generacion de codigo asistida: el autor mide una mejora de codigo Python en 182,87 s frente a 228,42 s del FP16 de referencia, adecuado para pipelines de CI con validacion automatica.
- Agentes sobre contextos largos: la memoria fractal de tres niveles permite reanudar sesiones largas (restauracion en 1,73 s a 122K tokens segun el autor) sin rehacer el prefill.
- Procesamiento de contratos o informes: el modelo puede resumir o responder preguntas sobre documentos de cientos de miles de tokens si se instancia con el motor modificado.
- Inferencia en portatiles o equipos con GPU integrada potente: la reduccion de KV cache (0,299 GiB a 256K frente a 5,293 GiB) hace viable el contexto largo en una Radeon 8060S o GPUs de 16 GB.
- Investigacion de cuantizacion y memoria: la ficha sirve como banco de pruebas para experimentos de compresion de KV cache y cuantizacion de MoE.

## Benchmarks y rendimiento

Datos publicados por el autor en AMD Radeon 8060S con Vulkan 1.4 y llama-bench (no verificados de forma independiente):

| Prueba | FP16 stock | v9_keqv_q2 | v9_3tier_fractal |
|---|---|---|---|
| KV global a 256K | 5,000 GiB | 0,505 GiB (x11,22) | 0,240 GiB (x20,87) |
| KV total a 256K | 5,293 GiB | 0,517 GiB | 0,299 GiB (x17,70) |
| Huella total modelo + KV 256K | 21,077 GiB | 16,289 GiB | 16,083 GiB |
| Decodificacion 16K (tg32) | 33,28 t/s | 25,83 t/s | 38,26 t/s (+15,0 %) |
| Decodificacion 32K (tg32) | 31,04 t/s | 27,51 t/s | 32,01 t/s (+3,1 %) |
| CODE-EXEC-24 (Python) | 22/24 en 228,42 s | 22/24 en 189,35 s | 22/24 en 182,87 s (-20,0 % tiempo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 15,784 GiB; con KV a 256K el autor reporta 16,083 GiB en su configuracion fractal. Con llama.cpp estandar la KV a 256K anadiria ~5,3 GiB adicionales, lo que eleva el total por encima de 21 GiB.
- GPUs recomendadas: el autor usa una AMD Radeon 8060S con Vulkan 1.4. No hay datos de NVIDIA publicados por el autor; por tamano de pesos, encaja en GPUs con 24 GB (RTX 4090, RTX 3090, L4) con el motor estandar, y en GPUs con 16 GB solo si se aplica la reduccion de KV del parche PhaseAttn.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o, con el parche PhaseAttn, en 16 GB.
- Opciones de despliegue: llama.cpp con backend Vulkan y el parche PhaseAttn (fuente: repositorio jacksonjp0311-gif/phase-attn); otras opciones como Ollama, TGI o vLLM no se mencionan en la informacion facilitada.
- Latencia y throughput estimados: 38,26 t/s a 16K y 32,01 t/s a 32K segun el autor; no hay datos independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PhaseGemma4-26B-A4B | ~25,2B MoE (~4B activos) | 256K | Apache-2.0 | Hugging Face (0 descargas, 0 likes al publicar la ficha) |
| PhaseGemma4-31B (mismo autor) | 31B denso | 256K | Apache-2.0 | Hugging Face |
| PhaseQwen4-35B-A3B (mismo autor) | 35B MoE (~3B activos) | 1M | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it (modelo base) | ~25,2B MoE | 256K | Apache-2.0 | Hugging Face |

No se dispone de datos independientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El proyecto tiene 0 descargas y 0 likes en el momento de la publicacion; no hay revision independiente de las cifras ni del parche.
- El parche PhaseAttn modifica llama.cpp y expone numeros (reduccion de KV, precision en pruebas de agujas, speedups) sin articulo revisado ni evaluacion por terceros.
- Las pruebas de agujas y de ejecucion de codigo son del propio autor y usan un conjunto pequeno (10 agujas, 24 tareas); no sustituyen evaluaciones estandar.
- Riesgo de alucinacion propio de un modelo de 4B activos y cuantizacion Q4_K_M; la cuantizacion puede degradar las tareas de razonamiento mas sensibles.
- El modelo base es de instrucciones y en ingles; el uso comercial esta permitido por Apache-2.0, pero conviene verificar terminos de uso del modelo base de Google en el repositorio original.
- No se detallan datos de entrenamiento, RLHF ni composicion del dataset del modelo base en la informacion suministrada.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/PhaseGemma4-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion origen: unsloth/gemma-4-26B-A4B-it-GGUF
- Motor PhaseAttn (codigo): https://github.com/jacksonjp0311-gif/phase-attn
- Parches incluidos: llamacpp/phaseattn_llamacpp_vulkan_v9_1579b0254.patch y llamacpp/phaseattn_llamacpp_vulkan_v10_1579b0254.patch
- Monografia: paper/physics_of_intelligence_monograph.pdf
- Libro blanco: paper/phase_memory_physics_whitepaper.pdf
- Recibos SHA-256: receipts/phaseattn_v10_intelligence_physics_receipt.json y receipts/phaseattn_v9_fractal_thermodynamics_receipt.json
- Modelos hermanos: https://huggingface.co/unifiedenergy11/PhaseGemma4-31B y https://huggingface.co/unifiedenergy11/PhaseQwen4-35B-A3B
