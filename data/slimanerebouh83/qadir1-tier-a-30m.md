# slimanerebouh83/qadir1-tier-a-30m

## Resumen
QADIR-1 Tier A 30M es un modelo de lenguaje bilingüe arabe-ingles de tipo decoder-only entrenado desde inicializacion aleatoria por el autor independiente slimanerebouh83 sobre hardware gratuito de Kaggle (2 x Tesla T4). No utiliza pesos preentrenados, destilacion ni fine-tuning de otro modelo base, lo que lo convierte en un caso de estudio de entrenamiento completo desde cero con presupuesto cero. El repositorio incluye el modelo base, tres cuantizaciones GGUF y los ficheros JSON de evaluacion en bruto.

La arquitectura es un transformer decoder-only compatible con la exportacion de Qwen3, con 10 capas, d_model de 512, atencion con 8 cabezas de consulta y 2 de KV (GQA) con QK-Norm, FFN SwiGLU de 1.536 unidades y una longitud de contexto de 2.048 tokens. El recuento real de parametros en safetensors es de 80.490.240 totales, de los cuales 30.158.592 son no-embedding (embeddings no atados). El tokenizador es un BPE a nivel de byte entrenado desde cero con 49.152 tokens.

Es relevante ahora como referencia metodologica: documenta de forma transparente el ciclo completo de entrenamiento (1.400 pasos, 699,4 millones de tokens, 9,63 horas de pared), la evaluacion honesta de un modelo que ronda el azar en tareas de conocimiento y el empaquetado reproducible en GGUF. No es un asistente ni un modelo de proposito general; es una base pequena para estudiar dinamicas de entrenamiento, comportamiento del tokenizador y evaluacion sin presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, compatible con exportacion Qwen3 |
| Parametros totales | 80.490.240 (embeddings no atados) |
| Parametros activos | no disponible (no es MoE) |
| Parametros no-embedding | 30.158.592 |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0; export fp16 |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | qadir1-weights (license: other); codigo CC0-1.0; datos con sus licencias originales |
| Formato de pesos | safetensors, GGUF |
| Capas | 10 |
| d_model | 512 |
| Atencion | 8 cabezas de consulta, 2 cabezas KV, head dim 64, QK-Norm |
| FFN | SwiGLU, hidden 1.536 |
| Tokenizador | BPE a nivel de byte desde cero, 49.152 tokens, NFC, byte fallback |
| IDs especiales | BOS 0, EOS 1, system 2, user 3, assistant 4, pad 5 |
| Precision de export | fp16 |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only con atencion de grupo de consultas (GQA): 8 cabezas de consulta y 2 de clave-valor, con dimension de cabeza 64 y normalizacion QK-Norm. El FFN usa SwiGLU con hidden de 1.536. El tokenizador es un BPE a nivel de byte entrenado desde cero con 49.152 entradas, normalizacion NFC y byte fallback, con IDs especiales reservados para system, user y assistant. La exportacion es compatible con Qwen3, aunque los pesos proceden de inicializacion aleatoria y no de ningun modelo preentrenado.

El entrenamiento se realizo en 2 x Tesla T4 de 15,64 GB con AdamW (beta 0,9/0,95, epsilon 1e-8, weight decay 0,1) y un schedule WSD con 2 por ciento de warmup, fase estable hasta el 80 por ciento y decaimiento coseno hasta el 10 por ciento. Se dieron 1.400 pasos y se procesaron 699.367.424 tokens (D/N de 23,19), con un throughput de 20.174,1 tokens/s y 34.666,6 s de tiempo de pared (9,63 h). El conteo planificado era de 734.003.200 tokens; la diferencia se explica por el ramp de acumulacion de gradiente de 4 a 32 en los primeros 150 pasos. No se repitio datos ni se produjo ningun pico de perdida que forzara rollback. La perdida final de validacion en FineWeb-Edu fue de 3,9048, con perplejidad de 49,64 y 1,0008 bits por byte.

Los datos de entrenamiento proceden de FineWeb-Edu (sample-10BT, ODC-BY), FineWeb-2 arabe arb_Arab (ODC-BY), Wikipedia arabe 20231101 (CC-BY-SA-4.0) y Cosmopedia v2 de Smollm-corpus (ODC-BY). Se aplico deduplicacion exacta con BLAKE2b, filtros de idioma y longitud y redaccion de PII; no se ejecuto deduplicacion casi-exacta con MinHash/LSH.

## Capacidades
- Generacion de texto autoregresiva bilingue en arabe e ingles, limitada a 2.048 tokens de contexto.
- Modelado de lenguaje base: no es un modelo instruido ni sigue instrucciones de forma fiable.
- Soporte de formato conversacional mediante los IDs especiales system, user y assistant, aunque sin entrenamiento de alineacion.
- Capacidad multilingue limitada a los dos idiomas de entrenamiento; no cubre otras lenguas.
- No dispone de tool calling ni function calling.
- No dispone de razonamiento multi-paso entrenado ni modo de pensamiento.
- No dispone de vision ni audio.
- Capacidad de codigo y matematicas no evaluada y previsiblemente muy limitada por tamano y datos.

## Casos de uso
- Estudio de dinamicas de entrenamiento: sirve como referencia reproducible de un ciclo completo desde cero en 2 x T4, con metricas de perdida, perplejidad y bits por byte documentadas para comparar schedules, optimizadores y tasas de aprendizaje en modelos pequenos.
- Investigacion de tokenizadores: el BPE de 49.152 tokens entrenado desde cero permite analizar el efecto de la tokenizacion en arabe e ingles, la cobertura de byte fallback y la compresion de texto por idioma.
- Docencia y formacion: util como ejemplo didactico de arquitectura decoder-only con GQA y QK-Norm, exportacion a safetensors y verificacion de equivalencia numerica (max_abs_diff = 0,0 frente a la implementacion original).
- Pruebas de pipelines de evaluacion: los JSON de lm-eval-harness permiten validar arneses de evaluacion zero-shot y deteccion de contaminacion por n-gramas en entornos con recursos limitados.
- Desarrollo de herramientas GGUF: los ficheros Q4_K_M, Q5_K_M y Q8_0 sirven para probar flujos de cuantizacion con llama.cpp, medir throughput en CPU (202,32 tokens/s en generacion con 4 hilos) y validar integraciones con llama-completion.
- Baseline para ablaciones: al ser un modelo de 30M parametros no-embedding, es un punto de partida barato para comparar tecnicas de filtrado de datos, deduplicacion o mezcla de idiomas antes de escalar a modelos mayores.
- Pruebas de infraestructura de inferencia: su tamano reducido permite validar despliegues con transformers, text-generation-inference o endpoints compatibles sin consumo significativo de GPU.

## Benchmarks y rendimiento
Evaluacion zero-shot con lm-eval-harness 0.4.9, transformers 4.57.1, CPU float32, 200 ejemplos por tarea:

| Tarea | Metrica | Valor | Stderr |
|---|---|---|---|
| hellaswag | acc | 0,360 | 0,0340 |
| hellaswag | acc_norm | 0,350 | 0,0338 |
| arc_easy | acc | 0,380 | 0,0344 |
| arc_easy | acc_norm | 0,415 | 0,0349 |
| piqa | acc | 0,580 | 0,0350 |
| piqa | acc_norm | 0,565 | 0,0351 |
| boolq | acc | 0,370 | 0,0342 |
| lambada_openai | acc | 0,050 | 0,0154 |
| lambada_openai | perplexity | 1.975,93 | 432,01 |
| winogrande | acc | 0,525 | 0,0354 |

Validacion por fuente (100 lotes de 8 x 2.048 tokens):

| Fuente | Loss | Perplejidad | bits por byte |
|---|---|---|---|
| FineWeb-Edu | 3,8956 | 49,19 | 1,2301 |
| FineWeb-2 arabe | 4,5184 | 91,69 | 0,9485 |
| Wikipedia arabe | 4,2203 | 68,05 | 0,9498 |
| Cosmopedia v2 | 3,1101 | 22,42 | 0,8863 |
| Media sin ponderar | 3,9361 | no disponible | 1,0037 |

Un escaneo post-hoc de 13-gramas sobre 2.924.059.784 13-gramas de entrenamiento frente a 118.350 de las muestras evaluadas encontro 764 coincidencias en boolq, 23 en arc_easy y 0 en el resto; boolq esta parcialmente contaminado, aunque su puntuacion queda por debajo del azar. El autor declara que las puntuaciones son cercanas al azar y no constituyen una afirmacion de capacidad.

## Requisitos de hardware
- Inferencia en fp16: el modelo completo ocupa aproximadamente 0,16 GB en pesos (80,49M parametros), por lo que cabe en cualquier GPU consumer con mas de 1 GB de VRAM.
- Cuantizaciones GGUF: Q4_K_M ocupa 55.201.216 bytes, Q5_K_M 61.582.784 bytes y Q8_0 87.854.016 bytes; todas caben en CPU y en GPU integradas.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizo en 2 x Tesla T4 de 15,64 GB, pero la inferencia no requiere hardware dedicado.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1-2 GB de VRAM (RTX 3060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: transformers, llama.cpp (probado con b12473), llama-completion, text-generation-inference y endpoints compatibles.
- Rendimiento medido con llama-bench en 4 hilos de CPU con Q4_K_M: procesamiento de prompt de 1.232,83 tokens/s (pp64) y generacion de 202,32 tokens/s (tg32); llama-completion genero 48 tokens a 227,03 tokens/s.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QADIR-1 Tier A 30M | 80,49M totales / 30,16M no-embedding | 2.048 | ar, en | qadir1-weights | Hugging Face, GGUF |
| SmolLM-135M | 135M | 2.048 | en (principalmente) | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | multilingue | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 | en (principalmente) | Apache-2.0 | Hugging Face |

La comparacion es orientativa: QADIR-1 es entre 4 y 20 veces menor que las alternativas citadas y no ha sido entrenado con alineacion ni con volumenes de datos comparables, por lo que su rendimiento en tareas de conocimiento queda muy por debajo. Su interes es metodologico (entrenamiento desde cero documentado y reproducible), no competitivo.

## Limitaciones y advertencias
- Con 30M parametros no-embedding no puede almacenar conocimiento amplio del mundo; las puntuaciones en tareas de conocimiento rondan el azar.
- El entrenamiento es corto (D/N de 23,19), lo que limita la calidad del modelado del lenguaje.
- El texto web arabe conserva ruido dialectal y de calidad tras el filtrado, y no se realizo evaluacion humana de la salida en arabe.
- El modelo puede reproducir sesgos y errores presentes en los datos de entrenamiento.
- El comportamiento mas alla de 2.048 tokens no esta soportado.
- No se garantiza comportamiento de seguridad; no es un asistente instruido.
- La licencia qadir1-weights es distinta de las licencias de los datos; el codigo es CC0-1.0 pero los datos conservan sus licencias (ODC-BY, CC-BY-SA-4.0), lo que debe revisarse antes de uso comercial.
- No se ejecuto deduplicacion casi-exacta (MinHash/LSH), por lo que puede haber duplicados proximos en el corpus.
- boolq presenta contaminacion parcial por 13-gramas, aunque su puntuacion es inferior al azar.
- No apto para produccion en tareas de atencion al cliente, generacion de codigo o razonamiento sin un modelo mayor o fine-tuning adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/slimanerebouh83/qadir1-tier-a-30m
- Kaggle training kernel: https://www.kaggle.com/code/slimanerebouh/qadir1-tier-a
- Kaggle packaging kernel: https://www.kaggle.com/code/slimanerebouh/qadir1-package
- Kaggle lm-eval kernel: https://www.kaggle.com/code/slimanerebouh/qadir1-lm-eval
- Kaggle GGUF kernel: https://www.kaggle.com/code/slimanerebouh/qadir1-gguf
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Wikipedia (ar): https://huggingface.co/datasets/wikimedia/wikipedia
- SmolLM-corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
