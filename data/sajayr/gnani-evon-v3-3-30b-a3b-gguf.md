# SajayR/gnani-evon-v3.3-30B-A3B-GGUF

## Resumen

`SajayR/gnani-evon-v3.3-30B-A3B-GGUF` es una coleccion de cuantizaciones GGUF de 3 bits exactas ("exact-padded") del modelo base `gnani/gnani-evon-v3.3-30B-A3B`, un transformer hibrido MoE/Mamba de 30B parametros totales y 3B activos orientado a generacion de texto en ingles y once idiomas indicos. El autor de la cuantizacion es SajayR, que publica dos variantes (`IQ3_XS` de 14,24 GiB e `IQ3_XXS` de 13,19 GiB) junto con una matriz de importancia (`imatrix`) bilingue ingles-indico.

La aportacion tecnica clave es un padding algebraico del residual stream (`hidden_size` 2688 -> 2816) combinado con padding cero de las anchuras de expertos (`moe_intermediate_size` 1856 -> 2048 y `moe_shared_expert_intermediate_size` 3712 -> 3840). Esto permite que `llama.cpp` stock, sin parches, cuantice de verdad por debajo de 4 bits y produzca ficheros que caben en GPUs de 16 GB, algo que las cuantizaciones estandar no lograban (quedaban atrapadas en ~16,8 GiB por fallbacks silenciosos a `Q4_0`/`Q5_0`/`Q8_0`).

Es relevante ahora porque desbloquea el despliegue local en hardware de consumo de un modelo MoE/Mamba de 30B con soporte indico, manteniendo la licencia Apache-2.0 del modelo base y una fidelidad medible frente a BF16 (KLD de 0,071 en ingles y 0,123 en indico para la variante `IQ3_XS`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE + Mamba (tags `nemotron`, `moe`, `mamba`); `hidden_size` original 2688, `moe_intermediate_size` 1856, `moe_shared_expert_intermediate_size` 3712 |
| Parametros totales | 36.461.894.592 (segun metadatos del Hub); el nombre del modelo indica 30B-A3B |
| Parametros activos | 3B (según nomenclatura `30B-A3B`); no disponible el desglose exacto |
| Longitud de contexto | 32K verificado en los ejemplos (`-c 32768`); el autor menciona cache KV+Mamba de ~0,85 GiB a 128K, por lo que 128K es viable |
| Tipos de cuantizacion | `IQ3_XS` (14,24 GiB) e `IQ3_XXS` (13,19 GiB); se probaron tambien `IQ2_M`, `IQ2_S`, `IQ2_XXS` pero no se publican |
| Idiomas soportados | en, hi, bn, te, ta, mr, gu, kn, ml, pa, or |
| Licencia | Apache-2.0 (hereda tambien `LICENSE-NVIDIA` / NVIDIA Open Model License y `NOTICE` del modelo base) |
| Formato de pesos | GGUF (llama.cpp stock, Ollama, LM Studio) |
| Tamano del repo | 29,6 GB |
| Imatrix incluida | `evon-v3.3-padded-en-indic.imatrix` (112,8 MiB, 144 chunks EN + indico + Hinglish) |

## Arquitectura y entrenamiento

El modelo base `gnani/gnani-evon-v3.3-30B-A3B` emplea una arquitectura hibrida que combina capas de mezcla de expertos (MoE) con capas Mamba, siguiendo la estela de la familia Nemotron. Los tags del repo (`nemotron`, `moe`, `mamba`) y las dimensiones citadas (`moe_intermediate_size`, `moe_shared_expert_intermediate_size`, `e_score_correction_bias`) confirman un diseno MoE con expertos compartidos y bias de correccion de scores de enrutamiento (23 tensores `e_score_correction_bias` que permanecen en F32 en la cuantizacion). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

La innovacion de esta ficha no esta en el entrenamiento sino en la cuantizacion: el autor aplica un padding algebraico del residual stream completo de 2688 a 2816 (`11 * 256`) escalando los escritores activos del residual por `alpha = sqrt(2816/2688)` y dividiendo los pesos de RMSNorm por `alpha` (con entradas finales a cero). El resultado es matematicamente identico en aritmetica exacta (incluido `eps`), pero con dimensiones divisibles por 256, lo que evita los fallbacks de `llama-quantize` (0/163 tensores con fallback no intencionado, frente a 134/163 en las cuantizaciones stock). El padding cero de las anchuras `relu2` de los expertos (1856 -> 2048, 3712 -> 3840) no altera la salida. El script y la prueba de paridad estan en `SajayR/nemotron-exact-pad`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y once idiomas indicos (hindi, bengali, telugu, tamil, marati, guyarati, canares, malayalam, punyabi, oriya).
- Soporte de Hinglish segun la composicion de la imatrix.
- Razonamiento y generacion de codigo: no disponible informacion especifica en la model card.
- Tool calling / function calling: no disponible informacion explicita.
- Modo agente y razonamiento multi-paso: no disponible informacion explicita.
- Capacidades multilingues: si, con cobertura indico verificada en benchmarks (perplejidad en `hi/ta/bn/te`).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Compatibilidad con plantilla Jinja (`--jinja`) para chat.

## Casos de uso

- Despliegue local en GPU de 16 GB: las variantes `IQ3_XS` (14,24 GiB) e `IQ3_XXS` (13,19 GiB) caben junto con cache KV/Mamba de 32K (~14,49 GiB en total para `IQ3_XS`), permitiendo ejecutar un MoE de 30B en tarjetas como RTX 4080/4090 o A4000 sin parches de `llama.cpp`.
- Asistentes multilingues para mercados indicos: el modelo cubre once idiomas de la India con perplejidad medida (KLD 0,123 en indico para `IQ3_XS`), adecuado para atencion al cliente o generacion de contenido en hindi, tamil, bengali, etc.
- Chat conversacional con contexto largo: con 32K de contexto verificado y capacidad de hasta 128K, sirve para resumen de documentos largos o conversaciones multi-turno con historial extenso.
- Integracion en Ollama / LM Studio: los ficheros son GGUF estandar, por lo que se cargan directamente con `ollama run hf.co/SajayR/gnani-evon-v3.3-30B-A3B-GGUF:IQ3_XS`, facilitando prototipado rapido en estaciones de trabajo.
- Inferencia en CPU: el autor indica pruebas en CPU ademas de CUDA y ROCm, por lo que es viable en servidores sin GPU para tareas de baja concurrencia.
- Evaluacion comparativa de tecnicas de cuantizacion: la ficha incluye una escalera de 11 variantes y pruebas de paridad (`padded-Q8_0` vs `unpadded-Q8_0`), util como referencia para investigadores que estudian padding algebraico en MoE.
- Generacion de texto en produccion con throughput moderado: 307 tok/s (`IQ3_XS`) y 326 tok/s (`IQ3_XXS`) en H100 para `tg128`, suficiente para servicios de chat con baja latencia por token.

## Benchmarks y rendimiento

Datos publicados por el autor (H100 80GB, `llama.cpp` stock b13449, 80 chunks x 512 tokens; `wikitext-2-raw` para EN, Wikipedia held-out `hi/ta/bn/te` para indico):

| Variante | Tamano | EN PPL (KLD vs BF16) | Indic PPL (KLD vs BF16) | H100 `tg128` |
|---|---:|---:|---:|---:|
| `unpadded-BF16` (ref) | 59,17 GiB | 5,927 (0,000) | 7,614 (0,000) | 232 tok/s |
| `unpadded-IQ4_NL` (ref, imatrix) | 16,88 GiB | 6,039 (0,022) | 7,841 (0,041) | 383 tok/s |
| `unpadded-Q4_0` (ref, sin imatrix) | 16,88 GiB | 6,220 (0,063) | 8,250 (0,096) | 376 tok/s |
| `padded-IQ3_XS` | 14,24 GiB | 6,339 (0,071) | 8,387 (0,123) | 307 tok/s |
| `padded-IQ3_XXS` | 13,19 GiB | 6,539 (0,103) | 8,746 (0,175) | 326 tok/s |

Comprobacion de paridad del padding: `padded-Q8_0` frente a `unpadded-Q8_0` da EN PPL 5,933 vs 5,933, KLD 0,00231 vs 0,00237 y KLD indico 0,00467 vs 0,00471; KLD sintetico F32-vs-F32 de 0,000000. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: `IQ3_XS` ocupa 14,24 GiB de pesos; con cache KV/Mamba de 32K el total es ~14,49 GiB mas scratch de computo. `IQ3_XXS` ocupa 13,19 GiB; la cache KV+Mamba es ~0,25 GiB a 32K y ~0,85 GiB a 128K.
- GPU recomendadas: H100 80GB (referencia de benchmarks), A100 40/80GB, y en consumo RTX 4090/4080 16 GB o superiores. El autor disena explicitamente para GPUs de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con `IQ3_XS` (margen ajustado) o `IQ3_XXS` (mas holgura para contexto).
- Opciones de despliegue: `llama.cpp` stock (b13449+, sin parches), Ollama, LM Studio; probado en CUDA, HIP/ROCm y CPU.
- Throughput: 307 tok/s (`IQ3_XS`) y 326 tok/s (`IQ3_XXS`) en H100 para `tg128`; la variante BF16 de referencia rinde 232 tok/s, por lo que las cuantizadas son mas rapidas que la referencia en este test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SajayR/gnani-evon-v3.3-30B-A3B-GGUF` (`IQ3_XS`) | 30B-A3B (36,46B en metadatos) | 32K verificado, 128K viable | EN PPL 6,339 / Indic PPL 8,387 | Apache-2.0 | GGUF en HF |
| `gnani/gnani-evon-v3.3-30B-A3B` (base) | 30B-A3B | no disponible | BF16 EN PPL 5,927 / Indic 7,614 | Apache-2.0 | Pesos completos en HF |
| `unpadded-Q4_0` de `evon-v3.3` | 30B-A3B | no disponible | EN PPL 6,220 / Indic 8,250, 16,88 GiB | Apache-2.0 | GGUF, no cabe en 16 GB |
| `unpadded-IQ4_NL` de `evon-v3.3` | 30B-A3B | no disponible | EN PPL 6,039 / Indic 7,841, 16,88 GiB | Apache-2.0 | GGUF, no cabe en 16 GB |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (MoE/Mamba indico) en la busqueda proporcionada.

## Limitaciones y advertencias

- No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K), solo perplejidad y KLD; el rendimiento real en tareas puede no correlacionar perfectamente con estas metricas.
- La cuantizacion de 3 bits introduce degradacion medible: KLD indico de 0,123 (`IQ3_XS`) y 0,175 (`IQ3_XXS`) frente a 0,041 de `IQ4_NL`; usar `IQ3_XS` si la fidelidad indico es critica.
- Las variantes de 2 bits (`IQ2_M`, `IQ2_S`, `IQ2_XXS`) fueron probadas y descartadas por el autor: KLD indico se dispara a 0,537 y 1,152, y aparecen bucles de repeticion en 4/5 y 5/5 casos; no se recomienda bajar de 3 bits.
- La licencia Apache-2.0 se hereda del modelo base, pero tambien se incluye `LICENSE-NVIDIA` (NVIDIA Open Model License) y `NOTICE`, por lo que conviene revisar ambas antes de uso comercial.
- El padding modifica las dimensiones reales de los tensores (`hidden_size` 2816 en lugar de 2688); herramientas que asuman las dimensiones originales del modelo base pueden fallar.
- No hay informacion sobre sesgos, riesgo de alucinacion, tool calling ni capacidades de agente; estos aspectos deben validarse empíricamente antes de produccion.
- La cobertura de idiomas indicos se evalua con perplejidad en `hi/ta/bn/te`; el resto de idiomas listados (mr, gu, kn, ml, pa, or) no tienen metrica especifica publicada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/SajayR/gnani-evon-v3.3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/gnani/gnani-evon-v3.3-30B-A3B
- Repositorio del script y pruebas de paridad: https://github.com/SajayR/nemotron-exact-pad
