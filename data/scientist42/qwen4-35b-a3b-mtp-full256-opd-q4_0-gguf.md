# Scientist42/Qwen4-35B-A3B-mtp-full256-opd-Q4_0-GGUF

## Resumen

Qwen4-35B-A3B-mtp-full256-opd-Q4_0-GGUF es un drafter de Multi-Token Prediction (MTP) de una capa, publicado por el usuario Scientist42, que se utiliza junto al modelo base Qwen/Qwen4-35B-A3B en llama.cpp para acelerar la decodificacion mediante decodificacion especulativa. No es un modelo generativo autonomo: es un artefacto auxiliar que propone tokens candidatos que el modelo objetivo verifica por rechazo exacto, preservando la distribucion de salida del objetivo (TVD = 0, cero perdida de calidad). El repositorio contiene dos variantes GGUF cuantizadas a Q4_0 en los 256 expertos MoE del drafter, con la cabeza de salida en Q8_0 (1,3 GiB) o Q6_K (1,2 GiB), y un total de 2,6 GB en el repositorio.

Su relevancia es practica: reduce el tamano del drafter MTP stock en un 32% respecto a la version Q8_0 de 1,9 GiB, libera 384 MiB de VRAM a contexto de 112K en una RTX 3090 de 24 GB y acelera cada paso de draft un 15,6% (de 1,41 a 1,19 ms), lo que se traduce en mejoras de throughput de hasta +13,45% en contexto corto y +4,76% en contexto de 64K frente al drafter original. El modelo base Qwen4-35B-A3B tiene 35B parametros totales y 3B activos (MoE) segun la nomenclatura del ID, aunque los datos de arquitectura, contexto y cuantizaciones del modelo base no estan detallados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza de prediccion multi-token (MTP) de 1 capa; drafter de decodificacion especulativa para el modelo objetivo Qwen4-35B-A3B |
| Parametros totales | No disponible (el ID indica 35B para el modelo base; el drafter MTP tiene 1 capa con 256 expertos MoE, sin cifra de parametros publicada) |
| Parametros activos | No disponible (el ID del modelo base indica A3B, 3B activos) |
| Longitud de contexto | No disponible para el drafter; el modelo base se probo con contexto de hasta 112K tokens en llama.cpp |
| Tipos de cuantizacion | GGUF: expertos MoE del drafter en Q4_0; cabeza de salida en Q8_0 (1,3 GiB) o Q6_K (1,2 GiB). Se mencionan Q8_0 y Q6_K tecnicas para KV cache y FlashAttention |
| Idiomas soportados | Ingles (en) y aleman (de) segun los tags y la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un drafter de Multi-Token Prediction de una sola capa que conserva los 256 expertos MoE del Qwen4-35B-A3B stock. Los expertos del drafter se cuantizan a Q4_0 mientras la cabeza de salida se mantiene en Q8_0 o Q6_K, y el drafter se sometio a destilacion on-policy sobre rollouts reales del modelo objetivo. La verificacion por rechazo exacta en llama.cpp garantiza que la distribucion de salida final coincide con la del modelo objetivo sin modificaciones en los pesos del mismo.

No se informa del numero de tokens de entrenamiento del modelo base ni del proceso de destilacion del drafter, ni si el modelo base Qwen4-35B-A3B emplea RLHF o DPO. La innovacion destacable es la combinacion de cuantizacion de expertos MoE con destilacion on-policy para obtener un drafter lossless de menor huella, junto con ajustes de llama.cpp como Q8_0 FlashAttention, KPool QSA y ventana de KV solo para el draft.

## Capacidades

- Decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`, con rechazo exacto que mantiene la distribucion del modelo objetivo.
- Generacion de texto en ingles y aleman (segun los idiomas declarados).
- Integracion en llama-server con soporte de plantillas Jinja (`--jinja`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Se probo con contexto largo de hasta 112K tokens y con KV cache Q8_0.
- No dispone de capacidades de vision, audio, tool calling ni agentes propias; estas dependerian del modelo base Qwen4-35B-A3B, cuyas capacidades no se detallan en la informacion proporcionada.

## Casos de uso

- Inferencia local acelerada en GPU de 24 GB: en una RTX 3090 con Qwen4-35B-A3B (UD-IQ4_XS, 19,06 GiB de VRAM antes de drafter y KV cache), este drafter permite servir hasta contexto de 112K con 601 MiB libres y sin swap, frente a los 217 MiB del drafter stock.
- Despliegue en produccion con llama-server: sustituye al drafter MTP Q8_0 de 1,9 GiB como drop-in con los mismos parametros de servidor, logrando 359,10 tok/s en contexto corto frente a 316,53 tok/s del stock.
- Aplicaciones de contexto largo (64K): mantiene aceptacion equivalente (E[tau] = 3,53, 84,3%) y mejora el throughput de 198,37 a 207,82 tok/s en bruto y de 279,1 a 298,4 tok/s en regimen estacionario.
- Entornos con memoria justa: en configuraciones hibridas CPU-MoE (ncmoe = 20) se obtuvo 84,07 tok/s, un 13,53% mas que la decodificacion especulativa estatica K = 3 (74,05 tok/s).
- Validacion de pipelines de codigo o texto generado con garantia de paridad: la verificacion bit-exacta (1.024/1.024 en contexto corto, coincidencia codiciosa verificada a 16,4K y 128) permite usar el drafter sin alterar los resultados del modelo objetivo.
- Investigacion sobre decodificacion especulativa: el artefacto sirve como referencia reproducible para medir el impacto de cuantizar expertos MoE del drafter con destilacion on-policy en curvas de throughput por longitud de contexto.

## Benchmarks y rendimiento

Resultados publicados por el autor en una NVIDIA RTX 3090 de 24 GB con KV Q8_0 y VmSwap = 0 kB:

| Configuracion | Throughput | Aceleracion vs. decode simple | Paridad |
|---|---:|---|---|
| Decode simple (B = 1, sin drafter) | 203,50 tok/s | 1,00x | Referencia |
| Drafter MTP stock Q8_0 de 1,9 GiB (K = 3) | 316,53 tok/s | 1,56x | Verificada |
| Este artefacto (Q4_0-outQ8 de 1,3 GiB, parada con 2 umbrales) | 359,10 tok/s | 1,76x (+13,45% vs. stock) | 1.024/1.024 bit-exacta |

Barrido de contexto largo con K = 3 fijo y `--spec-draft-n-ubatch 32`:

| Contexto | Decode simple (tok/s) | Este artefacto K = 3 (tok/s) | Stock Q8_0 K = 3 (tok/s) | VRAM pico (artefacto vs. stock) |
|---:|---:|---:|---:|---:|
| 128 | 214,17 | 334,27 (draft 1,19 ms) | 336,25 (draft 1,41 ms) | 21.700 vs. 22.300 MiB |
| 16,4K | 202,10 | 337,28 (E[tau] = 3,34) | no disponible | 22.100 MiB |
| 32,8K | 195,61 | 331,28 (E[tau] = 3,26) | no disponible | 22.400 MiB |
| 65,5K (bruto / estacionario) | no disponible | 207,82 / 298,4 (E[tau] = 3,53) | 198,37 / 279,1 (E[tau] = 3,53) | 23.197 vs. 23.297 MiB |
| 112K | no disponible | Cabe (601 MiB libres) | Cabe (217 MiB libres) | 23.509 vs. 23.893 MiB |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada del drafter: 1,3 GiB (variante Q4_0-outQ8) o 1,2 GiB (variante Q4_0-outQ6K); requiere ademas cargar el modelo base Qwen4-35B-A3B, que en la configuracion UD-IQ4_XS del autor ocupa 19,06 GiB antes de KV cache.
- GPU recomendada: NVIDIA RTX 3090 de 24 GB (configuracion validada en las mediciones); el autor menciona GPUs de 24 GiB como escenario objetivo. No se proporcionan mediciones para A100, H100 u otras.
- Cabida en GPU consumer: si, en RTX 3090 de 24 GB con modelo base UD-IQ4_XS, FlashAttention Q8_0 y ventana de contexto de hasta 112K tokens sin swap.
- Opciones de despliegue: llama.cpp / llama-server con `--spec-type draft-mtp`; la build CUDA del autor incluye Q8_0 FlashAttention, KPool QSA y ventana de KV solo para el draft. No se indica compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: paso de draft de 1,19 ms (frente a 1,41 ms del stock); 331-359 tok/s hasta 32K y 298,4 tok/s estacionarios a 64K; 84,07 tok/s en modo hibrido ncmoe = 20.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Funcion | Estado verificado | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-mtp-full256-opd-Q4_0-outQ8 (este) | GGUF, 1,3 GiB | Drafter MTP lossless | 359,10 tok/s corto; 298,4 tok/s estacionario 64K | Apache 2.0 |
| Stock MTP Q8_0 de Qwen4-35B-A3B | GGUF, 1,9 GiB | Drafter MTP de referencia | 316,53 tok/s corto; 279,1 tok/s estacionario 64K | no disponible en la informacion |
| Qwen4-35B-A3B-mtp-full256-opd-Q4_0-outQ6K (variante del mismo repo) | GGUF, 1,2 GiB | Drafter MTP lossless | No verificado en vivo (la model card indica que es el eslabon mas debil) | Apache 2.0 |
| Modelo base Qwen4-35B-A3B (UD-IQ4_XS) | GGUF, 2 archivos | Generacion, sin drafter | 203,50 tok/s en contexto corto | no disponible en la informacion |

No se dispone de comparaciones con otros drafters MTP de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona como drafter de Qwen4-35B-A3B en llama.cpp con soporte de `--spec-type draft-mtp`; no es un modelo generativo autonomo.
- La variante Q4_0-outQ6K (1,2 GiB) no esta verificada en vivo segun la propia model card, por lo que la variante Q8_0 de salida es la recomendada.
- A contexto de 65,5K se observo un pico de resincronizacion de draft de una ronda (183,2 ms con este artefacto, 179,3 ms con el stock), preexistente y comun a ambos.
- El autor no documenta sesgos conocidos ni datos de entrenamiento del modelo base; el riesgo de alucinacion del modelo generativo no puede evaluarse con la informacion disponible.
- Los idiomas declarados son solo ingles y aleman; no hay soporte multilingue documentado.
- Para uso comercial aplica la licencia Apache 2.0 del artefacto; no se indica la licencia del modelo base Qwen4-35B-A3B en la informacion disponible.
- Las mediciones de throughput provienen de una unica configuracion (RTX 3090, build CUDA personalizada, KV Q8_0) y no hay datos sobre otras GPUs ni sobre backends distintos de llama.cpp.
- El conteo de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Scientist42/Qwen4-35B-A3B-mtp-full256-opd-Q4_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
