# NeuralNotwerk/Qwen4-35B-A3B-Uncensored-MXFP4-W4A8

## Resumen

Qwen4-35B-A3B-Uncensored-MXFP4-W4A8 es una cuantizacion de 4 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una version del Qwen/Qwen4-35B-A3B de Alibaba con los mecanismos de rechazo eliminados mediante ablation direccional. El trabajo lo publica NeuralNotwerk y su unico proposito es cambiar el formato numerico de los pesos: reduce el modelo de 106 GB en BF16 a aproximadamente 60 GB manteniendo la misma funcionalidad.

El modelo base es un Mixture of Experts de arquitectura hibrida que combina atencion clasica con Gated DeltaNet y atencion dispersa, con 256 expertos enrutados y un contexto declarado de hasta 1.048.576 tokens. Esta version cuantizada emplea el esquema compressed-tensors mxfp4-pack-quantized: pesos OCP MXFP4 (valores E2M1 con una escala E8M0 compartida por cada 32 valores) y activaciones FP8 E4M3 con escalas dinamicas por token, lo que se conoce como W4A8.

Su relevancia es doble. Por un lado, demuestra que es viable servir un MoE de gran tamano en GPUs de consumo profesional con 32 GB de VRAM, en concreto la AMD Radeon AI PRO R9700 (RDNA4, gfx1201), mediante un plugin de vLLM especifico. Por otro, ilustra las tensiones entre rendimiento, portabilidad de hardware y las implicaciones eticas de distribuir un modelo sin mecanismos de rechazo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion clasica + Gated DeltaNet + atencion dispersa) sobre transformer, con MTP head |
| Parametros totales | 56.823.261.843 (~56,8 mil millones, segun safetensors) |
| Parametros activos | 35B-A3B implica ~3 mil millones activos por token (dato inferido de la nomenclatura; no confirmado en la informacion disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M); 65.536 tokens recomendado en una sola GPU de 32 GB |
| Tipos de cuantizacion | MXFP4 (pesos) + FP8 E4M3 (activaciones), esquema W4A8; compressed-tensors mxfp4-pack-quantized |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina tres mecanismos de atencion: atencion clasica, Gated DeltaNet (una variante de atencion lineal con estado recurrente) y atencion dispersa con un indexer dedicado. El bloque MoE contiene 256 expertos enrutados mas expertos compartidos, gestionados por un router y compuertas de experto compartido. Incluye ademas una torre de vision (el pipeline es image-text-to-text), una tabla de embeddings n-gram y una cabeza MTP (multi-token prediction). No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset en la documentacion proporcionada.

El proceso de cuantizacion cuantiza las proyecciones de atencion q/k/v/o, las proyecciones de Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj), el experto compartido y los 256 expertos enrutados (tensores fusionados divididos por experto). Se mantienen en BF16 el lm_head, los embeddings, la tabla de embeddings n-gram, la torre de vision, la cabeza MTP, el router, las compuertas de experto compartido, las proyecciones in_proj_a/b y conv1d de DeltaNet, el indexer de atencion dispersa y los mixers de residuo con compuerta. La cuantizacion usa redondeo al mas cercano sin datos de calibracion; por cada bloque de 32 valores el exponente compartido sigue la regla OCP o un paso por encima, el que minimice el error cuadratico. El modelo base incorpora una ablation direccional que elimina los rechazos del Qwen4 original.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante el parametro reasoning_effort y parser de razonamiento qwen4 en vLLM.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision conservada en BF16.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4 (no cuantificadas especificamente en la documentacion).
- Soporte de tool calling y function calling segun las capacidades del modelo base (no detallado en la model card de esta cuantizacion).
- Generacion especulativa mediante la cabeza MTP; el autor reporta que con 1 token de borrador resulto mas lenta de extremo a extremo en su configuracion y la desactivo.
- Contexto largo de hasta 1M tokens, con atencion dispersa para gestionarlo de forma eficiente.
- Ausencia deliberada de mecanismos de rechazo: el modelo atendera peticiones que el original rechaza.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Servicio de inferencia en GPUs AMD RDNA4: el modelo esta disenado y probado para la Radeon AI PRO R9700 con el plugin vllm_r9700_mod, lo que permite montar un endpoint OpenAI-compatible en hardware AMD de 32 GB con hasta 64k de contexto.
- Procesamiento de documentos largos con vision: la combinacion de contexto de 1M tokens y torre de vision permite analizar informes, contratos o expedientes con imagenes intercaladas en una sola pasada.
- Investigacion sobre alineacion y seguridad: al ser un modelo con los rechazos ablacionados, sirve para estudiar el comportamiento de modelos sin filtros, medir la eficacia de la ablation y evaluar riesgos de forma controlada.
- Despliegue en paralelo con dos GPUs: con tensor-parallel 2 y expert-parallel se alcanzan 688 tok/s agregados con 16 peticiones concurrentes, adecuado para entornos de laboratorio con varias R9700.
- Generacion de codigo y asistencia tecnica en pipelines internos: el soporte de tool calling y el modo de razonamiento permiten integrarlo en flujos de CI/CD o asistentes de desarrollo, siempre que el caso de uso tolere la ausencia de rechazos.
- Prototipado de agentes multi-paso: la ventana de contexto larga y la cabeza MTP facilitan tareas de planificacion y uso de herramientas en entornos de investigacion.
- Fine-tuning o evaluacion comparativa de formatos cuantizados: el repositorio incluye el script de cuantizacion, util para reproducir el proceso sobre otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, KL, tasa de rechazo) en la informacion disponible. El autor indica explicitamente que no se ha evaluado formalmente tras la cuantizacion y que solo se comprobo la coherencia de las salidas a mano.

Rendimiento de inferencia medido por el autor en R9700 limitadas a 210 W, grafos por defecto de vLLM, peticiones concurrentes reales de 200 tokens de salida, sin decodificacion especulativa:

| Configuracion | Contexto | 1 peticion | 4 | 9 | 16 | Prefill |
|---|---|---:|---:|---:|---:|---:|
| 2x R9700, TP2 + expert parallel | 1M | 89 tok/s | 283 tok/s | 452 tok/s | 688 tok/s | ~5,3k tok/s |
| 1x R9700 | 64k | 82 tok/s | 241 tok/s | 350 tok/s | 497 tok/s | ~3,0-3,7k tok/s |

El prefill se midio con prompts de 10k a 40k tokens a 64k de contexto. El autor reporta un problema conocido: con 5-8 peticiones concurrentes la decodificacion cae a ~14 tok/s por flujo (grafo de batch 8), en proceso de correccion en el repositorio del plugin.

## Requisitos de hardware

- VRAM: el modelo ocupa unos 60 GB en el formato cuantizado. Una cache KV de 1M tokens requiere ~21 GB adicionales.
- Una sola GPU de 32 GB (R9700) funciona con --max-model-len 65536 y --gpu-memory-utilization 0.92.
- Dos GPUs R9700 permiten contexto de 1M con tensor-parallel 2 y expert-parallel activado automaticamente por la imagen.
- GPU objetivo: AMD Radeon AI PRO R9700 (RDNA4, gfx1201). En otras GPUs el rendimiento depende del soporte de MXFP4 W4A8 en vLLM para ese hardware; el vLLM upstream emula el formato y descarta las activaciones FP8 en el MoE.
- Despliegue: vLLM con el plugin vllm_r9700_mod (imagen Docker incluida). No se mencionan llama.cpp, Ollama ni TGI.
- Variables de entorno criticas en imagenes ROCm vLLM: DEBUG_CLR_DEVICE_ORDERING_EDGE=0 y HSA_ENABLE_IPC_MODE_LEGACY=0 (el plugin las aplica automaticamente); sin ellas los kernels HIP-graph son ~10x mas lentos en RDNA4 y se rompe RCCL entre tarjetas.
- Throughput medido: 82-89 tok/s en una peticion, hasta 688 tok/s agregados con 16 peticiones en dos GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MXFP4-W4A8 | ~56,8B totales (MoE) | 1M | MXFP4 W4A8 | AMD RDNA4 (R9700) | Apache 2.0 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~56,8B totales (MoE) | 1M | BF16 (~106 GB) | GPU de datacenter | Apache 2.0 |
| Qwen/Qwen4-35B-A3B | ~56,8B totales (MoE) | 1M | BF16 | GPU de datacenter | Apache 2.0 |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas de otros fabricantes. No disponible informacion sobre benchmarks comparativos.

## Limitaciones y advertencias

- No hay evaluacion formal de calidad tras la cuantizacion: no se midieron KL, MMLU ni la tasa de rechazo. La coherencia solo se verifico manualmente.
- El autor del modelo base advierte que cuantizar los expertos enrutados a 4 bits podria debilitar la edicion de rechazos; no se ha medido.
- El modelo atendera peticiones que el original rechaza; la responsabilidad de uso recae en el usuario.
- Sesgos: no documentados en la informacion disponible, pero heredados del modelo base y del proceso de ablation.
- Riesgo de alucinacion: no cuantificado; aplican las advertencias generales de los modelos de lenguaje.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Portabilidad: fuera de RDNA4 con el plugin, el soporte de MXFP4 W4A8 en vLLM puede ser emulado o degradado, con perdida de rendimiento o de precision en las activaciones.
- Problema conocido de rendimiento con 5-8 peticiones concurrentes (~14 tok/s por flujo) pendiente de correccion.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo puede implicar obligaciones adicionales segun la jurisdiccion y el caso de uso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-MXFP4-W4A8
- Modelo base (ablation de rechazos): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Plugin de vLLM para RDNA4: https://github.com/NeuralNotwerk/vllm_r9700_mod
- Script de cuantizacion: https://github.com/NeuralNotwerk/vllm_r9700_mod/blob/main/tools/quantize_mxfp4.py
