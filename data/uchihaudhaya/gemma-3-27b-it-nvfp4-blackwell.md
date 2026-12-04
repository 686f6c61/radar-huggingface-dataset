# UchihaUdhaya/gemma-3-27b-it-NVFP4-Blackwell

## Resumen

Gemma 3 27B-IT NVFP4-Blackwell es una versión cuantizada a 4 bits en formato NVFP4 del modelo multimodal google/gemma-3-27b-it, publicada por el usuario UchihaUdhaya. El checkpoint reduce el peso de los pesos de 51,10 GiB en BF16 a 16,83 GiB, lo que supone una reducción del 67,1 % (3,04 veces más pequeño) y permite desplegar el modelo en una única GPU Blackwell de 96 GB con un pool de caché KV mucho mayor. La cuantización se realizó con NVIDIA ModelOpt 0.48.0 y está pensada específicamente para hardware Blackwell (SM100/SM120: B200, RTX PRO 6000 Blackwell, RTX 5090).

El modelo conserva la arquitectura original de Gemma 3 (transformer multimodal con torre de visión SigLIP-400M), pero cuantiza las 434 proyecciones lineales del decodificador de texto a FP4 E2M1 con escalas de bloque de 16 elementos en FP8 y escalas globales en FP32. Las capas de embeddings, la cabeza de salida, las normalizaciones RMSNorm, la torre de visión y el proyector multimodal se mantienen en BF16. El objetivo es ofrecer inferencia de alta eficiencia en GPUs Blackwell sin sacrificar apenas precisión: según el autor, retiene el 99,7 % de la media de cuatro tareas respecto a BF16.

La relevancia actual radica en que combina un modelo multimodal de 27B con un formato de cuantización nativo de hardware Blackwell, logrando 61,1 tokens/s en decodificación de un solo usuario y 1.525 tokens/s agregados con 64 usuarios concurrentes, cumpliendo un SLO de 50 ms p95 en TPOT. Es un checkpoint orientado a despliegue en producción con SGLang o vLLM, no a entrenamiento ni a ajuste fino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3) con torre de visión SigLIP-400M y decodificador de texto de 62 capas |
| Parámetros totales | 14.633.225.840 (según safetensors; el nombre comercial indica 27B, discrepancia no aclarada en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Gemma 3 soporta ventanas largas, pero no se especifica el valor exacto) |
| Tipos de cuantización | NVFP4 (FP4 E2M1 con escalas de bloque de 16 en FP8 E4M3 y escalas globales/entrada en FP32); capas no lineales en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Gemma (licencia de Google para Gemma) |
| Formato de pesos | Safetensors (2 shards, 18,1 GB de repo; 16,83 GiB de pesos) |

## Arquitectura y entrenamiento

El checkpoint parte de google/gemma-3-27b-it, un transformer multimodal que procesa texto e imágenes (pipeline image-text-to-text). La cuantización afecta a las 434 proyecciones lineales del decodificador de texto (q/k/v/o y gate/up/down en 62 capas), mientras que embed_tokens, lm_head, todas las capas Gemma3RMSNorm, la torre de visión SigLIP-400M y el proyector multimodal se conservan en BF16. El formato NVFP4 emplea FP4 E2M1 con micro-escalado por bloques de 16 elementos en float8_e4m3fn y escalas globales/entrada en float32, siguiendo la configuración NVFP4_DEFAULT_CFG de NVIDIA ModelOpt 0.48.0.

La calibración se realizó sobre un flujo balanceado 50/50 de FineWeb-Edu y UltraChat 200K, con 256 secuencias de 2048 tokens (524.288 tokens en total) y semilla 42. No se describe entrenamiento adicional, RLHF ni DPO: es un proceso de cuantización post-entrenamiento (PTQ). La innovación técnica principal es el uso de tensor cores FP4 de Blackwell mediante el backend flashinfer_cutlass en SGLang, junto con recomendaciones específicas para evitar regresiones de prefill en SM120 (backend de atención Triton y desactivación del CUDA graph de prefill en SGLang v0.5.17).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Gemma 3 27B-IT.
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de visión SigLIP-400M conservada en BF16.
- Razonamiento matemático: el autor reporta 90,30 % en GSM8K, ligeramente por encima del BF16.
- Generación de código: 76,22 % en HumanEval+ y 53,38 % en LiveCodeBench, igualando a BF16 en esta última.
- Comprensión de contexto largo: evaluado en RULER 4K–32K con 98,44 % de precisión media.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un asistente multimodal en una única GPU Blackwell de 96 GB: el checkpoint de 16,83 GiB deja espacio para un pool de caché KV de 263,9K tokens, permitiendo atender a 64 usuarios con contexto de 4K o 8 usuarios con 32K en un solo servidor.
- Atención al cliente automatizada con contexto largo: la ventana de caché ampliada (4,35 veces mayor que BF16) permite conversaciones multi-turno extensas y recuperación de contexto sin recargar el modelo.
- Generación de código en producción: con 76,22 % en HumanEval+ y 53,38 % en LiveCodeBench, puede integrarse en pipelines de revisión y autocompletado, siempre que el hardware sea Blackwell.
- Razonamiento matemático asistido: el 90,30 % en GSM8K lo hace adecuado para tutoría o verificación de cálculos en aplicaciones educativas.
- Procesamiento de documentos con imagen y texto: al conservar la torre de visión, puede extraer información de capturas, formularios o gráficos combinados con instrucciones textuales.
- Inferencia de baja latencia en tiempo real: con 61,1 tokens/s por usuario y TTFT de 74 ms para 512 tokens, es apto para interfaces conversacionales interactivas.
- Evaluación de contexto largo en investigación: el rendimiento medido en RULER 4K–32K permite usarlo en tareas de recuperación y resumen de documentos extensos.
- Servicio multi-tenant con SLO estricto: los 1.525 tokens/s agregados con 64 usuarios y p95 TPOT de 37,2 ms lo hacen viable para plataformas con acuerdos de nivel de servicio.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación con semilla 42, mismos prompts y scorer en todas las variantes):

| Benchmark | BF16 (51,10 GiB) | FP8 + FP8 KV (27,26 GiB) | NVFP4 (16,83 GiB) | Δ vs BF16 |
|---|---:|---:|---:|---:|
| RULER 4K–32K (n=128) | 99,22 % | 99,22 % | 98,44 % | −0,78 pp |
| GSM8K (n=1.319) | 89,23 % | 89,01 % | 90,30 % | +1,07 pp |
| HumanEval+ (n=164) | 77,44 % | 75,61 % | 76,22 % | −1,22 pp |
| LiveCodeBench (n=133) | 53,38 % | 53,38 % | 53,38 % | 0,00 pp |
| Media de 4 tareas | 79,82 % | 79,31 % | 79,59 % | −0,23 pp |
| UltraChat 200K (perplejidad) | 14,91 | 13,59 | 13,06 | — |

Rendimiento de servicio en RTX PRO 6000 Blackwell 96 GB con SGLang v0.5.17:

| Métrica | BF16 + BF16 KV | FP8 + FP8 KV | NVFP4 + FP8 KV | Ganancia vs BF16 |
|---|---:|---:|---:|---:|
| VRAM de pesos en GPU | 51,42 GB | 27,74 GB | 17,25 GB | −66,5 % |
| Pool de caché KV | 60,7K tok | 219,6K tok | 263,9K tok | 4,35× |
| Usuarios máx. (4K/32K/128K) | 14/1/0 | 53/6/1 | 64/8/2 | 8× en 32K |
| Decodificación 1 usuario (512 tok) | 24,3 tok/s | 28,3 tok/s | 61,1 tok/s | 2,51× |
| Decodificación 1 usuario (32K tok) | 22,4 tok/s | 27,9 tok/s | 53,7 tok/s | 2,40× |
| TTFT prefill (512/2K/8K/32K) | 133ms/364ms/1,47s/6,53s | 95ms/241ms/1,02s/4,42s | 74ms/155ms/752ms/3,37s | 1,81–2,35× |
| Throughput pico (C=64) | 634 tok/s (falla SLO) | 999 tok/s (falla SLO) | 1.525 tok/s (p95 37,2 ms) | 2,40× |

## Requisitos de hardware

- VRAM estimada para inferencia: 17,25 GB de pesos en GPU en el despliegue medido; el repo ocupa 18,1 GB en disco.
- GPU recomendadas: NVIDIA Blackwell SM100/SM120, es decir, B200, RTX PRO 6000 Blackwell (96 GB) y RTX 5090. El formato NVFP4 requiere tensor cores FP4 de esta generación.
- ¿Cabe en GPU de consumo? Sí, en RTX 5090 (Blackwell), siempre que se disponga de suficiente VRAM para pesos y caché KV; no es compatible con generaciones anteriores (Ampere, Hopper) para el camino FP4 nativo.
- Opciones de despliegue: SGLang v0.5.17 (recomendado, con `--quantization modelopt_fp4`, `--fp4-gemm-backend flashinfer_cutlass`, `--attention-backend triton` y `--cuda-graph-backend-prefill disabled`); vLLM >= 0.11.0 con CUDA 12.8+; transformers como librería declarada.
- Latencia y throughput: 16,4 ms por token en decodificación de un usuario; TTFT de 74 ms para 512 tokens y 3,37 s para 32K; 1.525 tokens/s agregados con 64 usuarios y p95 TPOT de 37,2 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 27B-IT NVFP4-Blackwell (este) | 14.633.225.840 (según safetensors) | NVFP4, 16,83 GiB | No disponible | Gemma | Hugging Face, 0 descargas |
| google/gemma-3-27b-it (BF16) | 27B (nominal) | BF16, 51,10 GiB | No disponible | Gemma | Hugging Face, modelo base oficial |
| Gemma 3 27B-IT FP8 + FP8 KV | 27B (nominal) | FP8, 27,26 GiB | No disponible | Gemma | Referencia interna de la model card |

La comparativa se limita a las variantes del mismo modelo base incluidas en la model card; no se han proporcionado datos de otros modelos de la misma categoría (por ejemplo, Llama o Qwen multimodales) para una comparación cruzada.

## Limitaciones y advertencias

- La cuantización NVFP4 solo es eficiente en hardware Blackwell (SM100/SM120); en GPUs anteriores no se aprovechan los tensor cores FP4 y el rendimiento puede degradarse o no ser compatible.
- El autor reporta una ligera pérdida de precisión en RULER (−0,78 pp) y HumanEval+ (−1,22 pp) frente a BF16; en tareas de contexto largo (32K) la precisión baja al 93,75 % en RULER.
- Riesgo de alucinación inherente al modelo base Gemma 3 27B-IT; la cuantización no lo elimina y puede amplificarlo en dominios poco representados en la calibración (FineWeb-Edu y UltraChat 200K).
- Los datos de calibración son mayoritariamente en inglés (FineWeb-Edu y UltraChat 200K), por lo que el rendimiento en otros idiomas no está validado.
- Licencia Gemma: existen restricciones de uso comercial y obligaciones de atribución según los términos de Google; es necesario revisarlos antes de un despliegue en producción.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-04), por lo que no hay validación comunitaria independiente de los resultados.
- Existe una discrepancia entre el nombre comercial (27B) y el recuento real de parámetros en safetensors (14.633.225.840); la model card no la aclara.
- Las recomendaciones de despliegue dependen de versiones concretas (SGLang v0.5.17, vLLM >= 0.11.0, CUDA 12.8+); otras versiones pueden requerir ajustes.
- No se dispone de información sobre sesgos, idiomas soportados, tool calling ni modo thinking, lo que limita la evaluación para casos de uso de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/UchihaUdhaya/gemma-3-27b-it-NVFP4-Blackwell
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- NVIDIA ModelOpt: no disponible en la información proporcionada
- SGLang: no disponible en la información proporcionada
- vLLM: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
