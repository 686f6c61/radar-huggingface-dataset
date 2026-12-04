# timbuksu/Ling-3.2-Air-NVFP4

## Resumen

Ling-3.2-Air-NVFP4 es una cuantización de precisión mixta del modelo inclusionAI/Ling-3.2-Air, publicada por el usuario timbuksu. Se trata de un checkpoint calibrado con ModelOpt que combina NVFP4 (grupo de 16) para los expertos enrutados del MoE y MXFP8 (grupo de 32) para las proyecciones KDA, MLA, MLPs densos y expertos compartidos, manteniendo en BF16/FP32 los embeddings, la cabeza de salida, los routers y los pesos de visión. El objetivo es reducir el peso en disco de los 120,39 GiB de la versión FP8 upstream a 70,12 GiB, permitiendo servir el modelo en una única GPU de 96 GiB.

El modelo base es un transformer híbrido con arquitectura bailing_moe_v3_vl, que combina capas de atención MLA (Multi-head Latent Attention) con capas KDA (Kimi Delta Attention) y un MoE de 512 expertos por capa, además de un predictor MTP (Multi-Token Prediction) en la capa 42 y capacidades multimodales de visión. Con 127.920.654.544 parámetros totales, está pensado para despliegue en hardware NVIDIA Blackwell (SM120) mediante el runtime Flare.

La relevancia de esta ficha radica en que demuestra una ruta práctica para servir un MoE de gran tamaño con cuantización de 4 bits en expertos y 8 bits en el resto, manteniendo una degradación de perplejidad de solo 1,0102× frente al FP8 upstream en WikiText-2, con throughput medido en una RTX PRO 6000 Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (transformer híbrido MLA + KDA con MoE) |
| Parametros totales | 127.920.654.544 |
| Parametros activos | no disponible (MoE con 512 expertos por capa, número de activos no indicado) |
| Longitud de contexto | no disponible (el benchmark cubre hasta 128k tokens) |
| Tipos de cuantizacion | NVFP4 (grupo 16) en expertos enrutados; MXFP8 (grupo 32, F8_E4M3 + F8_E8M0) en KDA, MLA, MLPs densos y expertos compartidos; BF16 en MLA kv_b_proj y g_proj; BF16/FP32 en embeddings, lm_head, routers, norms y visión |
| Idiomas soportados | no disponible (la calibración incluye inglés y chino técnico) |
| Licencia | MIT |
| Formato de pesos | safetensors (19 shards, custom_code) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-Air emplea una arquitectura híbrida que alterna capas de atención MLA (Multi-head Latent Attention) con capas KDA (Kimi Delta Attention), organizadas en 42 capas objetivo más una capa 42 adicional de predicción multi-token (MTP). El componente MoE contiene 512 expertos enrutados por capa, con expertos compartidos en las capas 2 a 42. La variante VL indica integración de pesos de visión para entrada multimodal.

Esta versión concreta no ha sido reentrenada: es una cuantización calibrada del checkpoint upstream inclusionAI/Ling-3.2-Air (revisión 1613b1a4, sin cambios en ff099487). La calibración se realizó sobre 384 × 512 = 196.608 tokens que abarcan código, matemáticas, razonamiento, XML de tool-calling, prosa en inglés y texto técnico en chino. Para los expertos enrutados se aplicó GPTQ con Cholesky por bloques de 16 en 19.376 de los 20.992 expertos, con un fallback de MSE ponderado por activaciones en los 1.616 restantes, usando Four-Over-Six (1,5× de margen) y escalas compartidas entre gate_proj y up_proj. Las proyecciones MLA kv_b_proj y g_proj se desquantizaron a BF16 para permitir la absorción exacta del latente y el gating por cabeza.

## Capacidades

- Generación de texto y conversación multi-turno en formato instruct.
- Razonamiento multi-paso y cadenas de pensamiento (la model card menciona etiquetas think en el modelo base).
- Generación de código y matemáticas, según la composición del corpus de calibración.
- Tool calling y function calling, con calibración específica sobre XML de tool-calling.
- Capacidades multimodales de visión: los pesos de visión se preservan en BF16 y el paquete Flare exportado habilita visión multimodal.
- Decodificación especulativa mediante el predictor MTP de la capa 42, con especulación adaptativa.
- Capacidades multilingües: el corpus de calibración incluye inglés y chino técnico; el resto de idiomas no está documentado.

## Casos de uso

- Servicio de inferencia en una sola GPU Blackwell de 96 GiB: el checkpoint está diseñado para ejecutarse con el runtime Flare en una RTX PRO 6000 Blackwell, ocupando 69,11 GiB de VRAM y permitiendo 2.787.072 tokens de caché KV con concurrencia 16.
- Asistentes conversacionales de contexto largo: el benchmark demuestra prefill estable hasta 128k tokens (2.130 tok/s a 128k) y decode sostenido con concurrencia hasta 16, adecuado para chat con historial extenso.
- Generación de código en pipelines de CI/CD: la calibración incluye código y tool-calling XML, y el modelo soporta function calling para integrarse en agentes que invocan herramientas.
- Agentes multi-paso: la combinación de razonamiento, tool calling y decodificación especulativa MTP reduce la latencia en bucles de agente.
- Procesamiento de documentos con visión: al preservar los pesos de visión en BF16 y habilitar multimodalidad en el runtime, puede emplearse en tareas de comprensión de imágenes y documentos.
- Razonamiento matemático y técnico: el corpus de calibración cubre matemáticas y razonamiento, lo que respalda su uso en asistentes técnicos y resolución de problemas.
- Despliegue de bajo coste frente al FP8 upstream: reduce el peso en disco de 120,39 GiB a 70,12 GiB, abaratando el almacenamiento y el ancho de banda de carga en producción.

## Benchmarks y rendimiento

Calidad frente al FP8 upstream (WikiText-2, 309.248 tokens):

| Ámbito | KL (FP8 \|\| NVFP4) | Top-1 | Top-5 | PPL FP8 | PPL NVFP4 | Ratio PPL |
|---|---:|---:|---:|---:|---:|---:|
| Modelo objetivo 42 capas | 0,10010 | 89,03% | 99,43% | 6,231 | 6,294 | 1,0102× |
| Predictor MTP capa 42 | 0,07677 | 88,32% | 99,49% | 8,471 | 8,616 | 1,0172× |

Sonda de verificación multi-dominio (2.048 tokens de evaluación):

| Ámbito | KL | Top-1 | Top-5 | Perplejidad |
|---|---:|---:|---:|---:|
| Modelo objetivo 42 capas | 0,05782 | 95,21% | 99,56% | 2,934 vs 2,864 (1,0245×) |
| Predictor MTP capa 42 | 0,06165 | 93,77% | 99,66% | no disponible |

Throughput de prefill (RTX PRO 6000 Blackwell, TTFT, N=1):

| Contexto | Tokens de prompt | TTFT | Prefill |
|---|---:|---:|---:|
| 8k | 8.197 | 0,60 s | 13.752 tok/s |
| 16k | 16.210 | 1,62 s | 10.013 tok/s |
| 32k | 32.255 | 4,63 s | 6.971 tok/s |
| 64k | 64.344 | 14,50 s | 4.439 tok/s |
| 128k | 128.495 | 60,33 s | 2.130 tok/s |

Decode sostenido: 25 de 25 celdas C=1..16 completadas sin errores ni bucles, con 305 W de potencia media y 435 W máxima. La tabla detallada de tok/s por contexto y concurrencia está truncada en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: 69,11 GiB cargados con el runtime Flare exportado; el checkpoint en disco ocupa 70,12 GiB (75.290.852.960 bytes).
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Server Edition (97.887 MiB, 600 W) para TP=1; requiere arquitectura Blackwell SM120.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GiB) ni en A100/H100 de 80 GiB por el tamaño del checkpoint y la necesidad de SM120 para NVFP4.
- Despliegue: runtime Flare (NVIDIA hyperflare-inference) mediante `flare run`; el paquete firmado está publicado en timbuksu/Ling-3.2-Air-NVFP4-FLARE. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 13.752 tok/s a 8k y 2.130 tok/s a 128k; decode sostenido medido con concurrencia 1 a 16 y especulación MTP adaptativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-Air-NVFP4 (este) | 127.920.654.544 | no disponible | NVFP4 + MXFP8 | MIT | Hugging Face, runtime Flare |
| inclusionAI/Ling-3.2-Air (FP8 upstream) | no disponible | no disponible | block-128 FP8 (120,39 GiB) | no disponible | Hugging Face |
| inclusionAI/Ling-3.2-Air (BF16 base) | no disponible | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una degradación medible: ratio de perplejidad de 1,0102× en WikiText-2 y 1,0245× en la sonda multi-dominio, con Top-1 del 89,03% y 95,21% respectivamente.
- Requiere hardware NVIDIA Blackwell SM120 y el runtime Flare; no es portable a otras pilas de inferencia sin conversión adicional.
- Los idiomas soportados no están documentados; la calibración solo cubre inglés y chino técnico.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de sesgo o factualidad para esta cuantización.
- La licencia MIT del checkpoint no exime de verificar la licencia del modelo base upstream para uso comercial.
- El predictor MTP de la capa 42 muestra mayor degradación (ratio 1,0172×) que el modelo objetivo, lo que puede afectar a la calidad de la decodificación especulativa.
- El tamaño del repositorio (75,3 GB) y la VRAM necesaria limitan su despliegue a infraestructura de gama alta.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/timbuksu/Ling-3.2-Air-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-Air
- Paquete runtime Flare: https://huggingface.co/timbuksu/Ling-3.2-Air-NVFP4-FLARE
- Repositorio Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Benchmark de inferencia: https://github.com/local-inference-lab/llm-inference-bench
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
