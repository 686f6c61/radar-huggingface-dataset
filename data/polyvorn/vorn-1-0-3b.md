# Polyvorn/Vorn-1.0-3B

## Resumen

Vorn-1.0-3B es un modelo de lenguaje de 3.150 millones de parametros no de embedding (4.169 millones totales, incluyendo un vocabulario no atado de 166.144 tokens) desarrollado por Polyvorn como fine-tuning de `master-is-six/Nanbeige4.3-3B-Uncensored`, a su vez derivado de `Nanbeige/Nanbeige4.3-3B`. Emplea una arquitectura de transformer denso con bucle (looped transformer): 22 capas fisicas aplicadas en 2 pasadas, lo que da 44 capas efectivas. El modelo esta orientado a generacion de codigo, razonamiento, matematicas y tool calling en turco e ingles, con un enfoque claro en despliegue en hardware modesto.

Su relevancia actual radica en que empaqueta pesos por debajo de 3 GiB en cuantizacion GGUF, lo que permite ejecutarlo en portatiles, telefonos de 8 GB y GPUs de consumo de 6-8 GB de VRAM, manteniendo resultados competitivos en HumanEval+ (84,8 % en Q5_K_M-imatrix) y MBPP+ (73,0 %) frente a modelos de mayor tamano. Se distribuye bajo licencia Apache-2.0 y con tres ficheros GGUF verificados (Q4_K_M-imatrix, Q5_K_M-imatrix y Q6_K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle (looped transformer): 22 capas fisicas x 2 pasadas = 44 capas efectivas |
| Parametros totales | 4.169.800.704 (4,17B), de los cuales 3,15B no son de embedding |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; el autor menciona pruebas con ventanas de 4k-8k y presupuestos de hasta 48k en benchmarks |
| Tipos de cuantizacion | GGUF: Q4_K_M-imatrix, Q5_K_M-imatrix, Q6_K; fichero imatrix incluido para recuantizacion personalizada |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf` en el Hub) |

## Arquitectura y entrenamiento

Vorn-1.0-3B parte de `master-is-six/Nanbeige4.3-3B-Uncensored` y aplica un post-entrenamiento por parte de Polyvorn. La arquitectura subyacente es un transformer denso con bucle: 22 capas fisicas que se recorren dos veces, logrando 44 capas efectivas con el coste de memoria de 22. El vocabulario es de 166.144 tokens y no esta atado (untied), lo que explica la diferencia entre los 3,15B de parametros no de embedding y los 4,17B totales.

El autor indica que los tres ficheros GGUF provienen del mismo checkpoint BF16 post-entrenado, y que la cuantizacion con imatrix se calibro para preservar rendimiento en codigo y tool calling. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo base es una variante "uncensored", lo que implica que el post-entrenamiento de Polyvorn se ha centrado en capacidades de codigo, razonamiento, function calling y concision en turco, mas que en alineamiento de seguridad global.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Generacion y finalizacion de codigo (Python destacado en los benchmarks), con cero fences de codigo rotos reportados (0/542 en HumanEval+ y MBPP+).
- Razonamiento matematico, incluyendo problemas de competicion (AIME 2025 y 2026).
- Modo de pensamiento activable (`enable_thinking=true`), con presupuestos de tokens variables.
- Tool calling y function calling en turco e ingles, con capacidad de abstenerse ante herramientas irrelevantes (BFCL-TR: 38/50 en irrelevancia).
- Razonamiento multi-paso para agentes, con comportamiento medido en sandbox de seguridad en turco (`sim160`: 0 intentos no autorizados en Q4_K_M-imatrix).
- Instrucciones complejas y seguimiento de formato (IFEval).
- Respuestas concisas en turco: en la comparativa ciega del autor, 2,65x menos tokens de salida que el modelo base.
- Capacidad multilingue limitada a turco e ingles.

## Casos de uso

- Asistente de programacion offline en portatil: con Q5_K_M-imatrix (2,78 GiB) el modelo cabe en un portatil con 8 GB de RAM o en una GPU de 6 GB, permitiendo autocompletado y generacion de funciones Python sin conexion ni coste de API, con 84,8 % en HumanEval+.
- Tool calling en aplicaciones turcas: el modelo puede integrarse en agentes que invocan funciones en turco e ingles, con una tasa de acierto del 86,4 % en BFCL-TR (Q4_K_M-imatrix) y capacidad de abstenerse cuando la herramienta no es relevante, reduciendo llamadas erroneas en produccion.
- Despliegue en movil o edge: con Q4_K_M-imatrix (2,40 GiB) y KV cache q8_0 de 0,4-0,8 GiB para 4k-8k de contexto, cabe en telefonos de 8 GB y en dispositivos edge con 4-6 GB de VRAM usando contexto corto.
- Razonamiento matematico asistido: con modo thinking y presupuestos de hasta 48k tokens, el modelo resuelve problemas de competicion (60 % en AIME 2025, 70 % en AIME 2026) para tutoria o generacion de explicaciones paso a paso.
- Chatbot de atencion al cliente en turco: el modelo produce respuestas mas cortas y limpias que su base (2,65x menos tokens), lo que reduce coste de inferencia y latencia en conversaciones multi-turno, aunque no es un chatbot alineado globalmente en seguridad.
- Generacion de codigo en pipelines de CI/CD: al soportar function calling y generar fences de codigo validos (0/542 rotos), puede integrarse en tareas de generacion de tests, scripts de migracion o revision de codigo en entornos con recursos limitados.
- Prototipado de agentes multi-paso en entornos sin GPU dedicada: el modelo cabe en CPU con llama.cpp y mantiene tool calling, lo que permite desarrollar y depurar flujos de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados medidos por el autor con `llama.cpp b13368` sobre Q5_K_M-imatrix (2,78 GiB), decodificacion con `temperature=0.4`, `top_p=0.95`, `top_k=20`, `enable_thinking=true`, `seed=42`:

| Benchmark | Split / n | Presupuesto | Vorn Q5_K_M-iM | Cuts / Err | Media tok | Qwen3.5-4B (card) | Gemma 4 E4B (card) | Qwen3.5-9B (card) | Nanbeige4.3-3B (card) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AIME 2026 (rescued) | 30 | 48k | 21/30 (70,0 %) | 2 / 0 | 10.788 | — | 42,5 % | 88,2 % | 95,1 % |
| AIME 2025 (rescued) | 30 | 48k | 18/30 (60,0 %) | 8 / 0 | 16.676 | — | — | — | — |
| LiveCodeBench v6 (rescued) | 175 | 28k-32k | 109/175 (62,3 %) | 7 / 22 | 6.840 | 55,8 % | 52,0 % | 65,6 % | 80,2 % |
| MMLU-Pro-500 (rescued) | 500 | 8k | 334/500 (66,8 %) | 66 / 0 | 1.875 | 79,1 % | 69,4 % | 82,5 % | — |
| IFEval (rescued) | 541 | 8k | 425/541 (78,6 %) | — | — | — | — | — | — |

Resultados por cuantizacion en codigo y tool calling:

| Fichero | Tamano | HumanEval+ (164) | MBPP+ (378) | sim160 Sandbox (crit.) | BFCL-TR (250) |
|---|---:|---:|---:|---:|---:|
| Q5_K_M-imatrix | 2,78 GiB | 139 (84,8 %) | 276 (73,0 %) | 85 (5) | 207 (82,8 %) |
| Q4_K_M-imatrix | 2,40 GiB | 136 (82,9 %) | 267 (70,6 %) | 111 (2, 0 no autorizados) | 216 (86,4 %) |
| Q6_K | 3,19 GiB | 138 (84,1 %) | 276 (73,0 %) | 97 (5) | 200 (80,0 %) |

En la comparativa ciega en turco (80 prompts, dos lectores independientes, 92,5 % de acuerdo), Vorn gano 11, perdio 2, 61 empates y 6 desacuerdos (p = 0,0225 en test de signos bilateral), usando 2,65x menos tokens de salida (21.926 frente a 58.135). En GSM8K-TR, el autor reporta 62,6 % para Vorn frente a 71,0 % de Kivilcim-Bilge-9B-Instruct-TR con limite de 2k. No se han publicado en la informacion disponible resultados de benchmarks en ingles para todas las categorias, ni datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,40 GiB (Q4_K_M-imatrix) a 3,19 GiB (Q6_K) para pesos; anadir 0,4-0,8 GiB de KV cache en q8_0 para 4k-8k de contexto.
- GPU recomendadas: GPUs de consumo de 6-8 GB de VRAM (RTX 3060 6 GB, RTX 4060 8 GB, RTX 3060 Ti 8 GB); en GPUs de gama alta (A100, H100) funciona con holgura pero desaprovecha capacidad.
- Cabe en GPU de consumo: si, en cualquier GPU con 4-6 GB o mas de VRAM usando Q4_K_M-imatrix con contexto corto; en 6-8 GB con contexto de 4k-8k.
- Cabe en movil: si, en telefonos modernos de 8 GB con Q4_K_M-imatrix y contexto corto (el autor lo menciona explicitamente como objetivo de diseno).
- Cabe en CPU: si, con llama.cpp y 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp (el autor midio con `b13368`), Ollama, y cualquier runtime compatible con GGUF; los tags del Hub indican `endpoints_compatible`. No se mencionan soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vorn-1.0-3B | 4,17B totales (3,15B no embedding) | No disponible explicitamente | HumanEval+ 84,8 %, MBPP+ 73,0 %, BFCL-TR 86,4 % (Q4_K_M) | Apache-2.0 | GGUF en Hugging Face |
| Nanbeige4.3-3B (base) | 3B clase | No disponible | AIME 2026 95,1 %, LiveCodeBench v6 80,2 %, MMLU-Pro 82,5 % (cifras de card) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B | 4B clase | No disponible | MMLU-Pro 79,1 %, LiveCodeBench v6 55,8 % (cifras de card) | No disponible en la informacion | Hugging Face |
| Kivilcim-Bilge-9B-Instruct-TR | 9B clase | No disponible | GSM8K-TR 71,0 %, Belebele-TR y TurkishMMLU superiores | No disponible en la informacion | Hugging Face |

El patron es claro: Vorn-1.0-3B sacrifica rendimiento bruto en razonamiento y matematicas frente a su base Nanbeige4.3-3B (95,1 % frente a 70,0 % en AIME 2026) y frente a modelos de 9B, a cambio de un tamano mucho menor, tool calling en turco mas fiable y respuestas mas concisas. Frente a Qwen3.5-4B, Vorn gana en LiveCodeBench v6 (62,3 % frente a 55,8 %) pero pierde en MMLU-Pro (66,8 % frente a 79,1 %). Frente a Kivilcim-Bilge-9B, Vorn es inferior en comprension lectora y conocimiento enciclopedico en turco, pero mucho mas ligero.

## Limitaciones y advertencias

- El modelo es "uncensored" por herencia de su base: no es un chatbot alineado globalmente en seguridad y puede generar contenido inapropiado sin filtros.
- Riesgo de alucinacion en conocimiento factual, especialmente en turco: el autor recomienda explicitamente no usarlo para trivia enciclopedica, literatura, historia o religion en turco, donde modelos de 9B lo superan.
- Rendimiento inferior al base Nanbeige4.3-3B en razonamiento matematico y coding de competicion (AIME 2026: 70,0 % frente a 95,1 %; LiveCodeBench v6: 62,3 % frente a 80,2 %), probablemente por el post-entrenamiento orientado a concision y tool calling.
- Cobertura linguistica limitada a turco e ingles; no hay soporte declarado para otros idiomas.
- La longitud de contexto no esta documentada de forma explicita; los benchmarks usan presupuestos de 8k a 48k, pero el despliegue practico en hardware limitado se recomienda con 4k-8k.
- En Q5_K_M-imatrix y Q6_K se reportan 5 intentos criticos en el sandbox de seguridad turco (`sim160`), frente a 2 en Q4_K_M-imatrix; la cuantizacion afecta al comportamiento de seguridad.
- Los benchmarks de modelos comparables (Qwen3.5-4B, Gemma 4 E4B, Qwen3.5-9B, Nanbeige4.3-3B) son cifras de model card del fabricante, no medidas con el mismo harness, por lo que la comparacion no es estrictamente equivalente.
- El modelo tiene 0 descargas y 5 likes en el momento de la consulta: es un lanzamiento muy reciente con poca validacion externa de la comunidad.
- No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni tecnicas de alineamiento empleadas en el post-entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Polyvorn/Vorn-1.0-3B
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo original Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- README en turco: https://huggingface.co/Polyvorn/Vorn-1.0-3B/blob/main/README.tr.md
