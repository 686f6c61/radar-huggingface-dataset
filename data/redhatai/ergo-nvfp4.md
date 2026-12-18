# RedHatAI/Ergo-NVFP4

## Resumen

Ergo-NVFP4 es un checkpoint cuantizado en precision mixta NVFP4/FP8 del modelo Ergo, desarrollado por Amazon-FMR y distribuido por RedHatAI. El modelo base es un transformer de mezcla de expertos (MoE) de 1,1 billones de parametros totales con 55.000 millones de parametros activos, 256 expertos enrutados mas 1 compartido, y una ventana de contexto de 1 millon de tokens. Esta disenado especificamente para ingenieria de software y flujos de trabajo agenticos.

La relevancia de este checkpoint radica en la compresion: reduce el peso de 2,22 TB en BF16 a 598 GB, lo que permite servir un modelo de escala frontera en un unico nodo de 8 GPU NVIDIA Blackwell (B200/B300). Los expertos enrutados, que representan aproximadamente el 95% de los parametros, se cuantizan a NVFP4 (W4A4) mediante GPTQ, mientras que la atencion y el experto compartido se mantienen en FP8. NVFP4 se ejecuta de forma nativa en GPU Blackwell.

El modelo esta orientado a generacion de codigo, razonamiento multi-paso, uso de herramientas y despliegues agenticos de largo horizonte, con soporte de decodificacion especulativa mediante un modelo draft separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (ErgoForCausalLM), 256 expertos enrutados + 1 compartido |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados; FP8_BLOCK (W8A8) en atencion y experto compartido; capas densas, routers, normas, embeddings y LM head sin cuantizar; KV cache BF16 (o FP8 en despliegue) |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | compressed-tensors (safetensors), compatible con vLLM |
| Tamano del checkpoint | 598 GB (frente a 2,22 TB en BF16 y 626 GB en MXFP4) |
| Modelo base | Amazon-FMR/Ergo-bf16 |

## Arquitectura y entrenamiento

Ergo es un transformer de mezcla de expertos con 63 capas de expertos enrutados. Cada capa contiene 256 expertos enrutados mas un experto compartido. Los expertos enrutados se almacenan como tensores 3D apilados por capa y proyeccion (por ejemplo, `layers.N.mlp.experts.up_proj.weight_packed` con forma `[256, 4096, 4096]`).

La cuantizacion se realizo con LLM Compressor y se almacena en formato compressed-tensors. Los expertos enrutados (`up_proj`, `down_proj`; capas 1-63) usan NVFP4 W4A4 con GPTQ y el observador de pesos `nvfp4_expanded_imatrix`, que selecciona escalas de grupo minimizando el error ponderado por importancia de activacion por canal. Las activaciones que entran en los expertos se cuantizan a NVFP4 en tiempo de ejecucion contra una escala global estatica por experto, calibrada sobre el conjunto de calibracion. Se aplico GPTQ a las 32.256 capas lineales de expertos enrutados, sin ningun fallback a round-to-nearest. La atencion (`wqkv`, `wo`) y el experto compartido usan FP8_BLOCK W8A8 con round-to-nearest. Las escalas de grupo son FP8 E4M3 en grupos de 16, con una escala global FP32 por experto. La capa MLP densa de la capa 0, los routers, las normas por experto, los embeddings y el LM head conservan su precision original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 1M de tokens.
- Generacion y razonamiento sobre codigo (etiqueta `coding` en el modelo).
- Razonamiento multi-paso y modo de razonamiento configurable (parser de razonamiento `ergo` en vLLM).
- Uso de herramientas y function calling nativo (`--enable-auto-tool-choice`, `--tool-call-parser ergo`, `--tool-strict-level function`).
- Flujos de trabajo agenticos de largo horizonte (validado con ejecuciones agenticas de 500 instancias).
- Decodificacion especulativa mediante el modelo draft Amazon-FMR/Ergo-dspark (longitud media de aceptacion ~3,8 en decodificacion con lote de 64).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Ingenieria de software asistida: generacion y refactorizacion de codigo en repositorios grandes. La ventana de 1M tokens permite cargar archivos y dependencias extensas en una sola pasada, y las etiquetas `coding` y `moe` indican especializacion en esta tarea.
- Agentes autonomos de programacion: el modelo soporta tool calling estricto y razonamiento multi-paso, lo que permite integrarlo en bucles agenticos que editan codigo, ejecutan pruebas y corrigen errores de forma iterativa.
- Atencion al cliente tecnica automatizada: conversaciones multi-turno con contexto muy largo gracias a la ventana de 1M tokens, manteniendo el historial completo de tickets y documentacion.
- Analisis de repositorios y revision de codigo en CI/CD: el modelo puede procesar diffs y arboles de archivos extensos, y su integracion en vLLM con `--enable-prefix-caching` reduce el coste de prompts repetidos.
- Generacion de codigo en produccion con function calling: integrable en pipelines mediante el parser de herramientas de vLLM, con modo estricto de llamada a funciones para garantizar esquemas validos.
- Despliegue de agentes de larga duracion: validado en ejecuciones agenticas de 500 instancias con decodificacion especulativa, adecuado para tareas que requieren muchas llamadas encadenadas.
- Razonamiento sobre documentacion tecnica extensa: la combinacion de contexto de 1M tokens y modo de razonamiento permite resumir y responder preguntas sobre manuales o especificaciones completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 78 GB de pesos por GPU en un despliegue de 8 GPU con tensor parallelism (TP=8) y expert parallelism. El checkpoint completo ocupa 598 GB.
- GPU recomendadas: NVIDIA B200 o B300 (Blackwell), unico nodo de 8 GPU. NVFP4 requiere GPU Blackwell para ejecucion nativa.
- No cabe en GPU de consumo: el checkpoint de 598 GB y la necesidad de NVFP4 nativo descartan RTX 4090 u otras GPU consumer.
- Opciones de despliegue: vLLM con wheel nightly (0.35.0rc1.dev879 en el momento de la validacion) mas los cambios de loader del PR vllm-project/vllm#74510. Se usa el kernel `trtllm_fp4_block_scale_moe` de FlashInfer para los expertos enrutados.
- Configuracion de referencia: `--tensor-parallel-size 8 --enable-expert-parallel --max-model-len 1048576 --kv-cache-dtype fp8 --max-num-seqs 64 --max-num-batched-tokens 8192 --attention-backend FLASHINFER`.
- Latencia y throughput: no disponibles. Se menciona una longitud media de aceptacion de ~3,8 con decodificacion especulativa DSpark a lote de 64, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-NVFP4 (este) | 1,1T | 55B | 1M | amazon-ergo-open-weight-license | Hugging Face, vLLM nightly |
| Amazon-FMR/Ergo-bf16 | 1,1T | 55B | 1M | amazon-ergo-open-weight-license | Hugging Face (2,22 TB) |
| Checkpoint MXFP4 oficial de Ergo | 1,1T | 55B | 1M | amazon-ergo-open-weight-license | Hugging Face (626 GB) |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fiabilidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia `amazon-ergo-open-weight-license` es de tipo "other"; es necesario revisar sus terminos antes de cualquier uso comercial.
- Soporte de despliegue inmaduro: Ergo no esta aun en una release estable de vLLM; requiere wheel nightly y el diff de cuatro archivos del PR #74510, que era un borrador en el momento de la validacion. Sin esos cambios, los expertos se construyen sin cuantizar y se produce OOM.
- Incompatibilidad conocida: el backend `trtllm-gen` de FlashInfer 0.7.6.post1 falla en prefill ragged bajo carga en sm100; se fuerza `use_trtllm_attention=false`. El autotuner de MoE re-perfila una vez por capa (unos 7 minutos por capa, 63 capas) si no se desactiva con `--disable-flashinfer-autotune`.
- El hook de finalizacion de rutas de Ergo no puede ejecutarse dentro de kernels monoliticos con router fusionado; requiere `require_decomposed_backend=True`.
- Hardware muy especifico: NVFP4 nativo exige GPU Blackwell; no hay ruta de ejecucion en GPU consumer ni en generaciones anteriores.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Ergo-NVFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Modelo draft especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Receta de despliegue vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- PR de vLLM: https://github.com/vllm-project/vllm/pull/74510
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
