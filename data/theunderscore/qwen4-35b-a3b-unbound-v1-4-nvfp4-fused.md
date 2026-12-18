# TheUnderscore/Qwen4-35B-A3B-Unbound-v1.4-NVFP4-fused

## Resumen

Qwen4-35B-A3B-Unbound-v1.4-NVFP4-fused es una cuantización NVFP4 de precisión mixta del finetune nokeepai/Qwen4-35B-A3B-Unbound (revisión v1.4), publicada por el usuario TheUnderscore. El modelo base es un MoE multimodal de la familia Qwen4 con 35B de parámetros totales y 3B activos por token (según la nomenclatura A3B), orientado a tareas image-text-to-text con soporte de razonamiento configurable mediante `reasoning_effort`. La cuantización reduce el checkpoint BF16 de 113,7 GB a 46,9 GB manteniendo en BF16 la atención, embeddings, normas, lm_head y los módulos MTP.

La relevancia de este paquete es muy específica: fusiona las proyecciones gate_proj y up_proj de cada experto MoE en un único tensor con una escala global compartida, requisito del kernel "skinny MoE" de ReVolta en SM70 (V100). Sin esa fusión, el runtime cae a TurboMind y consume ~1,45 GiB adicionales por GPU, lo que impide ejecutar el modelo en 2×16 GB. Con la fusión, el presupuesto de KV recupera ~1,18 GiB respecto a las cuantizaciones con escalas independientes.

El modelo está pensado para despliegue en hardware antiguo (V100) mediante ReVolta 0.3.0 con TP=2, contexto de 131.072 tokens y decodificación especulativa MTP. La licencia es Apache-2.0, igual que el finetune del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con MTP y hyper-connections |
| Parametros totales | 35B (según nomenclatura del ID; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo) |
| Tipos de cuantizacion | NVFP4 (float4) grupo 16 en expertos MoE; FP8 E4M3 per-tensor en tabla ngram/PLE; BF16 en atención, embeddings, normas, lm_head, MTP y hyper-connections |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `hf_quant_config.json` (modelopt 0.48.0, MIXED_PRECISION) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal de la familia Qwen4, con expertos en las proyecciones gate_proj, up_proj y down_proj. Incluye una tabla ngram (PLE/Engram) de aproximadamente 20 GB del payload total, módulos MTP (multi-token prediction) para decodificación especulativa y hyper-connections. La cuantización se realizó con `nvidia-modelopt` 0.48.0 mediante cuantizadores tensoriales amax-based y data-free, en streaming por CPU y experto a experto. Los expertos gate_proj y up_proj se cuantizan como un único tensor para compartir escala global (`amax / (6 * 448)`), lo que habilita el kernel skinny MoE de ReVolta en SM70.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el finetune base empleó RLHF o DPO. El finetune del que deriva (nokeepai/Qwen4-35B-A3B-Unbound) incorpora un parámetro `reasoning_effort` con valores `low`, `high` y `off`, lo que sugiere un ajuste con modos de razonamiento diferenciados, aunque no se detalla el método. La cuantización se hizo sobre la revisión v1.4 (commit `51d1db69`); revisiones posteriores requieren recuantizar.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (`reasoning_effort`: low, high, off).
- Procesamiento multimodal image-text-to-text (pipeline declarado).
- Generación de código y agentes de razonamiento en modo `high`.
- Roleplay, escritura creativa y chat diario en modo `low` u `off`.
- Capacidades multilingües (inglés, chino y multilingüe según tags).
- Decodificación especulativa mediante MTP con `num_speculative_tokens` configurable (3 en el ejemplo).
- Contexto largo de hasta 131.072 tokens con KV en host.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Atención al cliente multi-turno: el modelo puede mantener conversaciones largas con hasta 131.072 tokens de contexto, con KV en host para no agotar VRAM en GPUs de 16 GB.
- Agentes de código en pipelines CI/CD: el modo `reasoning_effort: high` con temperatura 0.6–1.0 y decodificación especulativa MTP reduce latencia en tareas de razonamiento complejo.
- Roleplay y escritura creativa: el modo `low` con temperatura 0.6–0.8 y `repetition_penalty` 1.0 está optimizado para este uso según el finetune.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido visual combinado con texto.
- Despliegue en hardware legacy: es uno de los pocos paquetes que permite ejecutar un MoE de 35B en 2×V100-16GB con TP=2 mediante ReVolta y el kernel skinny MoE en SM70.
- Evaluación de cuantizaciones de precisión mixta: útil como referencia para comparar NVFP4 con grupo 16 frente a FP8 o BF16 en calidad y presupuesto de memoria.
- Asistentes con contexto largo en entornos con RAM abundante: la tabla PLE de ~20 GB se fija en RAM, lo que permite ventanas de 131.072 tokens con KV en host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 46,9 GB en disco; con TP=2 en 2×V100-16GB el comando de ejemplo usa `--gpu-memory-utilization 0.93`, `--cpu-offload-gb 1` y KV en host con `host_store_gib: 28`.
- GPU recomendadas: V100-16GB en configuración 2× con TP=2 (entorno probado). No se documentan otras configuraciones.
- Compatibilidad consumer: no se indica; SM70 (V100) es el objetivo declarado y vLLM estándar no carga `modelopt_mixed` en SM70 (capacidad mínima 89).
- Opciones de despliegue: ReVolta 0.3.0 es el único runtime probado; vLLM estándar (1Cat-vLLM) falla en SM70.
- Latencia y throughput: no disponibles. El comando de ejemplo limita a `--max-num-seqs 4` y usa decodificación especulativa MTP con 3 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TheUnderscore/Qwen4-35B-A3B-Unbound-v1.4-NVFP4-fused | 35B totales / 3B activos (no verificado) | 131.072 | Apache-2.0 | Hugging Face, 84 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound (base BF16) | 35B / 3B (no verificado) | no disponible | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound-NVFP4 (upstream) | 35B / 3B (no verificado) | no disponible | Apache-2.0 | Hugging Face; escalas gate/up independientes, falla en ReVolta |

No hay datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La cuantización NVFP4 con grupo 16 puede degradar la calidad frente al BF16 original; no se aportan métricas de evaluación.
- El modelo está marcado como "uncensored", lo que implica ausencia de filtros de seguridad y riesgo de generar contenido inapropiado en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- La tabla PLE (~20 GB) requiere RAM fijada; sin suficiente RAM el despliegue falla.
- Solo es compatible con ReVolta 0.3.0 en SM70; vLLM estándar no soporta `modelopt_mixed` en esa arquitectura.
- El paquete cuantiza específicamente la revisión v1.4; revisiones posteriores del finetune requieren recuantizar.
- La fusión de escalas gate/up es un requisito del kernel de ReVolta; otros runtimes pueden no aprovecharla.
- El recuento de parámetros del ID no está verificado; no debe inferirse VRAM a partir de él.
- La licencia Apache-2.0 permite uso comercial, pero el carácter "uncensored" traslada la responsabilidad de moderación al operador.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-Unbound-v1.4-NVFP4-fused
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
