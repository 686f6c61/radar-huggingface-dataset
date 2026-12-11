# ProCreations/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de alta fidelidad del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations. Se trata de un checkpoint en formato NVFP4 (W4A4, block_size=16) generado con NVIDIA ModelOpt 0.48.0, pensado para servirse con SGLang (rama `qwen4`) y vLLM sobre GPUs Blackwell. El objetivo es reducir el peso de los pesos en VRAM de 72,7 GB (BF16) a 26,4 GB manteniendo una divergencia muy baja respecto al modelo de referencia.

El modelo base es un transformer MoE con 39.858.509.680 parametros totales (segun safetensors) y, segun la model card, arquitectura hibrida que combina 30 capas Gated DeltaNet con 10 capas de Qwen Sparse Attention (QSA), ademas de una tabla de embeddings n-gram PLE de 20,5 GB que se mantiene en disco o RAM de host. La cuantizacion conserva en BF16 sin perdida la "espina dorsal" del modelo (capas lineales, atencion dispersa, indexers QSA, hiperconexiones de 4 flujos, expertos compartidos, routers, embeddings, `lm_head`, torre de vision y los 31 pesos MTP de decodificacion especulativa).

La relevancia actual del checkpoint radica en su perfil de rendimiento: segun los benchmarks del autor en B200 con SGLang, logra una KLD media en 4 dominios de 0,03935 frente a 0,04120 del checkpoint NVFP4 de RadixArk, con una paridad de longitud de tokens de 0,997x respecto a BF16 (sin inflacion de tokens en modo thinking). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention (QSA), hiperconexiones de 4 flujos, torre de vision, cabezas MTP (NextN) |
| Parametros totales | 39.858.509.680 (~39,9 B) |
| Parametros activos | No disponible (el nombre A3B sugiere ~3 B activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, block_size=16) en capas MoE enrutadas; BF16 sin perdida en el resto; tabla PLE en FP8-E4M3 con 128 shards |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint MIXED_PRECISION de ModelOpt, compatible con SGLang y vLLM) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida poco convencional: 30 capas de Gated DeltaNet (familia de modelos de estado recurrente) combinadas con 10 capas de Qwen Sparse Attention con indexers QSA, hiperconexiones de 4 flujos y una torre de vision. Incluye ademas una tabla de embeddings n-gram PLE de 20,5 GB almacenada aparte (disco o RAM de host) y 31 pesos MTP (NextN) para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada.

La cuantizacion se realizo con NVIDIA ModelOpt 0.48.0 mediante optimizacion de escalas por bloque ponderada por Hessiano (`local_hessian` con `fp8_scale_sweep=True`) sobre las 40 capas MoE enrutadas (30.720 proyecciones de expertos), usando 192 secuencias de calibracion multi-dominio de 2048 tokens (~393K tokens en total, cubriendo codigo agentico, ingenieria de software, razonamiento matematico e instrucciones). Se aplico un calibrador de margen de activaciones (`NVFP4ActHeadroomCalibrator`, `anchor_percentile=1.0`, `upper_percentile=99.99`, `rho=16384.0`) para evitar el recorte de valores atipicos y eliminar la inflacion de tokens en modo thinking. La tabla PLE se cuantizo en CPU con su `amax` global real (`amax / 448.0`) para esquivar un bug de ModelOpt con `nn.Embedding` en el grafo.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo thinking (la model card menciona etiquetas think y elimina la inflacion de tokens asociada).
- Codigo y agentic coding: la calibracion cubre dominios de codigo agentico e ingenieria de software.
- Razonamiento matematico: dominio explicito en el conjunto de calibracion.
- Seguimiento de instrucciones (instruction following) como dominio calibrado.
- Vision: la torre de vision se conserva en BF16 sin perdida, por lo que el checkpoint mantiene capacidades multimodales del modelo base.
- Decodificacion especulativa: los 31 pesos MTP (NextN) se actualizan a la release de Qwen del 2026-12-07 y se preservan en BF16.
- Contexto largo: se evalua un dominio de long context de 8K en los benchmarks.
- Tool calling / function calling: no confirmado explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de agentes de codigo en produccion: el checkpoint esta calibrado especificamente en dominios de agentic coding y software engineering, y su perfil NVFP4 permite servir el modelo con 26,4 GB de pesos en VRAM, lo que facilita pipelines de generacion y revision de codigo con tool calling en GPUs Blackwell.
- Razonamiento matematico asistido: la calibracion incluye math reasoning y los benchmarks muestran KLD de 0,02324 en ese dominio, adecuado para asistentes de resolucion de problemas paso a paso con modo thinking.
- Atencion al cliente con contexto largo: el modelo conserva el dominio de long context 8K y la paridad de longitud de tokens (0,997x) evita respuestas infladas, util para conversaciones multi-turno.
- Servicio de inferencia de alto rendimiento en SGLang/vLLM: el checkpoint es drop-in con la rama `qwen4` de SGLang y con vLLM, lo que permite desplegarlo en clusters con B200 y decodificacion especulativa MTP para reducir latencia.
- Procesamiento multimodal con vision: al preservar la torre de vision en BF16, sirve para tareas de comprension de imagenes y documentos sin degradacion por cuantizacion.
- Evaluacion y comparacion de tecnicas de cuantizacion: el autor publica una familia de checkpoints (NVFP4, W4A8, EXL3 a varios bpw) con metricas KLD comparables, util para investigadores que estudian el impacto de la cuantizacion en calidad.
- Sustitucion de BF16 en entornos con VRAM limitada: reduce el peso en VRAM de 72,7 GB a 26,4 GB manteniendo una KLD media de 0,03935, lo que permite ejecutar el modelo en configuraciones de GPU antes inviables.

## Benchmarks y rendimiento

Resultados del autor en Blackwell B200 con SGLang (`qwen4`), KLD contra BF16 en dominios held-out y suite de 48 prompts verificables:

| Checkpoint | Formato | Pesos (VRAM) | PLE (RAM/Disco) | KLD agentic | KLD coding | KLD math | KLD general | KLD 8K | KLD media 4 dom. | Precision 48 prompts | Long. tokens vs BF16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B | BF16 (ref) | 72,7 GB | 41,0 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 | FP8 oficial | 39,7 GB | 20,5 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | NVFP4 W4A4 | 26,4 GB | 20,5 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| ProCreations NVFP4 | NVFP4 W4A4 | 26,4 GB | 20,5 GB | 0,02797 | 0,02855 | 0,02324 | 0,07763 | 0,01948 | 0,03935 | 58,33% (28/48) | 0,997x |
| ProCreations NVFP4-BF16Top4 | NVFP4 + 4 capas BF16 | 31,0 GB | 20,5 GB | 0,02677 | 0,02710 | 0,02387 | 0,07598 | 0,01896 | 0,03843 | 56,25% (27/48) | 1,063x |
| ProCreations NVFP4-W4A8 | W4A8_NVFP4_FP8 | 26,4 GB | 20,5 GB | 0,01865 | 0,01902 | 0,01552 | 0,06633 | 0,01284 | 0,02988 | 52,08% (25/48) | 0,782x |
| ProCreations EXL3 3,05 bpw | EXL3 | 17,3 GB | 15,7 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| ProCreations EXL3 4,5 bpw | EXL3 | 23,3 GB | 15,7 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| ProCreations EXL3 5,05 bpw | EXL3 | 25,4 GB | 20,8 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| ProCreations EXL3 6,05 bpw | EXL3 | 29,4 GB | 20,8 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 26,4 GB (24,6 GiB) de pesos en GPU, mas 20,5 GB (19,1 GiB) de tabla PLE en disco o RAM de host (46,9 GB totales).
- GPUs recomendadas: NVIDIA Blackwell, con B200 como plataforma de referencia de los benchmarks; el formato NVFP4 y el uso de kernels FP8 para KV cache e indexers QSA requieren soporte de arquitectura Blackwell.
- GPU de consumo: no disponible la confirmacion de compatibilidad con RTX 4090 (Ada Lovelace) u otras; el formato NVFP4 esta orientado a Blackwell.
- Opciones de despliegue: SGLang rama `qwen4` (comando de ejemplo en la model card con `--qsa-indexer-dtype fp8_e4m3`, `--kv-cache-dtype fp8_e4m3`, backends FlashInfer para prefill y decode de atencion lineal, `--mamba-ssm-dtype bfloat16`) y vLLM. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles cifras concretas; la model card indica que mantiene el mismo perfil de velocidad MoE NVFP4 40/40 que el checkpoint de RadixArk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | KLD media 4 dom. | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ProCreations/Qwen4-35B-A3B-NVFP4 | ~39,9 B | No disponible | NVFP4 W4A4 | 0,03935 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | NVFP4 W4A4 | 0,04120 | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | No disponible | No disponible | FP8 oficial | 0,02188 | No disponible | Hugging Face |
| ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw | No disponible | No disponible | EXL3 4,5 bpw | 0,02174 | No disponible | Hugging Face |

Frente al checkpoint NVFP4 de RadixArk, esta version mejora la KLD en todos los dominios evaluados con el mismo footprint de VRAM (26,4 GB) y elimina la inflacion de tokens (0,997x frente a 1,042x). Frente al FP8 oficial, el NVFP4 ocupa menos VRAM (26,4 GB frente a 39,7 GB) pero presenta mayor KLD; los checkpoints EXL3 de mayor bpw logran menor KLD a costa de mas VRAM.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce divergencia respecto a BF16: KLD media de 0,03935 en 4 dominios, con mayor degradacion en el dominio general (0,07763) que en coding o math.
- La precision en la suite de 48 prompts cae de 60,42% (BF16) a 58,33% (28/48), una perdida de un prompt respecto a la referencia.
- Requiere hardware Blackwell y kernels especificos; no hay confirmacion de funcionamiento en GPUs de generaciones anteriores.
- La tabla PLE de 20,5 GB debe residir en disco o RAM de host, lo que anade requisitos de almacenamiento y ancho de banda de host.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y sus pesos derivados deben verificarse contra los terminos del autor original.
- El checkpoint depende de la rama `qwen4` de SGLang y de `--trust-remote-code`; la compatibilidad con versiones futuras de vLLM no esta garantizada.
- Los benchmarks proceden del propio autor del checkpoint, no de una evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante NVFP4 + 4 capas BF16: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4
- Variante NVFP4 W4A8: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-W4A8
- Variante EXL3 3,05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3 4,5 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 5,05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3 6,05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
