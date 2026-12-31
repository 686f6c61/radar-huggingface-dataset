# SLT-AI/vodka-llm-25M

## Resumen

vodka-llm-25M es un modelo de lenguaje conversacional en ruso de 25.259.904 parámetros, desarrollado por SLT-AI y publicado bajo arquitectura LlamaForCausalLM (10 capas, hidden_size 384, 6 cabezas de atención y vocabulario de 12.000 tokens). Está entrenado desde cero íntegramente en CPU y su ventana de contexto es de 512 tokens, lo que lo sitúa en la categoría de modelos experimentales de juguete más que en la de asistentes utilizables en producción.

El modelo se entrenó sobre 2.039.553 diálogos rusos procedentes de siete conjuntos de datos (diálogos generales, chistes, anécdotas y comentarios tóxicos), de los que se prepararon 104.450.560 tokens para entrenamiento y 2.125.312 para validación. Sin embargo, el entrenamiento efectivo solo consumió 8.355.840 tokens en 255 pasos, y el checkpoint final (paso 442) contenía pesos NaN, por lo que se publicó el último checkpoint finito (paso 255), con un loss de validación de 6,2272.

Su relevancia es, por tanto, principalmente metodológica y educativa: demuestra un pipeline completo de entrenamiento de un LLM en CPU partiendo de datos rusos, pero el propio autor advierte de que el checkpoint publicado está infraentrenado y rinde peor que su modelo anterior de 15M (perplejidad de 583,97 frente a 65,44 en respuestas del asistente). Sirve como caso de estudio de sobreajuste, inestabilidad numérica en entrenamiento y evaluación honesta de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 25.259.904 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (max_position_embeddings) |
| Tipos de cuantizacion | safetensors en float32/float16; versión GGUF publicada en SLT-AI/vodka-llm-25M-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

Detalles adicionales de arquitectura: 10 capas, hidden_size 384, intermediate_size 1280, 6 cabezas de atención, 6 cabezas KV, vocabulario de 12.000 tokens, tie_word_embeddings true, rms_norm_eps 1e-05, rope_theta 10000.0. Tamaño del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM estándar: transformer decoder-only con RMSNorm, RoPE (theta 10.000) y embeddings de entrada y salida atados (tie_word_embeddings). No incorpora innovaciones como atención lineal, decodificación especulativa ni mezcla de expertos; es un diseño convencional escalado a un tamaño muy reducido (10 capas, 384 dimensiones).

El entrenamiento se realizó desde cero en CPU, con un total de 8.355.840 tokens procesados en 255 pasos. La función de pérdida se calculó únicamente sobre las respuestas del asistente y sus tokens de fin, enmascarando los turnos del usuario. Los datos provienen de Den4ikAI/russian_dialogues (1.000.000 diálogos), Den4ikAI/russian_dialogues_2 (500.000), kukunechka/russian-everyday-dialogues (20), IgorVolochay/russian_jokes (143.148), igorktech/anekdots_dialogs (96.385), d0rj/anekdot (200.000) y AlexSham/Toxic_Russian_Comments (100.000), sumando 2.039.553 diálogos. No se menciona uso de RLHF, DPO ni ajuste por preferencias. El autor documenta que el checkpoint del paso 442 contenía exclusivamente pesos NaN y que el publicado es el último checkpoint finito (paso 255), lo que evidencia inestabilidad numérica durante el entrenamiento.

## Capacidades

- Generación de texto en ruso orientada a conversación multi-turno (diálogos de usuario y asistente).
- Generación de respuestas con longitud variable hasta 80 tokens en los ejemplos documentados.
- Capacidad de detener la generación mediante token de fin (los ejemplos del autor terminan por end-token).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento (thinking).
- Multilingüismo limitado exclusivamente al ruso según los metadatos (`language: ru`).

## Casos de uso

- Estudio académico de entrenamiento de LLM en CPU: el modelo permite reproducir un pipeline completo (tokenización, enmascarado de pérdida sobre respuestas, entrenamiento y evaluación con perplejidad) en hardware sin GPU, útil para docencia e investigación metodológica.
- Evaluación de estabilidad numérica en entrenamiento: documenta un caso real de aparición de NaN en el paso 442 y la estrategia de publicar el último checkpoint finito, útil como referencia para depurar procesos de entrenamiento.
- Benchmark de referencia para modelos rusos de juguete: sirve como línea base de perplejidad (583,97 en respuestas del asistente sobre Den4ikAI/russian_dialogues_2) para comparar tokenizadores y configuraciones de modelos de menos de 30M de parámetros.
- Pruebas de infraestructura de despliegue ligero: al ocupar 0,2 GB en el repositorio, es adecuado para validar pipelines de carga con transformers, text-generation-inference o formatos GGUF en entornos con recursos mínimos.
- Generación de texto ruso experimental en entornos embebidos o sin GPU: con 199,38 tokens/s en CPU de 8 hilos en float32, puede usarse como prueba de concepto de generación local, siempre con expectativas de calidad muy bajas.
- Comparación de tokenizadores en ruso: su vocabulario de 12.000 tokens permite experimentar con efectos de compresión y perplejidad frente a tokenizadores más grandes en corpus rusos.

## Benchmarks y rendimiento

Perplejidad sobre una muestra de 300 diálogos de Den4ikAI/russian_dialogues_2 (config default, split train, últimas 500 de 1.701.649 filas):

| Subconjunto | Tokens | Loss | Perplejidad |
|---|---|---|---|
| Todos los tokens | 27.357 | 6,8246 | 920,19 |
| Solo respuestas del asistente | 12.086 | 6,3698 | 583,97 |

Nota del autor: la muestra procede del mismo conjunto usado en entrenamiento, por lo que puede haber solapamiento y no es una validación estrictamente held-out.

Velocidad de generación (CPU Intel Xeon, 8 hilos, float32, batch 1, temperature 0,8, top_p 0,9, repetition_penalty 1,1, max_new_tokens 80, seed 42):

| Indicador | Valor |
|---|---|
| Tokens por segundo | 199,38 |
| Tokens generados | 145 |
| Tiempo | 0,727 s (incluye prefill) |

Comparación con el modelo anterior de 15M del mismo autor:

| Modelo | Perplejidad (asistente) | Perplejidad (todos los tokens) | Tokens/s | Tokens de entrenamiento |
|---|---|---|---|---|
| 15M (anterior) | 65,44 | 137,18 | 261,32 | 39.064.064 |
| 25M (este) | 583,97 | 920,19 | 199,38 | 8.355.840 |

El autor indica que las perplejidades son solo aproximadamente comparables debido al uso de tokenizadores distintos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 25,26M de parámetros, en float32 ocupa aproximadamente 101 MB de pesos y en float16 unos 51 MB, más el espacio de activaciones y KV cache para 512 tokens.
- GPU recomendadas: no se documentan; el entrenamiento y las pruebas se realizaron en CPU (Intel Xeon de 8 hilos).
- Cabe en cualquier GPU de consumo, incluida una GTX 1060 o integrada, dado el reducido tamaño de pesos.
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y GGUF mediante llama.cpp u Ollama a partir del repositorio SLT-AI/vodka-llm-25M-GGUF.
- Latencia y throughput: 199,38 tokens/s en CPU Xeon de 8 hilos en float32; no se han publicado mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-AI/vodka-llm-25M | 25,26M | 512 | Perplejidad asistente 583,97 | Apache 2.0 | Hugging Face, GGUF |
| SLT-AI vodka-llm 15M (modelo anterior del autor) | ~15M (no disponible en detalle) | no disponible | Perplejidad asistente 65,44 | no disponible | no disponible |
| Otros modelos rusos de <50M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado está infraentrenado: solo consumió 8.355.840 tokens frente a los 39.064.064 del modelo anterior de 15M, y rinde peor que este.
- El autor documenta que el paso 442 produjo pesos NaN y que se publicó el último checkpoint finito (paso 255); persiste el riesgo de inestabilidad numérica.
- Los ejemplos de generación del propio autor son incoherentes y gramaticalmente incorrectos (por ejemplo, a "Привет!" responde "И если, что это есть"), lo que confirma la baja calidad de las respuestas.
- Los datos de entrenamiento incluyen chistes y comentarios tóxicos (AlexSham/Toxic_Russian_Comments), por lo que el modelo puede producir respuestas groseras u ofensivas.
- Riesgo alto de alucinación y respuestas sin sentido; no debe usarse en producción sin ajuste adicional.
- La ventana de contexto es de 512 tokens, insuficiente para conversaciones largas o documentos.
- El benchmark de perplejidad puede estar contaminado por solapamiento con el conjunto de entrenamiento, y las perplejidades frente a otros modelos solo son comparables de forma aproximada por diferencias de tokenizador.
- Restricción de licencia: Apache 2.0 permite uso comercial con atribución, pero la calidad del modelo hace desaconsejable su uso en aplicaciones reales.
- Solo soporta ruso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SLT-AI/vodka-llm-25M
- Versión GGUF: https://huggingface.co/SLT-AI/vodka-llm-25M-GGUF
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
