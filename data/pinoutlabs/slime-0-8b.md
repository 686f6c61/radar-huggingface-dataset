# pinoutlabs/slime-0.8B

## Resumen
slime-0.8B es un modelo de lenguaje de pesos abiertos desarrollado por Pinout Labs, obtenido mediante fine-tuning del modelo base Qwen/Qwen3.5-0.8B. La release corresponde al checkpoint J4-B y está distribuida bajo licencia Apache 2.0. El modelo emplea la arquitectura `qwen35` (familia Qwen3.5) con 752.393.024 parámetros totales y una longitud de contexto nativa de 262.144 tokens, lo que lo sitúa en la categoría de modelos pequeños con ventana de contexto muy amplia.

Su rasgo distintivo es el soporte de dos modos de chat: modo thinking (razonamiento explícito con etiquetas think) y modo non-thinking, seleccionables mediante el parámetro `enable_thinking` en la plantilla de chat. Esta dualidad permite al desarrollador elegir entre menor latencia o mayor profundidad de razonamiento según la tarea.

Es relevante ahora porque demuestra que un modelo sub-1B puede ofrecer contexto de 256K tokens y modos de razonamiento con pesos abiertos, publicados en formatos BF16 safetensors, GGUF (BF16, Q8_0, Q4_K_M) y MLX (4 y 8 bits), lo que facilita su despliegue en hardware de consumo y en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (familia Qwen3.5, transformer) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); MLX 4-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura `qwen35` de Qwen3.5, un transformer causal para generacion de texto con atencion de contexto largo que soporta hasta 262.144 tokens nativos. Se trata de un fine-tuning (relacion `base_model_relation: finetune`) sobre Qwen/Qwen3.5-0.8B, no de un entrenamiento desde cero.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La innovacion tecnica destacable documentada es el soporte nativo de dos modos de generacion (thinking y non-thinking) controlables por plantilla de chat, junto con la publicacion de cuantizaciones GGUF y MLX listas para usar en runtimes locales.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla de chat compatible con Qwen3.5.
- Modo thinking (razonamiento explicito mediante etiquetas think) y modo non-thinking, conmutables via `enable_thinking`.
- Generacion de codigo: HumanEval no-thinking 35,37 % y thinking 37,80 % en BF16.
- Razonamiento matematico: MATH-500 39,60 % (non-thinking) y 42,20 % (thinking); GSM8K 65,73 % en non-thinking.
- Seguimiento de instrucciones evaluado con IFEval (hasta 67,51 % instruction-level loose en non-thinking).
- Contexto largo de hasta 262.144 tokens nativos.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no documentado explicitamente; el modo thinking sugiere razonamiento interno, pero no se detallan capacidades de agente.
- Vision, audio: no disponibles.

## Casos de uso
- Asistente conversacional local en portatil o equipo de consumo: con cuantizacion Q4_K_M (unos 0,5 GB) el modelo cabe en GPU integrada o CPU, y su modo non-thinking ofrece respuestas rapidas para chat general.
- Analisis de documentos largos: la ventana nativa de 262.144 tokens permite resumir o extraer informacion de contratos, informes o libros completos sin troceado agresivo, aunque conviene validar la calidad en contextos extremos.
- Generacion de codigo asistida en IDE: con HumanEval en torno al 35-38 %, es adecuado para autocompletado y snippet generation de baja criticidad, no para tareas complejas sin revision.
- Prototipado de pipelines de razonamiento: el modo thinking permite experimentar con cadenas de razonamiento en un modelo pequeno antes de escalar a modelos mayores, reduciendo coste de iteracion.
- Despliegue en Apple Silicon: las variantes MLX 4-bit y 8-bit permiten ejecutar el modelo en Mac con `mlx-lm`, util para demos offline y desarrollo local.
- Evaluacion comparativa de fine-tunes: al ser un fine-tune de Qwen3.5-0.8B con benchmarks publicados, sirve como referencia para medir el efecto de tecnicas de ajuste sobre un modelo base conocido.
- Educacion e investigacion: modelo pequeno con pesos abiertos y contexto largo, adecuado para estudiar comportamiento de modelos sub-1B en tareas de instruccion y matemáticas.

## Benchmarks y rendimiento
Todos los resultados se midieron sobre el GGUF BF16 en precision completa (checkpoint J4-B), con decodificacion greedy y `maxNewTokens=32768`. Las cuantizaciones no se han evaluado por separado. Las entradas TBD estan pendientes.

| Benchmark | Non-thinking (%) | Thinking (%) |
|---|---:|---:|
| HumanEval | 35,37 | 37,80 |
| HumanEval+ | 31,10 | 34,15 |
| MBPP | 48,15 | 46,30 |
| MBPP+ | 40,74 | 38,36 |
| MATH-500 | 39,60 | 42,20 |
| GSM8K (strict explicit-answer parse) | 65,73 | 60,50 |
| IFEval (prompt-level strict) | 51,94 | 46,58 |
| IFEval (prompt-level loose) | 57,30 | 51,57 |
| IFEval (instruction-level strict) | 62,59 | no disponible |
| IFEval (instruction-level loose) | 67,51 | no disponible |
| GPQA-Diamond | 20,20 | 10,61 |
| MMLU (strict letter parse) | 52,98 | TBD |
| MMLU (with boxed-value mapping) | 53,87 | TBD |
| MMLU-Pro | TBD | TBD |
| LiveCodeBench-v6 | 2,75 | 3,32 |

Notas del autor: GSM8K usa un parser estricto de respuesta explicita (`#### 42`, respuestas en caja o "The answer is 42"). El score principal de MMLU extrae la letra de opcion; la fila adicional mapea valores de respuesta explicitos a la opcion correspondiente.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 1,5 GB de pesos mas overhead de activaciones y KV cache (el repo pesa 1,5 GB).
- VRAM estimada en Q8_0: del orden de 0,8-0,9 GB.
- VRAM estimada en Q4_K_M: del orden de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, etc.) con amplio margen; tambien A100/H100 para despliegues con contexto muy largo, donde la KV cache domina el consumo.
- Cabe en GPU consumer y en GPU integradas; en CPU es viable con cuantizacion Q4_K_M.
- Opciones de despliegue documentadas: Transformers, vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 32768`), llama.cpp (GGUF con `--jinja -cnv`), Ollama (`hf.co/pinoutlabs/slime-0.8B-GGUF`) y MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada. Conviene tener en cuenta que el contexto de 262.144 tokens exige memoria KV considerable y que el ejemplo de vLLM limita `--max-model-len` a 32768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| slime-0.8B | 752 M | 262.144 | Apache 2.0 | HF (safetensors, GGUF, MLX) | MMLU 52,98; HumanEval 35,37 (non-thinking) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible en esta ficha | no disponible en esta ficha | HF | no disponible en esta ficha |
| Alternativas sub-1B (p. ej. Llama 3.2 1B, Gemma 3 1B) | ~1 B | no disponible en esta ficha | no disponible en esta ficha | HF | no disponible en esta ficha |

No se dispone en la informacion proporcionada de resultados de benchmarks de los modelos comparables, por lo que la comparativa de rendimiento queda limitada al modelo base Qwen3.5-0.8B, del que tampoco se aportan cifras.

## Limitaciones y advertencias
- Modelo pequeno: el propio autor advierte que puede producir respuestas incorrectas, codigo defectuoso o razonamiento repetitivo.
- Riesgo de alucinacion elevado en tareas de conocimiento (GPQA-Diamond 20,20 % non-thinking, 10,61 % thinking; LiveCodeBench-v6 por debajo del 4 %).
- Puede continuar generando hasta alcanzar el limite de tokens; se recomienda fijar `max_new_tokens` y revisar salidas.
- El modo thinking no mejora de forma uniforme: empeora GSM8K (60,50 frente a 65,73), IFEval y GPQA-Diamond respecto al modo non-thinking.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- Los benchmarks se midieron solo en BF16; el rendimiento en Q4_K_M, Q8_0 y MLX puede degradarse.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos.
- Capacidades de tool calling y agentes no documentadas; no asumir su soporte en produccion.
- El contexto nativo de 262.144 tokens no implica calidad equivalente en toda la ventana; el ejemplo de vLLM usa 32768.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/pinoutlabs/slime-0.8B
- GGUF: https://huggingface.co/pinoutlabs/slime-0.8B-GGUF
- MLX 4-bit: https://huggingface.co/pinoutlabs/slime-0.8B-MLX-4bit
- MLX 8-bit: https://huggingface.co/pinoutlabs/slime-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
