# Theunixroot/Qwen4-9B-A3B

## Resumen

Qwen4-9B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de Qwen/Qwen4-35B-A3B mediante poda estructural de expertos y un ajuste fino posterior de "sanación". Lo desarrolla el usuario independiente Theunixroot dentro de su colección Edge & MoE Compression Lab, y su objetivo es demostrar que es posible reducir un MoE de 35B parámetros totales (256 expertos por capa) a uno de 9,0B totales (48 expertos por capa, top-8 de enrutamiento, 40 capas) manteniendo una coherencia aceptable con un coste de entrenamiento mínimo.

El modelo conserva aproximadamente 3B parámetros activos por token, está pensado solo para texto (se eliminaron la torre de visión y las cabezas MTP) y se distribuye en safetensors BF16 (5 shards, 16,8 GiB) y un GGUF cuantizado Q4_K_M (5,2 GiB) con la arquitectura `qwen4exp` de llama.cpp. La sanación se hizo con una H100 durante 84 minutos y unos 4,6 EUR, sobre 13,1M tokens de datos abiertos.

Es relevante ahora como caso de estudio reproducible de compresión de MoE: el autor publica mediciones negativas, comparativas entre la versión sin entrenamiento (v2) y la sanada (v3), y una evaluación fuera de distribución. No obstante, no se ejecutaron benchmarks estándar (MMLU, GSM8K, HumanEval), por lo que sus capacidades no están validadas más allá de la perplejidad y de una batería corta de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe_text), 40 capas, 48 expertos enrutados por capa, top-8 routing |
| Parametros totales | 8.999.892.131 (≈9,0B) |
| Parametros activos | ≈3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (datos de entrenamiento con EN 35 %, ES 20 %, code 20 %, think 20 %, chat 5 %) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 5 shards) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo transformer con 40 capas y 48 expertos enrutados por capa con enrutamiento top-8, derivado del profesor Qwen4-35B-A3B (256 expertos por capa). La poda se realizó con el criterio REAP-total, reduciendo de 256 a 48 expertos por capa, y se conservó una tabla PLE n-gram compacta. La versión v2, sin ningún paso de gradiente, no es coherente por sí sola y se mantiene solo con fines de estudio en la etiqueta `v2-zero-train`. La v3 (este repositorio) añade una sanación de nivel 1: 200 pasos × 65.536 tokens = 13,1M tokens en una H100 (Scaleway), con 712M parámetros entrenables (7,9 % del total), que incluyen la tabla PLE compacta, proyecciones PLE, routers, hyper-connections y normas, más LoRA r=16 (α=32) sobre atención, DeltaNet, expertos compartidos y los 48 expertos fusionados, todo fusionado en los pesos BF16.

El entrenamiento usó entropía cruzada simple, sin destilación del profesor, sobre 23,9M tokens de datos abiertos (fineweb-edu, fineweb-2, finemath, tulu-3-sft-mixture, codeparrot-clean, CodeFeedback-Filtered-Instruction, OpenR1-Math-220k y ultrachat_200k), deduplicados contra los fragmentos de evaluación. La mezcla fue EN 35 %, ES 20 %, código 20 %, etiquetas think 20 % y chat 5 %. Se eliminaron la torre de visión y las cabezas MTP, por lo que el modelo es solo texto. El autor advierte que la perplejidad en etiquetas think (2,18) es inferior a la del profesor (4,64), lo que atribuye a adaptación a la distribución OpenR1 y a su plantilla de chat, no a una mejora real del razonamiento.

## Capacidades

- Generación de texto conversacional en inglés, español y código, con calidad desigual según el dominio (el inglés es el más débil).
- Razonamiento con etiquetas think: el modelo fue entrenado con un 20 % de datos de razonamiento y muestra perplejidad baja en ese dominio, aunque el autor no lo interpreta como mejora real de razonamiento.
- Generación de código: batería Q4_K_M con 10/12 aciertos en prompts greedy, incluida una función Python válida (`is_even`).
- Respuestas estructuradas: produce JSON correcto en el ejemplo de Roma (`{"city": "Rome", "country": "Italy"}`).
- Aritmética simple y sentido común básico: resuelve el problema de los huevos (necesita 4, tiene 2, comprar 2).
- Multilingüe limitado: español presente en el entrenamiento (20 %) y con perplejidad OOD de 19,59 en Wikipedia en español, pero sin lista oficial de idiomas.
- No soporta visión ni audio (torre de visión eliminada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Estudio de compresión de MoE: usar el modelo como referencia reproducible para comparar poda con y sin sanación, ya que el autor publica scripts, mediciones y resultados negativos en el repositorio AI-infra-study.
- Despliegue en hardware de gama baja: el GGUF Q4_K_M de 5,2 GiB permite ejecutar un MoE de 9B en equipos con poca VRAM usando llama.cpp con la arquitectura `qwen4exp`, aunque el autor no midió VRAM ni tok/s.
- Generación de código asistida en local: la batería de 12 prompts greedy con 10 aciertos y 0 bucles sugiere utilidad para autocompletar funciones sencillas y generar JSON en pipelines ligeros.
- Prototipado de asistentes conversacionales en español: con un 20 % de datos en español y perplejidad OOD de 19,59 en Wikipedia en español, sirve para experimentos de chat de bajo coste, no para producción crítica.
- Investigación sobre recetas de sanación: el ajuste con 712M parámetros entrenables (LoRA r=16 fusionado) y 4,6 EUR de coste es un caso práctico para estudiar cuánto entrenamiento necesita un MoE podado para recuperar coherencia.
- Evaluación de la degradación por dominio: comparar la perplejidad EN/ES/código/think frente al profesor permite analizar qué dominios sufren más con la poda de expertos.
- Docencia y divulgación: el modelo y sus tablas de perplejidad (base 8 chunks, 16 chunks, OOD de 24 chunks) son material didáctico para explicar routing, poda y cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible. El autor indica explícitamente que no ejecutó ninguno y que no reclama ninguno. Las únicas métricas publicadas son de perplejidad y una batería corta de prompts:

| Metrica | Profesor 35B-A3B | v2 (sin entrenamiento) | v3 (este modelo) |
|---|---|---|---|
| PPL, base 8 chunks | 6,92 | 20,77 (3,0×) | 10,30 (1,49×) |
| PPL, 16 chunks | 7,45 | 34,15 | 16,13 (2,17×) |
| EN / ES / code / think (2 chunks cada uno) | 12,7 / 11,6 / 3,36 / 4,64 | 74,8 / 32,7 / 14,1 / 5,38 | 37,3 / 18,4 / 7,52 / 2,18 |
| EN extra (8 chunks) | 8,01 | 56,2 | 25,3 (3,15×) |
| Batería Q4_K_M 12 prompts: aciertos / bucles | n/a | 6/12 / 4 | 10/12 / 0 |
| Puerta de coherencia (PPL ≤ 2,5× profesor, ≥ 7/12, ≤ 2 bucles) | n/a | falla | pasa |

| PPL fuera de distribución (24 chunks × 256) | EN | ES | code | total 24 |
|---|---|---|---|---|
| v2 | 84,55 | 49,12 | 8,63 | 32,97 |
| v3 | 33,33 | 19,59 | 4,75 | 14,58 |

Sanidad instruct (5 prompts cortos, greedy, Q4_K_M): 4/5 correctos y concisos. El fallo es la autoría del Quijote ("William Quixote").

## Requisitos de hardware

- VRAM estimada para inferencia: no medida por el autor. Como referencia de tamaño, BF16 ocupa 16,8 GiB y Q4_K_M 5,2 GiB; a ello hay que sumar overhead de contexto y caché KV.
- GPU recomendadas: no disponible. El autor no publicó recomendaciones ni midió latencia ni throughput.
- ¿Cabe en GPU de consumo? El GGUF Q4_K_M de 5,2 GiB es compatible en términos de tamaño con GPUs de 8 GB o más, pero no hay confirmación oficial ni mediciones.
- Opciones de despliegue: llama.cpp con soporte de la arquitectura `qwen4exp` (probado con ggml-org/llama.cpp commit `fda623a`); transformers para los safetensors BF16. No se mencionan vLLM, TGI, Ollama ni otras herramientas.
- Latencia y throughput: no medidos (el autor indica explícitamente "VRAM/RAM and tok/s were not measured").
- Comando de ejemplo: `./llama-cli -m Qwen4-9B-v3-Q4_K_M.gguf -rea off --temp 0 -n 128 -p "Return only a JSON object with keys city and country for Rome."`

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen4-9B-A3B (este) | 9,0B | ≈3B | no disponible | Apache 2.0 | HF (safetensors + GGUF) | MoE podado y sanado; sin benchmarks estándar |
| Qwen4-35B-A3B (profesor) | 35B | ≈3B | no disponible | Apache 2.0 | HF | 256 expertos por capa; PPL base 6,92 |
| v2 zero-training (mismo repo) | 9,0B | ≈3B | no disponible | Apache 2.0 | HF (tag v2-zero-train) | Sin entrenamiento; no coherente; PPL 20,77 |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE de ~9B con ~3B activos) en la información proporcionada, por lo que la comparativa se limita al linaje del propio modelo.

## Limitaciones y advertencias

- No se ejecutaron benchmarks estándar (MMLU, GSM8K, HumanEval); no hay evidencia de rendimiento más allá de perplejidad y 12 prompts greedy.
- El inglés es el dominio más débil: 3,15× la perplejidad del profesor en los chunks extra en inglés.
- La perplejidad en etiquetas think (2,18) es inferior a la del profesor (4,64), lo que el autor atribuye a adaptación a la distribución OpenR1 y no a mejor razonamiento; no debe interpretarse como mejora.
- Los 16 chunks de la puerta de coherencia provienen de las mismas distribuciones que el corpus de entrenamiento (sin pasajes copiados), por lo que la evaluación no es totalmente independiente; la tabla OOD es la referencia independiente.
- Riesgo de alucinación demostrado: el modelo atribuye el Quijote a "William Quixote".
- Idiomas soportados no documentados oficialmente; el español está presente en el entrenamiento pero sin garantías.
- Longitud de contexto no disponible.
- Requiere una build de llama.cpp con la arquitectura `qwen4exp`; no funcionará en versiones antiguas.
- Sin visión ni audio (torre de visión y cabezas MTP eliminadas).
- Sin soporte documentado de tool calling ni de agentes multi-paso.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías de calidad para producción.
- El modelo base es de la familia Qwen4; todo el crédito del modelo original corresponde al equipo Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/Theunixroot/Qwen4-9B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de estudio (scripts, mediciones y resultados negativos): https://github.com/TheUnixRoot/AI-infra-study
- Colección Edge & MoE Compression Lab: https://huggingface.co/collections/Theunixroot/edge-and-moe-compression-lab-gtx-1050-and-low-budget-h100-6b17ede5715c776528152679
- Rama v2 zero-training: https://huggingface.co/Theunixroot/Qwen4-9B-A3B/tree/v2-zero-train
- llama.cpp (arquitectura qwen4exp, commit fda623a): https://github.com/ggml-org/llama.cpp
