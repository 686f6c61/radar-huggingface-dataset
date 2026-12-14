# neural-nova/GLM-5.2-Instruct-Optimized

## Resumen

GLM-5.2-Instruct-Optimized es un repositorio de receta de despliegue, no un modelo con pesos propios. Publicado por el usuario neural-nova bajo licencia MIT, contiene un Dockerfile, un script de lanzamiento y un script de reproducción de benchmarks para servir el modelo upstream zai-org/GLM-5.2 con vLLM sobre GPUs AMD Instinct. El repositorio no aloja pesos: `vllm serve` los descarga directamente del repositorio original de Z.ai al arrancar el servidor.

El modelo subyacente, GLM-5.2, es un LM causal de arquitectura MoE (mixture of experts) con MLA (multi-head latent attention) y atención dispersa dinámica. La receta está afinada para un nodo único de 8x AMD Instinct MI325X de 256 GB, con ROCm 7.2.3 y vLLM 0.25.1+rocm723, y sirve el modelo a una longitud máxima de contexto de 65.536 tokens con `--trust-remote-code`.

Su relevancia actual es práctica: documenta una configuración reproducible y comparada (baseline frente a optimizada) para servir un MoE grande en hardware AMD, un terreno donde las recetas de despliegue escasean frente al ecosistema NVIDIA. Incluye decisiones concretas como KV cache en FP8, prefix caching, scheduling asíncrono y captura de CUDA graphs, además de una omisión deliberada de decodificación especulativa por un deadlock conocido en gfx942 con TP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE causal LM con MLA (multi-head latent attention) y atención dispersa dinámica |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el repositorio no publica el ratio de expertos activos) |
| Longitud de contexto | 65.536 tokens (configurado en la receta) |
| Tipos de cuantizacion | KV cache en FP8 (e4m3); el repositorio no documenta cuantización de pesos |
| Idiomas soportados | no disponible |
| Licencia | MIT (el frontmatter incluye un TODO para añadir la licencia del modelo upstream) |
| Formato de pesos | no disponible en este repositorio; los pesos se descargan del repo upstream zai-org/GLM-5.2 al arrancar |
| Hardware de referencia | 8x AMD Instinct MI325X 256 GB, nodo único |
| Software | ROCm 7.2.3, vLLM 0.25.1+rocm723, imagen base vllm/vllm-openai-rocm:v0.25.1 |
| Paralelismo | Tensor-parallel 8, pipeline-parallel 1, ejecutor distribuido mp |
| Backends de atención | ROCM_AITER_MLA_SPARSE (decode), ROCM_AITER_FA (prefill MLA) |

## Arquitectura y entrenamiento

El modelo upstream es un transformer causal de tipo mixture of experts que emplea multi-head latent attention con atención dispersa dinámica. La receta caracteriza la carga de trabajo como dominada por prefill y limitada por cómputo (compute-bound), lo que justifica las decisiones de tuning orientadas a solapar prefill largo con decode. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica del repositorio no está en el modelo sino en la configuración de servicio: KV cache en FP8 e4m3, reducción de `--gpu-memory-utilization` de 0,95 a 0,90 para dejar margen a la captura de grafos, `--max-num-seqs 256`, `--max-num-batched-tokens 16384`, `--long-prefill-token-threshold 4096` para evitar que los prefills largos bloqueen el decode, prefix caching, scheduling asíncrono, compilación con `cudagraph_mode FULL_AND_PIECEWISE` y tamaño máximo de captura 256, y las variables `VLLM_ROCM_USE_AITER=1` y `VLLM_WORKER_MULTIPROC_METHOD=spawn`. La decodificación especulativa se omite deliberadamente: el único speculator que acompaña a GLM-5.2 es MTP, que sufre un deadlock en gfx942 con TP8 según el issue vllm-project/vllm#48568.

## Capacidades

- Generación de texto y razonamiento con un LM causal de gran escala servido mediante API compatible con OpenAI (`/v1/completions`, `/health`).
- Soporte de contexto largo: 65.536 tokens configurados, adecuado para documentos extensos y conversaciones multi-turno.
- Servicio de alto rendimiento con vLLM: prefix caching, scheduling asíncrono, CUDA graphs y kernels AITER en ROCm.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Reproducción automatizada de benchmarks con `run_benchmark.sh`, que compara baseline y configuración optimizada y emite JSON por ejecución.

## Casos de uso

- Despliegue de GLM-5.2 en infraestructura AMD: la receta permite levantar el modelo con un solo comando Docker sobre 8x MI325X, evitando la configuración manual de vLLM, AITER y ROCm en un nodo multi-GPU.
- Evaluación comparativa de configuraciones de servicio: `run_benchmark.sh both` arranca baseline y optimizado, ejecuta 1.000 prompts en cada uno y genera una tabla comparativa, útil para decidir flags de producción con datos propios.
- Servicio de contexto largo en producción: con 65.536 tokens y prefix caching, encaja en tareas de resumen de documentos extensos, análisis de contratos o conversaciones con historial amplio donde se reutilizan prefijos.
- API compatible con OpenAI para integración en aplicaciones existentes: el endpoint `/v1/completions` permite conectar clientes que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Reproducción de investigación en ROCm: los scripts y logs (`server_baseline.log`, `benchmark_optimized.json`) permiten auditar latencias y throughput en hardware AMD para comparar con resultados publicados en NVIDIA.
- Base para tuning de serving en clústeres AMD: los parámetros documentados (FP8 KV cache, `max-num-batched-tokens`, umbral de prefill largo) sirven como punto de partida para ajustar cargas con distribuciones de longitud distintas a la sintética del benchmark.
- Validación de salud de despliegues: el chequeo con `curl -sf http://localhost:8000/health` y una petición de prueba se integran en pipelines de CI/CD para verificar que el servidor arranca correctamente tras cada cambio de imagen.

## Benchmarks y rendimiento

La model card describe la metodología del benchmark pero no incluye la tabla de resultados en la información proporcionada. Los parámetros de la prueba son:

| Parametro | Valor |
|---|---|
| Framework | vllm bench serve |
| Dataset | random (sintético), range ratio 0,8 |
| Longitud de entrada | 409–3.686 tokens (nominal 2.048, uniforme) |
| Longitud de salida | 51–460 tokens (nominal 256, uniforme) |
| Prompts medidos | 1.000 |
| Warm-ups excluidos | 10 |
| Tasa de peticiones | inf |
| Concurrencia probada | 512 |

No se han publicado resultados numéricos de benchmarks (throughput, TTFT, TPOT) en la información disponible. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones del modelo upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la configuración de referencia usa 8x AMD Instinct MI325X de 256 GB (2 TB agregados) con `--gpu-memory-utilization 0.90`.
- GPUs recomendadas: AMD Instinct MI325X en nodo de 8 GPUs. El backend de atención AITER y el issue de deadlock de MTP referencian gfx942 (familia MI300/MI325).
- GPU de consumo: no disponible; el repositorio no documenta despliegue en GPUs consumer ni cuantizaciones de pesos que lo permitan.
- Opciones de despliegue: vLLM 0.25.1+rocm723 mediante la imagen `vllm/vllm-openai-rocm:v0.25.1`; llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles en la información proporcionada; el script de benchmark está diseñado para medirlos y dejar los JSON en `/workspace`.
- Requisitos de contenedor: `--device=/dev/kfd`, `--device=/dev/dri`, `--group-add video`, `--ipc=host`, `--shm-size 16g` y `--security-opt seccomp=unconfined`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto, rendimiento ni disponibilidad de modelos alternativos que permitan una comparación rigurosa. El propio repositorio solo compara su configuración baseline con la optimizada sobre el mismo modelo upstream.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una receta de servicio. Cualquier uso requiere descargar zai-org/GLM-5.2 del repositorio upstream.
- El frontmatter incluye un TODO sin resolver para añadir la licencia del modelo upstream; la licencia MIT declarada corresponde al repositorio de receta, no necesariamente a los pesos.
- La configuración está validada únicamente en 8x MI325X con ROCm 7.2.3 y vLLM 0.25.1+rocm723; su traslado a otro hardware o versión de software no está verificado.
- La decodificación especulativa está deshabilitada por un deadlock de MTP en gfx942 con TP8 (issue vllm-project/vllm#48568), lo que limita el rendimiento en decode frente a configuraciones con speculator funcional.
- El benchmark usa un dataset sintético con distribución uniforme de longitudes; los resultados no reflejan cargas reales con distribuciones sesgadas.
- No se documentan sesgos conocidos, riesgo de alucinación, limitaciones idiomáticas ni capacidades de tool calling del modelo upstream en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- El script optimizado de la model card contiene una errata (`xport` en lugar de `export`) en el bloque de comandos, que debe corregirse antes de usarlo tal cual.

## Enlaces

- Repositorio del modelo: https://huggingface.co/neural-nova/GLM-5.2-Instruct-Optimized
- Modelo upstream: https://huggingface.co/zai-org/GLM-5.2
- Issue de vLLM sobre el deadlock de MTP en gfx942: https://github.com/vllm-project/vllm/issues/48568
