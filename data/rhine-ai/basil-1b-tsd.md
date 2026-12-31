# Rhine-AI/basil-1b-tsd

## Resumen
Basil-1B-TSD es un modelo de lenguaje de difusión de 1.000 millones de parámetros desarrollado por Rhine AI Lab (Universidad de Basilea) para matemáticas y código. Se trata de un fine-tuning del checkpoint base Rhine-AI/basil-1b entrenado con Temporal Self-Distillation (TSD), un método propio para acelerar la decodificación en paralelo en modelos de difusión. Es relevante porque combina una arquitectura poco convencional (block diffusion con transformer enlazado en bucle) con un rendimiento que, según el autor, está a la altura de Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval y supera al resto de modelos de difusión medidos en velocidad.

El modelo se entrenó desde cero con aproximadamente 89.000 millones de tokens en unas 1.900 horas de GPU, sin pesos preentrenados en su linaje. Con TSD se llega a 1.318–1.459 tok/s en FP8 y a 50,93 % de media a 903 tok/s en BF16 sobre una sola H200. Su ventana de contexto efectiva en el motor de inferencia es de 4.864 tokens y la licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion con transformer enlazado en bucle (looped transformer), bloque de 32 tokens |
| Parametros totales | 1.000.251.680 (según metadatos del Hub) |
| Parametros activos | No es MoE |
| Longitud de contexto | 4.864 tokens en el motor basil-infer (no disponible en transformers) |
| Tipos de cuantizacion | BF16 y FP8 estático per-tensor (float8_e4m3fn, con lm_head en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, requiere trust_remote_code) |

## Arquitectura y entrenamiento
Basil-1B-TSD es un modelo de difusión de lenguaje con block diffusion de tamaño de bloque 32. Cada bloque comienza como tokens aleatorios y se refina en paralelo; los bloques anteriores permanecen fijos y se almacenan en caché. La red utiliza un transformer enlazado en bucle compuesto por un preludio de 2 bloques, un núcleo de 5 bloques reutilizado hasta 4 veces y una coda de 7 bloques, de modo que cada pasada forward ejecuta 29 bloques con 1.000 millones de parámetros.

El entrenamiento partió de cero sobre aproximadamente 89.000 millones de tokens y requirió unas 1.900 horas de GPU. Sobre el checkpoint Rhine-AI/basil-1b se aplicó Temporal Self-Distillation (TSD), que destila la distribución top-K del profesor en el momento de fijar cada bloque hacia los pasos de denoising previos, con una pérdida de JSD top-K con JSD_{0,5}, además de un ancla de reverse-KL congelada con semilla emparejada, sobre rollouts verificados de matemáticas, código y STEM. Esta técnica afina la confianza en los primeros pasos y eleva la aceptación paralela entre un 11 % y un 17 %, de modo que se confían más tokens por pasada forward a cambio de aproximadamente un punto de precisión frente a basil-1b en FP8. La fase de postentrenamiento del checkpoint base incluye RL con GDSD.

## Capacidades
- Generación de texto con decodificación paralela por bloques, con modo "think" (razonamiento dentro de etiquetas think antes de responder) y modo "no-think" (turno del asistente prellenado con un bloque think vacío).
- Razonamiento matemático y resolución de problemas tipo GSM8K y MATH-500.
- Generación de código de programación competitiva y resolución de tareas tipo MBPP y HumanEval.
- Auto-bloqueo de evaluación con verificación de rollouts en matemáticas, código y STEM.
- Compatible con ChatML a través de `tokenizer.apply_chat_template`.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso
- Resolución de problemas de matemáticas paso a paso: el modo think obliga al modelo a emitir razonamiento antes de la respuesta final, adecuado para aplicaciones de tutoría o corrección automática donde se requiere verificar el proceso, no solo el resultado.
- Generación de código en producción: sirve para completar funciones, corregir errores y escribir tests en pipelines de CI con un presupuesto de latencia bajo, aprovechando el modo no-think y la decodificación paralela a 1.318–1.459 tok/s en FP8.
- Evaluación automática de datos sintéticos: los rollouts verificados de matemáticas y STEM son el insumo de entrenamiento de TSD, por lo que el modelo sirve para generar y filtrar soluciones en pipelines de destilación o generación de datasets.
- Asistentes de chat técnico en inglés: aunque el contexto es de 4.864 tokens, el chat template y los modos think/no-think permiten conversaciones multi-turno en un rango de contexto moderado.
- Investigación en modelos de difusión: el checkpoint reproduce puntos exactos de la curva de Pareto (prefix_eb, gated_of, self_of) documentados por el autor, idóneo para estudios comparativos y reproducibilidad.
- Demos de baja latencia en una sola GPU: la decodificación paralela por bloques ofrece throughput superior a modelos autorregresivos del mismo tamaño en H200, útil para prototipos y servicios con SLA estricto.
- Benchmarking de agentes con verificación: el modelo produce trayectorias de código y matemáticas con etiquetas think, útiles para generar datos de evaluación de agentes.

## Benchmarks y rendimiento
Full test splits: GSM8K (1.319), MATH-500 (500, 4k), MBPP (500), HumanEval (164), 2.483 preguntas en total. Zero-shot, 1× H200, bs=1. FP8 estático per-tensor float8_e4m3fn con lm_head en BF16.

| Punto de operación | Modo | Precisión | GSM8K | MATH-500 | MBPP | HumanEval | Media | tok/s |
|---|---|---|---|---|---|---|---|---|
| Prefix-EB (precisión pico) | prefix_eb | BF16 | no disponible | no disponible | no disponible | no disponible | 50,93 % | 903 |
| Max velocidad BF16 (base) | lossless | BF16 | no disponible | no disponible | no disponible | no disponible | 49,97 % | 749 |
| Gated-of FP8 (TSD) | gated_of | FP8 | no disponible | no disponible | no disponible | no disponible | 48,68 % | 1.318 |
| Self-of FP8 (TSD) | self_of | FP8 | no disponible | no disponible | no disponible | no disponible | 47,10 % | 1.459 |

Los resultados por benchmark individual no están disponibles en la información proporcionada. El autor afirma que el modelo está a la altura de Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval, y que es más rápido que cualquier otro modelo de difusión medido.

## Requisitos de hardware
- VRAM estimada: ~4 GB en FP8 (1B parámetros más lm_head y caché) y ~8 GB en BF16, según los 4,0 GB del repositorio de safetensors.
- GPU recomendadas: H200 (entorno de referencia publicado), H100 o B200 para FP8 (requiere SM90 o superior, Hopper/Blackwell).
- Compatibilidad con GPUs de consumo: el modo BF16 funciona en cualquier GPU CUDA moderna; no se han publicado cifras de rendimiento en RTX 4090.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map="auto"`; el motor oficial `basil-infer` del repositorio Rhine-AI-Lab/basil con modos prefix_eb, gated_of y self_of. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput publicados: 1.318–1.459 tok/s en FP8 y 903 tok/s en BF16 sobre una H200 con bs=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media | Velocidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Basil-1B-TSD | 1.000 M | 4.864 tok (basil-infer) | 50,93 % (BF16) / 48,68 % (FP8) | 903 tok/s BF16, 1.318 tok/s FP8 | Apache 2.0 | Hugging Face + GitHub |
| Gemma-3-1B | no disponible en la información | no disponible | a la altura según el autor | no disponible | no disponible en la información | Hugging Face |
| LLaDA-8B | 8.000 M | no disponible | a la altura según el autor | no disponible | no disponible en la información | Hugging Face |

El autor sitúa Basil-1B-TSD a la altura de Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval tras entrenar con al menos 22 veces menos tokens. No se detallan cifras por benchmark ni comparativas independientes para el resto de modelos.

## Limitaciones y advertencias
- El contexto efectivo en el motor basil-infer es de 4.864 tokens; no hay datos publicados de la longitud máxima soportada por la arquitectura.
- Solo se documenta inglés como idioma soportado (etiqueta `en`), sin garantías en otros idiomas.
- Riesgo de alucinación y errores en matemáticas y código: no se han publicado evaluaciones de fiabilidad ni de sesgo sobre este checkpoint.
- El modo think añade tokens de razonamiento; el modo no-think puede degradar la precisión en tareas complejas, sin datos cuantitativos de esa degradación.
- El FP8 requiere GPU SM90 o superior (Hopper/Blackwell); en GPUs anteriores solo está disponible BF16.
- TSD supone aproximadamente un punto de precisión media frente a basil-1b en FP8, según el propio autor.
- Requiere `trust_remote_code=True` por definición de arquitectura personalizada (`basil_duodit` y `looped-transformer`), lo que implica revisar el código antes de ejecutarlo.
- El checkpoint está recién publicado (diciembre de 2026) y no cuenta con evaluaciones independientes publicadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Checkpoint base: https://huggingface.co/Rhine-AI/basil-1b
- Blog del modelo: https://basil.rhinelab.ai
- Paper de la arquitectura: https://arxiv.org/abs/2612.37545
- Paper de TSD: https://arxiv.org/abs/2609.15177
- Paper de GDSD: https://arxiv.org/abs/2605.29398
- Repositorio de inferencia: https://github.com/Rhine-AI-Lab/basil
- Sitio del laboratorio: https://rhinelab.ai
