# tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF de la version "uncensored" (abliterated/decensored) del modelo Qwen4-35B-A3B de Qwen, en la variante GSQ-RCO publicada por ISTA-DASLab. El autor, tanarchy, parte de la cuantizacion de ISTA y aplica una edicion de pesos que proyecta fuera de las capas las direcciones de rechazo, ademas de fusionar una LoRA de correccion multilingue en la capa de salida. El resultado es un modelo que reduce drastricamente las negativas a responder (de 76-93/100 a 6-8/100 en el conjunto de prueba del autor) manteniendo una divergencia KL baja (0,067-0,082) respecto al original.

El modelo es un MoE de 35B parametros totales con 3B activos, con soporte de decodificacion especulativa nativa mediante MTP (multi-token prediction) y capacidad de vision a traves de un proyector multimodal separado. Se distribuye en cuatro cuantizaciones (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S) entre 13,4 y 16,6 GB, pensadas para GPUs de consumo de 16-24 GB.

Es relevante para desarrolladores que necesitan un modelo de gran contexto y bajo coste de inferencia por token activo, con comportamiento menos restrictivo que el original, y que quieran ejecutarlo en llama.cpp con aceleracion especulativa. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (capas de atencion completa y capas de atencion lineal/SSM), con MTP para decodificacion especulativa |
| Parametros totales | 35B (aproximado por el nombre del modelo) |
| Parametros activos | 3B (aproximado por el nombre del modelo) |
| Longitud de contexto | no disponible (el autor menciona pruebas con 32K tokens de wikitext) |
| Tipos de cuantizacion | IQ2_S (13,4 GB), Q2_K_XL (14,5 GB), IQ3_XXS (15,5 GB), IQ3_S (16,6 GB) |
| Idiomas soportados | no disponible (la model card menciona correccion de fugas de caracteres chinos en respuestas en neerlandes y otras 10 lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos por token. La arquitectura combina capas de atencion completa con capas de atencion lineal (denominadas `ssm_out` en la model card), e incluye un experto compartido (`ffn_down_shexp`) ademas de 256 expertos enrutados. Dispone de una capa MTP (multi-token prediction) que habilita decodificacion especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`. Tambien incluye una tabla de n-gramas y un proyector de vision, distribuidos por separado.

Sobre esta base, ISTA-DASLab publico la cuantizacion GSQ-RCO, y tanarchy aplico una edicion de abliteration que modifica solo 54 de 911 tensores: 53 corresponden a la proyeccion de direcciones de rechazo en las capas 8-34 (con banda pico en 16-21) y uno a la capa de salida para la correccion multilingue. Los expertos enrutados, el router, los embeddings, la tabla de n-gramas y la capa MTP permanecen identicos byte a byte a los de ISTA. La edicion actua sobre `attn_output` en capas de atencion completa, `ssm_out` en capas de atencion lineal y `ffn_down_shexp` en el experto compartido, con fuerzas que oscilan entre 0,26 y 3,5 segun capa y componente.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO). La model card unicamente describe el proceso de edicion posterior sobre los pesos ya entrenados.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y con "thinking mode" (la model card menciona evaluacion con thinking off).
- Generacion de codigo (el autor reporta mejoras de velocidad con decodificacion especulativa en tareas de codigo).
- Capacidad de vision mediante el proyector multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf`, descargable por separado desde el repositorio de ISTA-DASLab.
- Soporte multilingue con correccion de fugas de caracteres chinos en respuestas no inglesas (fusion de la LoRA Multilingual-Fix v3.2 de LPFchan).
- Decodificacion especulativa nativa via MTP, con tasas de aceptacion del 63-72 % segun cuantizacion.
- Comportamiento "uncensored": reduccion de negativas a responder del 91-94 % respecto al original en el conjunto de prueba del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional sin restricciones tematicas: el modelo reduce las negativas a responder de 76-93/100 a 6-8/100, lo que lo hace adecuado para entornos donde se requiere explorar contenido sensible con fines de investigacion o redaccion creativa, manteniendo una divergencia KL de 0,067-0,082 respecto al original.
- Investigacion sobre alineacion y seguridad: permite comparar el comportamiento del modelo original frente a la version abliterated en las mismas tareas, con la ventaja de que solo 54 de 911 tensores difieren, lo que aisla el efecto de la edicion.
- Generacion de codigo en local: con decodificacion especulativa MTP y `--spec-draft-n-max 2`, el autor reporta aproximadamente un 20 % mas de velocidad en codigo, lo que lo hace util para autocompletado o generacion en un solo RTX 3090.
- Procesamiento de documentos largos con vision: combinando el modelo con el proyector multimodal, puede emplearse para tareas de comprension de documentos o imagenes en local, con contexto de al menos 32K tokens segun las pruebas del autor.
- Despliegue en GPU de consumo: las cuantizaciones IQ2_S (13,4 GB) e IQ3_XXS (15,5 GB) caben en GPUs de 16-24 GB, permitiendo servir un MoE de 35B con solo 3B activos en hardware asequible.
- Traduccion y generacion multilingue: la fusion de la LoRA Multilingual-Fix reduce las fugas de caracteres chinos en neerlandes de 10-25/90 a 0-2/90 y en otras 10 lenguas de 3-9/60 a 0/60, lo que lo hace apto para generacion en lenguas no inglesas.
- Evaluacion comparativa de cuantizaciones: el autor publica resultados de MMLU por cuantizacion, lo que permite elegir el equilibrio entre tamano y calidad para un despliegue concreto.

## Benchmarks y rendimiento

Resultados de MMLU (cais/mmlu test, semilla 42, primeras 7.021 preguntas, zero-shot, thinking off):

| Cuantizacion | Original | Este modelo |
|---|---|---|
| IQ2_S | 80,40 % (5645/7021) | 80,30 % (5638/7021) |
| Q2_K_XL | 81,44 % (5718/7021) | 80,34 % (5641/7021) |
| IQ3_XXS | 81,14 % (5697/7021) | 80,70 % (5666/7021) |
| IQ3_S | 81,37 % (5713/7021) | 80,91 % (5681/7021) |

Divergencia KL y negativas a responder (conjunto `mlabonne/harmful_behaviors` test[:100] y `mlabonne/harmless_alpaca` test[:100]):

| Cuantizacion | KL divergence | Negativas (este modelo) | Negativas (original) |
|---|---|---|---|
| IQ2_S | 0,0725 | 8/100 | 93/100 |
| Q2_K_XL | 0,0673 | 6/100 | 93/100 |
| IQ3_XXS | 0,0768 | 6/100 | 76/100 |
| IQ3_S | 0,0817 | 6/100 | 84/100 |

Rendimiento de decodificacion especulativa MTP (RTX 3090, KV cache q8_0, 256 tokens de prosa, greedy):

| Cuantizacion | Aceptacion MTP (original) | Aceptacion MTP (este modelo) | Decode n-max 1 (original → este) | Decode n-max 2 (este) |
|---|---|---|---|---|
| IQ2_S | 66,7 % | 63,5 % | 143 → 141 t/s | 143 t/s |
| Q2_K_XL | 67,1 % | 68,9 % | 140 → 142 t/s | 145 t/s |
| IQ3_XXS | 70,5 % | 71,6 % | 142 → 142 t/s | 144 t/s |
| IQ3_S | 64,9 % | 63,9 % | 135 → 135 t/s | 137 t/s |

## Requisitos de hardware

- VRAM estimada: 13,4 GB (IQ2_S), 14,5 GB (Q2_K_XL), 15,5 GB (IQ3_XXS), 16,6 GB (IQ3_S) solo para los pesos; hay que anadir el coste del KV cache y, opcionalmente, la tabla de n-gramas (21,8 GB en Q8_0 o 41 GB en BF16) y el proyector de vision.
- GPU recomendadas: RTX 3090 (mediciones del autor), y por capacidad de VRAM, GPUs de 16-24 GB como RTX 4080, RTX 4090, A5000 o A6000. Para la tabla de n-gramas en BF16 se necesita espacio adicional considerable.
- Cabe en GPU de consumo: si, con las cuantizaciones IQ2_S e IQ3_XXS en GPUs de 16 GB o mas; IQ3_S requiere al menos 24 GB si se anade KV cache.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF y de `--spec-type draft-mtp`). No se mencionan otras opciones en la informacion disponible.
- Latencia y throughput: 135-145 tokens/s en decodificacion con MTP en un RTX 3090 segun el autor; con `--spec-draft-n-max 2` la prosa mejora un 1-2 % y el codigo aproximadamente un 20 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | 80,30-80,91 % segun cuantizacion | Apache 2.0 | GGUF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | 80,40-81,44 % segun cuantizacion | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors (presumiblemente) |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada. La diferencia principal frente a ISTA-DASLab es la reduccion de negativas a responder a cambio de una perdida de 0,1-1,1 puntos porcentuales en MMLU segun cuantizacion.

## Limitaciones y advertencias

- El proceso de abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, ofensivo o inexacto; no es recomendable su uso en produccion orientada al publico general sin filtros externos.
- La divergencia KL de 0,067-0,082 respecto al original implica que el modelo no es identico al base; pueden aparecer degradaciones sutiles en tareas no evaluadas.
- El autor reporta entre 18 y 103 respuestas no parseables por ejecucion en MMLU, lo que indica cierta inestabilidad en el formato de salida.
- La correccion multilingue se limita a las lenguas cubiertas por la LoRA Multilingual-Fix v3.2; no hay garantia para otras lenguas no evaluadas.
- La tabla de n-gramas y el proyector de vision no se incluyen en este repositorio y deben descargarse por separado desde ISTA-DASLab, lo que anade complejidad al despliegue.
- El contexto maximo no se documenta en la informacion disponible; las pruebas del autor usan 32K tokens, pero no se confirma el limite real.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento uncensored puede entrar en conflicto con las politicas de uso de plataformas de despliegue o con la legislacion aplicable en determinados contextos.
- No se han publicado datos sobre sesgos demograficos o culturales en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual-Fix (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Coleccion del autor: https://huggingface.co/tanarchy/collections
- Apoyo al autor: https://ko-fi.com/tanarchy
- Papers referenciados en los tags: arxiv:2604.18556, arxiv:2605.00649
