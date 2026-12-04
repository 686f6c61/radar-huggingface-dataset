# PeterPetir/Qwen3.5-9B-Shrunk-OutQ6K-GGUF

## Resumen

Qwen3.5-9B-Shrunk-OutQ6K-GGUF es una distribucion GGUF derivada del modelo Qwen3.5-9B, publicada por el usuario PeterPetir. No es un modelo entrenado desde cero, sino una re-cuantizacion quirurgica de un merge comunitario de variantes Qwen3.5-9B (abliterated/uncensored) orientadas a generacion de codigo y escritura creativa. El autor parte de un GGUF de 4,60 GiB y aplica cuantizacion selectiva unicamente sobre el tensor de salida (LM head), dejando intactos los 426 tensores restantes y los 66 campos de metadatos.

El problema que aborda es practico: el tensor `output.weight` en BF16 ocupaba 1.940 MiB (41,3% del archivo), lo que inflaba el consumo de RAM a unos 7,2 GiB y hacia inviable la inferencia comoda en CPU. Al re-cuantizar solo esa capa a Q6_K, el archivo baja a 3,49 GiB (-24,3%) y el footprint de RAM a unos 3,7 GiB, manteniendo intactas las 32 capas de razonamiento del modelo original.

Es relevante ahora porque demuestra una tecnica de compresion selectiva reproducible (herramienta `shrink_output_head.py`) para modelos híbridos con vocabulario grande, y porque el autor publica un arnes de evaluacion en Rust que reporta una tasa de exito del 90% en un benchmark propio de 30 tareas de Python. Conviene tratar estas cifras con cautela: son autoinformadas y dependen de un verificador propio con reintentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 32 capas (DeltaNet hibrido + GQA), segun model card |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | Mezcla por tensor: IQ2_S, IQ3_S, Q4_K, F32 (426 tensores heredados) + Q6_K (LM head) |
| Idiomas soportados | en, id |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer hibrido de 32 capas que combina capas DeltaNet (atencion lineal de tipo delta) con capas de atencion GQA, segun la descripcion del autor. El tensor de salida tiene forma `[4096, 248320]`, lo que indica una dimension oculta de 4096 y un vocabulario de 248.320 tokens. Este vocabulario inusualmente grande es precisamente lo que hace que la LM head domine el tamano del archivo.

No hay informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF/DPO) en la informacion proporcionada. Lo que si se documenta es el proceso de merge comunitario: el autor parte de `Qwen3.5-9B-The-Defiant-Fable-Uncnr-Heretic-NEO-MAX-IQ2_M`, un modelo abliterated/uncensored construido a partir de seis modelos base de nightmedia y DavidAU. La innovacion tecnica de esta release es la cuantizacion selectiva: re-cuantizar solo `output.weight` a Q6_K mediante `ggml_quantize_chunk` de `libggml-base.so` y copiar bit a bit los 426 tensores restantes, evitando la doble cuantizacion. El autor acompania un arnes de inferencia en Rust (`harness-rs`, binario de 2,0 MB) con verificador AST y watchdog de sistema operativo.

## Capacidades

- Generacion de texto conversacional y de escritura creativa (los modelos base incluyen variantes orientadas a escritura estilo Bradbury, Orwell y F451).
- Generacion de codigo en Python, Rust y JavaScript, con ejecucion estandarizada en el arnes del autor.
- Razonamiento multi-paso con modo thinking, aunque el autor recomienda desactivarlo (`enable_thinking: false`) para evitar bucles en la etiqueta think.
- Soporte de API compatible con OpenAI a traves de `llama-server`, vLLM u Ollama.
- Capacidad de agente de codigo: inspeccion de repositorio, entrevista de dominio y generacion autonoma de arneses (plugin `harness-builder` v0.2.0).
- Multilingue limitado a ingles e indonesio segun los metadatos; no se declara soporte de castellano.
- Sin capacidades de vision ni audio declaradas.

## Casos de uso

- Asistencia de codigo en local sin GPU: con 3,49 GiB y ~3,7 GiB de RAM, el modelo se ejecuta en CPU en portatiles convencionales mediante llama.cpp, lo que permite entornos de desarrollo sin acelerador.
- Generacion y depuracion de scripts Python con verificacion automatica: el arnes en Rust ejecuta el codigo generado contra tests y reintenta hasta cinco veces, adecuado para pipelines de generacion con validacion.
- Prototipado de agentes de codigo: el plugin `harness-builder` guia a un agente en la inspeccion de un codebase y la generacion de un arnes de evaluacion propio, util para equipos que quieren montar su propio bucle de evaluacion.
- Escritura creativa y ficcion sin filtros: las variantes base incluyen merges orientados a escritura (Bradbury, Orwell) y abliterated, adecuados para experimentacion literaria o generacion de narrativa sin rechazos.
- Sustitucion de modelos de mayor tamano en hardware restringido: el autor compara con un Qwen3.8-27B en IQ2_M de 10,87 GiB y reporta entre 16 y 29 veces mas velocidad de inferencia con este modelo, lo que lo hace viable donde el 27B no lo es.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye el script `shrink_output_head.py`, util para reproducir la compresion selectiva sobre otros GGUF con vocabulario grande.
- Despliegue de servicio conversacional ligero en CPU: con `llama-server` en modo compatible OpenAI, puede servir como backend de chat en una maquina modesta.

## Benchmarks y rendimiento

Los datos proceden del benchmark propio del autor (30 tareas de Python: 10 iniciales y 20 no vistas). Son cifras autoinformadas y dependen del verificador y de la estrategia de reintentos del arnes, por lo que no son comparables directamente con benchmarks academicos estandar.

| Configuracion | Tasa de exito | Velocidad | Tamano |
|---|---:|---:|---:|
| Baseline 9B plano (`enable_thinking: true`) | 0,0% (0/2, bloqueado en etiqueta think) | 10-13 min/tarea | 4,60 GiB |
| Shrunk 9B + Smart Engine (10 tareas) | 70,0% (7/10) | 1,5-3 min/tarea | 3,49 GiB |
| Shrunk 9B + verificador etapas 1-2 (10 tareas) | 100,0% (10/10) | 1,23-1,69 t/s | 3,49 GiB |
| Shrunk 9B + Extra Engine v2 (20 tareas no vistas) | 65,0% (13/20) | 0,90-2,04 t/s | 3,49 GiB |
| Shrunk 9B + Extra Engine v3 / Rust Harness (30 tareas) | 90,0% (27/30) | 1,25-2,35 t/s | 3,49 GiB |

Comparativa directa declarada por el autor frente a Qwen3.8-27B en IQ2_M:

| Metrica | Qwen3.8-27B (IQ2_M) | Este modelo + Extra Engine v3 |
|---|---|---|
| Tamano de archivo | 10,87 GiB | 3,49 GiB (3,1x menor) |
| Velocidad | 0,081 t/s | 1,25-2,35 t/s (16x-29x) |
| Precisión en codigo | 73,5-88,2% (claim upstream) | 90,0% (27/30) |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las tres tareas no resueltas fueron `py_18_csv_parse_line`, `py_21_spiral_matrix` y `py_24_bipartite_check`.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 3,7 GiB de footprint segun el autor (frente a ~7,2 GiB del GGUF original de 4,60 GiB).
- Cabe holgadamente en GPU de consumo: cualquier GPU con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070) puede cargar el modelo completo en VRAM; tambien en Apple Silicon con memoria unificada.
- Inferencia en CPU viable: el autor lo orienta explicitamente a `cpu-inference`; el ejemplo usa `-t 4` hilos.
- GPU de datacenter (A100, H100) innecesarias para este tamano; solo tendrian sentido para servir muchas instancias en paralelo.
- Opciones de despliegue: `llama-server` (recomendado, con `--jinja` y `--no-reasoning-preserve`), llama.cpp CLI, Ollama, y endpoints compatibles OpenAI como vLLM (aunque vLLM no consume GGUF de forma nativa sin conversion).
- Throughput declarado: 1,25-2,35 t/s en la configuracion de CPU del autor; con GPU el rendimiento seria sustancialmente mayor, pero no se aportan cifras.
- Parametros de muestreo recomendados para codigo: `temperature=0.15`, `top_p=0.9`, `repeat_penalty=1.05`, `presence_penalty=0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---:|---:|---|---|
| Qwen3.5-9B-Shrunk-OutQ6K (este) | ~8,95B | no disponible | 3,49 GiB | Apache-2.0 | GGUF mixto IQ2/IQ3/Q4 + Q6_K en LM head |
| Qwen3.8-27B (IQ2_M) | ~27B (no confirmado) | no disponible | 10,87 GiB | no disponible | Referencia del autor; mas preciso en teoria pero 16-29x mas lento en su hardware |
| GGUF original de origen (4,60 GiB) | ~8,95B | no disponible | 4,60 GiB | Apache-2.0 | Mismo modelo sin la compresion de la LM head |
| Qwen3.5-9B base (upstream) | ~8,95B | no disponible | no disponible | no disponible | Modelo original sin merges uncensored; no evaluado aqui |

La comparativa con modelos de la misma categoria fuera del ecosistema Qwen3.5 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: los merges base han eliminado mecanismos de rechazo, por lo que puede generar contenido inapropiado sin filtros. No apto para exposicion directa a usuarios finales sin moderacion externa.
- Las cifras de benchmark (90% en 30 tareas) son autoinformadas, usan un verificador propio con hasta cinco reintentos y no son comparables con HumanEval o SWE-bench.
- El modo thinking por defecto puede entrar en bucles en la etiqueta think; el autor recomienda desactivarlo explicitamente.
- Idiomas declarados solo en e indonesio; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- La cuantizacion agresiva de las capas internas (IQ2_S/IQ3_S) puede degradar el razonamiento en tareas que requieren precision numerica o de formato; tres tareas del benchmark quedaron sin resolver atribuidas al "techo de 2,5 bits".
- El modelo es un merge comunitario de seis derivados, no un modelo oficial de Qwen; la calidad y los sesgos heredan de merges no auditados.
- Licencia Apache-2.0 heredada de los metadatos del GGUF de origen; conviene verificar que todos los modelos base del merge permitan uso comercial.
- Longitud de contexto real no documentada; el ejemplo de despliegue limita a 4096 tokens, muy por debajo de lo habitual en la familia Qwen.
- El repositorio tiene solo 6 likes y 1.848 descargas, con una unica release reciente (noviembre de 2026); no hay validacion independiente de las afirmaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PeterPetir/Qwen3.5-9B-Shrunk-OutQ6K-GGUF
- Repositorio del laboratorio y arnes: https://github.com/peterpetir123/qwen3.5-local-lab
- Script de compresion selectiva: https://github.com/peterpetir123/qwen3.5-local-lab/blob/main/tools/shrink_output_head.py
- Benchmark de 30 tareas: https://github.com/peterpetir123/qwen3.5-local-lab/blob/main/benchmark/tasks_30.json
- Portfolio del autor: https://peterpetir123.github.io
- Modelo base 1: https://huggingface.co/nightmedia/Qwen3.5-9B-TNG-PKD-Qwopus-Coder
- Modelo base 2: https://huggingface.co/nightmedia/Qwen3.5-9B-TNG-PKD-Qwopus-Coder-Fable-Polaris-Writer-V4-ANDR2B
- Modelo base 3: https://huggingface.co/nightmedia/Qwen3.5-9B-TNG-PKD-Qwopus-Writer-Bradbury-F451-Orwell-1984
- Modelo base 4: https://huggingface.co/DavidAU/Qwen3.5-9B-Pro-Writer-1984-Orwell-Uncensored-Heretic
- Modelo base 5: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Bradbury-F451-Pro-Writer-Uncensored-Heretic
- Modelo base 6: https://huggingface.co/DavidAU/Qwen3.5-9B-Polar-Rev1-Uncensored-Heretic
