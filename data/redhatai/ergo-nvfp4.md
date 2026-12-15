# RedHatAI/Ergo-NVFP4

## Resumen

Ergo-NVFP4 es un checkpoint cuantizado en precisión mixta NVFP4/FP8 del modelo Ergo, un transformer de mezcla de expertos (MoE) de 1,1 billones de parámetros totales y 55.000 millones de parámetros activos, desarrollado por Amazon-FMR y cuantizado por RedHatAI. El modelo base está diseñado específicamente para ingeniería de software y flujos de trabajo agénticos, con una ventana de contexto de 1 millón de tokens y 256 expertos enrutados más un experto compartido.

La relevancia de esta versión reside en la compresión: el checkpoint ocupa 598 GB frente a los 2,22 TB del modelo en BF16 y los 626 GB del checkpoint oficial MXFP4, lo que reduce los requisitos de memoria en más de un 70 % y permite servir el modelo en un único nodo de 8 GPU Blackwell (B200) con unos 78 GB de pesos por GPU. La cuantización se realizó con LLM Compressor en formato compressed-tensors, aplicando NVFP4 (W4A4) a los expertos enrutados y FP8 (W8A8) a la atención y al experto compartido.

El modelo está validado en vLLM sobre 8x NVIDIA B200 con paralelismo tensorial y de expertos, e incluye soporte para decodificación especulativa DSpark con el draft Amazon-FMR/Ergo-dspark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (transformer MoE) |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados; FP8_BLOCK (W8A8) en atención y experto compartido; capas densas, routers, normas, embeddings y LM head sin cuantizar; KV cache BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors, compressed-tensors |
| Tamano del checkpoint | 598 GB |
| Modelo base | Amazon-FMR/Ergo-bf16 |
| Expertos | 256 enrutados + 1 compartido |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos con 256 expertos enrutados y un experto compartido por capa, con 64 capas (los expertos enrutados ocupan las capas 1 a 63). Los expertos enrutados representan aproximadamente el 95 % de los parámetros totales. La cuantización aplicada en este checkpoint es mixta: los expertos enrutados (`up_proj`, `down_proj`) usan NVFP4 W4A4 con grupos de 16 y escalas FP8 E4M3, más una escala global FP32 por experto, cuantizados mediante GPTQ con el observador `nvfp4_expanded_imatrix` (32.256 capas lineales, ninguna con fallback a round-to-nearest). El experto compartido y las proyecciones de atención (`wqkv`, `wo`) usan FP8_BLOCK W8A8 con round-to-nearest. Las activaciones que entran a los expertos se cuantizan a NVFP4 en tiempo de ejecución contra una escala global estática por experto calibrada sobre el conjunto de calibración. Los routers, las normas de salida por experto, los embeddings y el LM head mantienen su precisión original.

Los expertos enrutados se almacenan como tensores 3D apilados por capa y proyección, por ejemplo `layers.N.mlp.experts.up_proj.weight_packed` con forma `[256, 4096, 4096]`. El modelo base fue creado con LLM Compressor sobre 8x H200 (DDP, un proceso por GPU). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Programación y tareas de ingeniería de software (el modelo está etiquetado como `coding`).
- Flujos de trabajo agénticos y razonamiento multi-paso.
- Tool calling y function calling, con parser de herramientas específico en vLLM (`--tool-call-parser ergo`, `--tool-strict-level function`).
- Modo de razonamiento con parser dedicado (`--reasoning-parser ergo`).
- Contexto largo de hasta 1M tokens, con soporte de prefix caching.
- Decodificación especulativa mediante DSpark con el draft Amazon-FMR/Ergo-dspark (longitud media de aceptación ~3,8 en decodificación con batch 64).
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Ingeniería de software asistida en producción: el modelo puede generar, revisar y refactorizar código en repositorios grandes gracias a su ventana de 1M tokens, que permite incluir múltiples ficheros y contexto de proyecto completo en una sola petición.
- Agentes autónomos de resolución de incidencias: con tool calling y razonamiento multi-paso, puede encadenar llamadas a herramientas (búsqueda en código, ejecución de tests, consulta de APIs) para resolver tareas de extremo a extremo; la model card menciona una ejecución agéntica de 500 instancias validada en vLLM.
- Atención al cliente técnica automatizada: el contexto de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar.
- Generación de código en pipelines de CI/CD: integrado vía servidor vLLM con tool calling estricto, puede actuar como paso de revisión o corrección automática en flujos de integración continua.
- Análisis de bases de código completas: la ventana de 1M tokens permite cargar monorepos o documentación técnica extensa para responder preguntas de arquitectura y dependencias.
- Asistente de investigación y documentación: con razonamiento y contexto largo, puede sintetizar documentación técnica extensa y generar informes estructurados.
- Servicio de inferencia de alto rendimiento: desplegado en 8x B200 con paralelismo de expertos y decodificación especulativa, adecuado para cargas concurrentes (hasta 64 secuencias simultáneas según la configuración validada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card menciona que la configuración de despliegue descrita produjo "los resultados de evaluación" y enlaza a la receta en recipes.vllm.ai/Amazon-FMR/Ergo, pero no incluye las cifras en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 598 GB; en el despliegue validado con TP=8 sobre 8x NVIDIA B200 se reparten ~78 GB de pesos por GPU.
- GPU recomendadas: NVIDIA Blackwell (B200, B300), necesarias para ejecutar NVFP4 de forma nativa. La validación se realizó en un nodo de 8x B200; la receta de referencia usa el preset single-node de B300.
- No cabe en GPU de consumo: el tamaño del checkpoint (598 GB) excede con mucho la VRAM de cualquier GPU consumer (RTX 4090, etc.).
- Opciones de despliegue: vLLM (rueda nightly 0.35.0rc1.dev879 o posterior, con un parche de loader que RedHatAI está subiendo a upstream). El soporte de Ergo no está aún en una release estable de vLLM. No se mencionan opciones como llama.cpp u Ollama.
- Configuración de servicio validada: `--tensor-parallel-size 8 --enable-expert-parallel --max-model-len 1048576 --enable-prefix-caching --async-scheduling --attention-backend FLASHINFER --kv-cache-dtype fp8 --max-num-seqs 64 --max-num-batched-tokens 8192`.
- Decodificación especulativa: compatible con Amazon-FMR/Ergo-dspark (`--speculative-config` con método dspark, 8 tokens especulativos, backend FLASH_ATTN), con longitud media de aceptación ~3,8 a batch 64.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible. Se advierte de que el autotuner de MoE de FlashInfer puede tardar ~7 minutos por capa (63 capas) en el arranque si no se usa `--disable-flashinfer-autotune`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Ergo-NVFP4 | 1,1T totales / 55B activos | 1M | NVFP4 + FP8 (598 GB) | amazon-ergo-open-weight-license | Hugging Face; vLLM nightly + parche |
| Amazon-FMR/Ergo-bf16 | 1,1T totales / 55B activos | 1M | BF16 (2,22 TB) | amazon-ergo-open-weight-license | Hugging Face |
| Checkpoint oficial MXFP4 de Ergo | 1,1T totales / 55B activos | 1M | MXFP4 (626 GB) | amazon-ergo-open-weight-license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La ventaja de la versión NVFP4 frente a la MXFP4 oficial es un menor tamaño (598 GB frente a 626 GB) y el uso nativo en GPU Blackwell; frente a BF16, la reducción es de 2,22 TB a 598 GB.

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; no hay soporte multilingüe declarado.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fiabilidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia `amazon-ergo-open-weight-license` (categoría "other"): es necesario revisar los términos completos antes de cualquier uso comercial; no se detallan restricciones concretas en la información disponible.
- El soporte en vLLM no está en una release estable: requiere la rueda nightly y un parche de loader (mapeo de nombres transformers→vLLM, carga de expertos apilados, `require_decomposed_backend=True` para los expertos NVFP4 modulares de TRT-LLM y adjuntado de los ids de routing top-k). Sin el parche, los expertos se construyen sin cuantizar y se produce OOM.
- `use_trtllm_attention` está forzado a desactivado porque el prefill ragged de trtllm-gen de FlashInfer 0.7.6.post1 falla en sm100 bajo carga.
- El autotuner de MoE de FlashInfer puede añadir ~7 minutos por capa en el arranque si no se desactiva.
- El checkpoint está almacenado como tensores 3D apilados por capa, lo que puede complicar la carga en herramientas distintas de vLLM con el parche correspondiente.
- No cabe en hardware de consumo; el despliegue requiere un nodo de 8 GPU Blackwell.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Ergo-NVFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Draft de decodificación especulativa: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Receta de despliegue: https://recipes.vllm.ai/Amazon-FMR/Ergo
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Ruedas nightly de vLLM: https://wheels.vllm.ai/nightly
