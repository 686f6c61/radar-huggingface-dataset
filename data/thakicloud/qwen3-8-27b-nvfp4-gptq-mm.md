# ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm

## Resumen

Qwen3.8-27B-NVFP4-GPTQ-mm es una cuantización NVFP4 (4 bits en pesos y activaciones) del apilamiento MLP de Qwen/Qwen3.8-27B, un modelo multimodal de tipo imagen-texto-a-texto con torre de visión integrada. Lo publica ThakiCloud (usuario de Hugging Face) y se genera con llm-compressor mediante un GPTQ oneshot calibrado sobre 1.024 muestras que combinan texto e imágenes.

El checkpoint reduce el peso en disco de 55,59 GB (bf16 original) a 30,14 GB, es decir, una reducción de 1,84x. La razón de que no alcance el ~3x esperado de un 4 bits completo es que la lista de módulos ignorados contiene 511 entradas: 336 proyecciones del bloque de atención lineal (48 capas × 7 proyecciones), 64 proyecciones q/k/v/o de self-attention (16 capas), `lm_head` y 110 módulos de la torre de visión, todos ellos en bf16. En consecuencia, el modelo está en NVFP4 únicamente en el MLP.

Su relevancia es metodológica y de servicio: el autor lo mantiene publicado como evidencia de un resultado nulo de calibración multimodal (el par `Qwen3.8-27B-NVFP4-GPTQ-txt` es idéntico pero calibrado solo con texto) y como brazo de una comparativa de seis variantes. En calidad MMMU no hay diferencia detectable frente a bf16 (p = 0,754), pero la velocidad de inferencia mejora entre 1,44x y 1,49x según la concurrencia. Para servir en producción el propio autor recomienda una build distinta, `ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN`, más pequeña (22,90 GB) y más rápida (1,641x).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con MLP cuantizado en NVFP4 y módulos de atención lineal (`linear_attn`) en 48 capas más 16 capas de self-attention; torre de visión en bf16 |
| Parametros totales | 27,78 B en el checkpoint original; 27,36 B en esta build (excluye la cabeza multimodales de predicción multi-token de 0,42 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la información de la model card; el harness de evaluaciones usa `max_model_len=32768` |
| Tipos de cuantizacion | NVFP4 (4 bits en pesos y activaciones) en el MLP; GPTQ oneshot con llm-compressor; 8,67 bits por peso sobre 27,78 B (8,81 sobre 27,36 B); resto de módulos en bf16 |
| Idiomas soportados | en, ko (según la etiqueta `language` de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, formato `compressed-tensors`; tamaño del repo 30,1 GB (30.114.087.584 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal con torre de visión y un bloque híbrido de atención: 48 capas con atención lineal (`linear_attn`, 7 proyecciones por capa) y 16 capas con self-attention convencional (`self_attn`, 4 proyecciones por capa). La cuantización es un GPTQ oneshot ejecutado con llm-compressor sobre 1.024 muestras de calibración con texto e imágenes, donde solo el MLP recibe NVFP4 y las 511 proyecciones listadas en la lista de ignorados permanecen en bf16.

No hay reentrenamiento ni RLHF/DPO propio: es un proceso de cuantización post-entrenamiento sobre el checkpoint original. La novedad técnica no está en la arquitectura sino en la receta de calibración: el par `-mm` (calibración texto + imágenes) frente a `-txt` (calibración solo texto) permite medir el efecto de la multimodalidad en la calibración. En este modelo el efecto es indistinguible del ruido (resultado nulo publicado), a diferencia de otro modelo de visión-lenguaje del mismo autor donde esa diferencia movió MMMU 1,89 puntos porcentuales.

## Capacidades

- Generación de texto e inferencia sobre imágenes (pipeline `image-text-to-text`): el modelo recibe texto y una o más imágenes y produce respuesta textual.
- Razonamiento multi-paso con etiquetas think: el autor indica que el modelo dedica más de 12.000 caracteres al razonamiento antes de responder, lo que motivó a elevar el límite de generación a 16.384 tokens en su harness de evaluación.
- Razonamiento matemático y de dominio vía cadena de pensamiento extendida.
- Capacidades multilingües limitadas a inglés y coreano según las etiquetas declaradas.
- Compatibilidad con transformers (librería declarada) y con vLLM para despliegue (etiqueta `vllm` y configuración de serving con `CompilationMode.VLLM_COMPILE` y `CUDAGraphMode.FULL_AND_PIECEWISE`).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas).
- Tool calling y function calling: no se documenta en la información disponible.

## Casos de uso

- Servicio de visión-lenguaje con alta concurrencia: con 3.189 tokens/s de salida a concurrencia 128 en una B200 (frente a 2.141 tokens/s en bf16), esta build permite servir cargas altas de análisis de imágenes con una mejora de 1,49x manteniendo la calidad de bf16 en MMMU.
- Evaluación y documentación de recetas de cuantización: el checkpoint es una referencia reproducible de un resultado nulo de calibración multimodal, útil para grupos que estudien cómo la calibración con imágenes afecta a modelos cuantizados a 4 bits.
- Análisis documental multimodal con razonamiento largo: el modelo admite ventanas efectivas de 16.384 tokens de generación, adecuado para tareas donde el modelo razona antes de responder sin truncamiento.
- Clasificación y preguntas de opción múltiple sobre imágenes: la comparativa MMMU-val (246 ítems emparejados, acierto 0,8537 frente a 0,8455 en bf16) valida el uso en pipelines de benchmark tipo elección múltiple.
- Inferencia en hardware con FP4 nativo (B200/Blackwell): aprovecha las instrucciones FP4 del chip para obtener el 1,44x a batch 1 sin sacrificar precisión detectable.
- Despliegue con vLLM como backend de API de chat multimodal: el repo declara `endpoints_compatible` y configuración de serving probada a `max_num_seqs=256`, `max_model_len=32768` y `gpu_memory_utilization=0.90`.
- Evaluaciones comparativas de seis brazos: sirve como brazo de referencia en comparativas frente a la build mixta FP8 (22,90 GB) y al original bf16 (55,59 GB).

## Benchmarks y rendimiento

Calidad en MMMU-val (elección múltiple, 246 ítems emparejados, temperatura 0, `max_new_tokens=16384`, puntuación por código):

| Build | MMMU-val MC (246 emparejados) | vs bf16 | McNemar |
|---|---|---|---|
| Qwen/Qwen3.8-27B (bf16, 55,59 GB) | 0,8455 | — | — |
| Esta build (30,14 GB) | 0,8537 | +0,8 pp | p = 0,754 (10 pares discordantes) |

Rendimiento (una B200, `max_num_seqs=256`, `max_model_len=32768`, `gpu_memory_utilization=0.90`, entrada 2048, salida 256, mediana de 3 repeticiones, tokens de salida por segundo):

| Concurrencia | Qwen/Qwen3.8-27B (bf16) | Esta build | Aceleración |
|---|---|---|---|
| 1 | 86,5 | 124,4 | 1,44x |
| 8 | 565,4 | 811,4 | 1,44x |
| 32 | 1.382,4 | 2.013,4 | 1,46x |
| 128 | 2.141,4 | 3.189,0 | 1,49x |

La build mixta `ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN` reporta 22,90 GB y 1,641x frente a bf16 en saturación (1,675x con `--kv-cache-dtype fp8`). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible como cifra oficial. El peso en disco es de 30,14 GB en NVFP4 con atención y torre de visión en bf16; el harness de evaluación usa `gpu_memory_utilization=0.90` con `max_num_seqs=256` y `max_model_len=32768` en una sola B200.
- GPU recomendadas: Blackwell con soporte NVFP4 nativo (B200 es la plataforma donde se midió). Para GPUs no Blackwell el kernel NVFP4 puede no estar disponible.
- GPU de consumo: no se documenta viabilidad en RTX 4090 u otras tarjetas de consumo; el tamaño de pesos y la necesidad de kernels FP4 hacen la disponibilidad incierta.
- Opciones de despliegue: vLLM con `CompilationMode.VLLM_COMPILE` y `CUDAGraphMode.FULL_AND_PIECEWISE` (configuración medida); transformers como librería declarada. No consta soporte confirmado en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 124,4 tokens/s de salida a concurrencia 1 y 3.189 tokens/s a concurrencia 128 en B200 (entrada 2048, salida 256).

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Contexto / configuración medida | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (bf16) | 27,78 B | 55,59 GB | `max_model_len=32768` en harness | apache-2.0 | público en HF | base de referencia (86,5 tokens/s a concurrencia 1) |
| ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm (esta build) | 27,36 B | 30,14 GB | `max_model_len=32768` | apache-2.0 | público en HF | 1,44x–1,49x sobre bf16; MMMU 0,8537 |
| ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN | no disponible | 22,90 GB | no disponible | apache-2.0 (heredada) | público en HF | 1,641x sobre bf16 a saturación (1,675x con KV en FP8) |
| ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt | misma que esta build | 30,14 GB | igual configuración | apache-2.0 | público en HF | ratios dentro de 0,002 de esta build |
| RadixArk/Qwen3.8-27B-NVFP4 | no disponible | no disponible | atención en FP8, MLP NVFP4, KV en FP8 | no disponible | público en HF | no comparable por receta distinta |

La comparativa correcta frente a `RadixArk/Qwen3.8-27B-NVFP4` no es de tamaños ni de puntuaciones, sino de recetas: allí las 208 proyecciones de atención están en FP8 y aquí en bf16.

## Limitaciones y advertencias

- La reducción de tamaño es de 1,84x, no de ~3x, porque la lista de ignorados conserva 511 módulos en bf16 (336 de `linear_attn`, 64 de self-attention, `lm_head` y 110 de la torre de visión).
- El resultado de calidad se limita a MMMU-val con n=246; el propio autor advierte que n=246 puede mostrar la ausencia de un efecto grande, no de uno pequeño. La mejora de +0,8 pp no debe interpretarse como ganancia: la cuantización no añade conocimiento.
- Existe una build recomendada para producción (`ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN`) más pequeña y más rápida; el autor desaconseja usar esta para servir en producción salvo que se necesite como brazo de comparación.
- El razonamiento previo a la respuesta supera los 12.000 caracteres; límites de generación bajos (por ejemplo 512 tokens) truncan el razonamiento y producen puntuaciones falsamente bajas. El autor retiró una cifra anterior de MMMU bf16 (0,4511) por ese motivo.
- Idiomas declarados solo inglés y coreano; el rendimiento en castellano no está documentado.
- No se han publicado benchmarks de MMLU, HumanEval, GSM8K ni de sesgos; riesgo de alucinación no cuantificado en la información disponible.
- Requiere kernels NVFP4 (Blackwell) para aprovechar la cuantización; el despliegue en hardware sin FP4 nativo no está documentado.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribución y aviso de cambios.
- El parámetro de la cabeza de predicción multi-token de 0,42 B no está incluido en esta build, lo que puede afectar a la decodificación especulativa multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build mixta recomendada: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN
- Build calibrada solo con texto (par de control): https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt
- Build alternativa de referencia: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- Llm-compressor (herramienta de cuantización): https://github.com/vllm-project/llm-compressor
- vLLM (motor de serving): https://github.com/vllm-project/vllm
