# solokv/Qwen4-35B-A3B-SoloKV-INT4

## Resumen

Qwen4-35B-A3B-SoloKV-INT4 es una cuantizacion nativa en 4 bits del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario solokv. Su rasgo diferencial no es la cuantizacion de pesos en si, sino la incorporacion de SoloKV: una implementacion de DELOS que colapsa las diez caches KV de atencion del modelo en una unica cache KV global compartida entre capas, manteniendo el 100 % de los tokens historicos sin eviction ni post-entrenamiento.

El objetivo es habilitar contextos de 256K o superiores en GPUs de consumo de 24-32 GB (RTX 3090, 4090, 5090) y en aceleradores de datacenter como A100, L4, H100 o Blackwell, donde una cache KV estandar de 10 capas agotaria la memoria mucho antes. El modelo combina pesos MoE cuantizados con AWQ-W4A16 (derivados de Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-W4A16) con cuatro niveles de compresion de KV co-calibrados (5x, 10x, 20x y 40x), siendo 20x INT4 el nivel por defecto.

Se distribuye en formato safetensors para transformers y vLLM, con activacion automatica mediante el plugin `vllm.general_plugins` sin parchear ficheros, y expone una API compatible con OpenAI para integrarse con agentes de codigo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con 10 capas de atencion full/sparse y cache KV compartida entre capas (SoloKV/DELOS) |
| Parametros totales | 35B nominales (A3B); recuento sin verificar, no inferir tamano de pesos a partir de el |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 256K+ en una sola GPU de 24 GB; pools de hasta 398K tokens en 24 GiB y 3,81M-5,71M tokens en 32 GiB |
| Tipos de cuantizacion | Pesos AWQ-W4A16 (INT4, 4 bits); KV cache en cuatro niveles: 5x (16 bits), 10x (8 bits), 20x (4 bits, por defecto) y 40x (4 bits de medio ancho) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 35,3 GiB en el repo (38,2 GB de tamano total) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, con diez capas de atencion de tipo full y sparse. Sobre esa arquitectura, SoloKV aplica DELOS: en lugar de mantener una cache KV independiente por capa, todas las capas comparten una unica cache KV global desde el primer token. Esto reduce el footprint de KV de 1M tokens de 20,00 GB (cache estandar de 10 capas) a 1,15 GB en el nivel 20x y 0,56 GB en el nivel 40x, es decir, entre 7x y 14x menos que NVFP4.

No hay post-entrenamiento ni eviction de tokens: la compresion se realiza mediante calibracion conjunta de los cuatro niveles de KV compartido con los pesos AWQ-W4A16. El runtime en vLLM 0.36+ incorpora prefill de doble ruta (Dual-Path prefill), MTP nativo (multi-token prediction) y prefix caching con una tasa de acierto del 99,3 % en sesiones de codigo concurrentes. La activacion es automatica via `vllm.general_plugins`, sin necesidad de parchear ficheros de vLLM.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de contexto largo: ventanas de 256K tokens en una GPU de 24 GB y pools de varios millones de tokens en 32 GB.
- Atencion a multiples distractores en tareas de retrieval tipo NIAH (needle-in-a-haystack) hasta 256K.
- Prefix caching con tasa de reutilizacion del 99,3 % en sesiones multi-turno y agentes de codigo.
- MTP nativo para generacion interactiva (213-224 tok/s en un solo stream).
- API compatible con OpenAI en `http://127.0.0.1:8000/v1`, integrable con Cursor, OpenCode, Cline, Roo Code, Cherry Studio y Open WebUI.
- Capacidades de vision: el pipeline declarado en los tags es image-text-to-text, aunque la model card no detalla el uso multimodal.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Agentes de codigo locales con contexto largo: el modelo mantiene sesiones de hasta 48K tokens con prefix caching al 99,3 %, permitiendo 8 sesiones concurrentes en una GPU de 32 GB para herramientas como Cursor o Cline.
- Analisis de repositorios completos: con 256K tokens de contexto en 24 GB se pueden cargar arboles de codigo extensos y hacer preguntas sobre ellos sin fragmentar el contexto.
- Retrieval sobre documentacion extensa: la fidelidad del 100 % en NIAH multi-distractor hasta 256K lo hace adecuado para busqueda semantica sobre manuales o contratos largos.
- Servicio multi-sesion en una sola GPU: en 32 GB caben 14-16 streams concurrentes de 256K, util para atencion al cliente o asistentes internos con muchos usuarios simultaneos.
- Procesamiento de documentos legales o financieros: el contexto largo permite analizar expedientes completos en una pasada, con perplexity autoregresiva de 3,05 (frente a 3,08 del modelo FP8 oficial).
- Despliegue en estaciones de trabajo con GPU de consumo: con offload a RAM del sistema (12-16 GB de VRAM + 48 GB de RAM) se puede servir con contexto de 64K a velocidad de decodificacion reducida.
- Generacion interactiva de codigo con MTP: 213-224 tok/s en un solo stream, adecuado para autocompletado y pair programming.

## Benchmarks y rendimiento

| Metrica | KV estandar 10 capas | SoloKV-FP8 (10x) | SoloKV-INT4 (20x) |
|---|---|---|---|
| NIAH multi-distractor 8K-256K (25 celdas) | 100 % (25/25) | 100 % (25/25) | 100 % (25/25) |
| Perplexity autoregresiva | 3,08 | 3,02 | 3,05 |
| Solapamiento top-5 / deriva KL por paso | no disponible | 99,2 % / 0,027 | 99,5 % / 0,029 |
| Prefill en contexto largo (64K) | 27,4K tok/s | 27,8K tok/s | 28,2K tok/s |
| Decode en batch paginado (B=32) | 1.427 tok/s | 1.475 tok/s | 1.474 tok/s |

| Hardware / escala | KV estandar 10 capas | SoloKV compartida | Impacto |
|---|---|---|---|
| Footprint de KV para 1M tokens | 20,00 GB (~8,0 GB NVFP4) | 1,15 GB (20x) / 0,56 GB (40x) | 7x-14x menor que NVFP4 |
| GPU de 24 GiB (RTX 3090/4090) | 40K max (OOM a 64K+) | 167K-398K tokens | Contexto de 166K-256K+ en una GPU |
| GPU de 32 GiB (RTX 5090) | 0,42M (1 stream de 256K) | 3,81M-5,71M tokens | 14-16 streams de 256K concurrentes |

## Requisitos de hardware

- VRAM recomendada: 24-32 GB para el despliegue estandar sin offload; el repo pesa 35,3 GiB en safetensors, por lo que el modelo completo en VRAM requiere mas de 32 GB si no se usa offload.
- GPUs objetivo: RTX 3090, RTX 4090, RTX 5090 (consumo), A100, L4, H100 y Blackwell (datacenter).
- Modo offload: 12-16 GB de VRAM con al menos 48 GB de RAM del sistema, descargando pesos MoE por PCIe con velocidad de decode reducida y contexto maximo de 64K.
- Cabe en GPU de consumo: si, en RTX 3090/4090 de 24 GB con contexto de 167K-256K, y en RTX 5090 de 32 GB con 14-16 streams de 256K.
- Despliegue: vLLM 0.36+ con plugin `vllm.general_plugins` (activacion automatica), CLI `solokv serve`, y API OpenAI-compatible. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput: prefill de 28,2K tok/s a 64K; decode en batch B=32 de 1.474 tok/s; generacion interactiva de 213-224 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-SoloKV-INT4 | 35B totales / 3B activos | 256K+ en 24 GB | Apache 2.0 | Hugging Face, 35,3 GiB |
| Qwen4-35B-A3B-SoloKV-FP8 | 35B / 3B activos | 256K+ en 36-48 GB | Apache 2.0 | Hugging Face, 56,3 GiB |
| Qwen4-35B-A3B-SoloKV-BF16 | 35B / 3B activos | 256K+ en 80 GB+ | Apache 2.0 | Hugging Face, 106,1 GiB |
| Qwen4-35B-A3B-SoloKV-Caches | no aplica (solo caches) | 256K+ con pesos locales | Apache 2.0 | Hugging Face, 226 MB |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada. Dentro de la propia familia SoloKV, la variante INT4 es la unica que cabe en 24-32 GB de VRAM manteniendo contexto de 256K, a costa de una perplexity ligeramente superior (3,05 frente a 3,02 en FP8) y una deriva KL de 0,029 frente a 0,027.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de la nomenclatura 35B-A3B.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- La cuantizacion INT4 de pesos y KV puede degradar tareas de razonamiento matematico o codigo complejo respecto al modelo BF16, aunque la perplexity y el NIAH se mantienen.
- Riesgo de alucinacion inherente a modelos MoE de este tamano; no se han publicado evaluaciones de factualidad.
- El modo offload (12-16 GB de VRAM) reduce la velocidad de decode por el trafico PCIe y limita el contexto a 64K.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos AWQ derivados deben cumplir tambien sus respectivas condiciones.
- El runtime requiere vLLM 0.36+ y el plugin SoloKV; no se garantiza compatibilidad con versiones anteriores ni con otros motores de inferencia.
- No se documenta soporte explicito de tool calling ni de function calling, lo que puede limitar su uso en pipelines de agentes que dependan de esas capacidades.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-INT4
- Repositorio GitHub: https://github.com/Alexios-M/SoloKV
- Paper DELOS: https://doi.org/10.5281/zenodo.25782297
- ModelScope: https://modelscope.cn/models/MyagentGPT/Qwen4-35B-A3B-SoloKV-INT4
- Documentacion en chino: https://github.com/Alexios-M/SoloKV/blob/main/README_ZH.md
- Caches drop-in: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-Caches
- Variante FP8: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-FP8
- Variante BF16: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos AWQ-W4A16 de origen: https://huggingface.co/Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-W4A16
