# sakthivarshans/SyndraX-125M

## Resumen

SyndraX-125M es un modelo de lenguaje de tipo base, entrenado desde cero por el usuario de Hugging Face sakthivarshans, con 125.856.512 parámetros y una arquitectura decoder-only al estilo Qwen3 (`Qwen3ForCausalLM`). Se entrenó sobre 2.490.368.000 tokens procedentes de una mezcla de FineWeb-Edu, DCLM-baseline, Project Gutenberg y CodeParrot-clean, en dos GPU NVIDIA T4, con precisión mixta fp16 y PyTorch DDP.

El modelo continúa texto; no está ajustado para instrucciones ni para diálogo, y el autor advierte explícitamente de que no debe usarse en producción ni para tomar decisiones sobre personas. Su relevancia es de tipo didáctico y experimental: demuestra cómo entrenar un transformer moderno (RMSNorm, RoPE, GQA, QK-norm, SwiGLU, embeddings atados) con recursos de Kaggle y compararlo frente a GPT-2 124M con resultados prácticamente equivalentes en la media de siete tareas de evaluación zero-shot.

La ventana de contexto es de 1.024 tokens, el vocabulario de 32.768 tokens (BPE a nivel de byte entrenado sobre la mezcla de datos) y la licencia es Apache 2.0, lo que permite usos comerciales y derivados con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer estilo Qwen3 (`Qwen3ForCausalLM`), RMSNorm, RoPE, grouped-query attention (12 cabezas query / 4 KV), QK-norm, SwiGLU, embeddings atados |
| Parametros totales | 125.856.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en fp16/bf16; el autor no publica cuantizaciones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Inglés (etiqueta `en`); el autor indica que otros idiomas son débiles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,5 GB) |

## Arquitectura y entrenamiento

El modelo emplea un decoder transformer de 16 capas, dimensión de modelo 768 y dimensión de feed-forward 2048, con vocabulario de 32.768 tokens. Incorpora técnicas habituales en modelos modernos: normalización RMSNorm, embeddings rotatorios (RoPE), atención con consultas agrupadas (12 cabezas query, 4 cabezas KV), QK-norm, activación SwiGLU y embeddings de entrada y salida atados. No hay innovaciones propietarias ni decodificación especulativa publicada.

El entrenamiento consumió 2.490.368.000 tokens en 19.000 pasos de 131.072 tokens, repartidos en dos fases: pasos 0–6.000 con 500 pasos de warmup y decaimiento en el último 12 %, y pasos 6.000–19.000 con un nuevo warmup de 500 pasos y decaimiento desde el paso 17.572. Se usó AdamW con LR pico de 6e-4, weight decay 0,1 y clipping de gradiente 1,0. La mezcla de datos fue aproximadamente 45 % FineWeb-Edu (`sample-10BT`), 35 % DCLM-baseline, 17 % Project Gutenberg y 3 % CodeParrot-clean (Python). La pérdida de validación final fue 3,111 en FineWeb-Edu, 3,294 en DCLM, 3,094 en Gutenberg y 1,705 en Python. Solo los últimos 2.000 millones de tokens se sometieron a decontaminación filtrando coincidencias de 13 palabras con LAMBADA, HellaSwag, ARC y PIQA; los primeros 1.000 millones no se filtraron.

## Capacidades

- Generación de texto autoregresiva en inglés, en modo continuación de contexto (base, sin alineamiento de instrucciones).
- Modelado de lenguaje sobre texto web y educativo, así como prosa literaria de dominio público.
- Generación de código Python (el autor reporta pérdida de validación de 1,705 sobre Python), aunque sin evaluación de benchmarks de código.
- Razonamiento básico de sentido común y respuesta a preguntas de ciencia escolar, con rendimiento cercano a GPT-2 124M.
- Multilingüe: únicamente inglés según la etiqueta del modelo; el autor señala que otros idiomas son débiles.
- No dispone de tool calling, function calling, agentes, modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación y educación sobre entrenamiento desde cero: el modelo sirve como referencia reproducible (código en GitHub y pesos públicos) para estudiar configuraciones de transformer moderno a pequeña escala.
- Experimentos de tokenización y mezcla de datos: permite comparar el efecto de distintas proporciones de datos web, libros y código en modelos de ~125M parámetros.
- Generación de texto de relleno o creativo en inglés en entornos de demostración: su pérdida baja en Project Gutenberg (3,094) lo hace aceptable para completar fragmentos de prosa literaria.
- Autocompletado de código Python en escenarios de laboratorio: aunque no hay benchmarks de código, la porción de CodeParrot-clean se refleja en una pérdida de 1,705, útil para probar pipelines de preentrenamiento de código.
- Pruebas de infraestructura de despliegue: su tamaño de 0,5 GB permite validar carga con `transformers`, TGI o endpoints compatibles en máquinas modestas o CPU.
- Línea base para estudios de cuantización: los desarrolladores pueden generar sus propias conversiones GGUF/AWQ y medir degradación frente a fp16.
- Generación de datos sintéticos para experimentos de destilación o aumento de corpus en inglés.

## Benchmarks y rendimiento

Evaluación zero-shot con `lm-evaluation-harness` en float32, CPU y batch size 8, sobre conjuntos de test completos:

| Test | Metrica | SyndraX-125M | GPT-2 (124M) |
|---|---|---|---|
| ARC-Easy | acc_norm | 42,5 | 39,5 |
| ARC-Challenge | acc_norm | 24,6 | 22,7 |
| OpenBookQA | acc_norm | 29,4 | 27,2 |
| Winogrande | acc | 52,9 | 51,6 |
| HellaSwag | acc_norm | 30,1 | 31,1 |
| PIQA | acc_norm | 61,0 | 62,5 |
| LAMBADA | acc | 30,9 | 32,6 |
| LAMBADA | perplexity (menor es mejor) | 48,8 | 40,1 |
| Media de 7 tareas | accuracy | 38,8 | 38,2 |

El autor indica que el error estándar de cada puntuación es de aproximadamente 0,5 a 2 puntos (mayor en OpenBookQA y Winogrande), por lo que las diferencias individuales están dentro del ruido. De media los dos modelos están prácticamente empatados.

## Requisitos de hardware

- Inferencia en fp16/bf16: aproximadamente 0,5 GB de pesos, más unas décimas de GB para el contexto y los estados (1.024 tokens). Menos de 1 GB de VRAM en total.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3050, RTX 4060, RTX 4090, incluso en iGPU con memoria compartida. También funciona en CPU con `transformers` en float32, como demuestra la evaluación del autor.
- GPU de clase数据中心 (A100, H100, L40S) innecesarias salvo para servir muchas peticiones concurrentes.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM`), text-generation-inference (etiquetado `text-generation-inference` y `endpoints_compatible`), y despliegue en Hugging Face Inference Endpoints. No se publican pesos GGUF para `llama.cpp`, aunque la arquitectura Qwen3 es convertible.
- Latencia y throughput: no se han publicado mediciones; con 125M parámetros y 0,5 GB de pesos cabe esperar generación en tiempo real incluso en CPU, pero es una estimación no documentada.
- Entrenamiento: el autor usó 2 GPU NVIDIA T4, fp16 y PyTorch DDP. No se han publicado requisitos para fine-tuning adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento comparable | Disponibilidad |
|---|---|---|---|---|---|
| SyndraX-125M | 125,9M | 1.024 | Apache 2.0 | Media 38,8 en 7 tareas (lm-eval) | Hugging Face, GitHub, Space demo |
| GPT-2 (124M) | 124M | 1.024 | MIT (pesos OpenAI) | Media 38,2 en mismas tareas | Universal |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | No disponible en la información | Hugging Face |
| Qwen3-0.6B | ~600M | mayor que 1.024 | Apache 2.0 | No disponible en la información | Hugging Face |

SyndraX-125M está a la par de GPT-2 124M en la media de tareas (38,8 frente a 38,2) y gana en cuestiones científicas (ARC-Easy, ARC-Challenge, OpenBookQA) y Winogrande, mientras cede en HellaSwag, PIQA y LAMBADA. No se dispone de resultados frente a SmolLM-135M ni Qwen3-0.6B en la información proporcionada.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones ni mantiene diálogo; responde continuando texto. No debe usarse como asistente sin fine-tuning.
- Alucinación y errores factuales: el autor advierte de que "a menudo afirma hechos falsos"; el recall factual es débil y el razonamiento limitado por el tamaño y la cantidad de tokens.
- Entrenamiento incompleto para su tamaño: 2,49B tokens para 125M parámetros está por debajo de los estándares actuales.
- Contexto corto: la ventana de 1.024 tokens limita tareas que requieran contexto largo.
- Idioma: entrenado principalmente con texto web y educativo en inglés y libros antiguos; los idiomas distintos del inglés y el lenguaje conversacional moderno son débiles.
- Decontaminación parcial: los primeros 1.000 millones de tokens no se filtraron y los ítems de benchmark con menos de 13 palabras no pueden detectarse con el método usado, por lo que puede haber cierto solapamiento con los benchmarks evaluados.
- Licencia Apache 2.0 permite uso comercial con atribución, pero el autor desaconseja explícitamente el uso en producción y para decisiones sobre personas.
- Sin cuantizaciones ni métricas de latencia publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/sakthivarshans/SyndraX-125M
- Demo Space: https://huggingface.co/spaces/sakthivarshans/SyndraX-demo
- Código en GitHub: https://github.com/sakthivarshans/SyndraX
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset Project Gutenberg: https://huggingface.co/datasets/manu/project_gutenberg
- Dataset CodeParrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Herramienta de evaluación: https://github.com/EleutherAI/lm-evaluation-harness
