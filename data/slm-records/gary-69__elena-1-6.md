# SLM-Records/Gary-69__Elena-1.6

## Resumen

Elena-1.6 es un modelo de lenguaje de 2.946.245 parámetros (por debajo de los 3M) entrenado desde cero por el autor SLM-Records (repositorio `Gary-69__Elena-1.6`). Emplea una arquitectura de transformer en bucle (*looped transformer*): almacena solo 3 bloques y los ejecuta 5 veces, lo que equivale a 15 capas efectivas con el coste de parámetros de 3. Está diseñado como experimento de *small language model* (SLM) extremadamente pequeño.

Su peculiaridad más destacable es el tokenizador «units-first numbers»: cada dígito es un token propio y las secuencias de dígitos se escriben invertidas para que el modelo genere primero las unidades, con acarreo incluido. El modelo está entrenado en un conjunto de corpus educativos y matemáticos (FineWeb-Edu, FineMath, Cosmopedia, SmolLM corpus, ClimbMix, SCIQ, Orca-Math, MetaMathQA, GSM8K) y publica resultados zero-shot en HellaSwag, ARC, PIQA y ArithMark-3.

Es relevante ahora porque permite estudiar arquitecturas recurrentes/looped y tokenización numérica con un presupuesto de entrenamiento muy reducido (una sola RTX 4070) y bajo licencia Apache 2.0, pero sus capacidades reales son muy limitadas y no es apto para producción de conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (3 bloques compartidos ejecutados 5 veces = 15 capas efectivas); anchura 272, 4 cabezas de atención, feed-forward SwiGLU de 704, RMSNorm, embeddings posicionales rotatorios |
| Parametros totales | 2.946.245 (2,95M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el repo usa safetensors; la model card no detalla GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, con `trust_remote_code=True` por arquitectura y tokenizador personalizados) |

## Arquitectura y entrenamiento

Elena-1.6 es un transformer en bucle: guarda 3 bloques transformer y los aplica 5 veces, con anchura 272, 4 cabezas de atención, SwiGLU de 704 ocultos, RMSNorm y RoPE. Cada pasada añade un *loop embedding* aprendido y una reinyección con puerta de la entrada. Los embeddings son factorizados y atados (vocabulario 2048 → 128 → 272). El tokenizador «units-first» convierte cada dígito en token y escribe las secuencias de dígitos al revés para que el modelo emita primero las unidades.

El entrenamiento se hizo en una RTX 4070 con optimizador Muon para matrices ocultas y AdamW para el resto, en bf16 y con calendario warmup–stable–decay. La etapa 1 (Elena-1.2) usó 8B tokens con 4 bucles sobre FineWeb-Edu, FineMath, Cosmopedia (WikiHow, historias, libros de texto), Q&A matemáticas (Orca-Math, MetaMathQA, AQuA-RAT, SVAMP, MAWPS, partición de entrenamiento de GSM8K), práctica aritmética generada con Python y problemas de palabras con respuestas calculadas por Python. La etapa 2 añadió 3B tokens: 30% ClimbMix y el resto sobre todo Cosmopedia-v2 (SmolLM), FineWeb-Edu con puntuación educativa ≥ 4 y SCIQ (train). La etapa 3 («loop-up and heal») pasó de 4 a 5 pasadas, añadiendo 273 parámetros, y afinó 300M tokens más con el mix de la etapa 2 a baja tasa de aprendizaje.

La contaminación de benchmarks se mitigó comprobando todos los splits (train, val, test) de HellaSwag, ARC-Easy, ARC-Challenge, PIQA, LAMBADA y ArithMark-3 y eliminando 4.592 documentos con secuencias solapadas de 13 palabras. No se indica explícitamente el uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés, con razonamiento muy limitado dado su tamaño.
- Aritmética básica y problemas de palabras sencillos, favorecidos por el tokenizador units-first y por el entrenamiento con datos matemáticos.
- Comprensión de sentido común a nivel mínimo (nivel cercano a aleatorio en HellaSwag/ARC).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidad especial: tokenización numérica units-first (dígitos individuales, secuencias invertidas).
- Modo de pensamiento: no disponible.

## Casos de uso

- Investigación de arquitecturas *looped*: permite reproducir experimentos de transformers recurrentes en una sola GPU de consumo y estudiar el efecto de aumentar el número de pasadas con muy pocos parámetros.
- Estudio de tokenización numérica: sirve para evaluar si la tokenización «units-first» mejora la aritmética con acarreo frente a tokenizadores estándar de dígitos agrupados.
- Educación en ML: ejemplo didáctico de entrenamiento desde cero con datos de FineWeb-Edu y FineMath y de decontaminación de benchmarks.
- Generación de texto corto y completado de frases simples en inglés, con resultados pobres en factualidad; solo como demo de inferencia.
- Base para *ablation studies*: comparar 3/4/5 pasadas de bucle sin cambiar el número de pesos, ya que la etapa 3 muestra el procedimiento de «loop-up and heal».
- Práctica de despliegue con `trust_remote_code=True` en transformers para validar código personalizado (tokenizador y arquitectura).

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| HellaSwag | acc_norm | 27,91 |
| ARC-Easy | acc_norm | 34,51 |
| ARC-Challenge | acc_norm | 21,25 |
| PIQA | acc_norm | 55,01 |
| ArithMark-3 | acc_norm (script oficial) | 49,0 |
| Open SLM Intelligence Index | — | 10,56 |

Los resultados de HellaSwag, ARC y PIQA son de `lm-evaluation-harness` 0.4.13, zero-shot, float32, batch 32. ArithMark-3 usa el script oficial con su configuración por defecto (bfloat16, batch 32).

## Requisitos de hardware

- VRAM estimada: menos de 20 MB en float32 (2,95M parámetros × 4 bytes ≈ 12 MB de pesos, más buffers); cabe con holgura en cualquier GPU y también en CPU.
- GPU recomendadas: no requiere GPU dedicada; fue entrenado en una RTX 4070. Para inferencia basta una GPU integrada o una RTX 3060/4060.
- Cabe en consumer GPU y también en móviles o Raspberry Pi.
- Opciones de despliegue: transformers con `trust_remote_code=True`. No hay GGUF ni configuración documentada para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Elena-1.6 | 2,95M | 512 | Apache-2.0 | Looped transformer, solo inglés |
| SmolLM-135M | 135M | 2048 | Apache-2.0 | Orden de magnitud mayor y mejor rendimiento |
| SmolLM2-135M | 135M | 2048 | Apache-2.0 | Versión mejorada, multilingüe parcial |
| TinyStories (modelos de ~1-10M) | <10M | 512 | Variable | Orientados a texto infantil, no a razonamiento |

No se dispone de resultados directos de Elena-1.6 frente a estos modelos en los mismos benchmarks en la información proporcionada; esta comparativa es orientativa por tamaño y licencia.

## Limitaciones y advertencias

- Con menos de 3M de parámetros, el conocimiento es muy limitado: produce texto fluido pero a menudo incorrecto; no debe usarse para hechos ni consejo.
- Riesgo alto de alucinación, especialmente con preguntas factuales.
- Contexto de solo 512 tokens: no admite documentos largos ni conversaciones multi-turno extensas.
- Solo inglés; sin capacidades multilingües.
- Sin soporte documentado de tool calling ni de agentes.
- Requiere `trust_remote_code=True`: conviene auditar el código personalizado antes de ejecutarlo.
- La licencia Apache-2.0 permite uso comercial, pero la calidad del modelo lo hace inadecuado para producción sin validación adicional.
- No se han publicado métricas de latencia ni cuantizaciones (GGUF) para despliegue en edge.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Gary-69__Elena-1.6
- lm-evaluation-harness 0.4.13: https://github.com/EleutherAI/lm-evaluation-harness
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- ClimbMix: https://huggingface.co/datasets/nvidia/ClimbMix
- SCIQ: https://huggingface.co/datasets/allenai/sciq
- Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
