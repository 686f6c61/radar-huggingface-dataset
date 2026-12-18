# TheUnderscore/Swift-Qwen4-35B-A3B-LiberShift-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-NVFP4 es una cuantizacion en precision mixta NVFP4/FP8 del modelo akumaburn/Swift-Qwen4-35B-A3B-LiberShift, un finetune de tipo MoE de la familia Qwen4 con 35B de parametros totales y 3B activos por token (segun la nomenclatura A3B del identificador). El autor de la cuantizacion es TheUnderscore y el modelo base es un finetune "abliterated" y "uncensored" con arquitectura MoE multimodal (pipeline image-text-to-text). La cuantizacion reduce el checkpoint BF16 original de 114,1 GB a 47,4 GB manteniendo en BF16 las capas de atencion, embeddings, normas, lm_head, MTP y hyper-connections.

El interes practico de esta version es que hace viable ejecutar un MoE de 35B en hardware SM70 (V100) mediante 2x V100-16GB con tensor parallelism 2, usando el runtime ReVolta, que soporta la configuracion `modelopt_mixed` que vLLM estandar no puede cargar en SM70. La tabla n-gram (PLE/Engram), de aproximadamente 20 GB, se fija en RAM del host y el KV cache largo se gestiona con offloading a host. Es una ficha orientada a despliegues de inferencia en GPU de generacion anterior con requisitos de memoria muy ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) multimodal image-text-to-text, con MTP y hyper-connections |
| Parametros totales | 35B (segun nomenclatura del identificador; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 131072 tokens en la configuracion de ejemplo (`--max-model-len 131072`) |
| Tipos de cuantizacion | NVFP4 (float4, grupo 16) en expertos MoE; FP8 E4M3 per-tensor en tabla n-gram; BF16 en atencion, embeddings, normas, lm_head, MTP y hyper-connections |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo transformers, 46,9 GB) con `hf_quant_config.json` y `quantization_config` en `config.json` |

## Arquitectura y entrenamiento

El modelo base es un finetune de Qwen4-35B-A3B, una arquitectura MoE con 35B parametros totales y 3B activos. Incluye mecanismos adicionales como MTP (multi-token prediction, usado aqui para decodificacion especulativa con 3 tokens), hyper-connections y una tabla n-gram (PLE/Engram) de aproximadamente 20 GB que actua como memoria de n-gramas. El finetune de origen esta marcado como "abliterated" y "uncensored", lo que implica que se han eliminado o reducido los mecanismos de rechazo del modelo original.

La cuantizacion se realizo con `nvidia-modelopt` 0.48.0 mediante cuantizadores de tensor (`NVFP4QTensor.quantize` y `FP8QTensor.quantize`), con metodo amax-based y data-free, en streaming por CPU y un experto cada vez. Los expertos MoE se cuantizan en NVFP4 con grupo 16; las proyecciones gate_proj y up_proj de cada experto se fusionan en un unico tensor para compartir una escala global (`amax / (6 * 448)`), requisito del camino skinny MoE de ReVolta en SM70. Los expertos de MTP permanecen en BF16, igual que la lista de exclusion de 248 modulos. El esquema es numericamente equivalente al usado por RadixArk/Venus en sus releases de Qwen4-35B-A3B. No se realizo merge de LoRA porque la fuente ya era un checkpoint BF16 de Hugging Face.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Generacion de codigo y matematicas (capacidades heredadas de la familia Qwen4; no se detallan en la model card).
- Decodificacion especulativa mediante MTP con 3 tokens especulativos.
- Contexto largo de hasta 131072 tokens con gestion de KV cache en host.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Comportamiento "uncensored"/"abliterated": el finetune de origen reduce los rechazos del modelo base.

## Casos de uso

- Inferencia en GPU V100: el caso principal documentado es ejecutar el modelo en 2x V100-16GB con ReVolta, TP=2 y offloading de PLE y KV a RAM del host, aprovechando la cuantizacion NVFP4 para caber en 32 GB de VRAM total.
- Procesamiento de documentos largos con imagenes: el pipeline image-text-to-text y la ventana de 131072 tokens permiten analizar documentos extensos con figuras, tablas o capturas en una sola pasada.
- Generacion de codigo asistida: el modelo puede usarse como backend de autocompletado o generacion de codigo en entornos con hardware limitado (V100), donde un 35B BF16 no cabria.
- Analisis de imagenes en produccion: clasificacion, descripcion o extraccion de informacion de imagenes combinadas con instrucciones de texto.
- Despliegue con contexto largo y KV en host: escenarios de chat multi-turno extenso o resumen de corpus largos donde el KV cache se almacena en RAM del host mediante `TieringOffloadingSpec` y politica LRU.
- Investigacion sobre cuantizacion NVFP4 en SM70: el pack sirve como referencia reproducible del esquema de cuantizacion de RadixArk/Venus y del script `quantize-nvfp4-qwen4.py`.
- Experimentacion con modelos sin censura: casos donde se requiere un modelo con rechazos reducidos para tareas de red teaming o evaluacion de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: configuracion probada en 2x V100-16GB (32 GB totales) con `tensor_parallel_size=2`, `gpu-memory-utilization 0.93`, `max-num-seqs 4`, `max-model-len 131072` y `cpu-offload-gb 1` con `cpu-offload-params embed_tokens`. La tabla n-gram (PLE) de ~20 GB se fija en RAM del host; el KV cache largo usa 28 GiB en host (`host_store_gib: 28`).
- GPU recomendadas: V100-16GB (SM70, configuracion probada). No se documentan otras GPU en la informacion disponible.
- Cabe en consumer GPU: no disponible; la configuracion documentada es de datacenter V100.
- Opciones de despliegue: ReVolta 0.3.0 (runtime vLLM modificado) es el unico runtime documentado; vLLM estandar no puede cargar `modelopt_mixed` en SM70 (capacidad minima 89). Se usa `--speculative-config` con metodo `mtp`, `num_speculative_tokens 3` y backend `FLASH_ATTN_V100`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-NVFP4 | 35B totales / 3B activos | 131072 | NVFP4 + FP8 + BF16 mixta | Apache-2.0 | Hugging Face, runtime ReVolta |
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift (base) | 35B totales / 3B activos | No disponible | BF16 (114,1 GB) | Apache-2.0 | Hugging Face |
| RadixArk/Venus Qwen4-35B-A3B (referencia de esquema) | 35B totales / 3B activos | No disponible | NVFP4 equivalente | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo base es un finetune "abliterated" y "uncensored": puede producir contenido que el modelo original rechazaria; requiere filtros y politicas de uso en produccion.
- Riesgo de alucionacion no cuantificado; no hay benchmarks publicados.
- Idiomas soportados no documentados.
- Restriccion de runtime: solo ReVolta 0.3.0 (o compatible) puede cargar `modelopt_mixed` en SM70; vLLM estandar falla por capacidad minima 89.
- La cuantizacion NVFP4 de expertos y FP8 de la tabla n-gram introduce perdida de precision frente al BF16 original; no se documenta evaluacion de degradacion.
- La tabla n-gram (~20 GB) debe residir en RAM del host, lo que exige al menos ~48 GB de RAM del sistema ademas de la VRAM.
- El recuento de parametros del identificador no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Licencia Apache-2.0 heredada del finetune; revisar obligaciones de atribucion antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Swift-Qwen4-35B-A3B-LiberShift-NVFP4
- Modelo base: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
