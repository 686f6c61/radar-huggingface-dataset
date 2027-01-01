# SLM-Records/AlgoDriveAI__Inferno-Exp-1.0

## Resumen

Inferno-Exp-1.0 es un modelo de lenguaje base de tipo decoder-only con 76,16 millones de parámetros, entrenado desde cero por AlgoDriveAI y publicado bajo el perfil SLM-Records en Hugging Face. Se presenta como un modelo "math-first": su entrenamiento se centra en aritmética y problemas verbales de matemáticas, y está orientado a las pruebas de small language models de AxiomicLabs (ArithMark 3.0 y ArithMark 2.0) empleadas en retos de SLM.

La arquitectura es un transformer con atención de consulta agrupada (GQA, 8 cabezas de consulta y 2 de KV, dimensión de cabeza 80, RoPE de cabeza completa), 14 capas de ancho 640, feed-forward SwiGLU de ancho interno 1536 y ventana de contexto de 2048 tokens. Usa el tokenizador de Mistral-7B-v0.1 (ampliado a 32.064 entradas) y embeddings de entrada y salida atados.

Es relevante porque explora el límite de rendimiento aritmético en modelos muy pequeños (<100 M de parámetros) y publica una evaluación reproducible con scripts oficiales de terceros (ArmithMark y lm-evaluation-harness). No obstante, es un modelo base sin ajuste de instrucciones, con resultados moderados fuera del dominio aritmético y una licencia Apache 2.0 que facilita su reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (8 cabezas de consulta / 2 de KV, head dim 80, RoPE de cabeza completa), SwiGLU, 14 capas × ancho 640 |
| Parámetros totales | 76.163.200 (76,16 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer estándar de solo decoder, con 14 capas de ancho 640 y atención GQA de 8 cabezas de consulta frente a 2 de clave/valor (dimensión de cabeza 80), rotación posicional RoPE aplicada a la cabeza completa y feed-forward SwiGLU de ancho interno 1536. Los embeddings de entrada y de salida están atados. El tokenizador es el de Mistral-7B-v0.1, con el vocabulario ampliado a 32.064 entradas y `<|endoftext|>` como separador de documentos.

El entrenamiento se realizó sobre el dataset AlgoDriveAI/SLM_v3 durante 2 épocas, con optimizador AdamW y un calendario WSD (warmup-stable-decay). El checkpoint publicado corresponde al paso 290.000 (identificado como `vanilla_gqa_epochs_r1`). La model card no detalla el número exacto de tokens procesados ni la composición interna del dataset, más allá de indicar que está centrado en aritmética y problemas verbales de matemáticas. No se menciona RLHF, DPO ni ninguna etapa de ajuste por preferencias: es un modelo base puro. El código del modelo se distribuye en el propio repositorio, por lo que la carga exige `trust_remote_code=True`.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de 2048 tokens.
- Aritmética por continuación de log-verosimilitud, especialmente fuerte con una sola operación (95,04 % en ArithMark 2.0) y degradada con 2 y 3 operadores.
- Resolución de problemas verbales aritméticos (54,20 % en ArithMark 3.0).
- Razonamiento físico y de sentido común básico (56,58 % en PIQA, 27,46 % en HellaSwag).
- Respuestas a preguntas de ciencia elemental (40,24 % en ARC-Easy, 24,66 % en ARC-Challenge).
- Modelo base: no incluye ajuste de instrucciones, por lo que no se garantiza seguimiento de instrucciones ni formato de chat.
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés declarado en la tarjeta.

## Casos de uso

- Evaluación de aritmética en modelos pequeños: sirve como referencia base para medir cuánto rinde un modelo de ~76 M de parámetros en ArithMark 2.0 y 3.0 antes de escalar el tamaño o el volumen de datos.
- Experimentos de ablación de arquitectura: permite comparar GQA frente a atención estándar, o SwiGLU frente a otros feed-forward, con un coste computacional mínimo y una receta de entrenamiento reproducible.
- Enseñanza y aprendizaje de preentrenamiento: el repositorio incluye el código del modelo, por lo que resulta didáctico para estudiar cómo se construye y entrena un transformer con tokenizador heredado de un modelo mayor.
- Generación de complementos aritméticos simples: en tareas de continuación de texto donde la respuesta correcta sea una operación de un solo operador, el modelo alcanza un 95 % de acierto en la evaluación declarada.
- Prototipado de pipelines de inferencia ligeros: con 76 M de parámetros, cabe en GPU de gama de entrada y en CPU, lo que permite validar procesos de carga con `trust_remote_code`, cuantización personalizada o integración en aplicaciones de bajo presupuesto.
- Base para ajuste fino (fine-tuning) en dominios aritméticos o de problemas matemáticos escolares: al estar bajo Apache 2.0 y ser un modelo base, se puede reentrenar con datasets específicos de problemas verbales sin restricciones comercial es.
- Benchmarking de librerías de evaluación: útil como modelo de pruebas para lm-evaluation-harness y scripts de ArithMark con datasets abiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo, en su mayoría sin verificación externa (`verified: false`):

| Benchmark | Métrica | Valor | Fuente / script |
|---|---|---|---|
| ArithMark 3.0 (problemas verbales aritméticos) | acc_norm (length-normalized) | 54,20 | bencharithmark-3.py, float32 |
| ArithMark 3.0 (problemas verbales aritméticos) | acc (continuación en bruto) | 54,20 | bencharithmark-3.py, float32 |
| ArithMark 2.0 (aritmética entera) | acc (global) | 67,32 | benchmark_arithmark-2.0.py, bfloat16 |
| ArithMark 2.0 (1 operador) | acc | 95,04 | benchmark_arithmark-2.0.py, bfloat16 |
| ArithMark 2.0 (2 operadores) | acc | 46,93 | benchmark_arithmark-2.0.py, bfloat16 |
| ArithMark 2.0 (3 operadores) | acc | 28,60 | benchmark_arithmark-2.0.py, bfloat16 |
| HellaSwag (validación) | acc_norm 0-shot | 27,46 | lm-evaluation-harness, float32 |
| ARC-Easy (test) | acc_norm 0-shot | 40,24 | lm-evaluation-harness, float32 |
| ARC-Challenge (test) | acc_norm 0-shot | 24,66 | lm-evaluation-harness, float32 |
| PIQA (validación) | acc_norm 0-shot | 56,58 | lm-evaluation-harness, float32 |

El patrón muestra un rendimiento claramente orientado a la aritmética: 95,04 % con un operador, caída a 46,93 % con dos y a 28,60 % con tres. En tareas de sentido común y ciencia, los valores son bajos o muy bajos, coherentes con un modelo base de 76 M de parámetros entrenado con foco matemático. No se han publicado comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 76,16 M de parámetros ocupan aproximadamente 305 MB; en bfloat16/float16, unos 152 MB. Con cuantización de 8 bits, unos 76 MB, y en 4 bits, alrededor de 38 MB, además del overhead de activaciones y del código de atención personalizado.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente (GTX 1650, RTX 3050, RTX 4060, T4). En GPU de datacenter (A100, H100) el modelo queda ampliamente sobredimensionado para la VRAM disponible.
- GPU de consumo: cabe sin problemas en cualquier GPU de consumo con más de 1 GB libre; también puede ejecutarse en CPU (la tarjeta menciona explícitamente un demo en Colab con T4 y en CPU con menor velocidad).
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `trust_remote_code=True`, como muestra la tarjeta. No se documentan pesos GGUF ni compatibilidad con llama.cpp, Ollama, vLLM o TGI; al tratarse de un modelo con código personalizado, la integración en motores de alta concurrencia requeriría trabajo adicional.
- Latencia y throughput: no se han publicado cifras. El tamaño de parámetros y el contexto de 2048 tokens permiten anticipar un throughput muy alto en GPU modestas, pero no hay mediciones oficiales.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia estructural consta únicamente el uso del tokenizador de Mistral-7B-v0.1, sin que se aporten resultados de modelos competidores.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inferno-Exp-1.0 | 76,16 M | 2048 | Apache 2.0 | Hugging Face (SLM-Records/AlgoDriveAI) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable y no incluye plantilla de chat; se debe usar como generador de continuaciones.
- Rendimiento bajo en sentido común y ciencia (HellaSwag 27,46 %, ARC-Challenge 24,66 %), por lo que no es adecuado para tareas generales de comprensión.
- Fuerte degradación aritmética al aumentar el número de operadores (95,04 % → 46,93 % → 28,60 %), lo que limita su uso en problemas de varias operaciones.
- Solo entrenado para inglés: no hay datos que respalden capacidades multilingües.
- Riesgo de alucinación esperable en un modelo base de 76 M de parámetros; los resultados no verificados (`verified: false`) proceden del autor y no cuentan con validación independiente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código arbitrario del repositorio; conviene auditar el archivo de modelado antes de desplegarlo.
- El tokenizador está ampliado a 32.064 entradas a partir de Mistral-7B-v0.1, lo que puede introducir tokens poco o nada entrenados según la composición del dataset, dato no publicado.
- No se documentan restricciones comerciales: la licencia Apache 2.0 permite uso comercial con atribución, pero no se han revisado posibles derechos sobre el dataset de entrenamiento.
- Ausencia de pesos GGUF publicados reduce las opciones de despliegue en entornos CPU o de baja cuantización sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/AlgoDriveAI__Inferno-Exp-1.0
- Dataset ArithMark 3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark 2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset PIQA: https://huggingface.co/datasets/ybisk/piqa
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Demo interactivo: script Gradio incluido en la model card para ejecutar en Google Colab (https://colab.research.google.com)
