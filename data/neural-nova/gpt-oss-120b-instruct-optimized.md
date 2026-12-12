# neural-nova/gpt-oss-120b-Instruct-Optimized

## Resumen

`neural-nova/gpt-oss-120b-Instruct-Optimized` no es un modelo de pesos, sino una receta de despliegue reproducible para servir el modelo `openai/gpt-oss-120b` con vLLM. El repositorio contiene un `Dockerfile` basado en `vllm/vllm-openai:v0.24.0`, un script de lanzamiento con dos configuraciones (baseline y optimizada) y un script de benchmarking automatizado que compara ambas configuraciones sobre una sola GPU NVIDIA H100 de 80 GB.

El modelo subyacente es un transformer causal de tipo Mixture-of-Experts (MoE) disperso con attention sinks, desarrollado por OpenAI. Los pesos de los expertos estan cuantizados en MXFP4, mientras que atencion, normalizaciones, embeddings y router se mantienen en BF16. La receta reporta una mejora de +24,5 % en tokens de salida por segundo (de 364 a 453 tok/s) y una reduccion de aproximadamente el 20 % en coste por token respecto a la configuracion baseline.

La relevancia actual del repositorio es practica: ofrece una via llave en mano para reproducir un benchmark de serving en una unica H100, con flags concretos de vLLM (prefix caching, chunked prefill, async scheduling, FlashAttention) y una metodologia de medicion documentada. Es util para equipos de infraestructura que quieran validar configuraciones de inferencia antes de desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE disperso con attention sinks |
| Parametros totales | no disponible (el nombre del modelo upstream sugiere 120B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la configuracion servida (`--max-model-len 16384`) |
| Tipos de cuantizacion | MXFP4 para pesos de expertos; BF16 para atencion, normas, embeddings y router |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos descargados desde el repo upstream `openai/gpt-oss-120b` (formato no especificado en la model card) |

## Arquitectura y entrenamiento

La model card describe el modelo subyacente como un LM causal MoE disperso con attention sinks. La innovacion de serving documentada no reside en el modelo, sino en la configuracion de vLLM: `--gpu-memory-utilization 0.92`, `--max-num-batched-tokens 32768`, `--max-num-seqs 128`, `--watermark 0.01`, `--block-size 16`, backend `FLASH_ATTN`, prefix caching, chunked prefill, async scheduling y `VLLM_FLOAT32_MATMUL_PRECISION=medium`. Tambien se desactiva el envio de estadisticas de uso mediante `VLLM_NO_USAGE_STATS=1` y `VLLM_DO_NOT_TRACK=1`.

No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla el mecanismo de attention sinks ni la distribucion de expertos. El repositorio no contiene pesos: `vllm serve` los descarga y cachea desde `openai/gpt-oss-120b` al arrancar el servidor.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo upstream `openai/gpt-oss-120b`.
- Serving compatible con la API OpenAI (`/v1/completions`) a traves de vLLM.
- Soporte de prefix caching, util para cargas con prefijos compartidos (system prompts, documentos repetidos).
- Chunked prefill y async scheduling para mejorar el throughput en cargas concurrentes.
- Capacidades especificas del modelo upstream (codigo, matematicas, tool calling, agentes, multilingue) no estan documentadas en esta model card.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Validacion de configuraciones de inferencia: el script `run_benchmark.sh both` arranca servidores baseline y optimizado, los mide y compara, lo que permite evaluar flags de vLLM antes de fijar una configuracion de produccion.
- Despliegue en una unica H100: la receta esta calibrada para 1x H100-80GB con tensor-parallel 1, adecuada para equipos con una sola GPU de gama alta.
- Reproduccion de benchmarks: la metodologia con dataset sintetico `random`, 200 prompts medidos y 10 de warm-up descartados permite auditar las cifras reportadas (+24,5 % tok/s, ~20 % menos coste por token).
- Servicio de completions compatible con OpenAI: el endpoint `/v1/completions` permite integrar el servidor en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de cliente.
- Cargas con prefijos repetidos: la prefix caching habilitada reduce el coste de prefill en escenarios con system prompts largos o contexto documental compartido entre peticiones.
- Contenerizacion en infraestructura existente: el `Dockerfile` basado en `vllm/vllm-openai:v0.24.0` facilita el despliegue en clusters con Docker y montaje de cache de Hugging Face.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 1x H100-80GB con vLLM v0.24.0, concurrencia 16, 200 prompts medidos y 10 warm-ups descartados:

| Metrica | Baseline | Optimizado |
|---|---|---|
| Output tok/s | 364 | 453 |
| TTFT mediana (s) | 14,6 | 11,4 |
| TPOT mediana (ms) | 169 | 127 |
| ITL medio (ms) | 65 | 51 |
| Espera de peticion (media) | 35,1 | 35,2 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: la receta esta disenada para 1x NVIDIA H100 de 80 GB con `--gpu-memory-utilization 0.92`.
- GPU recomendadas: H100-80GB (unica GPU validada en la model card). No se documentan resultados en A100, RTX 4090 u otras.
- GPU de consumo: no se indica compatibilidad con GPUs consumer; el tamano del modelo upstream y la configuracion de memoria sugieren que no cabe en GPUs de 24 GB.
- Despliegue: vLLM v0.24.0 sobre la imagen `vllm/vllm-openai:v0.24.0`, con Docker y montaje de `~/.cache/huggingface` para cachear pesos.
- Throughput: 453 tok/s de salida en configuracion optimizada con concurrencia 16.
- Latencia: TTFT mediana de 11,4 s y TPOT mediana de 127 ms en la configuracion optimizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b (baseline vLLM) | ~120B (segun nombre) | 16.384 tokens servidos | 364 tok/s salida (1x H100) | Apache 2.0 | Hugging Face |
| gpt-oss-120b (receta optimizada) | ~120B (segun nombre) | 16.384 tokens servidos | 453 tok/s salida (1x H100) | Apache 2.0 | Hugging Face |
| Otros modelos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las dos configuraciones documentadas en la propia model card; no se aportan datos de modelos alternativos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de la disponibilidad y del estado del repo upstream `openai/gpt-oss-120b`.
- La model card incluye un TODO sin resolver sobre anadir el valor de licencia del modelo upstream al frontmatter, lo que introduce ambiguedad sobre la licencia efectiva de los pesos.
- Los benchmarks se han medido con un dataset sintetico (`random`), no con cargas reales; los numeros pueden no trasladarse a produccion.
- Los resultados solo estan validados en 1x H100-80GB con tensor-parallel 1; no hay datos para otras GPUs ni para configuraciones multi-GPU.
- No se documentan sesgos, tasas de alucinacion ni limitaciones idiomaticas del modelo upstream.
- El contexto servido esta limitado a 16.384 tokens por `--max-model-len`, independientemente del contexto nativo del modelo.
- La etiqueta `bechmarking` del repositorio contiene una errata; no afecta a la funcionalidad pero indica falta de revision.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neural-nova/gpt-oss-120b-Instruct-Optimized
- Modelo upstream: https://huggingface.co/openai/gpt-oss-120b
- Benchmark fuente: https://www.neural-nova.com/benchmark/gpt-oss-120b
- Imagen base vLLM: `vllm/vllm-openai:v0.24.0`
