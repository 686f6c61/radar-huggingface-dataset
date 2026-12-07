# ShamelesAbyss/Mistral-Small-24B-Instruct-2501-QMF

## Resumen

Mistral-Small-24B-Instruct-2501-QMF es un paquete de pesos comprimidos de caracter experimental derivado del modelo `mistralai/Mistral-Small-24B-Instruct-2501` de Mistral AI, publicado por el usuario ShamelesAbyss. No se trata de un checkpoint convencional de Transformers, GGUF, vLLM ni llama.cpp, sino de un formato propio denominado QMF-v1 (Quantum Morph Format) que requiere el runtime Quantum Morph Laboratory (`qml` v0.8.0 o superior) para cargarse y ejecutarse. El repositorio incluye tres contenedores con distintas tasas de bits por parametro y un conjunto de metadatos (config, tokenizer, checksums SHA-256).

El modelo base es un transformer decoder-only de 23.572.403.200 parametros (43,91 GiB en BF16), con 40 capas, hidden size de 5120, intermediate size de 32768, 32 cabezas de consulta y 8 cabezas KV, con embeddings y `lm_head` sin atar de 131.072 x 5120. La compresion QMF busca reducir el peso a 6-9 GiB para permitir inferencia en GPUs de consumo como una RTX 4070 Laptop de 7,76 GiB de VRAM, manteniendo una calidad utilizable en tareas de razonamiento y codigo.

La relevancia actual es fundamentalmente metodologica: el autor publica mediciones de residencia en VRAM, velocidad de decodificacion y tasa de acierto en un suite propio de 12 casos (`titan-suite-v1`), mostrando el compromiso entre tasa de bits, residencia completa en GPU y degradacion de la calidad. Es un artefacto de investigacion, no un modelo listo para produccion, y su adopcion exige compilar o instalar el runtime propietario del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`MistralForCausalLM`), 40 capas |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta ventanas amplias; los ejemplos de ejecucion usan `--context-limit 2048`) |
| Tipos de cuantizacion | QMR-275 (2,749998 BPP), QMR-225 (2,249997 BPP), INT3 (`int3_hadamard`, 3,250546 BPP) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko |
| Licencia | apache-2.0 |
| Formato de pesos | QMF-v1 (contenedores `.qmf`), no safetensors ni GGUF |

Datos adicionales de geometria: hidden_size 5120, intermediate_size 32768, 32 cabezas de consulta, 8 cabezas KV, head_dim 128, `rope_theta` 100000000.0, `sliding_window` nulo, embeddings sin atar de 131.072 x 5.120. Revision fijada del checkpoint base: `8f4e4ef338fcc155464a42e15580e27a3bc91dd9`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Mistral-Small-24B-Instruct-2501 original: un transformer decoder-only denso con 40 capas, atencion con 32 cabezas de consulta y 8 cabezas KV (GQA), RoPE con theta de 1e8 y sin ventana deslizante. El repositorio no redistribuye los pesos BF16 originales ni incluye informacion sobre el dataset de entrenamiento del modelo base; toda la innovacion descrita se refiere al proceso de compresion, no al entrenamiento del modelo.

La contribucion tecnica es el formato QMF-v1 y su asignacion de precision por tensor: QMR-275 reparte 182 tensores en INT3, 100 en INT2 y 81 en F32, mientras que QMR-225 fuerza una tasa global por debajo de 2,25 BPP para lograr residencia completa en GPU. El runtime Quantum Morph Laboratory (PROJECT TITAN v0.8.0) implementa backend WGPU con modos Full-Resident y Split-Resident, cache KV en int8 y validacion CRC-32 por blob y por fichero completo. No se documentan etapas de RLHF o DPO adicionales sobre el modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Mistral-Small-24B-Instruct-2501.
- Generacion de codigo y explicaciones tecnicas (los ejemplos de la model card incluyen funciones Python y analisis de complejidad).
- Soporte multilingue en diez idiomas declarados: ingles, frances, aleman, espanol, italiano, portugues, chino, japones, ruso y coreano.
- Ejecucion en GPU de consumo mediante backend WGPU con residencia parcial o total de capas.
- Cache KV cuantizado en int8 para reducir el consumo de VRAM durante la generacion.
- Decodificacion determinista (greedy, temperatura 0) validada en el suite de evaluacion del autor.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion sobre compresion extrema de pesos: el paquete permite reproducir los experimentos del autor comparando QMR-275, QMR-225 e INT3 sobre el mismo modelo base, con checksums SHA-256 para verificar la integridad de cada contenedor.
- Inferencia local en GPU de 8 GB: con QMR-275 en modo Split-Resident 34/40 se puede ejecutar un modelo de 24B en una RTX 4070 Laptop, util para prototipado offline sin depender de la nube.
- Evaluacion de la "cliff" de 2 bits en modelos de 24B: QMR-225 permite medir empiricamente la degradacion de razonamiento por debajo de 2,5 BPP, con datos de referencia (3/12 frente a 9/12 en el suite del autor).
- Generacion de codigo asistida en entornos con VRAM limitada: los ejemplos de la model card muestran peticiones de funciones Python y explicaciones de algoritmos, adecuadas para tareas cortas con contexto de 2048 tokens.
- Analisis multilingue ligero: al heredar los diez idiomas del modelo base, sirve para traduccion o resumen en entornos de investigacion donde no se requiere maxima fidelidad.
- Docencia y formacion en tecnicas de cuantizacion: el repositorio documenta BPP, residencia por capas, TTFT y velocidad de decodificacion, lo que lo convierte en material didactico sobre compromisos precision-rendimiento.
- Comparacion de metodos de cuantizacion: el baseline `int3_hadamard` incluido permite contrastar tecnicas uniformes frente a asignacion mixta de precision por tensor.

## Benchmarks y rendimiento

Mediciones del autor en `titan-suite-v1` (12 casos, decodificacion greedy, temperatura 0,0, KV int8, contexto 2048, max_tokens 256) sobre Windows 11, Intel Core i9-14900HX, 32 GB RAM y NVIDIA GeForce RTX 4070 Laptop (7,76 GiB VRAM, Vulkan):

| Artefacto | BPP | Tamano | Residencia | VRAM de pesos | Error Frob rel. medio | Aciertos | Bucles | Decode tok/s | TTFT (ms) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `int3` | 3,251 | 8,92 GiB | Split 28/40 | 5,97 GiB | 0,1809 | 10/12 (83,3%) | 0 | 0,39 | 107.772,3 |
| `qmr275` | 2,750 | 7,55 GiB | Split 34/40 | 5,95 GiB | 0,2376 | 9/12 (75,0%) | 0 | 0,73 | 56.144,9 |
| `qmr225` | 2,250 | 6,17 GiB | Full 40/40 | 5,92 GiB | 0,3263 | 3/12 (25,0%) | 1 | 6,80 | 6.169,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,92-5,97 GiB de pesos en GPU segun artefacto; el autor indica que QMR-275 (7,55 GiB) cabe 100% en GPU con 10-12 GiB o mas de VRAM.
- GPU validadas: RTX 4070 Laptop (7,76 GiB) con Vulkan, en modo Split-Resident 34/40 para QMR-275 y Full-Resident 40/40 para QMR-225.
- GPU de consumo: si, el diseno apunta explicitamente a tarjetas de 8 GB; no se documentan pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: exclusivamente Quantum Morph Laboratory (`qml` v0.8.0+) con backend `gpu` (WGPU) o el backend que corresponda; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 6,80 tok/s (QMR-225), 0,73 tok/s (QMR-275) y 0,39 tok/s (INT3) en RTX 4070 Laptop; TTFT de 6.169 ms, 56.145 ms y 107.772 ms respectivamente.
- RAM de sistema: 32 GB en el equipo de pruebas; no se especifica minimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-24B-Instruct-2501-QMF (este) | 23,57B | no disponible | QMF-v1 | Apache-2.0 | Runtime propio requerido |
| Mistral-Small-24B-Instruct-2501 (base) | 23,57B | no disponible en la informacion | safetensors BF16 | Apache-2.0 | Transformers, vLLM, llama.cpp |
| Cuantizaciones GGUF del mismo base | 23,57B | segun implementacion | GGUF (Q4, Q5, etc.) | Apache-2.0 | llama.cpp, Ollama, LM Studio |
| Cuantizaciones AWQ/GPTQ del mismo base | 23,57B | segun implementacion | safetensors cuantizado | Apache-2.0 | vLLM, TGI |

La comparativa directa con otras tecnicas de cuantizacion no esta disponible en la informacion proporcionada; el unico contraste interno es el baseline `int3_hadamard` del propio autor.

## Limitaciones y advertencias

- Formato no estandar: los ficheros `.qmf` no cargan en Transformers, vLLM, llama.cpp, Ollama ni TGI; requieren compilar o instalar Quantum Morph Laboratory v0.8.0+.
- Proyecto experimental con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente de la comunidad.
- Degradacion severa de calidad en QMR-225: 3/12 aciertos y un bucle de repeticion, descrito por el propio autor como "2-bit reasoning cliff".
- Error de reconstruccion de pesos no trivial: error de Frobenius relativo medio de 0,2376 (QMR-275) y 0,3263 (QMR-225), frente a 0,1809 del baseline INT3.
- Throughput muy bajo en hardware de consumo: 0,39-6,80 tok/s y TTFT de hasta 107 segundos con contexto de 2048.
- Ventana de contexto limitada en los ejemplos de ejecucion a 2048 tokens; no se documenta soporte de contextos mayores en el runtime.
- Riesgo de alucinacion y sesgos heredados del modelo base, no evaluados de forma especifica en este paquete.
- La licencia Apache-2.0 se aplica al artefacto, pero el uso comercial exige verificar la licencia del runtime Quantum Morph Laboratory, que es un proyecto separado del autor.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no asumir su disponibilidad.
- El repositorio no redistribuye los pesos BF16 originales, por lo que la trazabilidad depende de la revision fijada del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShamelesAbyss/Mistral-Small-24B-Instruct-2501-QMF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Runtime Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
