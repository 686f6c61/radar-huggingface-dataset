# rkcth/Qwen4-35B-A3B-MLX-3bit-SSD-PLE

## Resumen

Qwen4-35B-A3B-MLX-3bit-SSD-PLE es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, desarrollada por el usuario rkcth. Su objetivo es hacer viable la inferencia de un modelo MoE de 35.000 millones de parametros (con unos 3.000 millones activos por token) en equipos Apple Silicon con 32 GB de memoria unificada, un escenario en el que una conversion estandar de 4 bits no cabria por el enorme tamano de la tabla de embeddings PLE.

La innovacion principal es la combinacion de tres tecnicas: cuantizacion mixta con GPTQ basado en Hessiano y asignacion optima por programacion dinamica tipo knapsack (RCO), un promedio de 3.300 bits por peso, y el traslado de la tabla de embeddings N-gram (PLE) al SSD en Int8, liberando unos 10,7 GiB de RAM de GPU a cambio de entre 0,5 y 1,5 ms por token de latencia adicional. El resultado ocupa 17,39 GiB de RAM Metal cableada mas 19,37 GiB en SSD.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 y emplea una arquitectura MoE con embeddings N-gram por capa. Esta ficha describe la version cuantizada publicada, no el modelo original sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla de embeddings N-gram por capa (PLE) |
| Parametros totales | 35.037.607.040 (unos 35B) mas 20,48B de la tabla PLE |
| Parametros activos | unos 3B por token (MoE, 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit GPTQ mixto (3.300 bpw), con 36 de 120 quanta de expertos enrutados a 4-bit Hessian-GPTQ; PLE en Int8 por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas tabla PLE en binarios Int8 (`ple_ngram/head_00..15.bin`) |
| Tamano del repositorio | 57,3 GB |
| RAM Metal cableada | 17,39 GiB |
| Huella en SSD (PLE) | 19,37 GiB |
| Grupo de cuantizacion | gs=64 (clip-searched) |
| Libreria | mlx / mlx-lm |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Ademas del cuerpo MoE, incorpora una tabla de embeddings N-gram con hash (PLE) de 20,48B parametros situada en la capa 2, con 16 cabezas de unas 10 millones de filas y 128 dimensiones cada una. Esta tabla realiza solo 16 busquedas dispersas de fila por token generado (unos 2.080 bytes en total), lo que permite mantenerla fuera de la GPU.

La cuantizacion de esta version (v2) usa GPTQ basado en Hessiano con busqueda de recorte (gs=64), calibrado sobre 530.000 tokens sin solapamiento con los conjuntos de evaluacion. Un solver de programacion dinamica tipo knapsack 0/1 asigna 36 de las 120 quanta de expertos enrutados a 4 bits (down_proj en capas L0-L15 y L24-L27; gate_proj y up_proj en L0, L2-L7 y L11) y mantiene las 84 restantes en 3 bits. La tabla PLE se almacena en Int8 por fila (0,65% de rel_RMSE) en lugar de 4 bits (9,2% de rel_RMSE) y se accede mediante `os.pread` directo con `F_NOCACHE` para evitar que macOS infle la memoria unificada con cache de ficheros. No se dispone de informacion sobre el entrenamiento del modelo base (composicion del dataset, tokens, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y matematicas: el desglose por dominios incluye evaluacion sobre math_aime, con Top-1 del 90,80% frente al modelo sin cuantizar.
- Generacion de codigo en Python y SQL: dominios code_python y code_sql evaluados con Top-1 del 96,32% y 95,82% respectivamente.
- Tool calling y function calling: dominio tools_json evaluado con Top-1 del 96,66%.
- Salida estructurada (JSON, tablas): dominio structured_json_table con Top-1 del 94,50%.
- Contexto largo: dominio long_context_qsa evaluado con Top-1 del 89,57%.
- Soporte opcional de steering HATS v3 mediante los flags `--hats`, `--softshield`, `--multilingual-guard` y `--loop-breaker` (a traves de rkcth/mlx-hats y rkcth/LLM-Hats).
- Capacidades multilingues: no disponible.

## Casos de uso

- Desarrollo local en Mac de 32 GB: el modelo permite ejecutar un MoE de 35B en un M1/M2/M3/M4 con 32 GB de memoria unificada, algo imposible con la conversion estandar de 4 bits, gracias a los 17,39 GiB cableados y la tabla PLE en SSD.
- Asistencia de codigo en el editor: con Top-1 del 96,32% en Python y 95,82% en SQL frente al modelo sin cuantizar, es adecuado para autocompletado y generacion de consultas en entornos de desarrollo sobre Apple Silicon.
- Automatizacion de tool calling: el 96,66% de Top-1 en tools_json lo hace apropiado para agentes que invocan funciones y APIs con salida JSON estructurada.
- Procesamiento de documentos largos: el dominio long_context_qsa (27.076 posiciones evaluadas) muestra un Top-1 del 89,57%, util para resumen y extraccion sobre contextos extensos.
- Razonamiento matematico asistido: el 90,80% de Top-1 en math_aime permite usarlo en tutoria o verificacion de problemas paso a paso.
- Generacion de JSON y tablas para pipelines de datos: el 94,50% de Top-1 en structured_json_table lo hace util para transformar texto en estructuras consumibles por sistemas downstream.
- Experimentacion con steering y control de comportamiento: los flags HATS permiten aplicar salvaguardas o modificaciones de estilo sin reentrenar, util para prototipado de politicas de salida.

## Benchmarks y rendimiento

Los datos publicados comparan la version v2 (GPTQ + RCO, 3.300 bpw) con la v1 (RTN, 3.100 bpw) frente al modelo sin cuantizar (True-BF16). No son benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), sino metricas de divergencia KL y perplejidad.

| Metrica | v1 RTN (3.100 bpw) | v2 GPTQ + RCO (3.300 bpw) | Delta relativo |
|---|---:|---:|---:|
| KL media True-BF16 (77 docs / 64.761 pos) | 0,078190 | 0,051463 | -34,18% |
| KL mediana / p95 / p99 | 0,0091 / 0,3152 / 0,9938 | 0,0061 / 0,2019 / 0,6493 | -33,7% / -35,9% / -34,7% |
| Top-1 agreement | 90,454% | 91,859% | +1,405 pp |
| Perplejidad (ref. 2,9936) | 3,0757 | 3,0338 | -51,0% de brecha |
| Documentos ganados | — | 77/77 (100%) | 0 regresiones |
| KL holdout (53 docs / 42.193 pos) | 0,112536 | 0,076024 | -32,44% |
| Top-1 / PPL holdout (ref. 5,1735) | 87,922% / 5,3024 | 90,340% / 5,2371 | +2,418 pp / -0,0653 |
| Documentos ganados holdout | — | 53/53 (100%) | 0 regresiones |

Desglose por dominio (Top-1 v2 frente al modelo sin cuantizar): code_python 96,32%, code_sql 95,82%, instruct_prose 87,49%, long_context_qsa 89,57%, math_aime 90,80%, prose_diverse 88,00%, structured_json_table 94,50%, tools_json 96,66%.

## Requisitos de hardware

- RAM: 17,39 GiB de memoria Metal cableada para los safetensors principales, con unos 14,6 GiB de margen para macOS, aplicaciones y cache KV en un Mac de 32 GB.
- Almacenamiento: 19,37 GiB adicionales en SSD para la tabla PLE en Int8, sin consumo de RAM de GPU.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4) con 32 GB de memoria unificada; no esta pensado para GPU NVIDIA.
- Latencia: la consulta al SSD anade entre 0,5 y 1,5 ms por token.
- Despliegue: libreria mlx / mlx-lm, con el script `run_qwen4_mac_ssd_ple.py` y flags opcionales `--hats`, `--softshield`, `--multilingual-guard` y `--loop-breaker`.
- No compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX especifico.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | RAM GPU | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-3bit-SSD-PLE (v2) | 35B (3B activos) + 20,48B PLE | 3,300 bpw GPTQ mixto, PLE Int8 en SSD | 17,39 GiB | no disponible | Apache 2.0 | Apple Silicon 32 GB |
| Qwen4-35B-A3B-MLX-3bit-SSD-PLE (v1) | 35B (3B activos) + 20,48B PLE | 3,100 bpw RTN, PLE Int8 en SSD | 16,64 GiB | no disponible | Apache 2.0 | Apple Silicon 32 GB |
| Qwen/Qwen4-35B-A3B (sin cuantizar) | 35B (3B activos) + 20,48B PLE | BF16 | no disponible (superior a 32 GB) | no disponible | Apache 2.0 | GPU de datacenter |

No se dispone de informacion sobre otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 3,300 bits: la perplejidad resultante (3,0338) sigue por encima de la del modelo sin cuantizar (2,9936), aunque la brecha se reduce a la mitad frente a v1.
- La tabla PLE reside en SSD: la latencia depende de la velocidad del NVMe y el modelo requiere el script y los binarios `ple_ngram/head_00..15.bin` en disco.
- Limitada a Apple Silicon con 32 GB de memoria unificada; no es portable a otros aceleradores ni a frameworks como vLLM o llama.cpp.
- El modelo base puede presentar sesgos y alucinaciones; la cuantizacion agresiva puede amplificarlos en dominios no evaluados. Los dominios con peor Top-1 son instruct_prose (87,49%) y prose_diverse (88,00%).
- Idiomas soportados y longitud de contexto no documentados en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento en produccion.
- El soporte HATS es opcional y depende de repositorios externos (rkcth/mlx-hats, rkcth/LLM-Hats) que pueden cambiar sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-MLX-3bit-SSD-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio HATS: https://github.com/rkcth/mlx-hats
- Pesos HATS: https://huggingface.co/rkcth/LLM-Hats
