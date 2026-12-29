# pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit

## Resumen
Qwen3.5-9B-DeltaSoftmax-MLX-4bit es una cuantizacion a 4 bits en formato MLX de `pgg3/Qwen3.5-9B-DeltaSoftmax`, un derivado de `Qwen/Qwen3.5-9B` al que se ha aplicado la tecnica de atencion Delta-Softmax. La publica el autor pgg3 (Ping Guo y colaboradores en el articulo asociado) el 12 de diciembre de 2026 y esta orientada a Apple Silicon con 16 GB o mas de memoria unificada.

El problema que aborda es el crecimiento del estado KV en contextos largos: Delta-Softmax sustituye la retencion completa por una borrado selectivo de claves con atencion tipo cosine spherical-cap umbralizada, de modo que el runtime Metal mantiene un coste declarado de 0,0 B por token entre 4K y 262K tokens. El paquete pesa 4,82 GiB con 4,605 bpw y alcanza un pico de 5,84 GB con prompt corto.

Es relevante ahora porque demuestra que un modelo de 9B puede atender contextos de hasta 262K tokens en un Mac sin depender de un pool de memoria proporcional al contexto, y porque la build incluye una verificacion empirica en M3 Ultra (88,9-92,9 tok/s) junto con benchmarks BF16 frente al Qwen3.5-9B de memoria completa y frente a StreamingLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 con atencion Delta-Softmax (qwen3_5_delta_softmax) |
| Parametros totales | 9B (modelo base Qwen/Qwen3.5-9B); recuento sin verificar, no inferir tamano de pesos a partir de el |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262K tokens verificados en la build MLX (escalado 4K-262K) |
| Tipos de cuantizacion | 4-bit affine con `group_size=64`; kernels `erase_kernel` (120 tensores) en FP32; existe build MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 5,2 GB; pesos 4,82 GiB a 4,605 bpw |

## Arquitectura y entrenamiento
La build cuantiza el backbone de `Qwen/Qwen3.5-9B` a 4-bit affine con `group_size=64` en formato MLX y conserva en FP32 los 120 tensores del `erase_kernel` (SHA-256: c42917f6...), necesarios para la operacion de borrado selectivo. Sobre ese backbone se anade un runtime Metal propio que incluye un shader `mx.fast.metal_kernel` de supervivencia de paginas por SIMDgroup y una `DeltaSoftmaxPagedCache` que declara 0,0 B/tok entre 4K y 262K tokens.

La innovacion tecnica central es Delta-Softmax Attention: borrado selectivo de claves mediante umbralizado en un casquete esferico coseno, con paginacion (`max_pages`, paginas `B=16`) y eviccion automatica de borradores tras la etiqueta think. Existe un modulo FP32 independiente de 130 MB y una integracion opcional con HorizonKV (v0.5.1+) para volcar paginas frias a NVMe L4. Los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto y conversacion multi-turno sobre el backbone Qwen3.5-9B.
- Recuperacion de hechos persistentes en contextos largos: el autor reporta 100 % de recall en tareas passkey bajo un limite forzado de 64 paginas (1.024 tokens) por capa.
- Atencion de contexto largo con memoria constante: 0,0 B/tok declarados entre 4K y 262K tokens.
- Eviccion automatica de contenido de borrador tras la etiqueta think, lo que reduce el estado retenido en razonamiento visible.
- Compatibilidad con `mlx-lm` mediante el fork `pgg3/mlx-lm` (rama `feat/delta-softmax-qwen35`).
- Uso de paginacion con tope configurable (`max_pages`) y, opcionalmente, deriva a NVMe L4 con HorizonKV.
- Idiomas, tool calling y capacidades de agente: no disponibles en la informacion proporcionada.

## Casos de uso
- Analisis de documentos largos en un Mac: el modelo procesa hasta 262K tokens con pico de 5,84 GB en prompt corto, adecuado para revisar contratos, informes o codigo extenso en local sin GPU dedicada.
- Asistente personal con memoria persistente: la retencion de hechos clave bajo borrado selectivo permite mantener hechos del usuario en sesiones largas sin que el estado KV crezca.
- Evaluacion de tecnicas de atencion y memoria: util como referencia reproducible para investigadores que comparan Delta-Softmax frente a StreamingLLM o atencion completa con el conjunto LongBench v2 y RULER.
- Prototipado en Apple Silicon: con MLX y `mlx-lm`, sirve para desarrollar aplicaciones de inferencia local en M3/M3 Ultra sin dependencias CUDA.
- Procesamiento por lotes en equipos con RAM limitada: al mantener un pico de 7,12 GB bajo un tope de 64 paginas por capa (3.952 tokens totales), encaja en maquinas de 16 GB.
- Escenarios con hechos frios excedidos: combinado con HorizonKV en NVMe, permite conservar paginas frias fuera de RAM con recuperacion lossless (diferencia maxima de logit float32 de 0,000000 cuando `n_cold_pages == 0`).
- Investigacion de razonamiento: la eviccion automatica de borradores tras la etiqueta think es aplicable a pipelines que necesitan contabilidad estricta de memoria durante cadenas de razonamiento largas.

## Benchmarks y rendimiento

| Benchmark | Delta-Softmax 4bit/FP32 (segun config.) | Referencia |
|---|---|---|
| LongBench v2 (2048 MB) | 54,87 % | Qwen3.5-9B memoria completa: 53,28 % |
| LongBench v2 (sin tope) | 55,47 % | - |
| LongBench v2 (pool 640 MB) | 46,92 % | StreamingLLM: 38,77 % |
| EvalScope 5 tareas (sin tope) | 80,13 % | Qwen3.5-9B: 77,60 % |
| EvalScope 5 tareas (2048 MB) | 78,86 % | - |
| RULER 128K, 500 prompts NVIDIA | 68,34 % | StreamingLLM: 28,25 % (+40,09 pts) |
| RULER 128K, 500 prompts (2048 MB) | 78,99 % | Memoria completa: 94,00 % |

Notas de rendimiento declaradas: 88,9-92,9 tok/s en M3 Ultra con MLX 0.32.5 y pico de 5,84 GB en prompt corto; 7,12 GB de pico bajo un tope de 64 paginas por capa en 3.952 tokens totales; estado de 689 MB en 262K con pool de 640 MB (12,0x menor). Los benchmarks de referencia son en BF16, no en la cuantizacion 4-bit.

## Requisitos de hardware
- Apple Silicon con al menos 16 GB de memoria unificada (Mac M-series); el autor indica explicitamente "16 GB+ Macs".
- Pesos: 4,82 GiB a 4-bit (4,605 bpw); pico de 5,84 GB con prompt corto y 7,12 GB con tope de paginas bajo carga larga.
- GPU recomendadas: Apple M3 Ultra como plataforma verificada; no se proporcionan datos para A100, H100 ni RTX 4090, porque el runtime es Metal/MLX y no CUDA.
- Grosor de modelo: 9B en 4-bit entra en Macs de 16 GB; no hay datos de despliegue en GPUs consumer NVIDIA por ausencia de runtime compatible.
- Despliegue: `mlx-lm` (fork `pgg3/mlx-lm`, rama `feat/delta-softmax-qwen35`); opcionalmente HorizonKV (`ashhart/HKV` v0.5.1+) para deriva a NVMe L4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 88,9-92,9 tok/s en M3 Ultra con MLX 0.32.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit | 9B (4-bit, 4,605 bpw) | 262K | 0,0 B/tok (runtime Metal) | apache-2.0 | MLX, Apple Silicon |
| Qwen/Qwen3.5-9B | 9B | no disponible en la informacion | Crece con el contexto (memoria completa) | no disponible en la informacion | Multiplataforma |
| pgg3/Qwen3.5-9B-DeltaSoftmax (FP32) | 9B | 262K | 0,0 B/tok | apache-2.0 | Modulo FP32 de 130 MB |
| StreamingLLM sobre Qwen3.5-9B | 9B | limitado por ventana de atencion | Ventana fija descartando prefijo | no disponible | Tecnica de inferencia |

La comparativa se limita a las variantes citadas por el autor; no hay datos de otros modelos de 9B con contexto comparable en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion 4-bit introduce perdida de precision frente a la referencia BF16; los benchmarks publicados (LongBench v2, EvalScope, RULER) son en BF16 y no en la build 4-bit.
- El runtime requiere un fork especifico de `mlx-lm` (`pgg3/mlx-lm`, rama `feat/delta-softmax-qwen35`); no es compatible con el ecosistema estandar de `mlx-lm` ni con runtimes CUDA.
- La licencia apache-2.0 se aplica a la build, pero no se confirma en la informacion disponible la licencia del modelo base Qwen/Qwen3.5-9B ni condiciones adicionales para uso comercial.
- El autor indica que el recuento de parametros no esta verificado y que no debe inferirse tamano de pesos ni VRAM a partir de el.
- El pool de memoria tiene un tope fijo: si los hechos persistentes sin borrar superan el cap, la retencion depende de la deriva opcional a NVMe mediante HorizonKV, que anade complejidad de despliegue.
- Bajo tope de 2048 MB, RULER 128K cae a 78,99 % frente al 94,00 % de memoria completa: hay una perdida medible de rendimiento en contextos muy largos.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni comportamiento en tool calling; deben evaluarse por separado antes de un uso en produccion.
- La adopcion es muy baja (84 descargas, 0 likes) y el modelo se publico hace menos de un mes; no hay historial de estabilidad en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modulo FP32 Delta-Softmax: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax
- Build MLX 8-bit: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit
- Articulo: https://arxiv.org/abs/2612.20844
- Pagina del proyecto: https://papers.guo-ping.com/delta-softmax/
- Repositorio GitHub: https://github.com/pgg3/delta-softmax
- Fork de mlx-lm: https://github.com/pgg3/mlx-lm.git (rama `feat/delta-softmax-qwen35`)
- Integracion HorizonKV: https://github.com/ashhart/HKV
- Incidencia de verificacion HorizonKV: https://github.com/ashhart/HKV/issues/20
