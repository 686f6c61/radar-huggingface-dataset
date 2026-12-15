# q-project/Inkling-2-Mini-QVolta

## Resumen

Inkling-2-Mini-QVolta es una conversión cuantizada del modelo Inkling-2-Mini de Thinking Machines Lab, un MoE de 26.400 millones de parámetros (3.400 millones activos, 128 expertos con top-8) con arquitectura de transformer con bucles: las 12 capas centrales de las 24 totales se ejecutan tres veces compartiendo pesos, combinando atención local (ventana de 1024 tokens) y global. El repositorio, publicado por q-project, empaqueta el modelo en un único archivo `.qv` de 9,89 GiB con expertos a 3 bits (GPTQ), atención a 5 bits y embeddings a 4 bits, lo que permite ejecutar un modelo de 26,4B en una Tesla V100 de 16 GB con contexto de hasta 256K tokens.

La relevancia de esta ficha radica en que demuestra una ruta de despliegue de modelos MoE grandes en hardware antiguo (V100, CPU con AVX2) mediante un motor propio en C++20/CUDA llamado Q-Volta. No obstante, es una release de investigación: el archivo solo carga en Q-Volta (no en transformers, vLLM ni llama.cpp), la cuantización a 3 bits introduce degradación medible y no se han evaluado calidad en tool calling, código ni contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped transformer): 24 capas, 12 centrales ejecutadas 3 veces con pesos compartidos; atención local (ventana 1024) y global |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 3,4B (128 expertos, top-8) |
| Longitud de contexto | 256K tokens (hasta ~580K con KV cache int4 en 16 GB) |
| Tipos de cuantizacion | Expertos 3 bits (GPTQ, grupo 128, metadatos 8 bits), atención 5 bits, embedding/unembedding 4 bits, normas/router/conv/loop gates fp16/fp32; KV cache int4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.qv` (contenedor propio de Q-Volta: cabecera + índice JSON de tensores + datos en bit-planes) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 128 expertos y top-8, donde las 12 capas centrales de las 24 totales se ejecutan tres veces con pesos compartidos (looped transformer). Combina atención local con ventana de 1024 tokens y atención global, lo que permite manejar contextos muy largos con coste computacional reducido. El checkpoint original ocupa 19,5 GB en NVFP4/MXFP8.

La conversión de q-project re-cuantiza los expertos a 3 bits mediante GPTQ con una matriz Hessiana reducida hacia la agrupada (grupo 128, metadatos de 8 bits), calibrada con 8.192 tokens de activaciones del propio modelo de referencia sobre wikitext y código. La atención pasa a 5 bits y los embeddings a 4 bits. El repositorio incluye además dos sidecars opcionales: un tower de visión (ViT de 23 capas, fp16, 0,639 GB) y un drafter MTP block-8 (matrices a 5 bits) para decodificación especulativa exacta.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso mediante arquitectura looped transformer.
- Contexto largo: hasta 256K tokens verificados con passkey retrieval (8K, 32K, 128K, 256K).
- Capacidad de visión opcional mediante sidecar (`image_url`), con tokens de imagen = ceil(h/40) × ceil(w/40).
- Decodificación especulativa exacta mediante sidecar MTP (salida bit-idéntica a greedy).
- Inferencia en GPU (CUDA) y CPU (AVX2).
- Soporte de tool calling: no evaluado en esta release.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Despliegue de modelos MoE grandes en hardware legacy: una Tesla V100 de 16 GB puede ejecutar un modelo de 26,4B con contexto de 256K a 120 tok/s de decode, lo que permite reutilizar infraestructura de centros de datos con GPUs antiguas sin adquirir H100.
- Procesamiento de documentos largos en local: con 256K tokens de contexto y passkey retrieval verificado, el modelo puede resumir o extraer información de contratos, informes o bases de código extensas en una sola pasada.
- Inferencia en CPU para entornos sin GPU: el backend AVX2 con 32 hilos alcanza 11 tok/s de decode y ~70 tok/s de prefill, adecuado para prototipado o despliegues de baja concurrencia.
- Análisis de imágenes con el sidecar de visión: el tower ViT procesa imágenes de 224×224 en 5,5 ms en V100 (186 ms a 1024×1024), útil para clasificación o descripción de imágenes en pipelines locales.
- Investigación en cuantización extrema: el repositorio publica métricas de NLL held-out (+0,016 nats/token frente al original) que sirven como referencia para estudiar el impacto de cuantizar expertos MoE a 3 bits.
- Servidor de inferencia con contexto masivo: con KV cache int4 y ~580K tokens de contexto en 16 GB, puede servir consultas sobre corpus muy grandes sin truncar.
- Decodificación acelerada con MTP: el drafter sidecar ofrece entre 0,55x y 1,73x de speedup sobre greedy según el texto, útil para reducir latencia en generación interactiva.

## Benchmarks y rendimiento

| Metrica | Original (referencia) | Q3A5 (este archivo) | 4-bit expertos (12,7 GiB) |
|---|---|---|---|
| NLL held-out (nats/token) | 1,4479 | 1,4643 (+0,016) | 1,4636 |
| NLL README (nats/token) | 1,7561 | 1,7620 (+0,006) | 1,7824 |
| Top-1 greedy vs referencia (4 prompts) | — | 32/32, 32/32, 32/32, 29/32 | — |
| Error absoluto medio de logit top-20 | — | 1,33 (máx. 10,3) | — |

Rendimiento en Tesla V100-SXM2-16GB (Xeon E5-2683 v4), KV cache int4:

| Escenario | Resultado |
|---|---|
| Decode (prompt 31 tokens, 256 nuevos) | 120 tok/s |
| Prefill (prompt 16.045 tokens) | 1.924 tok/s; decode 111 tok/s |
| Decode a ctx 25 / 4K / 32K / 128K / 256K | 122 / 114 / 101 / 76 / 57 tok/s |
| Prefill a 4K (chunk 4096) | 2.764 tok/s |
| Prefill a 256K | 766 tok/s (334 s) |
| CPU AVX2, 32 hilos | decode 11 tok/s, prefill ~70 tok/s |
| Visión (encoder V100) | 5,5 ms (224×224), 23 ms (512×512), 186 ms (1024×1024) |
| MTP speedup vs greedy | 0,55x a 1,73x |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,89 GiB para el archivo de texto; 0,60 GiB adicionales para visión; 0,25 GiB para MTP.
- GPU recomendadas: Tesla V100-SXM2-16GB (hardware de referencia de los benchmarks); cualquier GPU con ≥12 GB de VRAM y soporte CUDA.
- Cabe en consumer GPU: sí, en tarjetas de 16 GB (RTX 4080/4090, RTX 5080) con contexto reducido; con KV cache int4 se alcanzan ~580K tokens en 16 GB.
- Opciones de despliegue: exclusivamente el motor Q-Volta (`qv_server`) en C++20/CUDA; no compatible con transformers, vLLM ni llama.cpp.
- Latencia y throughput: 120 tok/s de decode en V100; 1.924 tok/s de prefill en prompt de 16K; 11 tok/s en CPU AVX2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-QVolta | 26,4B MoE (3,4B activos) | 256K (hasta ~580K) | Apache 2.0 | Solo Q-Volta |
| Inkling-2-Mini (original) | 26,4B MoE (3,4B activos) | 256K | Apache 2.0 | Hugging Face (19,5 GB NVFP4/MXFP8) |
| Qwen3.8-27B-QVolta | 27B | no disponible | Apache 2.0 | Solo Q-Volta |

## Limitaciones y advertencias

- Es una release de investigación, no un reemplazo directo del checkpoint original.
- La cuantización a 3 bits de los expertos introduce degradación medible (+0,016 nats/token en NLL held-out; error de logit notable en el top-20).
- Solo carga en Q-Volta; incompatible con transformers, vLLM y llama.cpp.
- Calidad en tool calling, código y contexto largo no evaluada.
- Solo soporta inglés.
- La visión es opcional y con deriva: en CUDA los tokens greedy coincidieron con la referencia fp32 en 9 de 32 pasos (31 de 32 en CPU) en un prompt de imagen.
- El path de log-scaling por encima de 8K tokens solo se verificó a nivel de módulo de atención, no en el modelo completo.
- No soporta WebP, HEIC ni vídeo; GIF solo primer frame.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero la degradación de calidad y la falta de evaluación en tareas de producción deben considerarse antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/q-project/Inkling-2-Mini-QVolta
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del motor: https://github.com/Q-Project-LM/q-volta
- Benchmarks: https://github.com/Q-Project-LM/q-volta/tree/main/benchmarks/results
- Modelo relacionado: https://huggingface.co/q-project/Qwen3.8-27B-QVolta
