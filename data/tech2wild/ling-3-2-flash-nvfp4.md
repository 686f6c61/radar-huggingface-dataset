# Tech2wild/Ling-3.2-flash-NVFP4

## Resumen

Ling-3.2-flash-NVFP4 es una compilación cuantizada en formato NVFP4 del modelo inclusionAI/Ling-3.2-flash, un transformer de tipo mixture-of-experts (MoE) nativo multimodal desarrollado por InclusionAI (Ant Group). El modelo base procesa entradas de texto, imagen y vídeo y cuenta con 560 mil millones de parámetros totales, de los cuales unos 25 mil millones están activos por token. Esta versión, publicada por el usuario Tech2wild, reencoda únicamente los pesos de los expertos enrutados a 4 bits (E2M1) con activaciones en BF16 (W4A16), manteniendo el resto de pesos en FP8 o BF16 exactamente como en la release oficial.

El objetivo de esta build es reducir el peso en disco de 574,7 GB a 331,4 GB para que el modelo pueda ejecutarse en cuatro máquinas NVIDIA DGX Spark (GB10) mediante paralelismo tensorial de grado 4. Se conservan los 54 shards con la misma disposición de tensores y se aplican tres correcciones de configuración, entre ellas la activación explícita de la capa MTP (multi-token prediction) que la release original dejaba desactivada por defecto.

Es relevante ahora porque demuestra que un MoE multimodal de 560B puede desplegarse en hardware de escritorio de gama alta (cuatro nodos GB10) con una pérdida de calidad a nivel de pesos cuantificada en un NMSE medio de 0,00709 (aproximadamente 21,5 dB de SNR). No obstante, el autor advierte explícitamente de que estas métricas son solo a nivel de pesos y no dicen nada sobre la calidad en tareas finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (bailing_moe_v3_vl) con atención KDA y gated MLA |
| Parametros totales | 572.572.234.288 (según safetensors) |
| Parametros activos | 25 mil millones (aproximado, según model card del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) en expertos enrutados; FP8 E4M3 con bloques 128x128 en atención, capas densas, shared expert, router, embeddings, lm_head y encoder visual; BF16 en `eh_proj` de la capa MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (54 shards, 331,4 GB en disco) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash es un transformer MoE con 72 capas, de las cuales las capas 4 a 71 son MoE y las 4 primeras son densas. Cada capa MoE contiene 512 expertos enrutados más un shared expert. La atención combina KDA y gated MLA (multi-head latent attention), y el modelo incorpora una capa MTP (multi-token prediction) en la posición 72 que permite decodificación especulativa. El encoder visual y el proyector son multimodales nativos, con soporte de entrada de imagen y vídeo además de texto.

En esta build NVFP4, los 35.328 expertos enrutados (105.984 matrices de peso) se reencodaron a 4 bits E2M1 con una escala FP8 E4M3 por cada 16 valores de entrada y una escala global FP32 por matriz. El proceso de conversión probó 8 candidatos de escala por bloque (absmax multiplicado por 1,0 a 1,5) y conservó el de menor error cuadrático, lo que redujo el error en aproximadamente un 21 % frente al redondeo absmax simple. El resto de pesos se mantiene byte a byte igual que en la release oficial FP8.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Las correcciones de configuración aplicadas incluyen fijar `text_config.num_nextn_predict_layers: 1`, añadir `model.layers.72.eh_proj` y `model.layers.72.mlp.gate` a `modules_to_not_convert`, y declarar `store_dtype: "nvfp4a16"` en la configuración de cuantización.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de texto, imagen y vídeo (pipeline `image-text-to-text`).
- Procesamiento de imágenes y vídeo de forma nativa a través de encoder visual y proyector propios.
- Decodificación especulativa mediante capa MTP, activada explícitamente en esta build.
- Razonamiento multi-paso y conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con vLLM como motor de inferencia, incluyendo kernels Marlin NVFP4 para expertos en GB10.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en clúster de cuatro DGX Spark: el caso de uso principal documentado por el autor. El modelo cabe en cuatro nodos GB10 con unos 80 GiB de pesos por nodo en TP4, lo que permite ejecutar un MoE de 560B en hardware de escritorio de gama alta con ConnectX-7 para la comunicación NCCL.
- Análisis de documentos con imágenes: gracias al encoder visual nativo, se puede usar para extraer información estructurada de capturas, diagramas o documentos escaneados en pipelines de automatización.
- Procesamiento de vídeo a texto: el soporte nativo de entrada de vídeo permite resumir, etiquetar o transcribir contenido audiovisual en flujos de moderación o catalogación.
- Investigación en cuantización: la build incluye métricas detalladas de NMSE por capa y por proyección (gate, up, down) que la hacen útil como referencia para estudiar el impacto de NVFP4 en MoE de gran escala.
- Asistente conversacional multimodal de contexto largo: aunque la longitud de contexto no está documentada, la arquitectura MoE con 25B activos permite servir conversaciones multi-turno con razonamiento sobre imágenes en entornos con recursos limitados.
- Prototipado de agentes multimodales en local: al ejecutarse en hardware propio con licencia MIT, es adecuado para experimentar con flujos de razonamiento multi-paso sobre entradas visuales sin depender de APIs externas.
- Evaluación comparativa de kernels: las instrucciones de configuración de kernels en GB10 (desactivación de DeepGEMM, uso de B12x y Marlin) sirven como caso práctico para optimizar despliegues vLLM en arquitecturas Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas finales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor proporciona únicamente métricas de error a nivel de pesos:

| Capa | Matrices | NMSE medio | Peor NMSE | SNR mínima (dB) | Coseno mínimo |
|---|---|---|---|---|---|
| 4 (primera MoE) | 12 | 0,00711 | 0,00716 | 21,4 | 0,99641 |
| 37 (intermedia) | 12 | 0,00706 | 0,00711 | 21,5 | 0,99644 |
| 70 (tardía) | 12 | 0,00716 | 0,00735 | 21,3 | 0,99635 |
| 72 (MTP) | 12 | 0,00710 | 0,00717 | 21,4 | 0,99641 |

Desglose por proyección: gate 0,00712, up 0,00712, down 0,00704. No se detectaron valores no finitos en el origen.

## Requisitos de hardware

- VRAM estimada: aproximadamente 80 GiB de pesos por nodo en configuración TP4 sobre cuatro DGX Spark. En una sola máquina no cabe en VRAM consumer.
- GPU recomendadas: cuatro NVIDIA DGX Spark (GB10) con ConnectX-7 para NCCL; el autor no documenta otras configuraciones.
- ¿Cabe en GPU consumer? No. El peso total en disco es de 331,4 GB y requiere al menos 80 GiB por nodo en TP4.
- Opciones de despliegue: vLLM con el parche `vllm_patch/fp8_nvfp4a16.patch` (unas 25 líneas) aplicado sobre `vllm/model_executor/layers/quantization/fp8.py`, escrito contra vLLM nightly `eff4de9` (0.34.0rc1.dev1163). Se recomienda montar el fichero parcheado sobre el contenedor.
- Variables de entorno necesarias en GB10: `VLLM_DISABLED_KERNELS=DeepGemmFp8BlockScaledMMKernel,CutlassFp8BlockScaledMMKernel,FlashInferFp8DeepGEMMDynamicBlockScaledKernel`, `VLLM_MOE_USE_DEEP_GEMM=0` y `VLLM_DEEP_GEMM_WARMUP=skip`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.2-flash-NVFP4 (esta build) | 572,6B | ~25B | no disponible | MIT | NVFP4 + FP8 + BF16 |
| inclusionAI/Ling-3.2-flash (base) | 560B | ~25B | no disponible | MIT | FP8 (574,7 GB) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada. La comparación más directa es con la release oficial FP8 del mismo modelo base, que ocupa 574,7 GB frente a los 331,4 GB de esta build.

## Limitaciones y advertencias

- Las métricas de error publicadas son exclusivamente a nivel de pesos (NMSE, SNR, coseno). El autor advierte que no dicen nada sobre la calidad en tareas finales; no hay evaluación de benchmarks downstream.
- La build requiere un parche no oficial de vLLM de unas 25 líneas aplicado sobre una versión nightly concreta (`eff4de9`). Cualquier actualización de vLLM puede romper la compatibilidad.
- La configuración de kernels en GB10 es frágil: sin las variables de entorno indicadas, vLLM intenta compilar unos 11.800 kernels DeepGEMM a ~2 segundos cada uno, o selecciona un kernel CUTLASS que falla en `fused_qkv_a_proj` (ancho de salida 2112).
- Solo se cuantificaron los expertos enrutados; atención, capas densas, shared expert, router, embeddings, lm_head y encoder visual permanecen en FP8 o BF16, por lo que el ahorro de memoria es parcial.
- La licencia MIT se hereda del modelo base, pero conviene verificar las condiciones de uso comercial del modelo original InclusionAI/Ling-3.2-flash antes de desplegarlo en producción.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto, lo que limita la evaluación de riesgos en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una build reciente y sin validación comunitaria.
- Los resultados de búsqueda web proporcionados no contienen información relevante sobre el modelo (son resultados sobre WhatsApp), por lo que no se han podido contrastar datos externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tech2wild/Ling-3.2-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
