# TheUnderscore/Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused

## Resumen

Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused es una requantizacion en precision mixta NVFP4/FP8 del finetune nokeepai/Qwen4-35B-A3B-Unbound (revision v1.3), publicado por el usuario TheUnderscore. El modelo base es un Mixture-of-Experts de la familia Qwen4 con 35B parametros totales y 3B activos por token (de ahi el sufijo A3B), orientado a generacion de texto, razonamiento y agentes de codigo.

El objetivo de este paquete es reducir el peso en disco de 113,7 GB (BF16) a 46,9 GB manteniendo el modelo cargable en GPUs SM70 (V100) mediante el runtime ReVolta. La innovacion clave es la fusion de las proyecciones gate_proj y up_proj de cada experto MoE en un unico tensor NVFP4 con escala global compartida, lo que evita el fallback TurboMind de ReVolta y libera presupuesto de KV cache para contexto largo.

Es relevante porque permite ejecutar un MoE de 35B con ventana de 131.072 tokens en 2x V100-16GB con tensor parallelism 2, un escenario de hardware antiguo donde las cuantizaciones NVFP4 estandar no funcionan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con MTP (multi-token prediction) y hyper-connections |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | 131.072 tokens (max_model_len configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (float4, grupo 16) en expertos MoE; FP8 E4M3 per-tensor en tabla Ngram (PLE/Engram); BF16 en atencion, embeddings, norms, lm_head, MTP y hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), con hf_quant_config.json y quantization_config en config.json |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de la familia Qwen4 con 35B parametros totales y 3B activos, segun la nomenclatura del autor. Incluye mecanismos adicionales: MTP (multi-token prediction) para decodificacion especulativa, hyper-connections, y una tabla Ngram (PLE/Engram) para memoria de n-gramas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el finetune base.

La cuantizacion se realizo con nvidia-modelopt 0.48.0 usando cuantizadores de tensor (NVFP4QTensor.quantize, FP8QTensor.quantize), metodo amax-based y data-free, con streaming en CPU experto a experto. Los expertos MoE (gate_proj + up_proj fusionados, y down_proj) se cuantizan a NVFP4 con grupo 16; la tabla Ngram a FP8 E4M3 per-tensor; el resto de modulos permanecen en BF16. La fusion de gate/up en un unico tensor con escala global compartida (amax / (6 * 448)) es requisito del camino SM70 skinny MoE de ReVolta: cuantizaciones independientes fuerzan el fallback TurboMind (+1,45 GiB/GPU) que no cabe en 2x16 GB. El paquete existe porque el NVFP4 upstream de nokeepai usa escalas independientes y falla en ReVolta con contexto largo (medido -0,34 GiB de presupuesto KV); la version fusionada restaura +1,18 GiB.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: low, high, off).
- Agentes de codigo y razonamiento complejo en modo `reasoning_effort: high`.
- Escritura creativa y roleplay en modo `low`.
- Respuestas directas rapidas y voz en modo `off`.
- Decodificacion especulativa mediante MTP (hasta 3 tokens especulativos en la configuracion de ejemplo).
- Contexto largo de hasta 131.072 tokens con KV cache en host.
- Soporte de etiquetas think (modo thinking) segun el finetune base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: con `reasoning_effort: high` y contexto de 131.072 tokens, el modelo puede mantener el estado de repositorios grandes y ejecutar tareas multi-paso de edicion y refactorizacion.
- Atencion al cliente automatizada: el modo `off` ofrece respuestas directas con baja latencia, y el contexto largo permite conversaciones multi-turno con historial extenso.
- Roleplay y escritura creativa: el modo `low` con temperature 0.6-0.8, top_p 0.95 y top_k 20 esta calibrado para generacion creativa con coherencia.
- Razonamiento matematico y analisis tecnico: el modo `high` con temperature 0.6-1.0 activa cadenas de razonamiento extendidas para problemas complejos.
- Despliegue en infraestructura legacy: unico runtime que carga modelopt_mixed en SM70 (V100), permitiendo servir un MoE de 35B en 2x V100-16GB sin migrar a GPUs Hopper o Ampere.
- Procesamiento de documentos largos: la ventana de 131.072 tokens con KV en host permite resumir o analizar contratos, informes o codebases completos.
- Asistentes de voz: el modo `off` con temperature 0.7 y respuestas directas es adecuado para interacciones conversacionales de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 46,9 GB en disco; el despliegue de referencia usa 2x V100-16GB con tensor parallelism 2, `gpu-memory-utilization 0.93`, `max-num-seqs 4` y `cpu-offload-gb 1` con `embed_tokens` en CPU.
- GPU recomendadas: V100-16GB (SM70) en configuracion 2x con ReVolta 0.3.0rc1. Stock 1Cat-vLLM no puede cargar `modelopt_mixed` en SM70 (capacidad minima 89); ReVolta es el unico runtime documentado.
- No cabe en una unica consumer GPU de 16 GB; el despliegue documentado requiere 2x V100-16GB con KV cache en host (28 GiB de host_store_gib) y PLE pinned en RAM.
- Opciones de despliegue: ReVolta (vLLM fork) con tensor-parallel-size 2, kv-cache-dtype float16, dtype half, speculative-config con metodo mtp y attention_backend FLASH_ATTN_V100.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| TheUnderscore/Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused | 35B totales / 3B activos | 131.072 | NVFP4 + FP8 + BF16 mixto | Apache-2.0 | ReVolta (SM70) |
| nokeepai/Qwen4-35B-A3B-Unbound-NVFP4 | 35B totales / 3B activos | 131.072 (falla en ReVolta con contexto largo) | NVFP4 con escalas independientes | Apache-2.0 | ReVolta (fallback TurboMind) |
| nokeepai/Qwen4-35B-A3B-Unbound (v1.3) | 35B totales / 3B activos | no disponible | BF16 (113,7 GB) | Apache-2.0 | transformers / vLLM |

## Limitaciones y advertencias

- La cuantizacion es data-free (amax-based), por lo que no hay calibracion con datos representativos; puede haber perdida de precision frente al BF16 en tareas sensibles.
- El paquete cuantiza especificamente la revision v1.3 del finetune; cualquier revision posterior requiere requantizacion.
- Dependencia estricta de ReVolta 0.3.0rc1: stock 1Cat-vLLM no carga `modelopt_mixed` en SM70.
- El despliegue de referencia requiere KV cache en host (28 GiB de RAM) y PLE pinned, lo que anade requisitos de memoria del sistema.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el finetune deben verificarse por separado.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- `repetition_penalty` debe mantenerse en 1.0 (nunca por encima de 1.05) segun las recomendaciones del finetune.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused
- Modelo base (finetune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- NVFP4 upstream: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
