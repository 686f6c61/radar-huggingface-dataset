# TheUnderscore/Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused

## Resumen

Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused es una recuantizacion en precision mixta NVFP4/FP8/BF16 del finetune nokeepai/Qwen4-35B-A3B-Unbound (revision v1.3), un modelo MoE de la familia Qwen4 con capacidad de entrada imagen-texto y 35.000 millones de parametros totales con 3.000 millones activos. El autor, TheUnderscore, aplica NVIDIA ModelOpt 0.48.0 para reducir el repositorio de 113,7 GB en BF16 a 46,9 GB, manteniendo en BF16 las capas sensibles (atencion, embeddings, normas, lm_head y MTP) y cuantizando solo los expertos MoE y la tabla Ngram.

La relevancia de este paquete es especifica: la version upstream NVFP4 cuantiza gate_proj y up_proj de forma independiente, lo que provoca un error de presupuesto KV en el runtime ReVolta (SM70, GPUs V100). Esta recuantizacion fusiona ambas proyecciones en un unico tensor con escala global compartida, restaurando un presupuesto KV de clase RadixArk y permitiendo servir contexto de 131.072 tokens en 2x V100-16GB con tensor parallelism.

El modelo conserva las capacidades del finetune base: modo de razonamiento configurable mediante `reasoning_effort` (low/high/off), soporte de decodificacion especulativa MTP y un ajuste orientado a uso sin censura (uncensored), con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion transformer, MTP y hyper-connections; pipeline image-text-to-text |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | 131.072 tokens (configurado en el comando de despliegue) |
| Tipos de cuantizacion | NVFP4 (float4, grupo 16) en expertos MoE; FP8 E4M3 per-tensor en tabla Ngram; BF16 en atencion, embeddings, normas, lm_head, MTP y hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), con `hf_quant_config.json` y bloque `quantization_config` en `config.json` |
| Tamano del repo | 46,9 GB |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound (revision v1.3) |
| Runtime requerido | ReVolta (probado en 0.3.0rc1); vLLM estandar no carga `modelopt_mixed` en SM70 |

## Arquitectura y entrenamiento

El modelo es un transformer disperso (MoE) de la familia Qwen4 con 35B parametros totales y 3B activos por token. Sobre el finetune base se anaden mecanismos MTP (multi-token prediction) para decodificacion especulativa, hyper-connections y una tabla Ngram (PLE/Engram). La cuantizacion se realiza con `nvidia-modelopt` 0.48.0 mediante cuantizadores de tensor (`NVFP4QTensor.quantize`, `FP8QTensor.quantize`), con enfoque amax-based y data-free, en streaming por CPU y un experto cada vez.

La innovacion tecnica clave de este paquete es la fusion de gate_proj y up_proj de cada experto en un unico tensor cuantizado que comparte una escala global (`amax / (6 * 448)`). Esta fusion es requisito del camino skinny MoE SM70 de ReVolta: con proyecciones cuantizadas por separado, el runtime cae al fallback TurboMind, que consume aproximadamente 1,45 GiB adicionales por GPU y no cabe en 2x16 GB. La cuantizacion upstream NVFP4 presentaba ese problema y ademas fallaba con el error de modo KV de contexto largo (`max_model_len=131,072`, con -0,34 GiB de presupuesto KV); la version fusionada recupera un presupuesto de +1,18 GiB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del finetune base.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort`: low, high, off).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo y agentes de razonamiento multi-paso (caso de uso declarado para `reasoning_effort="high"`).
- Escritura creativa y roleplay (caso de uso declarado para `reasoning_effort="low"`).
- Decodificacion especulativa mediante MTP con 3 tokens especulativos.
- Contexto largo de hasta 131.072 tokens con KV en host.
- Finetune orientado a uso sin censura (tag `uncensored`).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Roleplay y escritura creativa: con `reasoning_effort="low"`, temperatura 0,6-0,8 y top_p 0,95, el modelo ofrece respuestas fluidas sin el coste de un modo de razonamiento extendido, adecuado para chat diario e interaccion conversacional.
- Agentes de codigo y razonamiento complejo: con `reasoning_effort="high"` y temperatura 0,6-1,0, el modelo puede encadenar pasos de razonamiento para tareas de programacion y resolucion de problemas, aprovechando el contexto de 131.072 tokens para mantener el estado de la tarea.
- Despliegue en hardware legacy (V100): el paquete esta disenado especificamente para servir en 2x V100-16GB con TP=2 y ReVolta, lo que permite ejecutar un MoE de 35B en GPUs sin soporte nativo de FP8/NVFP4 de generacion reciente.
- Asistente multimodal: al ser un modelo image-text-to-text, puede recibir imagenes junto con instrucciones de texto para tareas de descripcion, extraccion de informacion o preguntas sobre contenido visual.
- Procesamiento de documentos largos: el presupuesto KV de 28 GiB en host con `long_context_kv` habilitado permite analizar documentos extensos o conversaciones multi-turno muy largas sin agotar la VRAM.
- Generacion rapida de respuestas directas o voz: con `reasoning_effort="off"` y temperatura 0,7, el modelo responde sin cadena de razonamiento, adecuado para interfaces de baja latencia o roleplay explicito.
- Investigacion sobre cuantizacion de MoE: el script `quantize-nvfp4-qwen4.py` y la configuracion `hf_quant_config.json` sirven como referencia reproducible para cuantizar MoE con escalas fusionadas en ModelOpt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 46,9 GB, por lo que la inferencia requiere al menos ~24 GB en una sola GPU o ~12 GB por GPU en configuracion TP=2 (2x16 GB es la configuracion probada).
- GPU recomendadas: el autor prueba en 2x V100-16GB con TP=2, RAM-pinned PLE y KV en host. Stock 1Cat-vLLM no carga `modelopt_mixed` en SM70 (minimo capability 89), por lo que ReVolta es el unico runtime documentado.
- Cabe en consumer GPU: no disponible; la configuracion documentada usa GPUs de datacenter V100. Con cuantizacion adicional no se documentan pruebas en RTX 4090 u otras consumer.
- Opciones de despliegue: ReVolta (vLLM fork, probado en 0.3.0rc1) con `--tensor-parallel-size 2`, `--gpu-memory-utilization 0.93`, `--max-num-seqs 4`, `--max-model-len 131072`, `--cpu-offload-gb 1`, `--cpu-offload-params embed_tokens`, `long_context_kv` con `host_store_gib: 28` y `OffloadingConnector` con `TieringOffloadingSpec`.
- Decodificacion especulativa: MTP con `num_speculative_tokens: 3` y `attention_backend: FLASH_ATTN_V100`.
- Latencia y throughput: no disponibles. El modo de fallback TurboMind consumiria ~1,45 GiB extra por GPU; la version fusionada evita ese fallback.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused (este) | 35B totales / 3B activos | 131.072 | NVFP4 + FP8 + BF16 mixta | Apache-2.0 | ReVolta (SM70) |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | BF16 (113,7 GB) | Apache-2.0 | transformers / vLLM |
| nokeepai/Qwen4-35B-A3B-Unbound-NVFP4 | 35B totales / 3B activos | 131.072 (falla en ReVolta) | NVFP4 con escalas gate/up independientes | Apache-2.0 | ReVolta (error de presupuesto KV) |

La diferencia principal frente al NVFP4 upstream es la fusion de escalas gate/up, que corrige el fallo de presupuesto KV y evita el fallback TurboMind. Frente al BF16 base, reduce el tamano de 113,7 GB a 46,9 GB.

## Limitaciones y advertencias

- El modelo es un finetune `uncensored`: puede producir contenido que otros modelos rechazan; requiere filtros y politicas de uso en produccion.
- La cuantizacion NVFP4/FP8 introduce perdida de precision frente al BF16 base; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Solo esta documentado y probado en ReVolta sobre SM70 (V100); vLLM estandar no carga `modelopt_mixed` en esa arquitectura y no se garantiza compatibilidad con otros runtimes o GPUs.
- La cuantizacion es especifica de la revision v1.3; cualquier revision posterior del finetune requiere recuantizacion.
- El recuento de parametros del nombre (35B/3B) no esta verificado por el autor del paquete.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- `repetition_penalty` debe mantenerse en 1.0 (nunca por encima de 1.05) segun las recomendaciones del finetune.
- La licencia Apache-2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused
- Modelo base (finetune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cuantizacion NVFP4 upstream: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
