# ShamelesAbyss/Qwen2.5-Coder-14B-Instruct-QMF

## Resumen

Qwen2.5-Coder-14B-Instruct-QMF es un bundle experimental de investigacion publicado por ShamelesAbyss que contiene representaciones cuantizadas de tipo QMF-v1 derivadas del checkpoint oficial Qwen/Qwen2.5-Coder-14B-Instruct (revision fijada `aedcc2d42b622764e023cf882b6652e646b95671`). No se redistribuyen pesos BF16 en safetensors: el repositorio incluye unicamente contenedores `.qmf`, assets del tokenizer, configuraciones y ficheros de integridad, con un total de 24,3 GB en el repositorio.

El modelo base es un transformer Qwen2 de 14.770.033.664 parametros con 48 capas, 40 cabezas de consulta y 8 cabezas KV, especializado en generacion de codigo e instrucciones. La propuesta de este bundle es explorar cuantizaciones agresivas (entre 1,75 y 3,25 bits por parametro) mediante asignacion ponderada por comportamiento (`ResonanceMapB`) y adaptadores `EchoCorrected`, con el objetivo de reducir el peso a 3-6 GiB manteniendo la calidad en tareas objetivas.

Su relevancia es limitada pero tecnica: no es un checkpoint utilizable con Transformers, GGUF, vLLM ni llama.cpp, sino que requiere el runtime propio Quantum Morph Laboratory (`qml`, v0.8.0+) escrito en Rust. Los resultados publicados por el autor en una RTX 4070 Laptop (7,76 GiB de VRAM) muestran 9-11 aciertos sobre 12 tareas objetivas segun la variante, con velocidades de decodificacion de 4-14,5 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (48 capas, 40 query heads, 8 KV heads, embeddings no atados de 152.064 x 5.120) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 1024 tokens en la configuracion de evaluacion COLOSSUS; 2048 y 4096 evaluados en PROJECT TITAN segun variante |
| Tipos de cuantizacion | int3_hadamard (3,25 bpp), int2_hadamard (2,25 bpp), QMR-200 (2,00 bpp), QMR-190 (1,90 bpp), QMR-175-v2 (1,75 bpp), QMR-200-v2 (ablacion negativa, 2,00 bpp) |
| Idiomas soportados | Ingles (segun la model card; el modelo base Qwen2.5-Coder soporta mas idiomas, pero el bundle declara solo `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores `.qmf` propietarios (no safetensors, no GGUF, no PyTorch) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de la familia Qwen2 con 14,77 mil millones de parametros, 48 capas, 40 cabezas de atencion y 8 cabezas KV (GQA), con embeddings de entrada y salida no atados. La model card no detalla el corpus de entrenamiento del modelo base ni si hubo RLHF o DPO; esos datos corresponden a la documentacion oficial de Qwen, no a este bundle.

La innovacion de este repositorio es la capa de cuantizacion QMF-v1: el autor aplica transformaciones Hadamard (`int3_hadamard`, `int2_hadamard`) y una asignacion de precision ponderada por comportamiento llamada `ResonanceMapB`, que distribuye bits entre bloques segun su sensibilidad. En la variante `qmr175-v2` (1,75 bpp) se asignan 238 bloques ternarios, 99 de int2, 1 de int3 y 241 de normas/sesgos en F32 denso. Tambien introduce adaptadores `EchoCorrected` para compensar el error de cuantizacion en capas tardias. El runtime `qml` (v0.6.5 COLOSSUS y v0.8.0 PROJECT TITAN) es el encargado de la inferencia, con backend Vulkan y cache KV en int8. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni proceso de calibracion mas alla de las referencias a `titan-suite-v1` y a los experimentos EXP-007/EXP-008.

## Capacidades

- Generacion de texto y codigo en ingles, con el conocimiento heredado de Qwen2.5-Coder-14B-Instruct.
- Razonamiento aritmetico, logico y de comprension lectora evaluado en tareas objetivas (`logic_syllogism`, `reading_comprehension_crates`, formateo, conocimiento general).
- Modo conversacional (`--chat`) con plantilla de chat del tokenizer original.
- Cache KV cuantizada en int8 y limite de contexto configurable (1024, 2048 o 4096 tokens segun la variante y el runtime).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidades multilingues: la model card declara unicamente ingles; no hay evidencia de evaluacion en otros idiomas.

## Casos de uso

- Investigacion en cuantizacion extrema: el bundle sirve como referencia reproducible para estudiar el compromiso entre bits por parametro (1,75-3,25 bpp) y calidad en tareas objetivas, con hashes SHA-256 y metricas de error de Frobenius publicadas.
- Evaluacion de runtimes alternativos: permite probar el runtime Quantum Morph Laboratory (`qml`) en escenarios de inferencia local con backend Vulkan y cache KV int8, comparando con implementaciones estandar.
- Despliegue en portatiles con GPU consumer de gama media: la variante `qmr200.qmf` (3,44 GiB) cabe en una RTX 4070 Laptop con 7,76 GiB de VRAM y deja margen para el contexto y el cache KV, con 13,85 tok/s de decodificacion.
- Pruebas de generacion de codigo en entornos aislados: con 3-6 GiB de pesos, se puede ejecutar en maquinas sin GPU dedicada de gran capacidad para asistencia basica de codigo en ingles, siempre que se acepte la perdida de calidad frente al modelo base.
- Reproduccion cientifica de ablaciones: la variante `qwen25-14b-qmr200-v2.qmf` documenta una ablacion negativa (forzar int3 en `embed_tokens` y `lm_head` sin adaptadores Echo), util para validar metodologias de cuantizacion.
- Benchmarking de hardware: las metricas de TTFT (3,5-9,1 s) y throughput (4,2-14,5 tok/s) permiten comparar el rendimiento de Vulkan frente a otros backends en GPUs consumer.
- Docencia y formacion: como ejemplo practico de cuantizacion post-entrenamiento con asignacion no uniforme de bits y verificacion de integridad mediante CRC-32 y SHA-256.

## Benchmarks y rendimiento

Resultados publicados por el autor en PROJECT TITAN (`titan-suite-v1`, 12 tareas objetivas, temperatura 0,0, KV int8, 256 tokens maximos, RTX 4070 Laptop con 7,76 GiB de VRAM, Vulkan):

| Artefacto | BPP | Contexto | VRAM de pesos | Error Frob. rel. medio | Aciertos | Bucles | Decode tok/s | TTFT (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `int3.qmf` | 3,252 | 2048 | 5,30 GiB | no disponible | 11/12 (91,7%) | 0 | 4,22 | 9.145,7 |
| `int2.qmf` | 2,252 | 2048 | 3,67 GiB | no disponible | 11/12 (91,7%) | 0 | 8,20 | 4.479,0 |
| `qmr200.qmf` | 2,000 | 4096 | 3,14 GiB | no disponible | 10/12 (83,3%) | 0 | 13,85 | 3.530,6 |
| `qwen25-14b-qmr190.qmf` | 1,900 | 2048 | 3,06 GiB | 0,3653 | 9/12 (75,0%) | 0 | 13,30 | 3.710,9 |
| `qwen25-14b-qmr175-v2.qmf` | 1,750 | 2048 | 2,85 GiB | 0,4005 | 9/12 (75,0%) | 1 | 14,49 | 3.529,7 |
| `qwen25-14b-qmr200-v2.qmf` | 2,000 | 1024 | 3,14 GiB | 0,3759 | 9/12 (75,0%) | 0 | 14,33 | 3.458,7 |

Resultados historicos COLOSSUS (EXP-007 y EXP-008, contexto 1024): `int3.qmf` obtuvo 11/14 tareas objetivas personalizadas, con una ratio de perplejidad candidato/referencia de 1,01036 y 107/125 (85,6%) de coincidencia top-1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,85 GiB (`qmr175-v2`) y 5,30 GiB (`int3.qmf`) solo para pesos; hay que anadir el cache KV int8 y overhead del runtime.
- GPU recomendadas: el autor valida en RTX 4070 Laptop (7,76 GiB, Vulkan). Por tamano, caben en GPUs consumer de 6-8 GiB o superiores (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090). No hay datos publicados para A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU consumer: si, todas las variantes caben en GPUs de 8 GiB o mas con contexto 2048; `int3.qmf` requiere margen adicional por su tamano de 5,30 GiB.
- Opciones de despliegue: exclusivamente Quantum Morph Laboratory (`qml` / `qml-desktop`, v0.8.0+), con backend `gpu-full` o Vulkan. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: TTFT de 3,5 a 9,1 s y decodificacion de 4,22 a 14,49 tok/s segun variante, medidos en RTX 4070 Laptop con Vulkan y KV int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct-QMF (este) | 14,77 B | 1024-4096 segun variante | `.qmf` propietario | Apache-2.0 | Hugging Face, runtime `qml` | Cuantizacion 1,75-3,25 bpp; requiere runtime propio |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14,77 B | 32.768 tokens (modelo base) | safetensors | Apache-2.0 | Hugging Face, Transformers, vLLM, llama.cpp | Referencia oficial sin cuantizar; ~29,5 GB en BF16 |
| Qwen2.5-Coder-14B-Instruct-GGUF (comunidades) | 14,77 B | 32.768 tokens | GGUF | Apache-2.0 | Hugging Face, llama.cpp, Ollama | Cuantizaciones Q4_K_M ~9 GB; ecosistema maduro |
| Qwen2.5-Coder-7B-Instruct | 7,62 B | 32.768 tokens | safetensors, GGUF | Apache-2.0 | Hugging Face, Transformers, vLLM | Alternativa de menor tamano con soporte estandar |

## Limitaciones y advertencias

- El bundle no es compatible con el ecosistema estandar (Transformers, GGUF, vLLM, llama.cpp, Ollama, TGI); requiere el runtime `qml` del autor, lo que limita su portabilidad y mantenimiento.
- La model card declara unicamente ingles como idioma soportado; no hay evaluacion multilingue.
- Los benchmarks publicados son internos (`titan-suite-v1`, 12 tareas) y no comparables con MMLU, HumanEval o GSM8K; no hay datos de calidad frente al modelo base sin cuantizar.
- La cuantizacion a 1,75-1,90 bpp degrada la calidad (9/12 frente a 11/12 en int3/int2) y puede introducir bucles de generacion (se observo 1 bucle en `qmr175-v2`).
- La variante `qmr200-v2` es una ablacion negativa documentada: forzar int3 en embeddings y cabeza de salida sin adaptadores Echo reduce la precision a 9/12.
- El contexto maximo evaluado es 1024-4096 tokens, muy inferior a los 32.768 del modelo base; no hay datos de comportamiento con contextos largos.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Licencia Apache-2.0 permite uso comercial, pero el runtime `qml` y los contenedores `.qmf` son desarrollos experimentales sin garantias de estabilidad ni soporte.
- El repositorio tiene 108 descargas y 1 like en el momento de la consulta; la validacion por terceros es practicamente inexistente.
- Los pesos BF16 originales no se redistribuyen; cualquier uso que requiera el checkpoint completo debe obtenerse del repositorio oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShamelesAbyss/Qwen2.5-Coder-14B-Instruct-QMF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Runtime Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
