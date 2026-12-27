# ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt

## Resumen

Qwen3.8-27B-NVFP4-GPTQ-txt es una cuantización realizada por ThakiCloud (y publicada en Hugging Face) del modelo multimodal `Qwen/Qwen3.8-27B`. Aplica cuantización NVFP4 (pesos y activaciones de 4 bits) únicamente al bloque MLP del modelo de lenguaje mediante GPTQ en modo oneshot con `llm-compressor`, sobre 1.024 muestras de calibración exclusivamente textuales. El resultado ocupa 30,14 GB en disco frente a los 55,59 GB del checkpoint original en bf16 (1,84x de reducción).

Todo lo que queda fuera del MLP —proyecciones de atención (64 módulos `self_attn` y 336 módulos `linear_attn` en 48+16 capas), `lm_head` y torre de visión (110 módulos)— permanece en bf16, lo que explica que la reducción sea de 1,84x y no del ~3x teórico de un paso completo a 4 bits. Según los datos aportados, el modelo rinde 1,44-1,49x el throughput del bf16 en un B200 sin diferencia medible en MMMU (0,8577 frente a 0,8455 en 246 ítems emparejados, p = 0,453).

El repo es relevante como evidencia empírica de un resultado nulo de calibración: existe un gemelo `ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm` idéntico pero calibrado con texto e imágenes. El propio autor recomienda, para servir en producción, el build mixto `ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN`, más pequeño (22,90 GB) y más rápido (1,641x frente a 1,488x).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8 / `qwen3_5`), con capas de atención lineal (`linear_attn`) y atención estándar (`self_attn`), más torre de visión |
| Parametros totales | 27,36 B en el checkpoint publicado (el original declara 27,78 B; se omite la cabeza de multi-token prediction de 0,42 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita en la model card; la configuración de servicio medida usa `max_model_len=32768` |
| Tipos de cuantizacion | NVFP4 (FP4) en pesos y activaciones del MLP; bf16 en atención, `lm_head`, embeddings y torre de visión; GPTQ oneshot con `llm-compressor`; formato `compressed-tensors` |
| Idiomas soportados | Inglés (`en`) y coreano (`ko`), según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con metadatos `compressed-tensors` (8,67 bits por peso sobre 27,78 B; 8,81 sobre los 27,36 B publicados) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.8-27B`, un transformer multimodal de tipo image-text-to-text que combina capas de atención lineal y de atención convencional en el modelo de lenguaje, junto a una torre de visión. La cuantización de este repo mantiene 511 módulos enumerados en bf16 (336 de `linear_attn`, 64 de `self_attn`, `lm_head` y 110 del bloque `model.visual`) y aplica NVFP4 solo a los pesos del MLP.

El procedimiento de cuantización es un GPTQ oneshot en `llm-compressor` con 1.024 muestras de calibración **solo de texto** (`multimodal: false` en `quantize_meta.json`). El repo gemelo `Qwen3.8-27B-NVFP4-GPTQ-mm` aplica exactamente la misma receta con un conjunto de calibración que incluye imágenes, y en este modelo ambos calibraciones dan resultados indistinguibles en MMMU. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composición del corpus, RLHF/DPO o fases de razonamiento) en la información proporcionada.

## Capacidades

- Generación de texto y modelado conversacional a partir de entrada imagen-texto (`pipeline_tag: image-text-to-text`).
- Razonamiento multimodal: la model card describe un comportamiento de razonamiento extenso antes de responder (generación superior a 12.000 caracteres en la evaluación de MMMU), coherente con modo de pensamiento.
- Evaluación en MMMU (multimodal understanding) con ítems de opción múltiple y abiertos.
- Servido compatible con `vLLM` y con `CompilationMode.VLLM_COMPILE` + `CUDAGraphMode.FULL_AND_PIECEWISE`.
- Soporte de endpoints compatibles (tag `endpoints_compatible`) y carga vía `transformers`.
- Soporte de llamada a herramientas, ejecución de agentes en múltiples pasos y capacidades multilingües adicionales: no disponible en la información proporcionada.

## Casos de uso

- **Servicio de chat multimodal en producción con vLLM**: el checkpoint reduce el peso en disco de 55,59 GB a 30,14 GB y ofrece 3.186 tokens/s de salida a concurrencia 128 (frente a 2.141 del bf16) en un B200 con la misma configuración de servicio, lo que permite más réplicas por GPU en el mismo presupuesto de memoria.
- **Despliegue en GPU Hopper/Blackwell con FP4 nativo**: al usar `compressed-tensors` y `nvfp4`, es adecuado para servidores con soporte de FP4 en hardware (p. ej. B200, donde se midieron los números) y para cargas de trabajo de alto rendimiento con ventana de 32.768 tokens.
- **Evaluación comparativa de recetas de cuantización**: junto con el gemelo `-mm` y con `RadixArk/Qwen3.8-27B-NVFP4` (receta mixta FP8+NVFP4 de `modelopt`), sirve como referencia para reproducir experimentos controlados de cuantización con igual receta y distinto conjunto de calibración.
- **Inteligencia artificial con razonamiento extendido**: en tareas donde el modelo produce cadenas de razonamiento largas antes de responder, hay que configurar `max_new_tokens` alto (se usaron 16.384 en la evaluación) para no truncar el razonamiento y penalizar el resultado artificialmente.
- **Automatización de tareas visuales en texto-tarea (VQA, extracción de información de imágenes)**: el modelo conserva la torre de visión completa en bf16, por lo que no se espera degradación en la parte visual, si bien no se han reportado métricas específicas fuera de MMMU.
- **Carga en infraestructura con `transformers` para experimentación**: el repo usa la librería `transformers` con `safetensors`, lo que facilita la integración en pipelines de evaluación y en scripts de ajuste personalizados.

## Benchmarks y rendimiento

Medidos en una única GPU B200, con configuración idéntica en todos los brazos (`max_num_seqs=256`, `max_model_len=32768`, `gpu_memory_utilization=0.90`, `CompilationMode.VLLM_COMPILE` + `CUDAGraphMode.FULL_AND_PIECEWISE`), in=2048, out=256, tres repeticiones por nivel y mediana:

| Concurrencia | Qwen3.8-27B (bf16) | Este build | Speedup |
|---|---|---|---|
| 1 | 86,5 tok/s | 126,3 tok/s | 1,46x |
| 8 | 565,4 tok/s | 814,4 tok/s | 1,44x |
| 32 | 1.382,4 tok/s | 2.013,1 tok/s | 1,46x |
| 128 | 2.141,4 tok/s | 3.186,2 tok/s | 1,49x |

| Build | MMMU-val MC (246 emparejados) | vs bf16 | McNemar |
|---|---|---|---|
| Qwen3.8-27B (bf16, 55,59 GB) | 0,8455 | — | — |
| Este build (30,14 GB) | 0,8577 | +1,2 pp | p = 0,453 (7 pares discordantes) |

Advertencias de medición publicadas por el autor: el tamaño muestral de 246 ítems solo puede mostrar ausencia de efectos grandes, no de efectos pequeños; la evaluación cubre únicamente MMMU; y un valor de bf16 de 0,4511 que aparecía en una revisión anterior está retirado por provenir de un arnés que limitaba la generación a 512 tokens sobre un modelo que razona más de 12.000 caracteres.

## Requisitos de hardware

- El repo ocupa 30,14 GB en disco; la carga en memoria exige capacidad suficiente para pesos, cache KV y overhead del servidor `vLLM` (se usó `gpu_memory_utilization=0.90` en B200).
- Los datos de rendimiento se obtuvieron en NVIDIA B200, la única GPU mencionada.
- ¿Cabe en GPU de consumo? No disponible: no se han publicado mediciones en RTX 4090/L40S/A100/H100.
- Opciones de despliegue documentadas: `vLLM`; compatibilidad declarada con `transformers` y `compressed-tensors`. No hay datos de `llama.cpp`, `Ollama` ni TGI.
- Throughput medido en B200: 126,3 tok/s a concurrencia 1 y 3.186,2 tok/s a concurrencia 128 (in=2048, out=256). Latencia por petición no disponible.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño en disco | Throughput B200 (sat.) | MMMU-val MC | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (bf16) | bf16 | 55,59 GB | 2.141,4 tok/s | 0,8455 | Apaches 2.0 (base) |
| Este build (NVFP4-GPTQ-txt) | NVFP4 en MLP, bf16 en atención | 30,14 GB | 3.186,2 tok/s (1,49x) | 0,8577 | Apache 2.0 |
| ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm | NVFP4 en MLP, bf16 en atención, calibrado con imágenes | 30,14 GB (igual) | ratios dentro de 0,002 de este build | indistinguible | Apache 2.0 |
| ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN | NLFP4 en MLP, FP8 en atención | 22,90 GB | 1,641x frente a bf16 (1,675x con KV cache FP8) | sin diferencia de bf16 en MMMU emparejado | Apache 2.0 |
| RadixArk/Qwen3.8-27B-NVFP4 | Mezcla `modelopt`: 208 proyecciones de atención en FP8, MLP NVFP4, KV cache FP8 | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **La cuantización no parece ser óptima para producción**: el propio autor recomienda el build `Qwen3.8-27B-NVFP4-FP8ATTN`, más pequeño y más rápido, para servicio.
- **No es un 4-bit completo**: atención, embeddings, `lm_head` y torre de visión siguen en bf16 (511 módulos en la lista de exclusión); se declaran 8,67-8,81 bits por peso.
- **La calibración es solo textual**, aunque el modelo es imagen-texto. El gemelo `-mm` calibrado con imágenes no muestra diferencias medibles, pero la evaluación se restringe a MMMU con n=246.
- **Idiomas limitados**: la model card declara `en` y `ko`; no se garantiza castellano ni otros idiomas.
- **Riesgo de alucinación**: no disponible explícitamente, pero es aplicable a un modelo generativo de 27 B; no se han publicado evaluaciones de fidelidad o factualidad.
- **Riesgo de truncamiento en el razonamiento**: el modelo genera respuestas de 12.000+ caracteres antes de responder; límites bajos de `max_new_tokens` invalidan los resultados de evaluación (el propio autor retiró una cifra de MMMU por esto).
- **Licencia Apache 2.0**, permisiva para uso comercial, sin restricciones adicionales declaradas.
- **No se han publicado mediciones en GPUs de consumo** ni benchmarks de código, matemáticas o razonamiento textual (MMLU, HumanEval, GSM8K no disponibles).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build gemelo calibrado con imágenes: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm
- Build mixto recomendado: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN
- Cuantización alternativa de referencia: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- Herramienta de cuantización `llm-compressor`: no se proporciona URL en la información disponible
- Papers, blogs o demos adicionales: no disponible
