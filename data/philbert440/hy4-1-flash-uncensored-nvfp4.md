# philbert440/Hy4.1-Flash-Uncensored-NVFP4

## Resumen

Hy4.1-Flash-Uncensored-NVFP4 es una cuantización de precisión reducida del modelo Hy4.1-Flash-Uncensored (a su vez un fine-tune del modelo MoE `tencent/Hy4.1-flash`) publicada por el usuario philbert440. El objetivo es doble: eliminar los filtros de rechazo del modelo base mediante técnicas de *abliteration* y comprimir los pesos a NVFP4 (grupo de 16 con escalas FP8) junto con una capa de atención MLA en FP8, de modo que el modelo pueda ejecutarse en GPUs Tesla V100 (arquitectura SM70) con TP4 o TP8.

El interés práctico reside en la eficiencia de despliegue en hardware antiguo de datacenter: según la model card, el pack ocupa 94,9 GB, iguala la calidad de un `W4A16-AWQ g32` (KL FP32 offline de 0,04622 frente a 0,04606, y un 88,125 % de coincidencia top-1 servida frente a BF16 real) y ofrece entre un 20 y un 68 % más de velocidad de prefill, entre un 6,5 y un 61 % más de decodificación y 2,5 veces más KV residente en 4×V100. La arquitectura subyacente es un transformer MoE con atención MLA y decodificación especulativa DFly2.1.

La disponibilidad es muy limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el motor de inferencia recomendado (1CatRT) es un runtime específico con soporte SM70. La licencia es `tencent-hy-license-1.0`, de tipo "other", lo que obliga a revisar términos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA (multi-head latent attention) y decodificación especulativa DFly2.1 |
| Parametros totales | No disponible (el autor advierte que el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens nativos (según la model card: "full 1M native context") |
| Tipos de cuantizacion | NVFP4 g16 con escalas FP8, MLA en FP8 (`FP8_QPN8`), sidecar W8 compartido en expertos (`hy4-v100-shared-w8.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | `tencent-hy-license-1.0` (other) |
| Formato de pesos | safetensors (tags: safetensors, nvfp4, fp8, gptq) |

Capas MoE cuantificadas: 41 (según la model card). Tamaño del repositorio: 161,7 GB; tamaño del pack cuantizado citado en la model card: 94,9 GB.

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con atención MLA, heredado de `tencent/Hy4.1-flash`. Sobre esa base, philbert440 aplicó un proceso de *abliteration* (eliminación de dirección de rechazo) que da lugar a `philbert440/Hy4.1-Flash-Uncensored`, y después una cuantización NVFP4 para SM70.

La cuantización se realizó desde BF16 real con 581.183 tokens de calibración GPTQ repartidos en las 41 capas MoE, con 6 escalaciones de Cholesky sobre 62.976 matrices. Se reutilizan 16 ediciones BF16 del ablation v5 (32 de 1.344 cabezas de atención, 6 `routed_expert_up_proj`, 2 `shared_experts.down_proj`) y un sidecar W8 para los expertos compartidos (Gate-G2). El motor de inferencia usa decodificación especulativa DFly2.1 con `k=7` y caché KV en formato `fp8_ds_mla`. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del corpus ni si hubo RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think) y modo directo (`no_think`); la model card reporta 83 % en `mlabonne100` con `thinking=high`, 90 % en `no_think` y 89 % en `broad100` en el ablation v5.
- Razonamiento científico: 166/198 (83,84 %) en GPQA Diamond `high/16k` con 0/8 de confabulación, según el ablation heredado.
- Tool calling y function calling: la model card indica que las comprobaciones de parser L1, streaming, tool-calling y prefix-cache pasan (`3152/3161`, `exact_match=true`).
- Soporte de agentes y razonamiento multi-paso mediante decodificación especulativa DFly2.1 y prefix caching.
- Contexto largo de hasta 1M tokens nativos.
- Modelo "uncensored/abliterated": reducción de rechazos en contenido sensible, sin garantía de ausencia total de filtros.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Despliegue en infraestructura V100 existente: el pack NVFP4 permite servir un MoE de gran tamaño en 4 u 8 Tesla V100-SXM2-32GB con TP4/TP8, lo que resulta adecuado para organizaciones con flotas V100 que no pueden migrar a H100/A100.
- Atención al cliente con contexto largo: con hasta 1M tokens nativos y 1,36M de KV residente en TP8 `C16`, permite conversaciones multi-turno con historial extenso o documentos completos adjuntos.
- Procesamiento de documentos jurídicos o técnicos: la ventana de 1M tokens y el prefill de hasta 7.047 tok/s en TP8 `C8 8×1K` facilitan el análisis de contratos, informes o expedientes extensos.
- Generación de código y asistencia en IDE: el soporte de tool calling y streaming validado en la model card lo hace apto para asistentes de programación con function calling.
- Investigación sobre seguridad y alineación: al ser una versión abliterated, sirve para estudiar el efecto de la eliminación de rechazos en benchmarks de seguridad y comportamiento.
- Despliegue en entornos con restricciones de memoria: el pack de 94,9 GB frente a los 108 GB del W4A16-AWQ reduce requisitos de memoria y aumenta la capacidad de KV residente.
- Evaluación de cuantizaciones: el repositorio incluye comparativa directa entre NVFP4, W4A16-AWQ y MXFP4 con métricas KL, top-1 y throughput, útil como referencia metodológica.

## Benchmarks y rendimiento

| Variante | Tamano del pack | KL FP32 offline / Top-1 (2.560 pos) | KL servida TP8 / Top-1 | KV residente (TP4 C4 / TP8 C16) | Prefill TP8 C1 1K / C8 8×1K | Decode TP8 C1 1K / C8 8×1K |
|---|---:|---|---|---|---|---:|
| W4A16-AWQ g32 + FP16 MLA | 108 GB | 0,04606 / 95,70 % | 0,3217 / 88,125 % | 181K / 1,15M | 3.699 / 4.423 tok/s | 327,6 / 456,5 tok/s |
| **NVFP4 g16 + FP8-MLA (este repo)** | **94,9 GB** | **0,04622 / 95,55 %** | **0,3304 / 88,125 %** | **452K / 1,36M** | **4.955 / 7.047 tok/s** | **348,8 / 664,3 tok/s** |
| MXFP4 g32 + FP8-MLA | 90,3 GB | 0,06645 / 94,69 % | 0,3505 / 87,422 % | 582K / 1,44M | 5.082 / 7.089 tok/s | 340,7 / 546,0 tok/s |

Métricas de rendimiento en 4×V100-SXM2-32GB (TP4) y 8×V100-SXM2-32GB (TP8), `1CatRT v2.1.0+`, `fp8_ds_mla`, DFly2.1 `k=7`, a 1530 MHz SM y 1026 MHz HBM2:

| Concurrencia | Prompt | TTFT TP4 (ms) | Prefill TP4 (tok/s) | Decode TP4 (tok/s) | TTFT TP8 (ms) | Prefill TP8 (tok/s) | Decode TP8 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| C1 | 1.024 | 275,2 | 3.720,8 | 301,6 | 206,7 | 4.955,3 | 348,8 |
| C1 | 4.096 | 1.116,5 | 3.668,6 | 267,9 | 906,7 | 4.517,3 | 306,4 |
| C1 | 8.192 | 2.351,7 | 3.483,4 | 269,0 | 1.929,6 | 4.245,4 | 298,6 |
| C1 | 16.384 | 5.071,5 | 3.230,6 | 247,1 | 4.258,3 | 3.847,5 | 271,7 |
| C1 | 32.768 | 11.620,2 | 2.819,9 | 221,0 | 9.968,7 | 3.287,1 | 238,9 |
| C4 | 4×1.024 | 833,3 | 4.915,7 | 451,5 | 597,6 | 6.854,0 | 533,2 |
| C4 | 4×4.096 | 4.903,8 | 3.341,1 | 218,8 | 4.017,6 | 4.078,0 | 261,6 |
| C8 | 8×1.024 | 1.624,1 | 5.044,1 | 424,3 | 1.162,5 | 7.047,1 | 664,3 |

GVQA Diamond (ablation v5 heredado): 166/198 (83,84 %). `mlabonne100` `thinking=high`: 83 %. `no_think`: 90 %. `broad100`: 89 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: pack cuantizado de 94,9 GB más overhead de KV; requiere al menos 2×V100-32GB para pesos y varias unidades para KV según contexto. Con 4×V100-32GB (128 GB totales) y `--gpu-memory-util 0.96` caben 451.952 tokens de KV en C4 y 363.776 en C8; con 8×V100-32GB, hasta 1.357.152 (C16) y 1.578.992 (C8).
- GPU recomendadas: Tesla V100-SXM2-32GB en TP4 o TP8; el runtime objetivo es SM70. No se indica compatibilidad con A100, H100 ni RTX.
- GPU de consumo: no soportado según la información disponible (el pack de 94,9 GB no cabe en GPUs consumer de 24 GB ni 48 GB sin sharding extremo).
- Despliegue: motor 1CatRT v2.1.0+ (rama `feat/hy4-flash` en 1CatAI/1CatRT PR #2233); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 206,7 ms (TP8 C1 1K) a 11.620,2 ms (TP4 C1 32K); decodificación de 221 a 664 tok/s según configuración; `19,66 ms/token` p50 en TP8 C1 1K y `22,45 ms/token` en TP4 C1 1K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Hy4.1-Flash-Uncensored-NVFP4 (este) | No disponible | 1M | NVFP4 g16 + FP8-MLA | tencent-hy-license-1.0 | KL offline 0,04622; top-1 servida 88,125 %; prefill TP8 4.955 tok/s (C1 1K) |
| Hy4.1-Flash-Uncensored (W4A16-AWQ g32) | No disponible | 1M | AWQ g32 + FP16 MLA | tencent-hy-license-1.0 | KL offline 0,04606; top-1 88,125 %; prefill TP8 3.699 tok/s; KV 181K/1,15M |
| MXFP4 g32 + FP8-MLA (variante del mismo autor) | No disponible | 1M | MXFP4 g32 + FP8-MLA | tencent-hy-license-1.0 | KL offline 0,06645; top-1 94,69 % (variante base); prefill TP8 5.082 tok/s; KV 582K/1,44M |
| `tencent/Hy4.1-flash` (base) | No disponible | 1M | BF16 | tencent-hy-license-1.0 | Referencia de calidad BF16; sin datos de throughput en la información disponible |

## Limitaciones y advertencias

- Repositorio sin tracción verificada: 0 descargas y 0 likes; no hay pipeline declarado ni datos de idiomas.
- Parámetros totales y activos no verificados; el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento del repo.
- Licencia `tencent-hy-license-1.0` de tipo "other": revisar términos de uso comercial antes de desplegar.
- El modelo está *abliterated/uncensored*; se espera menor tasa de rechazo en contenido sensible, con posible impacto en sesgos y en comportamientos de seguridad.
- Riesgo de alucinación inherente a modelos de razonamiento de gran escala; la model card solo reporta 0/8 de confabulación en una prueba concreta de GPQA Diamond, no es garantía general.
- Requiere un runtime específico (1CatRT, rama `feat/hy4-flash`) y GPUs V100 SM70; no hay soporte documentado para vLLM, llama.cpp, Ollama, A100 o H100.
- El KV cache de 1M tokens requiere 4 u 8 V100 de 32 GB; en configuraciones menores la ventana efectiva se reduce.
- Calibración GPTQ con 581.183 tokens: si el dominio de uso se aleja del corpus de calibración, la degradación respecto a BF16 puede ser mayor.
- El pack de 94,9 GB y el repo de 161,7 GB implican un coste logístico de descarga y almacenamiento considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Hy4.1-Flash-Uncensored-NVFP4
- Modelo base (W4A16-AWQ g32, mismo v5): https://huggingface.co/philbert440/Hy4.1-Flash-Uncensored
- Modelo original: `tencent/Hy4.1-flash` (referenciado en model card; sin URL directa en la búsqueda)
- Write-up técnico y guía de despliegue en V100: https://philtompkins.com/models/hy4.1-flash-uncensored
- Runtime 1CatRT (PR de soporte SM70 NVFP4/FP8): https://github.com/1CatAI/1CatRT/pull/2233
- Imagen comparativa de cuantizaciones: `./quant_shootout.png` (relativa al repo del modelo)
