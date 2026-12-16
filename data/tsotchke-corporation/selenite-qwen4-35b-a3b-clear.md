# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear

## Resumen

Selenite-Qwen4-35B-A3B-Clear es una versión comprimida sin pérdida del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por Tsotchke-Corporation. No es un modelo nuevo: es el mismo checkpoint BF16 del modelo base, empaquetado en un formato propietario llamado BCTX v2 que reduce el tamaño un 34 % (de 113,65 GB a 74,55 GB) manteniendo una reconstrucción bit a bit idéntica de los 1.466 tensores originales, sin cuantización ni poda.

El modelo base es un Mixture-of-Experts multimodal de 35.000 millones de parámetros totales con 3.000 millones activos, 40 capas, 256 expertos enrutados por capa con top_k = 8, Per-Layer Embeddings, torre de visión y cabezas MTP, con una ventana de contexto de 1 millón de tokens. La relevancia de esta variante es práctica: el BF16 original (105,85 GiB) no cabe en una GPU de 96 GB, mientras que esta versión ocupa 69,43 GiB y deja unos 26 GiB libres para caché KV y activaciones.

La propuesta del autor es un códec CUDA propio (GeoRefine BI-GEMM) que decodifica los pesos comprimidos directamente en GPU con aceleración frente a cuBLAS BF16, de modo que la compresión no solo ahorra memoria, sino que también acelera la decodificación en Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (texto + visión), con Per-Layer Embeddings y cabezas MTP |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (top_k = 8 expertos enrutados de 256 por capa, 40 capas) |
| Longitud de contexto | 1M tokens (segun tags del modelo) |
| Tipos de cuantizacion | No es cuantizacion: compresion sin perdida bit-exacta en BF16 (10,4952 bits por peso); no se listan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | Ingles, chino y multilingue (segun tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCTX v2 (formato propietario comprimido); no es safetensors y transformers no puede cargarlo directamente; requiere restauracion a BF16 o decodificacion con GeoRefine |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 40 capas, 256 expertos enrutados por capa y top_k = 8, complementado con Per-Layer Embeddings, una torre de visión para entrada image-text-to-text y cabezas MTP (multi-token prediction). El checkpoint de referencia citado es la revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb` de Qwen/Qwen4-35B-A3B.

Esta variante no ha sido reentrenada ni ajustada: es una transformacion de formato. El proceso de empaquetado y verificacion roundtrip completo tardo 400,5 segundos en un host `g4-standard-96` (unos 264 MiB/s de rendimiento sobre el padre), y la verificacion SHA-256 confirma 1.466 de 1.466 tensores identicos al original, con 0 discrepancias. La compresion alcanza aproximadamente el 99,8 % del techo Shannon IID medido para pesos BF16 (1,5275x-1,5286x), lo que indica que el codificador se acerca al limite teorico de compresion sin perdida para estos datos. La innovacion tecnica destacable es el codec CUDA `bi_gemm_sm120_context` (GeoRefine), que decodifica los frames BCTX directamente en GPU durante el calculo, con kernels fusionados para MoE de 9 ranuras (8 expertos enrutados + 1 compartido).

## Capacidades

- Generacion de texto, razonamiento, programacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Multimodal image-text-to-text: procesamiento de imagenes junto con texto mediante la torre de vision incluida en los tensores comprimidos.
- Modo agente y razonamiento multi-paso, segun los tags `agentic` y `reasoning`.
- Conversacion multi-turno con ventana de contexto de hasta 1 millon de tokens.
- Capacidades multilingues: ingles, chino y otros idiomas.
- Multi-token prediction (MTP) para decodificacion acelerada.
- Compatibilidad declarada con vLLM, MLX y llama-cpp (segun tags), aunque la carga directa en transformers no es posible sin restaurar el checkpoint.
- Decodificacion bit-exacta en GPU con el runtime GeoRefine, con 7 de 7 clases de matrices verificadas sin flips de bits.

## Casos de uso

- Despliegue en una sola GPU de 96 GB: el caso principal. Permite servir el modelo completo en BF16 en una unica NVIDIA RTX PRO 6000 Blackwell o similar, donde el checkpoint original de 105,85 GiB no cabe. El espacio libre (26,16 GiB) se reserva para cache KV y activaciones.
- Atencion al cliente automatizada con contexto largo: la ventana de 1M tokens permite mantener historiales extensos y documentacion de producto en el mismo prompt, con conversaciones multi-turno sin truncar.
- Analisis de documentos e imagenes: al soportar image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados combinados con texto de referencia.
- Generacion de codigo asistida en pipelines de desarrollo: las capacidades de coding y agentic permiten integrarlo en herramientas de autocompletado o revision, siempre que se despliegue con el runtime GeoRefine o tras restaurar el BF16.
- Razonamiento multi-paso para tareas de investigacion: el modo de razonamiento y el contexto de 1M tokens son adecuados para sintesis de articulos, comparativas tecnicas o analisis de repositorios completos.
- Servicio de inferencia de alto rendimiento: con el codec GeoRefine en Blackwell se miden 94,37 tok/s por usuario con M = 1 y hasta 8.026,3 tok/s agregados con M = 128 (solo GEMMs de pesos activos), lo que permite atender cargas concurrentes en un solo nodo.
- Evaluacion comparativa sin perdida de calidad: al ser bit-exacto, sirve para validar pipelines de compresion o para reproducir resultados del modelo base con menor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos medidos que si aparecen son de compresion y rendimiento de inferencia:

| Medicion | Resultado | Ambito |
|---|---:|---|
| Tamano padre / paquete | 113.651.836.779 / 74.549.622.251 bytes; 1,524513x (10,4952 bpw) | Inventarios completos con metadatos |
| Payload de tensores padre / paquete | 113.646.523.896 / 74.546.603.977 bytes; 1,524503x | Payload de tensores y frames |
| Verificacion bit-exacta | 1.466 / 1.466 tensores exactos (0 discrepancias) | Roundtrip completo con SHA-256 |
| Empaquetado + verificacion | 400,5 s (~264 MiB/s) | Host g4-standard-96 |
| Proximidad al techo Shannon IID BF16 | ~99,8 % del techo 1,5275x-1,5286x | Pesos BF16 de Qwen4-35B-A3B |
| Residencia en una GPU de 96 GB | Cabe (69,43 GiB / 95,59 GiB, 26,16 GiB libres) | El padre BF16 (105,85 GiB) no cabe |

Rendimiento de decodificacion en NVIDIA RTX PRO 6000 Blackwell 96 GB (GEMMs de pesos activos, 40 capas):

| Usuarios concurrentes (M) | GeoRefine Clear (ms/tok) | Por usuario (tok/s) | Agregado (tok/s) |
|---:|---:|---:|---:|
| 1 | 10,60 | 94,37 | 94,4 |
| 8 | 10,71 | 93,41 | 747,3 |
| 16 | 10,69 | 93,57 | 1.497,1 |
| 32 | 11,47 | 87,20 | 2.790,3 |
| 64 | 13,77 | 72,61 | 4.647,0 |
| 128 | 15,95 | 62,71 | 8.026,3 |

Por matriz (cold-HBM M = 1, 100 % bit-exacto): `lm_head` (248.320 x 2.048) 544,77 us frente a 695,45 us de cuBLAS BF16 (1,28x, 1.867,1 GB/s efectivos); `down_proj` MoE fusionado de 9 ranuras 28,63 us frente a 72,51 us (2,53x, coste marginal del experto compartido de 2,17 us); `gate_up` MoE fusionado 41,79 us frente a 93,91 us (2,25x).

## Requisitos de hardware

- VRAM para inferencia: 69,43 GiB para los pesos comprimidos en una GPU de 96 GB, con 26,16 GiB libres para cache KV y activaciones. El checkpoint BF16 restaurado requiere 105,85 GiB, por lo que no cabe en una sola GPU de 96 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB (medida y verificada). Para el BF16 restaurado hacen falta dos GPU de 96 GB o una H100/H200/B200 con 141 GB o mas (no verificado en la informacion disponible).
- GPU de consumo: no cabe en ninguna GPU consumer (24 GB o 48 GB) en BF16 ni en el formato comprimido; no se documentan cuantizaciones alternativas.
- Opciones de despliegue: runtime GeoRefine con kernel CUDA `bi_gemm_sm120_context` (`georefine-context-fast-runtime`); tags que declaran compatibilidad con vLLM, MLX y llama-cpp; transformers no puede leer los frames BCTX directamente y requiere restaurar a BF16.
- Almacenamiento: 74,55 GB para el paquete comprimido mas 113,65 GB si se restaura el BF16.
- Latencia y throughput: 10,60 ms/token y 94,37 tok/s por usuario con M = 1 en Blackwell 96 GB (solo GEMMs de pesos activos, sin incluir atencion ni KV cache); 62,71 tok/s por usuario y 8.026,3 tok/s agregados con M = 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Clear | 35B totales / 3B activos (MoE) | 1M | BCTX v2 comprimido bit-exacto; Apache 2.0 | Hugging Face (276 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | 1M | safetensors BF16; Apache 2.0 | Hugging Face, modelo de referencia |
| Alternativas de 35B MoE de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al propio modelo base: misma calidad bit a bit, 1,524513x menos tamano y decodificacion nativa en GPU hasta 2,53x mas rapida que cuBLAS BF16 en las clases de matrices medidas. No se proporcionan datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo nuevo ni afinado: hereda integramente los sesgos, riesgos de alucinacion y limitaciones del modelo base Qwen/Qwen4-35B-A3B.
- El formato BCTX v2 es propietario y no lo lee `transformers.from_pretrained`; sin el runtime GeoRefine hay que restaurar primero el BF16, lo que exige 113,65 GB de disco y tiempo de conversion.
- El ecosistema de despliegue (vLLM, MLX, llama-cpp) solo aparece en los tags; no se documentan instrucciones ni niveles de soporte verificados para esos backends.
- Las mediciones de rendimiento son parciales: cubren GEMMs de pesos activos y no incluyen atencion, KV cache, torre de vision ni overhead de servidor, por lo que el throughput real de extremo a extremo sera menor.
- Las mediciones se limitan a una NVIDIA RTX PRO 6000 Blackwell 96 GB con CUDA 12.9; no hay datos para Ampere, Hopper ni otros aceleradores.
- No se ofrecen cuantizaciones adicionales (GGUF, AWQ, GPTQ), de modo que el despliegue en hardware con menos de 96 GB no esta cubierto.
- La licencia Apache 2.0 permite uso comercial, pero el codigo del codec GeoRefine y sus condiciones de uso no se detallan en la informacion disponible.
- La ficha del repositorio tiene pocas descargas (276) y likes (8); el proyecto es reciente (creado en diciembre de 2026) y con poca validacion externa.
- La model card no incluye evaluaciones de calidad, seguridad ni sesgos; no hay garantia independiente de que el roundtrip bit-exacto se reproduzca en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recibos de benchmarks citados en la model card: `qualification/qwen4_35b_a3b_clear_v3_blackwell_bench.json`, `qualification/qwen4_35b_a3b_clear_v4_moe9_blackwell_bench.json` y `qualification/qwen4_35b_a3b_clear_blackwell_bench.json` (en el repositorio del modelo)
- Manifiesto del paquete: `package/manifest.json` (SHA-256 `77f2b305d30382ee3bb76ad331d9581e2d2ad08991128d1694f4da8f8e50cc7d`)
