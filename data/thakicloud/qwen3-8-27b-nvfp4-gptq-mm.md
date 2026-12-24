# ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm

## Resumen

Qwen3.8-27B-NVFP4-GPTQ-mm es un checkpoint cuantizado del modelo multimodal Qwen/Qwen3.8-27B, publicado por ThakiCloud el 18 de agosto de 2026. Aplica cuantizacion NVFP4 (pesos y activaciones de 4 bits) sobre el stack MLP del modelo base mediante llm-compressor con una pasada oneshot de GPTQ, calibrada con 1.024 muestras que combinan texto e imagenes. El resultado pasa de 55,59 GB en bf16 a 30,14 GB en disco, una reduccion de 1,84x.

El modelo emplea una arquitectura hibrida con 48 capas de atencion lineal y 16 capas de atencion completa (64 capas en total), ademas de una torre de vision, y esta orientado a tareas de image-text-to-text. La cuantizacion afecta unicamente al MLP: las 336 proyecciones de atencion lineal, las 64 proyecciones de self-attention, el lm_head y los 110 modulos de la torre de vision permanecen en bf16, lo que explica que la reduccion sea menor que la de un pase completo a 4 bits.

Su relevancia actual es metodologica: el autor lo publica junto a un hermano calibrado solo con texto (mismo recetario, mismo tamano) como evidencia de un resultado nulo en calidad entre calibraciones, y advierte explicitamente de que existe una variante posterior (NVFP4-FP8ATTN) mas pequena (22,90 GB) y mas rapida (1,641x frente a 1,488x sobre bf16) recomendada para servir en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 64 capas (48 de atencion lineal + 16 de self-attention) con torre de vision; modelo multimodal image-text-to-text |
| Parametros totales | No disponible (el ID indica 27B, sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (configuracion de servicio medida: `max_model_len=32768`) |
| Tipos de cuantizacion | NVFP4 (4 bits, pesos y activaciones) en el stack MLP; bf16 en atencion, lm_head y torre de vision; formato compressed-tensors, GPTQ oneshot con llm-compressor |
| Idiomas soportados | En y ko (segun etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.8-27B, un modelo multimodal de 64 capas que combina bloques de atencion lineal (48 capas, con 7 proyecciones cada una, 336 en total) y bloques de atencion completa (16 capas, 4 proyecciones cada una, 64 en total), mas una torre de vision de 110 modulos y un lm_head. La cuantizacion NVFP4 se aplica solo al stack MLP mediante una pasada GPTQ oneshot sobre 1.024 muestras de calibracion que incluyen texto e imagenes; la lista de exclusion (`ignore`) contiene 511 modulos, de los cuales 110 son la torre de vision. El repositorio gemelo `ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt` emplea la misma receta, el mismo ancho de bits y el mismo tamano de archivo, pero calibrado solo con texto, diferenciandose unicamente en `multimodal: true` dentro de `quantize_meta.json`.

El autor documenta tambien una variante posterior (`ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN`) que cuantiza las proyecciones de atencion a FP8 en lugar de dejarlas en bf16, logrando 22,90 GB y un speedup de 1,641x sobre bf16 (1,675x con `--kv-cache-dtype fp8`), y senala que existe otro checkpoint del mismo modelo con receta distinta (`RadixArk/Qwen3.8-27B-NVFP4`, con atencion FP8 y cache KV FP8) que no debe compararse directamente bajo el mismo nombre.

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline `image-text-to-text`): el modelo recibe imagenes y texto como entrada y produce texto.
- Razonamiento extenso: la model card indica que el modelo emplea mas de 12.000 caracteres razonando antes de responder en tareas MMMU, lo que requiere `max_new_tokens` amplios.
- Comprension multimodal evaluada en MMMU (multiple choice), con resultado cercano al bf16 original.
- Capacidad multilingue limitada segun las etiquetas de la card a ingles y coreano.
- Conversacional (`conversational`), compatible con endpoints.
- Integracion con vLLM y transformers.
- No se documentan funciones de tool calling, agentes o modo audio en la informacion disponible.

## Casos de uso

- Servicio de inferencia multimodal a alta concurrencia: con 30,14 GB de pesos y hasta 3.189 tokens/s a concurrencia 128 sobre B200, el checkpoint mantiene el rendimiento del modelo bf16 en produccion con 1,84x menos huella en disco y 1,49x mas throughput.
- Despliegue en entornos con VRAM limitada: la reduccion de 55,59 GB en bf16 a 30,14 GB permite almacenar y servir el modelo en GPU con 40 GB o menos, aunque la atencion permanezca en bf16.
- Analisis de documentos e imagenes con preguntas abiertas: el contexto de 32768 tokens permite procesar imagenes junto con texto largo; conviene configurar `max_new_tokens` altos por el razonamiento extenso del modelo.
- Evaluacion y reproducibilidad de cuantizaciones: el par `-mm`/`-txt` esta pensado como evidencia de que la calibracion con imagenes frente a solo texto no altera MMMU de forma detectable, util para quien planifique recetas de cuantizacion.
- Pipelines de comparacion de recetas: util como brazo de referencia en estudios que enfrenten NVFP4-GPTQ (atencion bf16) con NVFP4-FP8ATTN u otras recetas mixtas.
- Investigacion en modelos hibridos de atencion lineal: el modelo conserva 48 capas de atencion lineal en bf16, por lo que sirve para estudiar el comportamiento de estos bloques en cuantizacion NVFP4 del MLP.

## Benchmarks y rendimiento

**Calidad (MMMU validation, multiple choice, 246 items emparejados, temperature 0, `max_new_tokens=16384`, correccion por codigo):**

| Build | MMMU-val MC (246 paired) | vs bf16 | McNemar |
|---|---|---|---|
| Qwen/Qwen3.8-27B (bf16, 55,59 GB) | 0.8455 | — | — |
| Este build (30,14 GB) | 0.8537 | +0,8 pp | p = 0,754 (10 pares discordantes) |

No se detecta diferencia de calidad en MMMU; el autor advierte que n=246 solo permite descartar efectos grandes, no pequenos. El build hermano calibrado solo con texto produce resultados indistinguibles.

**Throughput (B200 unico, `max_num_seqs=256`, `max_model_len=32768`, `gpu_memory_utilization=0.90`, VLLM_COMPILE + CUDAGraphMode.FULL_AND_PIECEWISE, entrada 2048 / salida 256 tokens, mediana de 3 repeticiones):**

| Concurrencia | bf16 (tok/s) | Este build (tok/s) | Speedup |
|---|---|---|---|
| 1 | 86,5 | 124,4 | 1,44x |
| 8 | 565,4 | 811,4 | 1,44x |
| 32 | 1.382,4 | 2.013,4 | 1,46x |
| 128 | 2.141,4 | 3.189,0 | 1,49x |

## Requisitos de hardware

- VRAM para inferencia: 30,14 GB de pesos en disco; con `gpu_memory_utilization=0.90` sobre B200 el modelo cabe sobradamente, y el tamano sugiere que es desplegable en GPU de 40 GB, extremo no medido en la informacion disponible.
- GPU recomendadas: las mediciones proporcionadas son unicamente sobre NVIDIA B200.
- No se confirma el encaje en GPU de consumo; los 30,14 GB de pesos superan la VRAM de la mayoria de tarjetas consumer actuales, aunque no se aportan medidas al respecto.
- Opciones de despliegue: vLLM (configuracion medida: `max_num_seqs=256`, `max_model_len=32768`, `gpu_memory_utilization=0.90`, `CompilationMode.VLLM_COMPILE` con `CUDAGraphMode.FULL_AND_PIECEWISE`) y transformers. No se mencionan llama.cpp u Ollama (formato compressed-tensors, no GGUF).
- Latencia y throughput medidos: 124,4 tokens/s a batch 1; 3.189 tokens/s a concurrencia 128 (B200, in=2048/out=256).
- Existencia de un build alternativo mas eficiente: NVFP4-FP8ATTN con 22,90 GB y 1,641x sobre bf16 (recomendado por el autor para servir).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm (este) | 27B (ID, no verificado) | 32768 | 1,44x-1,49x sobre bf16; MMMU 0,8537 vs 0,8455 | Apache-2.0 | HF, 85 descargas |
| Qwen/Qwen3.8-27B (bf16, base) | 27B | 32768 | Referencia; MMMU 0,8455; 55,59 GB | Apache-2.0 | HF oficial |
| ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN | 27B | no disponible | 1,641x sobre bf16 (1,675x con KV FP8); 22,90 GB; sin diferencia detectable en MMMU | no disponible en la informacion | HF (segundo repo del autor) |
| ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt | 27B | no disponible | Indistinguible de `-mm` a 0,002 en ratios de throughput; misma receta, calibracion solo texto | no disponible en la informacion | HF (repo hermano) |
| RadixArk/Qwen3.8-27B-NVFP4 | 27B | no disponible | Receta distinta: atencion FP8 + MLP NVFP4 + KV FP8; sin datos de rendimiento aportados | no disponible en la informacion | HF |

## Limitaciones y advertencias

- La cuantizacion cubre solo el MLP; atencion, lm_head y torre de vision siguen en bf16, por lo que la ganancia de tamano es 1,84x y no ~3x.
- El autor recomienda explicitamente usar NVFP4-FP8ATTN para servir en produccion; este repo se mantiene como evidencia de un resultado nulo de calibracion.
- Los datos de calidad se limitan a MMMU multiple choice con n=246; no se han publicado metricas de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), por lo que no hay evidencia de no degradacion en otros dominios.
- El modelo razona extensamente (mas de 12.000 caracteres antes de responder); un limite de generacion bajo provoca truncamientos y puntuaciones erroneas, como documenta el autor respecto a una revision anterior de la card.
- En la evaluacion se detecto que un fallo del servidor judge se convierte silenciosamente en `judge_score = 0` en lmms_eval, indistinguible de un fallo real del modelo.
- Idiomas declarados solo en y ko; el rendimiento fuera de esos idiomas no esta evaluado.
- Las mediciones de rendimiento proceden de un unico B200 con configuracion concreta de vLLM; extrapolaciones a otras GPU o configuraciones no estan verificadas.
- Licencia Apache-2.0 permite uso comercial, pero no se aportan observaciones sobre como afecta a los terminos del modelo base.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build recomendado: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN
- Repo hermano (calibracion solo texto): https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt
- Checkpoint de receta alternativa: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- No se han proporcionado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
