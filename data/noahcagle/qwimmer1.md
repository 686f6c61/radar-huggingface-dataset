# noahcagle/Qwimmer1

## Resumen

Qwimmer1 es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B publicado por el usuario noahcagle. El proyecto, bautizado como Qwimmer, destila trazas concisas de razonamiento y codigo procedentes del modelo profesor meta-models/Muse-Glimmer-1.5-30B hacia el modelo base Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos.

El problema que aborda es el comportamiento del modelo base: segun el autor, Qwen4-35B-A3B tiende a quedarse atrapado en bucles de duda repetitivos y a generar respuestas excesivamente verbosas. Qwimmer1 reduce esa verbosidad e incrementa la precision en codigo. Se implementa como un adaptador rsLoRA denso aplicado a las 40 capas con un factor de escala de 0,5, dejando intactos los expertos enrutados del MoE, el codificador de vision y la tabla Engram.

La relevancia actual es limitada pero clara: es la primera publicacion publica del proyecto, con codigo, datos y guia de entrenamiento abiertos, y demuestra una mejora medible (+1,22 puntos porcentuales en HumanEval+ frente al modelo base) con una reduccion notable del numero de tokens generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen4-35B-A3B) con adaptador rsLoRA denso en 40 capas |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base MoE, denotado A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, IQ4_XS, IQ3_XS, Q3_K_S, IQ2_M, NVFP4 (evaluacion) |
| Idiomas soportados | en |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (PEFT), GGUF (LoRA F16 y GGUFs fusionados) |

## Arquitectura y entrenamiento

Qwimmer1 hereda la arquitectura del MoE Qwen/Qwen4-35B-A3B (35B totales, 3B activos), que incluye expertos enrutados, un codificador de vision y una tabla Engram. Sobre esa base se aplica un adaptador rsLoRA con r=32, lora_alpha=64 y use_rslora=True, aplicado a un factor de escala de 0,5, lo que produce una escala efectiva de merge de 0,5 × (64 / sqrt(32)) ≈ 5,656854. El adaptador es denso en las 40 capas; no se modifican los expertos enrutados, el codificador de vision ni la tabla Engram.

El entrenamiento sigue un pipeline de post-entrenamiento en dos etapas: SFT seguido de DPO, con destilacion de trazas concisas de codigo y razonamiento desde meta-models/Muse-Glimmer-1.5-30B (profesor denso de 30B). No se informa del numero de tokens de entrenamiento ni de la composicion exacta del dataset, aunque el autor enlaza los datos en el directorio data/ del repositorio. El adaptador PEFT resultante pesa 76,8 MB y la version GGUF LoRA F16 pesa 100,3 MB.

## Capacidades

- Generacion de texto y razonamiento con trazas mas concisas que el modelo base (reduccion del 18,0 % de tokens promedio en HumanEval+).
- Generacion de codigo mejorada: +1,22 puntos en HumanEval+ frente a Qwen4-35B-A3B.
- Reduccion de bucles de duda repetitivos y respuestas verbosas propias del modelo base.
- Capacidades de vision heredadas del modelo base (el codificador de vision no se modifica).
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento configurable (reasoning_effort=xhigh en la evaluacion de HumanEval+).

## Casos de uso

- Asistente de codigo en local: el modelo cabe en 16-24 GB de VRAM con cuantizacion Q4_K_M (recomendada por el autor) y ofrece 91,46 % de Pass@1 en HumanEval+, por lo que es adecuado para autocompletado y generacion de funciones en entornos de desarrollo offline.
- Generacion de codigo con presupuesto de tokens ajustado: la reduccion del 18 % de tokens promedio (y del 21,5 % en problemas resueltos) lo hace apropiado para pipelines donde el coste de inferencia o las ventanas de contexto acotadas penalizan respuestas verbosas.
- Evaluacion de tecnicas de destilacion y rsLoRA: al publicar adaptador, datos y guia de entrenamiento, sirve como referencia practica para investigadores que quieran reproducir el pipeline SFT + DPO sobre un MoE.
- Despliegue con vLLM o SGLang aplicando el adaptador PEFT: aplicando scale=0.5 en el adaptador de 76,8 MB se obtiene el comportamiento de Qwimmer1 conservando los pesos base originales.
- Despliegue en llama.cpp o llama-server con LoRA F16: permite usar Qwimmer1 en CPU o GPUs consumer sin re-descargar los pesos completos, aplicando :2.828427 como escala.
- Escenarios con GPU de gama media (RTX 5090 o similar): la evaluacion se realizo en una RTX 5090 con NVFP4 y KV int8, con un tiempo total de 52,9 s para 164 problemas, lo que permite usarlo como servicio de generacion de codigo con baja latencia.
- Tareas de agentes en ingles: el modelo soporta reasoning_effort elevado y trazas de razonamiento, adecuado para pipelines multi-paso de codigo, aunque el soporte de tool calling no esta documentado.

## Benchmarks y rendimiento

Evaluacion en HumanEval+ (evalplus 0.3.1, 164 problemas), 1× RTX 5090 con NVFP4, Basalt v0.12.0 y KV int8, muestreo identico en los tres modelos (reasoning_effort=xhigh, n=1, temperature=0.6, top_p=0.95, top_k=20, max_tokens=32768, seed=42).

| Modelo | Precision / adaptador | HumanEval+ Pass@1 (base+extra) | HumanEval base Pass@1 | Tokens medios | Mediana / P90 | Truncamientos (32k) | Tiempo total (24×) |
|---|---|---):|---:|---:|---:|---:|---:|---:|
| Muse Glimmer 1.5 30B (profesor) | NVFP4 (30B denso) | 93,29 % (153/164) | 97,56 % (160/164) | 2.562,3 | 1.379 / 4.792 | 1 (0,6 %) | 286,5 s |
| Qwimmer1 (SFT+DPO, escala 0,5) | NVFP4 + Qwimmer1 (scale=0.5, eff=5,66) | 91,46 % (150/164) | 96,95 % (159/164) | 839,1 | 601 / 1.418 | 0 (0,0 %) | 52,9 s |
| Qwen4-35B-A3B base | NVFP4 (35B-A3B MoE) | 90,24 % (148/164) | 98,17 % (161/164) | 1.022,7 | 622 / 1.665 | 0 (0,0 %) | 56,1 s |

Qwimmer1 supera al modelo base en HumanEval+ en 1,22 puntos porcentuales y cierra el 40 % de la brecha con el profesor denso. Genera 3,05× menos tokens que el profesor y 18,0 % menos que el modelo base, con 0 truncamientos y un tiempo total 5,4× inferior al del profesor. No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM y RAM segun cuantizacion (datos del autor):
  - BF16 (16 bpw): 96+ GB de RAM + GPU, aproximadamente 112,8 GB en total con Engram.
  - Q8_0 (8 bpw): 64+ GB de RAM + GPU, aproximadamente 60,0 GB con Engram (KLD 0,033 frente a BF16).
  - Q4_K_M / IQ4_XS (4 bpw): 16-24 GB de VRAM + 32 GB de RAM; recomendado como opcion diaria.
  - IQ3_XS / Q3_K_S (3 bpw): 8-16 GB de VRAM + 16-32 GB de RAM.
  - IQ2_M (2,5 bpw): 8 GB de VRAM + 16 GB de RAM; el autor advierte degradacion notable.
- GPU recomendadas: RTX 5090 (usada en la evaluacion), GPUs con 16-24 GB para Q4, GPUs de datacenter (H100, A100) para BF16 o Q8.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 5090 con Q4_K_M, y en GPUs de 8-16 GB con IQ3_XS o Q3_K_S.
- Opciones de despliegue: vLLM, SGLang, Unsloth, transformers + peft, Basalt v0.12.0+, llama.cpp (llama-server, llama-cli).
- Latencia y throughput: en la evaluacion con RTX 5090 y NVFP4, 52,9 s para 164 problemas (frente a 56,1 s del base y 286,5 s del profesor); no se informa throughput por token ni latencia individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwimmer1 | 35B totales / 3B activos | no disponible | 91,46 % | AGPL-3.0 | Hugging Face (GGUF y adaptadores) |
| Qwen4-35B-A3B base | 35B totales / 3B activos | no disponible | 90,24 % | no disponible en la informacion | Hugging Face |
| Muse Glimmer 1.5 30B | 30B densos | no disponible | 93,29 % | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y uso en red; conviene revisarla antes de uso comercial propietario.
- Idioma unico declarado: ingles; el rendimiento en castellano u otros idiomas es desconocido.
- El autor reconoce que es su primer modelo de post-entrenamiento y que queda trabajo pendiente; no se han publicado benchmarks mas alla de HumanEval+.
- Riesgo de alucinacion propio de modelos generativos de codigo; las trazas de razonamiento se destilan de un profesor y no se garantiza correccion en problemas fuera de distribucion.
- Las cuantizaciones a 2,5 bpw degradan la calidad de forma notable segun el autor.
- El adaptador requiere aplicar correctamente la escala 0,5 (efectiva 5,656854 en PEFT; :2.828427 en llama.cpp); un uso incorrecto de la escala produce resultados incorrectos.
- La evaluacion se realizo con reasoning_effort=xhigh y max_tokens=32768; el comportamiento con configuraciones distintas no esta documentado.
- Al ser un proyecto de un unico autor con 0 descargas y 0 likes en el momento de la consulta, no hay validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/noahcagle/Qwimmer1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo profesor: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Codigo, datos y guia: https://github.com/NoahCagle/qwimmer
- Guia tecnica: docs/TRAINING_WRITEUP.md (en el repositorio)
- Datos de entrenamiento: data/ (en el repositorio)
- Apoyo al autor: https://ko-fi.com/noahcagle
