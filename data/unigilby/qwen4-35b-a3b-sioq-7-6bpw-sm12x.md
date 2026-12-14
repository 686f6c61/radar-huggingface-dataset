# unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x

## Resumen

Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x es una distribucion cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario unigilby. No se trata de un modelo nuevo entrenado desde cero, sino de un reempaquetado en formato SiOQ (Silicon-Optimized Quantization) que combina precision mixta FP6 E2M3 y NVFP4 para maximizar el rendimiento en memoria y la fidelidad numerica sobre hardware NVIDIA Blackwell. El checkpoint mantiene la arquitectura MoE original de 35,9B parametros totales con 3B activos por token, ademas de un codificador de vision en BF16 sin perdida.

La relevancia de esta ficha reside en que el formato SiOQ no emplea safetensors ni GGUF, sino shards propietarios `SIOQ0001` de mmap zero-copy, lo que reduce el tiempo de carga en frio a 28,6 s y permite servir streams de 128K tokens con KV cache en FP4. El modelo esta afinado especificamente para DGX Spark GB10 (`sm_121a`) y GPUs Blackwell `sm_12x`, por lo que no es portable a arquitecturas anteriores sin recompilar los kernels.

El checkpoint incluye un drafter especulativo MTP cuantizado a NVFP4 dentro del propio peso, eliminando la necesidad de descargar un modelo auxiliar. La licencia es Apache 2.0 y el repo pesa 34,1 GB, con 31,71 GiB de pesos efectivos a 7,6 bits por parametro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP integrado |
| Parametros totales | 35,9B (incluye 10,7B de tabla de embeddings n-grama PLE) |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 131.072 tokens (128K) verificados |
| Tipos de cuantizacion | FP6 E2M3 (6,25 bpw) en densos/mixer/lm_head; NVFP4 (group_size=16) en 41 capas expertas MoE y PLE; BF16 en vision encoder; KV cache FP4 E4M3 block16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards `SIOQ0001` v0.8.0 (3 ficheros, 31,71 GiB), 0 ficheros `.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35,9B parametros totales y 3B activos por token, complementada con un codificador de vision para tareas image-text-to-text. Incluye un modulo MTP (Multi-Token Prediction) que actua como drafter especulativo para decodificacion acelerada. La innovacion principal de esta distribucion es el formato SiOQ: un contenedor de pesos con mmap zero-copy, cabeceras CRC32C embebidas y empaquetado de precision mixta por tipo de tensor (FP6 E2M3 para densos, NVFP4 para expertos MoE y tablas PLE, BF16 para vision).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la documentacion proporcionada. La cuantizacion SiOQ no reentrena pesos: empaqueta los originales con verificacion de divergencia KL (0,0000192 frente a BF16 en `lm_head`, con 100% de acuerdo Top-1 y 38,52 dB SQNR). El checkpoint incluye kernels fusionados shared-expert-in-MoE, CUDA decode graphs y streaming mmap de la tabla PLE.

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 128K tokens de contexto.
- Razonamiento y matematicas (suite interna: 97/100 en GSM8K).
- Comprension de conocimiento general (77/100 en MMLU en la suite del autor).
- Capacidades multimodales image-text-to-text con encoder de vision BF16 sin cuantizar.
- Decodificacion especulativa MTP integrada (drafter NVFP4 embebido, sin descarga adicional).
- Seguimiento de instrucciones (20/20 en la suite interna de instructions).
- Long-context retrieval (8/8 en long_context; needle-in-a-haystack PASS a 10K y contexto verificado a 113K–115K).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat multimodal en DGX Spark GB10: el modelo puede atender conversaciones con imagenes y texto simultaneamente gracias al encoder de vision BF16 y a los 131K tokens de contexto, con throughput medido de ~104 tok/s en decodificacion a temperatura 1.0.
- Analisis de documentos largos con imagenes: la ventana de 128K y el KV cache FP4 (1,52 GiB por stream de 128K) permiten procesar informes extensos con figuras en una sola pasada, verificado con needle-in-a-haystack a 10K y contexto de 113K–115K.
- Inferencia de baja latencia en workstations Blackwell: con decodificacion especulativa MTP activada se alcanzan 127,08 tok/s en codigo y 98,09 tok/s en chat en modo greedy, adecuado para asistentes interactivos.
- Despliegue con multiples sesiones concurrentes: `--parallel 4` con 128K de contexto permite servir cuatro conversaciones simultaneas en los 128 GiB de memoria unificada del GB10.
- Recarga rapida de prefijos en produccion: el formato `.sioq-kv` permite recargar prefijos de 4K en 10,60 ms y de 115K en 1,48 s desde NVMe con O_DIRECT, util para cachear system prompts largos entre peticiones.
- Razonamiento matematico asistido: con 97/100 en GSM8K de la suite interna, es adecuado para tutoria o resolucion de problemas paso a paso en entornos educativos o de analisis financiero.
- Generacion de codigo en pipelines: el modelo alcanza 104,05 tok/s en decodificacion de codigo y 127,08 tok/s con MTP greedy, lo que lo hace viable para autocompletado y generacion en IDE sobre hardware Blackwell.

## Benchmarks y rendimiento

Resultados medidos por el autor en NVIDIA DGX Spark GB10 (`sm_121a`, 128 GiB) con `--context 131072 --parallel 4 --vision`:

| Metrica | Resultado |
|---|---|
| Decodificacion T=1.0 c=1 (codigo / chat) | 104,05 / 104,34 tok/s |
| Decodificacion greedy T=0 con MTP (codigo / chat) | 127,08 / 98,09 tok/s |
| Prefill en frio pp2K / pp8K | 3.516 / 3.588 tok/s |
| Prefill a contexto 113K–115K | 3.177,4 tok/s (decodificacion 120,4 tok/s) |
| Carga en frio del modelo | 28,6 s (-23,9% vs safetensors) |
| Recarga `.sioq-kv` desde NVMe (4K / 115K) | 10,60 ms / 1,48 s |
| Suite `quality_suite.py` (228 items) | 202/228 (88,6%) |
| — gsm8k / mmlu / instructions / long_context | 97/100 / 77/100 / 20/20 / 8/8 |
| KL divergence / acuerdo Top-1 (lm_head) | 0,0000192 / 100,0% |
| SQNR lm_head | 38,52 dB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible; los datos anteriores son mediciones internas del autor sobre la suite propia.

## Requisitos de hardware

- VRAM/memoria: 31,71 GiB de pesos en disco; en GB10 con memoria unificada de 128 GiB se sirve con contexto 128K y paralelismo 4. En GPUs discretas Blackwell se requiere al menos ~40 GiB de VRAM para pesos mas overhead de runtime y KV cache.
- GPU objetivo: NVIDIA DGX Spark GB10 (`sm_121a`) y GPUs Blackwell `sm_12x` (workstation). No compatible con Ampere, Ada ni Hopper sin recompilar kernels.
- GPU de consumo: no cabe en RTX 4090 (24 GiB) ni en RTX 5090 (32 GiB) por el tamano de pesos mas KV cache; requiere hardware Blackwell de gama profesional o superior.
- Despliegue: exclusivamente mediante `tensorfold-native` (rama `sioq` de gilby/TensorFold), compilado con Zig 0.17.0 y CUDA 13.0+. No soporta vLLM, llama.cpp, Ollama ni TGI por el formato propietario `SIOQ0001`.
- Latencia y throughput: ver tabla de benchmarks; ~104 tok/s en decodificacion c=1 y ~3.500 tok/s de prefill en GB10.
- Almacenamiento: 34,1 GB de repo; se recomienda NVMe para aprovechar la recarga `.sioq-kv` con O_DIRECT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SiOQ-7.6bpw (este) | 35,9B totales / 3B activos | 128K | SIOQ0001 | Apache 2.0 | Blackwell sm_12x |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Ampere/Ada/Hopper/Blackwell |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de otros fabricantes (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad limitada: los kernels estan compilados para `sm_121a` y `sm_12x`; no funciona en Ampere, Ada ni Hopper sin recompilacion y posiblemente sin ajustes adicionales.
- Ecosistema cerrado: requiere el runtime `tensorfold-native` de la rama `sioq` de TensorFold, con dependencia de Zig 0.17.0 y CUDA 13.0+; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Madurez del formato: `SIOQ0001` v0.8.0 es un formato propietario y reciente, con un unico autor y 35 descargas; riesgo de cambios incompatibles en versiones futuras.
- Idiomas soportados no documentados: no se especifica la cobertura linguistica del modelo base en esta ficha.
- Riesgo de alucinacion: inherente a los modelos generativos; la suite interna reporta 77/100 en MMLU, lo que indica margen de error en conocimiento factual.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime TensorFold (rama `sioq`) debe verificarse por separado en cuanto a su licencia y estabilidad.
- El drafter MTP esta cuantizado a NVFP4 dentro del checkpoint; el drafter DFlash2 opcional del autor RadixArk no es necesario para servir con MTP, pero su calidad puede diferir.
- Verificacion de integridad: los checksums SHA256 excluyen `README.md` y `SHA256SUMS` por diseno, de modo que actualizaciones de documentacion no invalidan la verificacion de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Drafter DFlash2 opcional: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
