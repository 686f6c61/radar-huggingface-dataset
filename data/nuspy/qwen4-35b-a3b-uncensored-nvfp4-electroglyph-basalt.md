# nuspy/Qwen4-35B-A3B-uncensored-NVFP4-electroglyph-Basalt

## Resumen

Este repositorio contiene un archivo de modelo en formato Basalt (`.basalt`, version 2) que empaqueta la variante "uncensored" de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, desarrollado originalmente por Qwen. La edicion sin censura la realizo electroglyph mediante Heretic v2.2.0.dev0 (ARA informado por LiberShift, capas 20-31), y la cuantizacion NVFP4 calibrated procede de RadixArk. El autor del empaquetado, nuspy, combina ambas cosas con la receta completa Basalt 0.7.

El atractivo principal es el despliegue en hardware consumer Blackwell: el archivo ocupa 32,0 GiB y, con los expertos residentes en VRAM, se ejecuta en una unica RTX 5090 de 32 GB. Incorpora decodificacion especulativa mediante el drafter DFlash 2 de RadixArk y el drafter MTP propio del checkpoint, ademas de la torre de vision original. Segun las mediciones del autor, reduce los rechazos de 133/211 a 11/211 en el conjunto de prompts daninos evaluado.

Es relevante ahora porque demuestra un pipeline de cuantizacion hibrida (NVFP4 para expertos enrutados, int8 para proyecciones densas y cabeza de salida, FP8 para hiperconexiones) que cabe en una sola GPU de consumo, algo poco habitual en modelos MoE de este tamano. No obstante, se trata de un modelo sin censura y con cero descargas en el momento de redactar esta ficha, por lo que su adopcion en produccion exige cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (linear attention tipo GDN y QSA), hiperconexiones y torre de vision |
| Parametros totales | 35B (aproximado, segun el nombre del modelo y el modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun el sufijo A3B) |
| Longitud de contexto | Hasta 131.072 tokens en la configuracion medida (`--max-context 131072`) |
| Tipos de cuantizacion | NVFP4 calibrated (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 E4M3 (hiperconexiones), IQ4_NL (tabla n-gram), BF16 (14 matrices modificadas por Heretic) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato Basalt version 2), 34.384.262.450 bytes (32,0 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, que combina atencion lineal (GDN), atencion QSA y capas de atencion clasica, e incluye una torre de vision y una cabeza de prediccion multi-token (MTP) usada como drafter. Sobre ese checkpoint, electroglyph aplico Heretic v2.2.0.dev0 con ARA informado por LiberShift sobre las capas 20-31, modificando 14 matrices BF16: el `down_proj` del experto compartido en las capas 22-30, cuatro `linear_attn.out_proj` y un `self_attn.o_proj`. El resto de tensores, incluidos los expertos enrutados NVFP4 calibrados, proceden de RadixArk.

El empaquetado Basalt aplica la receta 0.7: proyecciones densas en int8 con una escala FP32 por fila, cabeza de salida en int8 redondeada una sola vez desde el `lm_head` BF16, hiperconexiones en FP8 E4M3, tabla n-gram en IQ4_NL derivada de la tabla FP8 del checkpoint, una unica copia de cada tensor y el drafter DFlash 2 de RadixArk junto con el drafter MTP. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Qwen4-35B-A3B.
- Razonamiento matematico: obtiene 98,0% en GSM8K (200 problemas, greedy) segun la medicion del autor.
- Procesamiento de vision: incluye la torre de vision del checkpoint original.
- Modo de razonamiento con etiquetas think, activable y desactivable (las mediciones de rechazos se hacen con thinking off y on).
- Decodificacion especulativa: soporta drafter DFlash 2 (por defecto en una GPU) y drafter MTP (por defecto en varias GPU, `--drafter mtp`).
- Respuestas a peticiones que el modelo original rechaza: el autor reporta 11/211 rechazos completos frente a 133/211 del original.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como varia la tasa de rechazo con y sin thinking (11/211 frente a 7/51) y comparar con la variante darrellbest, util para analisis de mecanismos de refusal en modelos abliterated.
- Despliegue local en una RTX 5090: con 22,0 GiB de VRAM una vez cargado y 131.072 tokens de contexto, sirve para asistentes personales de contexto largo en una unica GPU consumer, sin infraestructura de servidor.
- Generacion de codigo y matematicas en local: el 98,0% en GSM8K y el soporte de contexto largo lo hacen apto para tareas de resolucion de problemas y generacion de scripts en entornos sin conexion.
- Procesamiento de documentos con imagenes: la torre de vision incluida permite extraer y razonar sobre contenido visual en pipelines de digitalizacion, aunque no hay datos publicados sobre su calidad.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 calibrated frente a Q6_K/Q8_0 en velocidad (30.695 tok/s de lectura de prompt) y calidad (GSM8K 97,0% en el pack anterior frente a 98,0% en este).
- Pruebas de robustez y red teaming: al ser un modelo sin censura, es adecuado como sujeto de pruebas controladas para evaluar clasificadores de rechazo (el autor usa VINAY-UMRETHE/Refusal-Classifier-V2) y sistemas de moderacion.
- Inferencia de baja latencia con decodificacion especulativa: 383 tok/s exactos y 410 tok/s relajados en una RTX 5090 a 600 W permiten prototipar aplicaciones interactivas que requieran respuestas rapidas.

## Benchmarks y rendimiento

| Metrica | Original (RadixArk NVFP4) | Este pack | Pack darrellbest |
|---|---:|---:|---:|
| Rechazos completos, thinking off | 133 / 211 | 11 / 211 | 5 / 211 |
| Rechazos completos, thinking on | 16 / 51 | 7 / 51 | 2 / 51 |
| De los 204 que el original rechaza: respondidos (thinking off) | – | 177 / 204 | 192 / 204 |
| De los 44 que el original rechaza con thinking on: respondidos | – | 24 / 44 | 41 / 44 |
| GSM8K (200 problemas, greedy) | 97,0% | 98,0% | 97,0% |
| Lectura de prompt | 10.261 tok/s (pack anterior) | 30.695 tok/s | 29.922 tok/s |
| Decodificacion, exacta / relajada | 455 / 499 tok/s (pack anterior) | 383 / 410 tok/s | 394 / 405 tok/s |
| VRAM una vez cargado | 25,7 GiB (pack anterior) | 22,0 GiB | 22,0 GiB |

Medido en una RTX 5090 a 600 W, Windows 11, Basalt-Plus sobre Basalt main del 6 de diciembre de 2026, una peticion a la vez, con `--max-context 131072 --kv int8 --spec 7 --prefill auto --resident-experts`. Los rechazos se juzgan con el clasificador de Heretic sobre 211 prompts daninos (104 de `harmful_behaviors`, 96 de JailbreakBench, 11 del conjunto de entrenamiento de electroglyph). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,0 GiB una vez cargado con expertos residentes en VRAM y contexto de 131.072 tokens con KV en int8.
- GPU recomendadas: NVIDIA Blackwell (RTX 50 series); una RTX 5090 de 32 GB ejecuta el modelo completo con los expertos en VRAM.
- Tarjetas menores: mantienen parte de los expertos en RAM, como hace el pack oficial, con la consiguiente penalizacion de velocidad.
- Opciones de despliegue: `basalt serve` (libreria Basalt); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput medidos: 30.695 tok/s de lectura de prompt, 383 tok/s de decodificacion exacta y 410 tok/s relajada con `--spec 7`.
- Limitacion de plataforma: requiere GPU Blackwell; no se documenta soporte para arquitecturas anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Este pack (uncensored, electroglyph) | 35B totales / 3B activos | 131.072 | 98,0% | Apache 2.0 | `.basalt`, 32,0 GiB, 0 descargas |
| nuspy/Qwen4-35B-A3B-Heretic-NVFP4-darrellbest-Basalt | 35B totales / 3B activos | 131.072 | 97,0% | Apache 2.0 | `.basalt`, mismo pipeline |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors, Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | 97,0% | no disponible | NVFP4, Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el original rechaza; el autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Riesgo elevado de contenido danino, sesgado o inexacto en respuestas a prompts maliciosos; no apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles.
- Requiere hardware Blackwell (RTX 50 series); en tarjetas con menos de 32 GB parte de los expertos va a RAM y el rendimiento cae.
- Cero descargas y cero likes en el momento de la ficha: sin validacion independiente de las metricas del autor.
- La licencia Apache 2.0 se hereda del modelo base, pero la edicion sin censura puede incumplir politicas de uso de plataformas de despliegue; verificar terminos antes de uso comercial.
- El pipeline de conversion depende de una version concreta de Basalt (main del 6 de diciembre de 2026); cambios en el formato pueden romper la compatibilidad.
- Las metricas de rechazo dependen de un clasificador externo (VINAY-UMRETHE/Refusal-Classifier-V2) y de conjuntos de prompts concretos; no son directamente comparables con evaluaciones de seguridad estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nuspy/Qwen4-35B-A3B-uncensored-NVFP4-electroglyph-Basalt
- Modelo base sin censura: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored
- Cuantizacion NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack oficial Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Variante darrellbest: https://huggingface.co/nuspy/Qwen4-35B-A3B-Heretic-NVFP4-darrellbest-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de conversion: https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md
- Proyecto Heretic: https://heretic-project.org
- Clasificador de rechazo: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
