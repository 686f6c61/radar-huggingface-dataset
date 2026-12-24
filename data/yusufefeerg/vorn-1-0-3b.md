# yusufefeerg/Vorn-1.0-3B

## Resumen

Vorn-1.0-3B es un modelo de generacion de texto post-entrenado por Polyvorn (usuario `yusufefeerg` en Hugging Face) a partir de `master-is-six/Nanbeige4.3-3B-Uncensored`, a su vez derivado de `Nanbeige/Nanbeige4.3-3B`. Su objetivo es ofrecer un modelo offline de ~3B parametros que genere codigo Python solido, ejecute tool calling y function calling limpio en turco e ingles, y quepa en un portatil convencional o en un telefono con 6-8 GB de memoria sin depender de APIs externas.

Emplea una arquitectura de transformer denso en bucle ("looped transformer") con 22 capas fisicas aplicadas en 2 pasadas, lo que equivale a 44 capas efectivas. Cuenta con 3,15B de parametros no de embedding y 4,17B totales (vocabulario sin atar de 166.144 tokens). Se distribuye unicamente en formato GGUF, con tres variantes verificadas que van de 2,40 GiB a 3,19 GiB.

Es relevante ahora porque demuestra que un modelo de ~3B cuantizado con imatrix puede mantener puntuaciones competitivas en HumanEval+ (84,8%) y MBPP+ (73,0%) ocupando menos de 3 GiB en disco, lo que lo convierte en una opcion practica para edge AI y despliegues locales con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso en bucle (looped transformer), 22 capas fisicas x 2 pasadas = 44 capas efectivas |
| Parametros totales | 4.169.800.704 (4,17B), incluyendo vocabulario sin atar de 166.144 tokens |
| Parametros activos | No aplica (no es MoE); 3,15B de parametros no de embedding |
| Longitud de contexto | No disponible (la model card menciona KV cache a 4k-8k como referencia de despliegue) |
| Tipos de cuantizacion | Q4_K_M-imatrix (2,40 GiB), Q5_K_M-imatrix (2,78 GiB), Q6_K (3,19 GiB); checkpoint BF16 imatrix incluido para requantizacion |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

El modelo parte de un transformer denso dispuesto en bucle: 22 capas fisicas que se ejecutan dos veces, sumando 44 capas efectivas, con un vocabulario sin atar de 166.144 tokens. El checkpoint fue post-entrenado por Polyvorn sobre `master-is-six/Nanbeige4.3-3B-Uncensored` (licencia Apache-2.0), que a su vez deriva de `Nanbeige/Nanbeige4.3-3B`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

Las innovaciones destacables documentadas se centran en el post-entrenamiento y la cuantizacion: las variantes Q4_K_M y Q5_K_M usan calibracion imatrix, y el autor reporta mejoras medibles frente al base Q6_K, como la eliminacion de code fences rotos (0/542 en HumanEval+ y MBPP+, frente a 23/542 en el base Q6_K), una mejora en la abstencion ante herramientas irrelevantes en BFCL-TR (de 20/50 a 38/50) y la reduccion de intentos no autorizados en el sandbox turco (de 11 a 0 con Q4_K_M-imatrix). Tambien se reporta una prueba A/B ciega en turco con 80 prompts en la que Vorn gano 11, perdio 2, ambos fallaron en 61 y hubo 6 desacuerdos, con 2,65 veces menos tokens de salida (21.926 frente a 58.135).

## Capacidades

- Generacion de texto en turco e ingles, con salidas mas cortas y limpias que el modelo base.
- Generacion de codigo, especialmente Python, con cero code fences rotos reportados en HumanEval+ y MBPP+.
- Razonamiento y matematicas: la model card reporta resultados en AIME 2025/2026, LiveCodeBench v6, MMLU-Pro e IFEval.
- Tool calling y function calling en turco e ingles, con capacidad de abstenerse ante herramientas irrelevantes (BFCL-TR: 38/50 en el conjunto de irrelevancia).
- Modo de pensamiento: la model card indica `enable_thinking=true` en la configuracion de decodificacion.
- Capacidades conversacionales multi-turno (tag `conversational`).
- Modelo no censurado ("uncensored"), derivado de una variante sin censura del base.
- Compatible con endpoints de inferencia (`endpoints_compatible`).

## Casos de uso

- Asistente de codigo en portatil: con Q5_K_M-imatrix (2,78 GiB) y una ventana de 4k-8k, un portatil de 6-8 GB de VRAM o un CPU moderno puede generar Python con calidad reportada de 84,8% en HumanEval+ sin conexion.
- Tool calling en turco para automatizacion local: BFCL-TR de 82,8-86,4% y abstencion mejorada ante herramientas irrelevantes lo hacen adecuado para agentes que invocan funciones en aplicaciones turcas.
- Despliegue en movil o edge AI: Q4_K_M-imatrix (2,40 GiB) cabe en telefonos de 6-8 GB y permite inferencia offline de chat y funciones basicas sin coste de API.
- Generacion de codigo en pipelines de CI/CD: con `endpoints_compatible` y cuantizacion pequena, puede servir como generador de parches o tests en entornos con memoria restringida.
- Chat de instrucciones en turco: la prueba A/B ciega reporta respuestas mas cortas (2,65x menos tokens) que el base, util para atencion al cliente o asistentes con presupuesto de tokens ajustado.
- Razonamiento matematico de presupuesto limitado: AIME 2026 al 70,0% con presupuesto de 48k tokens, util en entornos educativos o de resolucion de problemas sin GPU de gama alta.
- Evaluacion comparativa de arquitecturas en bucle: el modelo sirve como referencia para investigar transformers con pasadas repetidas en capas fisicas.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card (runs medidos en AWS con `llama.cpp b13368`) sobre `Q5_K_M-imatrix`, salvo donde se indique. Decodificacion: `temperature=0.4`, `top_p=0.95`, `top_k=20`, `enable_thinking=true`, `seed=42`.

| Benchmark | n | Presupuesto | Q5_K_M-iM | Cuts/Err | Media tokens | Qwen3.5-4B (card) | Gemma 4 E4B (card) | Qwen3.5-9B (card) | Nanbeige4.3-3B (card) |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| AIME 2026 (rescued) | 30 | 48k | 21/30 (70,0%) | 2 / 0 | 10.788 | — | 42,5% | 88,2% | 95,1% |
| AIME 2025 (rescued) | 30 | 48k | 18/30 (60,0%) | 8 / 0 | 16.676 | — | — | — | — |
| LiveCodeBench v6 (rescued) | 175 | 28k-32k | 109/175 (62,3%) | 7 / 22 | 6.840 | 55,8% | 52,0% | 65,6% | 80,2% |
| MMLU-Pro-500 (rescued) | 500 | 8k | 334/500 (66,8%) | 66 / 0 | 1.875 | 79,1% | 69,4% | 82,5% | — |
| IFEval (rescued) | 541 | 8k | 425/541 (78,x%) | no disponible | no disponible | — | — | — | — |

Resultados por cuantizacion en la model card:

| Fichero | Tamano | HumanEval+ (164) | MBPP+ (378) | Sandbox sim160 (crit.) | BFCL-TR (250) |
|---|---:|---:|---:|---|---:|
| Q5_K_M-imatrix | 2,78 GiB | 139 (84,8%) | 276 (73,0%) | 85 (5) | 207 (82,8%) |
| Q4_K_M-imatrix | 2,40 GiB | 136 (82,9%) | 267 (70,6%) | 111 (2, 0 no autorizados) | 216 (86,4%) |
| Q6_K | 3,19 GiB | 138 (84,1%) | 276 (73,0%) | 97 (5) | 200 (80,0%) |

La model card tambien menciona comparaciones en turco con `Kivilcim-Bilge-9B-Instruct-TR` (que supera a Vorn en Belebele-TR, ARC-TR, PIQA-TR, GSM8K-TR con 71,0% frente a 62,6% en 2k cap, y en Literatura, Historia y Religion turcas dentro de TurkishMMLU). El dato exacto de IFEval aparece truncado en la informacion disponible; se ha indicado el valor observable (425/541) y no se ha inventado el porcentaje completo.

## Requisitos de hardware

- VRAM estimada: pesos de 2,40 a 3,19 GiB segun cuantizacion; con Q4_K_M-imatrix, sumar 0,4-0,8 GiB de KV cache `q8_0` a 4k-8k de contexto.
- Total practico: aproximadamente 2,8-4,0 GiB para Q4_K_M y contexto corto/medio; 3,2-4,4 GiB para Q5_K_M con 4k-8k.
- Cabe en GPU consumer de 6-8 GB (RTX 3060, RTX 4060, RTX 4070, etc.) y en telefonos modernos de 8 GB; en configuraciones de 4-6 GB funciona con contexto corto.
- Despliegue: la model card cita `llama.cpp b13368` y formato GGUF; no se documentan opciones como vLLM, TGI, Ollama o LM Studio en la informacion disponible.
- Latencia y throughput: no se han publicado metricas de latencia o tokens por segundo en la informacion disponible.
- Para inferencia de mayor precision (BF16 imatrix original) se requiere mas memoria, no cuantificada en la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Codigo/razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vorn-1.0-3B (Q5_K_M-iM) | 4,17B (3,15B no-embed) | No disponible (referencias a 4k-8k) | HumanEval+ 84,8%, MBPP+ 73,0%, AIME 2026 70,0% | Apache-2.0 | GGUF, 3 variantes |
| Nanbeige4.3-3B (base, card) | ~3B | No disponible | LiveCodeBench v6 80,2%, AIME 2026 95,1% | Apache-2.0 (segun cadena base) | Modelo base original |
| Qwen3.5-4B (card) | ~4B | No disponible | LiveCodeBench v6 55,8%, MMLU-Pro 79,1% | No disponible en la informacion | No disponible |
| Qwen3.5-9B (card) | ~9B | No disponible | LiveCodeBench v6 65,6%, MMLU-Pro 82,5%, AIME 2026 88,2% | No disponible en la informacion | No disponible |
| Kivilcim-Bilge-9B-Instruct-TR | ~9B | No disponible | GSM8K-TR 71,0% vs 62,6% de Vorn | No disponible en la informacion | No disponible |

Observaciones de la comparativa: frente al base Nanbeige4.3-3B, Vorn sacrifica rendimiento en LiveCodeBench v6 (62,3% frente a 80,2%) y AIME 2026 (70,0% frente a 95,1%) a cambio de menor tamano de fichero, ausencia de code fences rotos y mejor comportamiento en tool calling y turco conversacional. Frente a Qwen3.5-4B, Vorn mejora en LiveCodeBench v6 (62,3% frente a 55,8%) pero queda por debajo en MMLU-Pro-500 (66,8% frente a 79,1%). Frente a Qwen3.5-9B, Vorn pierde en todos los benchmarks comparables pero ocupa aproximadamente un tercio del espacio en disco.

## Limitaciones y advertencias

- El modelo es "uncensored": la model card advierte explicitamente de que no ofrece un chatbot con alineacion de seguridad global de fabrica. Requiere guardarrailes externos en produccion.
- En turco enciclopedico (literatura, historia, religion, lectura comprensiva) queda por debajo de modelos turcos dedicados de 9B como Kivilcim-Bilge-9B-Instruct-TR.
- En programacion competitiva de alta dificultad y matematicas de olimpiada, el base Nanbeige4.3-3B sin cuantizar y con presupuesto de pensamiento ilimitado obtiene mejores resultados que Vorn.
- Los benchmarks de Vorn proceden en gran parte de runs propios del autor ("AWS-measured") con prompts y presupuestos especificos; las cifras de modelos competidores son "card" (publicadas por el fabricante) y no son directamente comparables.
- Algunas puntuaciones se publican como "rescued" (repeticion de items cortados o con error a mayor presupuesto), lo que puede sobreestimar el rendimiento con presupuestos fijos.
- La licencia Apache-2.0 permite uso comercial, pero al derivar de un modelo "uncensored" conviene revisar la cadena de licencias del modelo base `master-is-six/Nanbeige4.3-3B-Uncensored`.
- No se documentan datos de sesgo, tasas de alucinacion ni evaluaciones de seguridad.
- La longitud de contexto maxima oficial no esta publicada; la model card solo cita valores de KV cache a 4k-8k como referencia de despliegue.
- Solo se distribuye en GGUF; para fine-tuning o investigacion sobre pesos BF16 hay que partir del checkpoint imatrix incluido, no de un formato estandar de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yusufefeerg/Vorn-1.0-3B
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo origen de la cadena: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- El repositorio incluye `benchmarks.json` y `README.tr.md` (referenciados en la model card).
