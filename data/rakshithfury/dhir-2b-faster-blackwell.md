# RakshithFury/dhir-2b-faster-blackwell

## Resumen

Dhir-2B-faster-blackwell es una variante optimizada del modelo zenteiq-ai/Dhir-2B, un modelo de lenguaje de 2.030 millones de parametros orientado a generacion de texto y conversacion en ingles y lenguas indias. Lo desarrolla el usuario RakshithFury y su aportacion principal no es un reentrenamiento, sino un motor de inferencia con kernels CUDA y Triton personalizados para la arquitectura Blackwell (sm_120) de NVIDIA, manteniendo los pesos originales en precision completa BF16 sin cuantizacion alguna.

El modelo base Dhir-2B procede de zenteiq-ai y esta disenado para cubrir once idiomas: ingles, hindi, gujarati, bengali, kannada, malayalam, marati, oriya, punyabi, tamil y telugu. Esta variante conserva integramente esos pesos y anade un conjunto de kernels fusionados que reducen el numero de lanzamientos de operaciones en GPU de mas de 1700 a unos 250 por token, con el objetivo de saturar la memoria y la unidad de calculo.

La relevancia actual del repositorio reside en su enfoque de ingenieria: demuestra como, sin tocar los pesos ni recurrir a tecnicas de cuantizacion, se puede multiplicar el rendimiento de un transformer pequeno en hardware Blackwell. Los datos publicados reportan aceleraciones de hasta 6,10 veces en decodificacion con contexto de 16K y de 1,74 veces en tiempo hasta el primer token con prompts largos, medidas de forma estricta en modo eager contra el checkpoint oficial de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GQA 2:1, RMSNorm, RoPE, SwiGLU), con kernels personalizados sm_120 |
| Parametros totales | 2.030.167.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens en los benchmarks publicados (16K) |
| Tipos de cuantizacion | no disponible; el repositorio mantiene BF16 de precision completa sin cuantizar |
| Idiomas soportados | en, hi, gu, bn, kn, ml, mr, or, pa, ta, te |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), con custom_code para transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de aproximadamente 2.000 millones de parametros con atencion de consultas agrupadas (GQA) en proporcion 2:1, normalizacion RMSNorm, embeddings rotatorios (RoPE) y activacion SwiGLU en las capas MLP. El repositorio no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del corpus ni si hubo RLHF o DPO); esa informacion corresponde a la model card de zenteiq-ai/Dhir-2B y no se incluye en la informacion disponible.

La innovacion tecnica de esta variante es el motor de inferencia. Se sustituyen las operaciones de PyTorch por kernels propios: RMSNorm fusionada con suma residual en CUDA C++ para sm_120 (con cargas de 128 bits uint4 y reduccion warp mediante __shfl_xor_sync), fusion de QK-RMSNorm por cabeza con RoPE y escritura directa en la cache KV (eliminando 56 operaciones torch.cat por token), atencion de decodificacion con Split-KV Flash-Decoding (32 splits, 256 bloques sobre 70 SM, atencion conjunta de las dos cabezas Q de cada grupo GQA cargando K y V una sola vez) y atencion de prefill en Triton autotunada con softmax en linea. Ademas se incorporan kernels fusionados de normalizacion, RoPE y SwiGLU, y se precalcula una tabla FP32 de cosenos y senos para RoPE.

## Capacidades

- Generacion de texto conversacional en ingles y diez lenguas indias (hindi, gujarati, bengali, kannada, malayalam, marati, oriya, punyabi, tamil y telugu).
- Razonamiento y generacion de texto general; el modelo base esta etiquetado como text-generation y conversational.
- Capacidades multilingues centradas en el subcontinente indio, con cobertura de scripts devanagari, gujarati, bengali, kannada, malayalam, oriya, gurmuji, tamil y telugu.
- Inferencia de precision completa en BF16 sin perdida de calidad por cuantizacion.
- Aceleracion especifica para hardware Blackwell (sm_120) mediante kernels CUDA y Triton personalizados.
- Soporte de decodificacion por lotes B=1 en las mediciones publicadas; no se documenta tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- Compatibilidad con la libreria transformers mediante custom_code.

## Casos de uso

- Atencion al cliente multilingue en la India: el modelo puede gestionar conversaciones multi-turno en hindi, tamil, bengali y otras lenguas indias, con una ventana de hasta 16K tokens que permite mantener historial extenso de la conversacion sin truncar.
- Despliegue en estaciones de trabajo con GPU Blackwell consumer: gracias a los kernels sm_120, un unico usuario puede obtener mas de 160 tokens por segundo en decodificacion con contexto corto, lo que hace viable la inferencia interactiva en local sin cuantizar.
- Generacion de contenido en lenguas indias de bajos recursos: redaccion de articulos, resumenes o respuestas en gujarati, malayalam u oriya, aprovechando la cobertura linguistica del modelo base.
- Procesamiento de documentos largos en ingles e hindi: con contexto de 16K y un TTFT de aproximadamente 1,05 segundos en prefill de 16K tokens, resulta adecuado para resumir o extraer informacion de informes extensos.
- Prototipado de asistentes conversacionales en produccion: la licencia Apache 2.0 y el formato safetensors facilitan la integracion en pipelines propios y el ajuste fino posterior.
- Evaluacion comparativa de motores de inferencia: el repositorio incluye trazas del PyTorch Profiler, resultados JSON en bruto y auditorias de precision, utiles para reproducir y validar optimizaciones en hardware Blackwell.
- Investigacion en optimizacion de kernels: sirve como referencia tecnica de como fusionar operaciones (RMSNorm, RoPE, SwiGLU, atencion) para reducir lanzamientos de GPU en transformers pequenos.

## Benchmarks y rendimiento

Decodificacion (B=1, eager frente a eager, GPU RTX 5070 Ti Blackwell):

| Longitud de secuencia | Baseline HF eager | Variante Blackwell | Aceleracion | Utilizacion GPU |
|---|---:|---:|---:|---:|
| 128 | 23,57 ms (42,4 t/s) | 5,89 ms (169,7 t/s) | 4,00x | 57,1% a 95,6% |
| 512 | 23,44 ms (42,7 t/s) | 5,92 ms (168,9 t/s) | 3,96x | 57,8% a 96,1% |
| 2.048 | 23,27 ms (43,0 t/s) | 6,29 ms (159,0 t/s) | 3,70x | 73,7% a 96,4% |
| 8.192 | 32,32 ms (30,9 t/s) | 7,28 ms (137,4 t/s) | 4,44x | 87,9% a 96,6% |
| 16.300 | 51,02 ms (19,6 t/s) | 8,37 ms (119,5 t/s) | 6,10x | 89,6% a 97,3% |

Prefill (TTFT, B=1):

| Longitud de prompt | Baseline HF (SDPA) | Variante Blackwell | Aceleracion |
|---|---:|---:|---:|
| 512 | 34,12 ms | 23,92 ms | 1,43x |
| 2.048 | 127,99 ms | 95,56 ms | 1,34x |
| 8.192 | 699,95 ms | 441,52 ms | 1,59x |
| 16.384 | 1.832,07 ms | 1.051,96 ms | 1,74x |

Ganancias por kernel: RMSNorm fusionada 4,9x a 6,4x; QK-RMSNorm + RoPE + escritura KV 14,7x en T=512; atencion de decodificacion 4,2x con contexto 512 y 11,8x con contexto 8K; atencion de prefill 1,85x en S=512 y 2,42x en S=8K. La generacion completa de 128 tokens pasa de 3,00 a 0,76 segundos (3,97x) y la decodificacion de un solo token es 1,58x mas rapida que torch.compile. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 de 2.030 millones de parametros ocupan aproximadamente 4,1 GB; con cache KV y overhead de ejecucion conviene disponer de 6-8 GB de VRAM para contexto corto y de 10-12 GB para contexto de 16K.
- GPU objetivo: los kernels estan escritos especificamente para arquitectura Blackwell sm_120 (por ejemplo, RTX 5070 Ti, RTX 5080, RTX 5090). En GPU Ampere, Ada o anteriores los kernels personalizados no se aprovecharian.
- Cabe en GPU consumer Blackwell: si, la RTX 5070 Ti con la que se midio dispone de 16 GB y ejecuta el modelo en BF16 completo.
- Opciones de despliegue: transformers con custom_code (requerido por los kernels propios); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput medidos en RTX 5070 Ti: 169,7 t/s en decodificacion con contexto 128, 119,5 t/s con contexto 16K, TTFT de 23,92 ms para prompt de 512 tokens y de 1,05 segundos para prompt de 16K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Dhir-2B-faster-blackwell | 2,03 B | 16K (evaluado) | Apache 2.0 | Optimizacion de inferencia en Blackwell |
| zenteiq-ai/Dhir-2B | 2,03 B | no disponible | Apache 2.0 | Modelo base multilingue indic |
| Modelos de ~2B de proposito general | no disponible | no disponible | variable | Comparativa de rendimiento no disponible |

La informacion proporcionada no incluye resultados de calidad comparables frente a otros modelos de tamano similar, por lo que la comparativa se limita al modelo base y a la ausencia de datos de rendimiento de terceros.

## Limitaciones y advertencias

- El repositorio no documenta sesgos conocidos del modelo base; al cubrir lenguas indias, es previsible un sesgo hacia el ingles y el hindi en calidad de generacion, aunque no hay datos que lo confirmen.
- Riesgo de alucinacion propio de un modelo de 2B parametros; no se han publicado evaluaciones de fidelidad factual.
- Los kernels estan especializados en sm_120 (Blackwell); en otras arquitecturas el rendimiento puede degradarse o requerir el camino estandar de transformers.
- No se documenta soporte de tool calling, agentes ni modo thinking; el uso en pipelines agenticos requeriria validacion adicional.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base zenteiq-ai/Dhir-2B.
- Las mediciones se realizaron en una unica GPU (RTX 5070 Ti) y con B=1; el rendimiento con lotes mayores o en configuraciones multi-GPU no esta documentado.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-09) es posterior a la fecha actual de referencia; conviene tratar los metadatos con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RakshithFury/dhir-2b-faster-blackwell
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B
