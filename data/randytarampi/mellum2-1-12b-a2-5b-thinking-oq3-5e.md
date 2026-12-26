# randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ3.5e

## Resumen

Mellum2.1-12B-A2.5B-Thinking-oQ3.5e es una cuantización de precisión mixta afin en formato MLX del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de razonamiento con arquitectura Mixture-of-Experts (MoE) especializado en código. El original cuenta con 12.000 millones de parámetros totales, 2.500 millones activos por token, 64 expertos (8 activos por token) y una ventana de contexto de 131.072 tokens. Emite su razonamiento mediante etiquetas think antes de la respuesta final.

La versión cuantizada la publica el usuario randytarampi mediante el cuantizador oQe de oMLX 0.8.8. Aplica una base de 3 bits con down-projections de expertos en 4 bits, ponderación de canales activación-consciente (imatrix), reajuste de escalas por mínimos cuadrados y verificación de salida capa a capa; los routers MoE y las normas se mantienen en precisión completa. El resultado pesa 6,08 GB (unos 4,00 bits efectivos por peso, frente a 24,30 GB del BF16 original) y tiene como objetivo Macs de 16 GB con el máximo rendimiento de decodificación posible.

Su relevancia radica en hacer viable un modelo MoE de razonamiento y código de 12B en hardware de consumo con memoria unificada Apple, manteniendo una tasa de acierto en HumanEval base del 94,5% (155/164) y velocidades de decodificación de hasta 170 tok/s en un Apple M3 Max. Es un formato orientado exclusivamente a runtimes MLX (mlx-lm, oMLX, LM Studio), no a ecosistemas CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts), 64 expertos con 8 activos por token |
| Parámetros totales | 12B |
| Parámetros activos | 2,5B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | oQ3.5e (base 3-bit, down-projections de expertos 4-bit, `group_size=64`), ~4,00 bits efectivos por peso |
| Idiomas soportados | en (único idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6,08 GB / 5,66 GiB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts orientado a razonamiento y generación de código: de los 12B parámetros totales, solo 2,5B se activan por token, repartidos entre 64 expertos con 8 activos por cada token. La ventana de contexto alcanza 131.072 tokens y el modelo genera su cadena de razonamiento dentro de etiquetas think antes de emitir la respuesta final. La información proporcionada no detalla la composición del corpus de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de RLHF o DPO; tampoco describe innovaciones de atención o decodificación más allá de la propia arquitectura MoE.

La cuantización `oQ3.5e` se generó con oMLX 0.8.8 sobre el BF16 original (24,30 GB). El proceso combina una base de 3 bits con down-projections de expertos promovidas a 4 bits, reajuste de escalas mediante mínimos cuadrados, ponderación de canales sensible a activaciones (imatrix) y verificación de la salida de cada capa. Los routers MoE y las capas de normalización quedan a precisión completa, y determinadas capas sensibles (heads y atención) se promocionan. La configuración de generación fija `bos_token_id=0` y `eos_token_id=28` (`<|im_end|>`) sin hiperparámetros de muestreo embebidos, por lo que deben pasarse explícitamente.

## Capacidades

- Generación de texto con razonamiento explícito en etiquetas think antes de la respuesta.
- Generación y razonamiento sobre código, con especialización declarada en tareas de coding.
- Conversación multiturno (pipeline tag `conversational`).
- Contexto largo de 131.072 tokens, apto para repositorios extensos o historiales de conversación largos.
- Modo instrucción y modo razonamiento disponibles como builds hermanos de la misma serie (Thinking e Instruct).
- No consta soporte explícito de tool calling, function calling, visión, audio ni capacidades de agente en la información proporcionada; tampoco multilingüe más allá del inglés declarado.

## Casos de uso

- Asistente de programación en Mac de 16 GB: el modelo cuantizado ocupa 6,08 GB de pesos y alcanza 147 tok/s de decodificación a 16K de contexto en un M3 Max, lo que permite ejecutarlo junto a herramientas locales (IDE, terminal) sin salir de la memoria unificada.
- Completado de código en editor con mlx-lm: con 131.072 tokens de ventana se pueden incluir varios ficheros del proyecto en el prompt y obtener sugerencias coherentes con el contexto del repositorio.
- Generación de tests unitarios y análisis de código en pipelines locales: el modo razonamiento que emite bloques think resulta útil para explicar decisiones de refactorización antes de generar parches.
- Autoformación y prototipado de agentes de código en entornos sin GPU NVIDIA: al correr sobre MLX, se puede integrar en scripts de Python en macOS con mlx-lm >= 0.32.0 y transformers >= 5.11.0.
- Evaluación rápida de modelos MoE de razonamiento: la cuantización permite comparar el comportamiento del modelo original BF16 frente a variantes de 3,5, 4 y 6 bits en el mismo equipo, con métricas reproducibles de HumanEval y HumanEval+.
- Despliegue en portátiles con LM Studio: al ser un formato MLX estándar, el modelo puede cargarse directamente en LM Studio para uso interactivo sin infraestructura adicional.
- Servicio de generación de documentación técnica a partir de código: el contexto de 131K permite introducir módulos completos y pedir resúmenes o docstrings consistentes.

## Benchmarks y rendimiento

Datos proporcionados en la model card (EvalPlus, 164 tareas, greedy, presupuesto de 8.192 tokens incluyendo razonamiento; hardware Apple M3 Max 128 GB, oMLX 0.8.8):

| Build | Pesos | bpw ef. | 1K PP/TG (tok/s) | 4K PP/TG (tok/s) | 16K PP/TG (tok/s) | Pico @16K | HumanEval | HumanEval+ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| JetBrains BF16 | 24,30 GB | 16,00 | 2273 / 69,5 | 2106 / 68,9 | 1868 / 65,6 | 25,42 GB | 156/164 (95,1%) | 153/164 (93,3%) |
| Thinking-oQ6e | 10,14 GB | 6,68 | 2215 / 124,3 | 1999 / 122,3 | 1776 / 112,9 | 11,33 GB | 159/164 (97,0%) | 151/164 (92,1%) |
| imaadd05 mlx-6bit-g64 | 9,87 GB | 6,50 | 1564 / 110,3 | 1558 / 101,1 | 1425 / 102,3 | 11,06 GB | 156/164 (95,1%) | 146/164 (89,0%) |
| Thinking-oQ4e | 7,30 GB | 4,80 | 2235 / 148,2 | 1936 / 147,5 | 1764 / 133,1 | 8,48 GB | 156/164 (95,1%) | 149/164 (90,9%) |
| imaadd05 mlx-nvfp4 | 6,84 GB | 4,50 | 2136 / 144,5 | 1769 / 143,1 | 1635 / 132,6 | 8,03 GB | 153/164 (93,3%) | 147/164 (89,6%) |
| randmaru mlx-mxfp4 | 6,46 GB | 4,25 | 2313 / 154,7 | 2055 / 150,8 | 1815 / 138,8 | 7,65 GB | 154/164 (93,9%) | 149/164 (90,9%) |
| **Thinking-oQ3.5e (esta ficha)** | **6,08 GB** | **4,00** | **2324 / 170,0** | **2061 / 166,7** | **1822 / 147,3** | **7,27 GB** | **155/164 (94,5%)** | **145/164 (88,4%)** |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: pesos de 6,08 GB; pico medido de 7,27 GB con contexto de 16K en MLX.
- GPU o equipos recomendados: Apple Silicon con memoria unificada; los datos de rendimiento corresponden a un Apple M3 Max con 128 GB. El objetivo declarado del author es Macs de 16 GB.
- Cabida en GPU de consumo: no aplica en CUDA; es un formato MLX para Apple Silicon (GPU NVIDIA/AMD no soportadas por mlx-lm).
- Opciones de despliegue: mlx-lm >= 0.32.0 (con transformers >= 5.11.0), oMLX >= 0.8.8, LM Studio. No hay conversión GGUF indicada en la información disponible.
- Latencia y throughput medidos (M3 Max): 2324 tok/s de prefill y 170,0 tok/s de decodificación a 1K; 2061/166,7 a 4K; 1822/147,3 a 16K.

## Comparativa con modelos similares

| Alternativa | Parámetros totales/activos | Contexto | HumanEval / HumanEval+ | Licencia | Tamaño en 4-bit aprox. | Disponibilidad |
|---|---|---|---|---|---|---|
| Thinking-oQ3.5e (esta ficha) | 12B / 2,5B | 131.072 | 155/164 · 145/164 | Apache 2.0 | 6,08 GB | MLX |
| Thinking-oQ4e | 12B / 2,5B | 131.072 | 156/164 · 149/164 | Apache 2.0 | 7,30 GB | MLX |
| randmaru mlx-mxfp4 | 12B / 2,5B | 131.072 | 154/164 · 149/164 | Apache 2.0 | 6,46 GB | MLX |
| JetBrains BF16 original | 12B / 2,5B | 131.072 | 156/164 · 153/164 | Apache 2.0 | 24,30 GB | BF16 |

Frente al original BF16 pierde 1 punto de acierto en HumanEval base y 8 en HumanEval+ a cambio de reducir 4 veces el tamaño de pesos; frente a Thinking-oQ4e gana 8 puntos porcentuales de decodificación a 1K (170 frente a 148 tok/s) pero pierde 4 tareas en HumanEval+ (145 frente a 149). No se dispone de alternativas externas del mismo tamaño comparadas en la información.

## Limitaciones y advertencias

- La penalización de HumanEval+ (145/164 frente a 149/164 en oQ4e y 153/164 en BF16) indica degradación notable en casos límite; la model card recomienda usar oQ4e u oQ6e si hay memoria suficiente.
- El modelo solo declara inglés; no hay evidencia de rendimiento multilingüe.
- El modo razonamiento añade 1.800–2.100 tokens de media en las tareas evaluadas, por lo que debe reservarse presupuesto suficiente en `max_tokens` para no truncar las etiquetas think.
- La configuración de generación no incluye hiperparámetros de muestreo: es obligatorio pasarlos explícitamente (JetBrains recomienda `temperature=0.6, top_p=0.95, top_k=20` para chat).
- Es un formato MLX: requiere mlx-lm >= 0.32.0 y transformers >= 5.11.0; no funciona en vLLM, llama.cpp ni Ollama según la información disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones especiales; aun así, conviene revisar la model card del modelo base por si existen términos adicionales.
- No se han publicado evaluaciones de sesgos ni de robustez frente a alucinación para esta cuantización; el autor no proporciona datos al respecto.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ3.5e
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Serie oQ6e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ6e · https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ6e
- Serie oQ4e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ4e · https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ4e
- Serie oQ3.5e Instruct: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ3.5e
- Comparativas externas: https://huggingface.co/imaadd05/Mellum2.1-12B-A2.5B-Thinking-mlx-6bit-g64 · https://huggingface.co/imaadd05/Mellum2.1-12B-A2.5B-Thinking-mlx-nvfp4 · https://huggingface.co/randmaru/Mellum2.1-12B-A2.5B-Thinking-mlx-mxfp4
- Cuantizador oMLX: https://github.com/jundot/omlx · https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Investigación Mellum-MLX: https://github.com/imaddde867/mellum-mlx
- Artículo arXiv citado: arxiv:2605.31268
