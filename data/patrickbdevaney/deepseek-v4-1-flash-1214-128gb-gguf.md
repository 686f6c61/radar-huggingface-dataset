# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-GGUF es una cuantización agresiva del modelo base DeepSeek-V4.1-Flash-1214, un mixture-of-experts (MoE) de aproximadamente 763.000 millones de parámetros, publicada por el usuario patrickbdevaney. El objetivo es empaquetar el modelo en un GGUF de 104,8 GB (6 shards) para que quepa en una única máquina con 128 GB de memoria unificada, concretamente una NVIDIA Jetson AGX Thor, manteniendo entrada de texto, imagen y tool calls.

La reducción se logra mediante poda de expertos (se conservan 312 de 384 expertos por capa, seleccionados por saliencia medida en un corpus de calibración) y un pool de expertos en precisión mixta de aproximadamente 1,77 bits por peso, mayoritariamente IQ1_M. El resultado es un modelo que, según el autor, mantiene una concordancia top-1 de 0,7295 con el modelo sin podar sobre 104.107 tokens de validación, con una KL top-32 de 0,7406.

Su relevancia radica en que demuestra que un MoE de escala frontera puede servirse localmente en hardware de borde con memoria unificada, a costa de requerir un fork específico de llama.cpp (no funciona con llama.cpp estándar, Ollama ni LM Studio) y de rendimientos de decodificación bajos (~8,1 tok/s en modo plano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, 40 capas, 384 expertos enrutados por capa (312 tras poda) |
| Parametros totales | 449.944.496.952 (~450B según metadatos del Hub); el modelo base tiene ~763B |
| Parametros activos | no disponible |
| Longitud de contexto | 16K probado en llama.cpp; el motor CUDA reporta 8K y 200K |
| Tipos de cuantizacion | IQ1_M (mayoría de expertos), precisión mixta ~1,77 bits/peso, NVFP4 (tag), drafter Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards, 104,8 GB) + mmproj bf16 (0,97 GB) + drafter Q8_0 (7,98 GB, opcional) |

## Arquitectura y entrenamiento

El modelo base es un MoE de aproximadamente 763.000 millones de parámetros con 40 capas y 384 expertos enrutados por capa, complementado con dos tablas de búsqueda n-grama Engram de unos 203 GB. La cuantización aplica dos técnicas principales: poda de expertos por saliencia (masa de enrutamiento y norma de salida medidas por dominio sobre un corpus de calibración, con un solver que elige conjuntamente el conjunto de expertos a conservar y la precisión de cada uno bajo un presupuesto fijo de bytes) y un pool de expertos en precisión mixta de ~1,77 bits por peso, con la mayoría en IQ1_M.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base. Como innovaciones destacables, la release incluye un drafter especulativo DSpark (Q8_0) que aporta ~14% de mejora en decodificación, visión mediante mmproj, y la plantilla de chat original del modelo 1214 embebida byte a byte en el GGUF. El autor reporta validaciones "gated" (registradas antes de ver los datos): fidelidad, 20/20 prompts de smoke test, plantilla de chat, fin de turno, drafter y una comprobación de imagen con 12/12.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia del modelo 1214.
- Entrada multimodal de imagen (pipeline image-text-to-text, mediante mmproj bf16).
- Tool calling y tool calls en paralelo, con parseo incluido en el fork.
- Razonamiento multi-paso y uso como agente (soporte de plantilla Jinja y API compatible con OpenAI).
- Decodificación especulativa opcional con el drafter DSpark.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Jetson AGX Thor: el modelo cabe en 128 GB de memoria unificada y sirve una API compatible con OpenAI vía `llama-server`, adecuado para entornos sin conexión a la nube donde la privacidad es requisito.
- Análisis de documentos con imagen: gracias al mmproj bf16 puede procesar capturas, diagramas o documentos escaneados junto con texto, con 16K de contexto probado.
- Agentes con tool calling en pipelines internos: el parseo de tool calls y tool calls paralelos permite integrarlo en flujos de automatización que invocan APIs o funciones locales.
- Prototipado de investigación sobre poda de expertos: el repo documenta el método U312g (saliencia + solver de presupuesto de bytes) y métricas de fidelidad frente al modelo sin podar, útil para estudiar compresión de MoE.
- Evaluación de despliegue en hardware de borde: sirve como referencia práctica de latencia y memoria en Jetson Thor (8,1 tok/s plano, 9,1 tok/s con drafter, 11,6 GiB libres a 16K).
- Generación de código y razonamiento en entornos aislados: aunque no hay benchmarks publicados, el modelo base es de propósito general y el fork soporta las mismas capacidades de chat y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas de fidelidad frente al modelo base sin podar y rendimiento de inferencia:

| Metrica | llama.cpp fork (este repo) | Motor CUDA (repo Thor) |
|---|---|---|
| Decode plano | ~8,1 tok/s (16K contexto) | 24,1 tok/s @ 8K; 22,4 @ 200K |
| Decode especulativo | ~9,1 tok/s (drafter DSpark) | 32,1 tok/s @ 8K |
| Prefill | ~36 tok/s en prompts cortos; lento en largos | 311 tok/s @ 8K |
| KL top-32 al modelo base | 0,7406 | 0,7511 |
| Concordancia top-1 | 0,7295 | 0,7278 |
| Pesos | 104,8 GB GGUF (6 shards) + 0,97 GB mmproj + 7,98 GB drafter | 108,3 GiB + 3,42 GiB overlay |

Las cifras de llama.cpp son medianas sobre 12 prompts con salidas de 256 tokens; el brazo plano llevaba el mmproj cargado y el brazo con drafter no.

## Requisitos de hardware

- VRAM/memoria: ~128 GB de memoria unificada. Probado solo en NVIDIA Jetson AGX Thor (128 GB, CUDA, sm_110). A 16K de contexto, el mínimo de memoria libre observado fue 11,6 GiB en modo plano (con mmproj) y 3,8 GiB con drafter (sin mmproj).
- GPU recomendadas: Jetson AGX Thor (único probado). DGX Spark, AMD Strix Halo 128 GB y Apple Silicon de 128 GB son plausibles pero no están probados; hay recetas en el directorio PORTING del repo.
- Consumer GPU: no cabe en GPUs de consumo convencionales (24 GB o menos); requiere 128 GB de memoria unificada.
- Disco: ~105 GB para el GGUF, más ~203 GB en NVMe local para los dos ficheros de filas Engram, que se construyen una vez desde el modelo base.
- Despliegue: exclusivamente mediante el fork `patrickbdevaney/llama.cpp` (rama `deepseek-v4.1-reap-thor`, tag `v41-1214-u312`) compilado con CUDA (`-DCMAKE_CUDA_ARCHITECTURES=110` para Thor). No funciona con llama.cpp estándar, Ollama ni LM Studio.
- Latencia y throughput: ver tabla de benchmarks (8,1 tok/s plano, 9,1 tok/s con drafter, prefill ~36 tok/s en prompts cortos).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el propio autor compara esta release con su variante para motor CUDA (DeepSeek-V4.1-Flash-1214-128GB-312E-Thor), con los mismos pesos pero ~3x más rápida (24,1 tok/s frente a 8,1 tok/s en decodificación plana) y con 108,3 GiB + 3,42 GiB de overlay en lugar de 104,8 GB de GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-128GB-GGUF (este) | ~450B (metadatos); base ~763B | 16K probado | MIT | GGUF | llama.cpp fork |
| DeepSeek-V4.1-Flash-1214-128GB-312E-Thor | mismos pesos | 8K / 200K | MIT | motor CUDA propio | motor CUDA |
| Modelo base sin podar | ~763B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp; no carga en llama.cpp estándar, Ollama ni LM Studio, lo que limita la portabilidad y el soporte.
- Los ficheros de filas Engram (~203 GB en NVMe) son obligatorios y no se incluyen en el repo; hay que construirlos desde el modelo base.
- Solo está probado en Jetson AGX Thor; otras plataformas de 128 GB (DGX Spark, Strix Halo, Apple Silicon) no están verificadas.
- La cuantización a ~1,77 bits por peso y la poda de 72 de 384 expertos por capa introducen degradación medible: concordancia top-1 de 0,7295 y KL top-32 de 0,7406 frente al modelo sin podar.
- El prefill es lento en prompts largos (~36 tok/s en cortos), lo que penaliza casos de uso con contextos extensos.
- El drafter y el mmproj no pueden cargarse simultáneamente con margen suficiente en el build 1017 (<3 GiB libres juntos).
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; al ser una cuantización de baja precisión, cabe esperar mayor degradación en tareas sensibles a precisión numérica.
- Licencia MIT según los metadatos, pero la licencia del modelo base no se detalla en la información disponible; conviene verificarla antes de uso comercial.
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-GGUF
- Repo variante CUDA (Thor): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-Thor
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Repo de recetas y portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en metadatos; sin URL directa en la información disponible)
