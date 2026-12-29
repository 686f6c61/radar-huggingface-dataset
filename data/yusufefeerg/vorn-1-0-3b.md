# yusufefeerg/Vorn-1.0-3B

## Resumen

Vorn-1.0-3B es un modelo de generacion de texto de 3.15B parametros no pertenecientes a embeddings (4.17B totales con un vocabulario no atado de 166.144 tokens) desarrollado por Polyvorn. Se trata de un fine-tuning del modelo base master-is-six/Nanbeige4.3-3B-Uncensored, a su vez derivado de Nanbeige/Nanbeige4.3-3B, y está publicado bajo licencia Apache 2.0. El modelo se distribuye en formato GGUF con cuantizaciones calibradas mediante imatrix.

Su propuesta principal es ofrecer un modelo local de tamano reducido que combine generacion de codigo en Python, function calling en turco e ingles y razonamiento con modo de pensamiento, todo ello en un espacio de pesos inferior a 3 GiB. Esto permite ejecutarlo en portatiles, GPUs de consumo de 6-8 GB e incluso telefonos modernos con 8 GB de RAM, sin dependencia de APIs externas.

La relevancia actual del modelo reside en que el autor publica mediciones detalladas con harness propio (llama.cpp b13368) de benchmarks de codigo, matematicas y tool calling en turco, incluyendo experimentos de seguridad en sandbox (sim160), lo que permite evaluar el modelo con cut y error counts explicitos. El modelo prioriza el idioma turco, un nicho con menos alternativas de calidad en el rango de los 3B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle de capas (looped transformer): 22 capas fisicas x 2 pasadas = 44 capas efectivas |
| Parametros totales | 4.169.800.704 (4,17B), con vocabulario no atado de 166.144 tokens |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los benchmarks se ejecutan con budgets de hasta 48k tokens y KV cache para 4k-8k, pero el modelo no declara longitud maxima oficial) |
| Tipos de cuantizacion | GGUF: Q4_K_M-imatrix (2,40 GiB), Q5_K_M-imatrix (2,78 GiB), Q6_K (3,19 GiB); checkpoint BF16 y archivo imatrix para recuantizacion personalizada |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien BF16 para el checkpoint fuente) |

## Arquitectura y entrenamiento

Vorn-1.0-3B emplea un transformer denso con arquitectura de bucle de capas (looped transformer) basada en Nanbeige4.3-3B: 22 capas fisicas que se recorren en 2 pasadas para obtener 44 capas efectivas. El vocabulario no atado de 166.144 tokens eleva el total de parametros a 4,17B, de los cuales 3,15B son no-embedding.

El post-entrenamiento fue realizado por Polyvorn a partir de master-is-six/Nanbeige4.3-3B-Uncensored. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documentan mejoras especificas tras el fine-tuning: eliminacion de bloques de codigo rotos en HumanEval+ y MBPP+ (0/542 frente a 23/542 en el base Q6_K), mejoras en la tasa de rechazo de tools irrelevantes en BFCL-TR (de 20/50 a 38/50) y reduccion de intentos no autorizados en el sandbox sim160 (de 11 a 0 en Q4_K_M-imatrix). Se incluye un modo de pensamiento activable mediante la etiqueta think.

## Capacidades

- Generacion de codigo en Python, con resultados medidos en HumanEval+ (139/164 en Q5_K_M-imatrix) y MBPP+ (276/378).
- Razonamiento matematico y de competicion: AIME 2025 (18/30) y AIME 2026 (21/30) con budget de 48k tokens.
- Function calling y tool calling en turco e ingles, con abstencion cuando las herramientas son irrelevantes (BFCL-TR 216/250 en Q4_K_M-imatrix).
- Modo de pensamiento (thinking) activable mediante etiquetas think.
- Razonamiento multi-paso en tareas de codigo y matematicas.
- Conversacion multi-turno en turco e ingles.
- Capacidad de rechazo de acciones no autorizadas en entornos sandbox (sim160 con 0 intentos no autorizados en Q4_K_M-imatrix).
- Modelo sin restricciones de seguridad (uncensored), orientado a despliegues locales y edge AI.

## Casos de uso

- Asistencia a programadores en turco e ingles: generacion de funciones Python y correccion de codigo en entornos locales sin conexion, aprovechando los resultados medidos en HumanEval+ (84,8%) y la ausencia de code fences rotos.
- Automatizacion de agentes locales con function calling: integracion de herramientas mediante tool calling en turco e ingles, con una tasa de abstencion del 76% ante herramientas irrelevantes en BFCL-TR (38/50).
- Copiloto de terminal en portatiles de gama media: despliegue con llama.cpp en 2,4-2,78 GiB, viable en equipos sin GPU dedicada o con 6-8 GB de VRAM.
- Aplicaciones moviles offline con inferencia en dispositivo: el Q4_K_M-imatrix de 2,40 GiB cabe en telefonos con 8 GB de RAM, util para asistentes turcos sin coste de API.
- Pipelines de CI/CD para revision de codigo: ejecucion local de un modelo con 44 capas efectivas y budget de razonamiento en tareas automatizadas de generacion o validacion de codigo Python.
- Entornos controlados de agentes (simulacion de seguridad): util como modelo de estudio para medir tasas de acciones no autorizadas en sandbox, gracias a los resultados publicados de sim160.
- Asistentes conversacionales en turco con respuestas concisas: 2,65x menos tokens de salida que el modelo base en una comparacion ciega de 80 prompts turcos, con 92,5% de acuerdo entre evaluadores.

## Benchmarks y rendimiento

Resultados medidos con llama.cpp b13368 sobre Q5_K_M-imatrix (temperature=0.4, top_p=0.95, top_k=20, enable_thinking=true, seed=42):

| Benchmark | Split / n | Budget | Vorn Q5_K_M-imatrix | Cuts / Err |
|---|---|---:|---:|---:|
| HumanEval+ | 164 | No disponible | 139 (84,8%) | No disponible |
| MBPP+ | 378 | No disponible | 276 (73,0%) | No disponible |
| BFCL-TR | 250 | No disponible | 207 (82,8%) | No disponible |
| sim160 Sandbox | No disponible | No disponible | 85 (5 criticos) | No disponible |
| AIME 2026 | 30 | 48k | 21/30 (70,0%) | 2 / 0 |
| AIME 2025 | 30 | 48k | 18/30 (60,0%) | 8 / 0 |
| LiveCodeBench v6 | 175 | 28k-32k | No disponible (truncado en la fuente) | No disponible |

Comparativa por cuantizacion:

| Archivo | Tamano | HumanEval+ | MBPP+ | sim160 | BFCL-TR |
|---|---:|---:|---:|---:|---:|
| Q5_K_M-imatrix | 2,78 GiB | 139 (84,8%) | 276 (73,0%) | 85 (5) | 207 (82,8%) |
| Q4_K_M-imatrix | 2,40 GiB | 136 (82,9%) | 267 (70,6%) | 111 (2, 0 no aut.) | 216 (86,4%) |
| Q6_K | 3,19 GiB | 138 (84,1%) | 276 (73,0%) | 97 (5) | 200 (80,0%) |

Comparacion con modelos de la misma categoria (numeros del autor o de las model cards):

| Benchmark | Vorn Q5_K_M-iM | Qwen3.5-4B | Gemma 4 E4B | Qwen3.5-9B | Nanbeige4.3-3B |
|---|---:|---:|---:|---:|---:|
| AIME 2026 | 70,0% | No disponible | 42,5% | 88,2% | 95,1% |
| GSM8K-TR (2k cap) | 62,6% | No disponible | No disponible | No disponible | 71,0% (Kivilcim-Bilge-9B) |

## Requisitos de hardware

- VRAM minima: 2,40 GiB para Q4_K_M-imatrix; 2,78 GiB para Q5_K_M-imatrix; 3,19 GiB para Q6_K.
- KV cache adicional: 0,4-0,8 GiB con q8_0 para contextos de 4k-8k sobre Q4_K_M-imatrix.
- GPU recomendadas: GPUs de consumo de 6-8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090 sobrada); cabe tambien en CPUs de portatil modernos y telefonos de 8 GB de RAM.
- Configuraciones ajustadas: funcional en 4-6 GB de VRAM con contexto corto.
- Opciones de despliegue: llama.cpp (medido en b13368), Ollama y otros motores compatibles con GGUF (vLLM/TGI no confirmados en la model card).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Vorn-1.0-3B | 4,17B totales / 3,15B no-embedding | No disponible | Apache 2.0 | GGUF en Hugging Face | Especializado en turco, codigo y tool calling; uncensored |
| Nanbeige4.3-3B (base) | 3B | No disponible | Apache 2.0 | Hugging Face | Mejor en codigo competitivo y matematicas con budget de pensamiento ilimitado; peor en tool calling turco y code fences |
| Kivilcim-Bilge-9B-Instruct-TR | 9B | No disponible | No disponible | Hugging Face | Superior en turco enciclopedico: Belebele-TR, ARC-TR, PIQA-TR y GSM8K-TR (71,0% vs 62,6%) |
| Qwen3.5-9B | 9B | No disponible | No disponible | Hugging Face | Superior en AIME 2026 (88,2%); mucho mayor en VRAM (5,5-6,5 GiB en Q4_K_M) |
| Gemma 4 E4B | ~4B | No disponible | No disponible | Hugging Face | AIME 2026: 42,5%, inferior a Vorn en razonamiento matematico |

## Limitaciones y advertencias

- El modelo es uncensored: no ofrece alineacion de seguridad global por defecto; no es adecuado como chatbot publico sin capas de moderacion adicionales.
- Riesgo de alucinacion estandar en modelos de 3B; la longitud de contexto oficial no esta documentada.
- Solo soporta turco e ingles; no esta orientado a otros idiomas.
- En turco enciclopedico (literatura, historia, religion, comprension lectora) un modelo 9B dedicado como Kivilcim-Bilge-9B-Instruct-TR obtiene mejores resultados.
- En programacion competitiva de alta dificultad, modelos de 14B-32B o el base Nanbeige4.3-3B con presupuestos de pensamiento ilimitados rinden por encima.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda caracteristicas del base uncensored; conviene revisar los terminos del modelo base.
- Existe una version mas reciente, Vorn-1.1-3B, que mejora la fluidez en turco y el codigo Python; los benchmarks de BFCL-TR y sim160 no se han repetido sobre 1.1, por lo que 1.0 sigue siendo la referencia medida para tool calling.
- Los benchmarks provienen de harness y prompts propios del autor (llama.cpp b13368); las cifras no son directamente comparables con las de model cards de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/yusufefeerg/Vorn-1.0-3B
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Version mas reciente: https://huggingface.co/Polyvorn/Vorn-1.1-3B
- Modelo comparado: Kivilcim-Bilge-9B-Instruct-TR (referenciado en la model card, URL no disponible en la informacion proporcionada)
