# tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB

## Resumen

Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB es una cuantizacion GGUF de dos fragmentos del modelo MoE Qwen4-35B-A3B, publicada por el usuario tjarvis91 (JE Horizon) sobre la base ya cuantizada por AtomicChat. El objetivo es reducir el peso en disco de 23,14 GB a 17,38 GB (un 25 % menos) sustituyendo solo la tabla de embeddings por capa (PLE) de 11,52 GB en Q4_0 por una version Q2_0 ajustada con el metodo SCOPE, manteniendo el fragmento principal IQ2_XXS byte a byte identico.

La relevancia practica es que un MoE de 35B parametros totales y 3B activos, con 56.376.690.560 parametros almacenados (incluida la tabla PLE de 20,48B entradas y los pesos de prediccion multi-token), pasa a caber en configuraciones de consumo mediante offload parcial de expertos a CPU, con velocidades medidas de 24,6 a 60,9 tok/s en GPUs de gama media y 8 GB. El coste es una perdida medible de fidelidad frente al modelo AtomicChat IQ2_XXS: 1,88 puntos porcentuales de acuerdo top-1 y un 9 % mas de perplejidad.

La ficha documenta exclusivamente lo publicado por el autor y los metadatos del Hub; no hay evaluaciones estandar (MMLU, HumanEval, GSM8K) ni informacion sobre datos de entrenamiento o capacidades declaradas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); metadatos de runtime `qwen4`, pre-tokenizador Qwen35 |
| Parametros totales | 35B en el modelo nominal; 56.376.690.560 parametros almacenados en el GGUF (incluye tabla PLE de 20,48B entradas y pesos de prediccion multi-token) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible en la model card; la evaluacion de calidad se hizo a 512 tokens y las medidas de rendimiento a 4096 tokens |
| Tipos de cuantizacion | Hibrida de dos fragmentos: fragmento principal IQ2_XXS (identico al de AtomicChat) + fragmento PLE en Q2_0 ajustado con SCOPE; referencia Q8_0 disponible en AtomicChat |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dos fragmentos, 17,4 GB (17,38 GB decimales) |

## Arquitectura y entrenamiento

El modelo es una variante de mezcla de expertos de Qwen4 con 35B parametros y 3B activos. El autor cita el repositorio `Qwen/Qwen4-35B-A3B` como referencia del modelo base y senala que el checkpoint original en safetensors incluye embeddings de n-gramas y pesos de prediccion multi-token, que elevan el conteo almacenado a 56.823.261.808 parametros en punto flotante. La cuantizacion JEH-SCOPE reorganiza el reparto: el fragmento principal conserva los pesos IQ2_XXS de AtomicChat sin modificacion alguna, mientras que la tabla de embeddings por capa (PLE, 20,48B entradas) se cuantiza a Q2_0 con un ajuste SCOPE, lo que explica por si solo los 5,76 GB ahorrados.

No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO en el modelo original. Tampoco hay innovaciones declaradas por el autor mas alla de la propia tecnica SCOPE y de la cuantizacion con matriz de importancia (`imatrix` en las etiquetas). La model card menciona ademas un cambio de una hunk que mapea `qwen4` al pre-tokenizador Qwen35 con fusion ignorada, ya integrado en el commit `72a780e6a6b5e64aee96379f67765760003d7948` de llama.cpp, y un script en 1 linea de Python junto a un archivo de parche para arboles de codigo fuente.

## Capacidades

- Generacion de texto conversacional en formato GGUF orientado a `llama.cpp` (etiqueta `conversational`).
- Modo de razonamiento con etiquetas think desactivable, segun las condiciones de medida del autor (decodificacion voraz, thinking off).
- Mezcla de expertos con 3B parametros activos, lo que reduce el coste de calculo por token frente a un denso de 35B.
- Pesos de prediccion multi-token presentes en el checkpoint base segun la model card.
- Compatibilidad con `llama-server` y `endpoints_compatible` (etiqueta del Hub), lo que facilita su exposicion como API local.
- Variante "Uncensored" heredada del modelo base de AtomicChat, orientada a conversacion sin filtros de rechazo.
- Soporte de tool calling, agentes, vision, audio o multilingueismo: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en Windows 11 con una sola GPU de gama media: con 4096 tokens de contexto y `--n-cpu-moe 30`, un RTX 5070 Ti sostiene 40,8 tok/s medianos y 49 tok/s en generaciones de 68 a 364 tokens con 6.049 MiB de VRAM pico, suficiente para asistentes conversacionales interactivos.
- Despliegue en una GPU de 8 GB repartiendo expertos a CPU: con `--n-cpu-moe 41` en un RTX 5050 el pico baja a 2.386 MiB y se obtienen 24,6 tok/s, util para prototipos y demostraciones en equipos economicos.
- Generacion de codigo por lotes con alto throughput: subiendo a `--n-cpu-moe 12` en un 5070 Ti se alcanzan 60,9 tok/s de mediana y 83 tok/s en salidas largas, con 9.757 MiB pico, apropiado para reescritura masiva de snippets o generacion de documentacion.
- Agentes locales sobre `llama-server`: al exponerse como endpoint compatible, puede conectarse a frameworks de agentes que no salen del equipo, un caso donde el caracter "uncensored" puede interesar a investigacion sobre seguridad de modelos.
- Evaluacion de tecnicas de cuantizacion: el par de fragmentos (IQ2_XXS identico + PLE Q2_0 SCOPE) sirve como caso de estudio reproducible para medir el impacto de cuantizar tablas de embeddings frente a pesos del transformer, con metricas publicadas de KL y perplejidad frente a Q8_0.
- Analisis de sesgos y jailbreaks en entornos controlados: un modelo refinado de este estilo permite estudiar el comportamiento de variantes sin alineamiento humano en laboratorio, siempre dentro de las condiciones de la licencia Apache 2.0.
- Experimentacion con inferencia hibrida GPU/CPU en estaciones con varias tarjetas NVIDIA sin NVLink, mediante el pooling de GPUs que el propio autor promociona con Pool Forge.

## Benchmarks y rendimiento

| Build | Tamano (GB decimales) | Acuerdo top-1 vs Q8_0 | KL media vs Q8_0 | Perplejidad |
|---|---:|---:|---:|---:|
| JEH-SCOPE hybrid (esta ficha) | 17,38 | 88,12 % | 0,3474 | 2,004 |
| AtomicChat IQ2_XXS | 23,14 | 90,00 % | 0,2577 | 1,836 |
| AtomicChat Q8_0 (referencia) | 59,99 | — | — | 1,588 |

| GPU | `--n-cpu-moe` | Decodificacion mediana (tok/s) | Generacion larga (tok/s) | VRAM pico (MiB) |
|---|---:|---:|---:|---:|
| RTX 5070 Ti | 30 | 40,8 | 49 | 6.049 |
| RTX 5070 Ti | 12 | 60,9 | 83 | 9.757 |
| RTX 5050 8 GB | 41 | 24,6 | no disponible | 2.386 |

Condiciones de medida: `llama-server`, contexto 4096, Flash Attention activado, seis hilos de CPU, decodificacion voraz y razonamiento desactivado; la VRAM es consumo total de la tarjeta (las cifras del 5070 Ti incluyen unos 1,3 GB de escritorio). La comparativa de calidad uso un unico ejemplo de texto con 48 fragmentos, 12.240 posiciones evaluadas y contexto de 512 tokens. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K): no disponibles. El autor advierte de que la referencia cruzada LAMQ (18,56 GB; 91,13 % de acuerdo top-1, KL 0,2255, perplejidad 1,666) usa otra base de cuantizacion y otro runtime, por lo que no es directamente comparable.

## Requisitos de hardware

- VRAM: entre 2,4 GiB y 9,8 GiB de pico segun cuantos expertos se descarguen a CPU, con contexto de 4096 y Flash Attention. La ejecucion de medicion de perplejidad llego a 8.079 MiB.
- Cabe en GPU de consumo: si, en RTX 3050/4060 de 8 GB con `--n-cpu-moe` alto (41), y sobradamente en RTX 4070 Ti, 5070 Ti o 5080 repartiendo parte de los expertos.
- GPUs recomendadas: RTX 5070 Ti 16 GB con `--n-cpu-moe 12` para el mejor equilibrio (60,9 tok/s, 9.757 MiB); RTX 4090 o H100 no estan medidas en la informacion disponible.
- Transporte de pesos: requiere el runtime `llama.cpp` con soporte `qwen4exp`, compilacion reciente fijada al commit `72a780e6a6b5e64aee96379f67765760003d7948` (la hunk necesaria ya esta en upstream); no hay fichero Ollama ni soporte declarado de vLLM o TGI.
- Despliegue: `llama-server` con opcion `--n-cpu-moe`; 6 hilos de CPU en las medidas. Descarga total de 17,4 GB repartida en dos fragmentos.
- Latencia y throughput: 24,6 tok/s en RTX 5050 8 GB y 40,8 a 60,9 tok/s en RTX 5070 Ti, con contextos de 4096 y salidas de 68 a 364 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored JEH-SCOPE (este) | 35B / 3B activos; 56,38B almacenados | No disponible (medido a 4096) | 88,12 % top-1, KL 0,3474, perplejidad 2,004 vs Q8_0; 17,38 GB | Apache 2.0 | GGUF en Hugging Face; llama.cpp con `qwen4exp` |
| AtomicChat Qwen4-35B-A3B Uncensored GGUF (IQ2_XXS) | Igual base; 23,14 GB en IQ2_XXS | No disponible | 90,00 % top-1, KL 0,2577, perplejidad 1,836 | Apache 2.0 | GGUF en Hugging Face |
| AtomicChat Qwen4-35B-A3B Uncensored GGUF (Q8_0) | Igual base; 59,99 GB en Q8_0 | No disponible | Referencia (1,588 de perplejidad) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B LAMQ (tjarvis91) | Igual base; 18,56 GB, 2,39 bpw | No disponible | 91,13 % top-1, KL 0,2255, perplejidad 1,666, con runtime CUDA propio | Apache 2.0 | GGUF/LAMQ en Hugging Face; comparativa no directamente comparable segun el autor |

## Limitaciones y advertencias

- Perdida de calidad frente al IQ2_XXS de AtomicChat: -1,88 puntos de acuerdo top-1 (+34,8 % de KL media, +9,1 % de perplejidad). Todo el ahorro procede de cuantizar la tabla PLE a Q2_0, que degrada el mapeo de tokens y por tanto el texto generado.
- Evaluacion muy limitada: una sola muestra, 12.240 posiciones y contexto de 512 tokens; sin MMLU ni otras tareas estandar, la cifra de 88,12 % no extrapola a contextos largos ni a tareas de codigo o matematicas.
- Etiqueta "uncensored": la variante de AtomicChat elimina mecanismos de rechazo, lo que eleva el riesgo de contenido nocivo y de alucinacion en dominios sensibles; para produccion se recomienda capa de moderacion propia.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de una variante "uncensored" de terceros y las condiciones del modelo base Qwen4 deben verificarse antes de un despliegue comercial.
- Compatibilidad de runtime fragil: requiere una compilacion reciente de llama.cpp con `qwen4exp` y el mapeo de pre-tokenizador Qwen35; sin ello la carga o la tokenizacion fallan.
- La cuantizacion IQ2_XXS + PLE Q2_0 es extremadamente agresiva: el modelo no es apto para tareas que exijan fidelidad numerica estricta ni para contextos de 32K o mayores sin verificar el comportamiento real.
- Idiomas y sesgos: no hay informacion publicada sobre cobertura linguistica ni sobre sesgos medidos, por lo que el soporte de castellano no esta verificado.
- Las cifras de velocidad del RTX 5050 se obtuvieron compartiendo CPU con otra tarea, asi que son una cota inferior.
- No se han publicado datos del entrenamiento original (tokens, dataset, fases de alineamiento), lo que impide auditar la procedencia de los sesgos.
- El modelo esta marcado como `endpoints_compatible`, pero no se detalla que backends de servidor concreto lo soportan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB
- Modelo base cuantizado (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Informes de investigacion de JE Horizon: https://jehorizon.com/research/
- Comunidad en Discord: https://discord.gg/PtuHZDv5ju
- Pool Forge (pooling de GPUs NVIDIA): https://jehorizon.com/poolforge/?utm_source=huggingface&utm_medium=referral&utm_campaign=quant_cards
- Pool Forge en Microsoft Store: https://apps.microsoft.com/detail/9PD4M5KH2TQC
- Pool Forge en Hugging Face Spaces: https://huggingface.co/spaces/Qovaryx/poolforge
- Otras cuantizaciones del mismo autor: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB, https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB, https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-quanted, https://huggingface.co/tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted, https://huggingface.co/tjarvis91/Llama-3.2-1B-Instruct-quanted
- Parche de pre-tokenizador incluido en el repo (`qwen4-pretok.patch`, ruta relativa al repositorio)
- Commit de referencia de llama.cpp: `72a780e6a6b5e64aee96379f67765760003d7948`
