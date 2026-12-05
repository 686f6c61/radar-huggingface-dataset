# ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2-cashback

## Resumen

`qwen3-4b-instruct-2507-phi-lattice-v2-cashback` es una versión cuantizada a 4 bits del modelo `Qwen/Qwen3-4B-Instruct-2507` de Alibaba Qwen, publicada por el usuario `ununununununununununununununununununun`. No se trata de un modelo entrenado desde cero, sino de un artefacto de compresión: aplica una técnica propia denominada "phi-lattice v2 + cashback" sobre las 252 capas lineales del transformer original, sustituyendo cada matriz de pesos BF16 por dos flujos de 4 bits que, sumados, reconstruyen los pesos originales con una calidad de señal de 38,91 dB SQNR.

La innovación central es el "cashback": en lugar de una única cuantización a 4 bits (que degrada la perplejidad de forma medible), se almacena un primer flujo de 4 bits y un segundo flujo de 4 bits que codifica el residuo exacto entre el peso BF16 y la reconstrucción del primer flujo. El resultado ocupa 4.076,44 MiB, un 53,1 % del modelo BF16 completo (7.671,6 MiB), y recupera métricas de benchmarks prácticamente idénticas a las del modelo original en MMLU, GSM8K, HellaSwag e IFEval.

Es relevante para desarrolladores que necesitan desplegar un modelo de 4B parámetros con calidad cercana a BF16 pero con la mitad de huella de memoria, sin recurrir a GGUF ni a formatos de cuantización estándar. La licencia Apache 2.0 y la compatibilidad con `transformers` facilitan su integración, aunque el formato de pesos propietario (`.pt` empaquetado) exige código de descompresión específico del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos empaquetados en dos flujos de 4 bits por capa lineal |
| Parámetros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Phi-lattice v2 + cashback (dos flujos de 4 bits por peso, ~8,7 bpw efectivos) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` empaquetado (`qwen3_4b_phi_v2_cashback_all_packed_4bit.pt`, 4.076,44 MiB); RMSNorms en BF16; `lm_head` atado al embedding |
| Tamaño del repositorio | 16,4 GB |
| SQNR global vs BF16 | 38,91 dB (cuerpo 38,87 dB, embedding 39,38 dB) |
| Capas lineales cuantizadas | 252 |
| Embedding | Par cashback de dos flujos (742 → 394 MiB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4B parámetros ya instruido. Sobre él se aplica un proceso de compresión determinista, no un reentrenamiento: cada una de las 252 capas lineales se descompone en un flujo de 4 bits (idéntico al publicado en la variante `v2-gecko`) más un segundo flujo de 4 bits que almacena el residuo exacto `R = W_bf16 − unpack(stream1)`. La suma de ambos flujos reconstruye el peso BF16 con 38,91 dB SQNR a nivel de modelo completo. Las RMSNorms permanecen en BF16 y el `lm_head` sigue atado al embedding.

La técnica se validó previamente en `gemma-3-270m-it`, donde la variante de un solo flujo rompía la perplejidad y la de dos flujos reparaba el 100,3 % del daño de cuantización, devolviendo las cinco métricas evaluadas a nivel BF16. En este modelo, el A/B del embedding muestra que la cuantización simple a 4 bits degrada la perplejidad de 7,395 a 7,712, mientras que el par cashback la devuelve a 7,370 con 394,1 MiB frente a 741,9 MiB en BF16. No se documenta ningún proceso de RLHF, DPO ni ajuste fino adicional sobre el modelo base.

## Capacidades

- Generación de texto conversacional y de un solo turno, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas: evaluado en GSM8K con 84,91 % strict-match, lo que indica capacidad sólida para problemas aritméticos multi-paso.
- Conocimiento general: 70,55 % en MMLU, prácticamente idéntico al BF16 (70,63 %).
- Seguimiento de instrucciones: 47,32 % prompt_strict y 61,03 % inst_strict en IFEval, con ligeras mejoras respecto al BF16 en varias métricas.
- Comprensión de lenguaje natural: 52,42 % acc y 69,08 % acc_norm en HellaSwag.
- Capacidades de tool calling, agentes y multi-step reasoning: no documentadas en la información proporcionada, aunque el modelo base Qwen3 las soporta; deben verificarse empíricamente tras la descompresión.
- Capacidades multilingües: no documentadas en la información proporcionada.
- Modo thinking: no documentado en la información proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo con memoria limitada: el archivo empaquetado de 4.076 MiB permite cargar el modelo en tarjetas con 8 GB de VRAM tras la descompresión a BF16 en memoria, o mantener el formato comprimido si se implementa la descompresión bajo demanda. Adecuado para estaciones de trabajo con RTX 3060/4060 de 8-12 GB.
- Evaluación de técnicas de cuantización: investigadores que comparan formatos (GGUF Q4_K_M, Q6_K, Q8_0 frente a phi-lattice) disponen de métricas pareadas en MMLU, GSM8K, HellaSwag e IFEval sobre el mismo motor `lm-eval`, lo que facilita estudios reproducibles de degradación por compresión.
- Servicio de generación de texto en producción con requisitos de calidad cercanos a BF16: al mantener MMLU en 70,55 % y HellaSwag acc_norm en 69,08 %, es apto para tareas de clasificación, resumen y respuesta a preguntas donde un 4-bit estándar (Q4_K_M, 69,40 % MMLU) no alcanza el umbral de calidad exigido.
- Razonamiento aritmético en asistentes educativos: GSM8K strict-match de 84,91 % permite usar el modelo para resolver y explicar problemas matemáticos de nivel escolar sin la pérdida típica de las cuantizaciones agresivas.
- Seguimiento estricto de instrucciones en pipelines de generación estructurada: IFEval inst_strict de 61,03 % (superior al BF16 con la misma lista de stop tokens) lo hace utilizable para generar JSON, plantillas o respuestas con formato controlado.
- Investigación sobre compresión de embeddings: el par cashback del embedding (394,1 MiB, 39,38 dB SQNR, PPL 7,370) sirve como caso de estudio reproducible para quienes trabajan en cuantización de tablas de embeddings de gran tamaño.
- Prototipado con `transformers` y endpoints compatibles: la etiqueta `endpoints_compatible` sugiere integración con infraestructura de inferencia estándar, útil para pruebas de concepto antes de migrar a un despliegue a mayor escala.

## Benchmarks y rendimiento

Resultados medidos con `lm-eval` en BF16 sobre el archivo exacto de este repositorio, comparados con el modelo base BF16 y otras cuantizaciones del mismo modelo:

| Tarea | Métrica | BF16 base | v2 (simple) | v2-gecko | Q4_K_M | Q6_K | Q8_0 | v2-cashback (este repo) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| MMLU (14.042) | acc | 70,63 % | 68,06 % | 69,02 % | 69,40 % | 70,53 % | 70,50 % | 70,55 % |
| GSM8K (1.319) | strict-match | 85,90 % | 83,93 % | 85,06 % | 84,84 % | — | 86,05 % | 84,91 % |
| HellaSwag (10.042) | acc | 52,56 % | 50,64 % | 51,04 % | 52,23 % | 52,49 % | 52,57 % | 52,42 % |
| HellaSwag (10.042) | acc_norm | 69,05 % | 67,19 % | 67,36 % | 68,39 % | 68,97 % | 69,10 % | 69,08 % |
| IFEval (541) | prompt_strict | 46,58 % | 45,47 % | 46,95 % | — | — | 46,40 % | 47,32 % |
| IFEval (541) | inst_strict | 60,31 % | 60,07 % | 61,03 % | — | — | 60,67 % | 61,03 % |
| IFEval (541) | prompt_loose | 54,53 % | 51,39 % | 55,64 % | — | — | 55,27 % | 56,01 % |
| IFEval (541) | inst_loose | 66,67 % | 64,87 % | 67,87 % | — | — | 67,63 % | 67,99 % |

Perplejidad en WikiText-2 (16.383 tokens, contexto 2048, stride 1024): BF16 7,923; Q6_K 7,938; el nivel 4+3 de esta familia 7,983. El autor advierte que las columnas BF16 de IFEval se remidieron con la lista de stop tokens de los modelos reconstruidos; con la lista original del hub las mismas ponderaciones dan 57,86 / 69,18 / 64,14 / 74,10. GSM8K se reporta solo como strict-match porque no depende de la lista de stop tokens.

## Requisitos de hardware

- VRAM estimada: el archivo empaquetado ocupa 4.076,44 MiB; la descompresión a BF16 en memoria requiere aproximadamente 7.671,6 MiB (7,5 GB) más overhead de activaciones y KV cache.
- GPU recomendadas: para formato comprimido con descompresión bajo demanda, RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB; para BF16 descomprimido, A100 40 GB, H100 80 GB o RTX 4090 24 GB con margen para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 24 GB, siempre que se gestione la descompresión y el contexto de forma cuidadosa.
- Opciones de despliegue: `transformers` (librería declarada), con la etiqueta `endpoints_compatible` que sugiere compatibilidad con infraestructura de endpoints. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, dado que el formato `.pt` empaquetado requiere código de descompresión propio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| qwen3-4b-instruct-2507-phi-lattice-v2-cashback | 4B | no disponible | 70,55 % | 84,91 % | Apache 2.0 | `.pt` empaquetado (~8,7 bpw) |
| Qwen3-4B-Instruct-2507 (BF16) | 4B | no disponible | 70,63 % | 85,90 % | Apache 2.0 | safetensors BF16 |
| Qwen3-4B-Instruct-2507 Q8_0 (GGUF) | 4B | no disponible | 70,50 % | 86,05 % | Apache 2.0 | GGUF (~8,5 bpw) |
| Qwen3-4B-Instruct-2507 Q4_K_M (GGUF) | 4B | no disponible | 69,40 % | 84,84 % | Apache 2.0 | GGUF (~4,5 bpw) |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos de otros fabricantes. Frente a Q4_K_M, este repositorio gana 1,15 puntos de MMLU y 0,07 de GSM8K a costa de duplicar el tamaño en disco; frente a Q8_0, iguala MMLU (70,55 % vs 70,50 %) con un tamaño similar y peor GSM8K (84,91 % vs 86,05 %).

## Limitaciones y advertencias

- Formato propietario: los pesos están empaquetados en un único `.pt` que requiere el código de descompresión del autor; no es un checkpoint estándar de `transformers` ni un GGUF, lo que complica la integración con vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 cubre el artefacto, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propios términos; conviene revisar la licencia del modelo original antes de uso comercial.
- Sesgos: no documentados en la información proporcionada; hereda los del modelo base Qwen3, no evaluados en esta ficha.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el modelo base es un 4B, con la tasa de alucinación esperable en esa escala.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe tras la cuantización.
- Longitud de contexto: no disponible; no se especifica si la cuantización afecta a la ventana de contexto del modelo base.
- Sensibilidad a la lista de stop tokens: el autor documenta que, con la lista de stop tokens incorrecta, GSM8K flexible-extract cae de 85,33 a 16,00 en 150 problemas y IFEval prompt_strict de 58,33 a 45,83 en 48 prompts; en producción es crítico configurar `<|im_end|>` y `<|endoftext|>` correctamente.
- Las métricas de IFEval del BF16 en la tabla principal se remidieron con la lista de stop tokens de los modelos reconstruidos, no con la del hub; las comparaciones con el BF16 original deben hacerse con cautela.
- El modelo no ha pasado por un proceso de alineación adicional tras la cuantización; las capacidades de agente y tool calling del base no están verificadas en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2-cashback
- Variante v2-gecko: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2-gecko
- Validación previa en gemma-3-270m-it: https://huggingface.co/ununununununununununununununununununun/gemma-3-270m-it-phi-lattice-v2-cashback
- Repositorio de benchmarks q4km-bench: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench
- JSON del A/B del embedding: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench/blob/main/evals/cashback_embed_qwen4b.json
- JSON del A/B de stop tokens: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench/blob/main/evals/eos_ab_bf16_qwen.json
- JSON de perplejidad Q6_K: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench/blob/main/evals/ppl_wikitext2/ppl_q6_k.json
- JSON de perplejidad del nivel 4+3: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench/blob/main/evals/ppl_wikitext2/ppl_s2_3bit.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
