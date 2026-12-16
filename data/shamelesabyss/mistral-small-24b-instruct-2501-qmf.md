# ShamelesAbyss/Mistral-Small-24B-Instruct-2501-QMF

## Resumen

Mistral-Small-24B-Instruct-2501-QMF es una representación comprimida experimental del modelo Mistral-Small-24B-Instruct-2501 de Mistral AI, publicada por el usuario ShamelesAbyss bajo el formato propietario QMF-v1 (Quantum Morph Format). No se trata de un checkpoint estándar de Transformers, GGUF, vLLM ni llama.cpp: requiere el runtime Quantum Morph Laboratory (v0.8.0 o superior) para cargarse y ejecutarse. El objetivo declarado es reducir el peso del modelo de 43,91 GiB en BF16 a entre 6,17 y 8,92 GiB, permitiendo inferencia en GPUs de consumo como una RTX 4070 Laptop de 7,76 GiB de VRAM.

El repositorio incluye tres contenedores QMF-v1: QMR-275 (7,55 GiB, 2,75 bits por parámetro), QMR-225 (6,17 GiB, 2,25 bpp) e INT3 con transformada de Hadamard (8,92 GiB, 3,25 bpp). Todos derivan del checkpoint original de Mistral Small 24B Instruct 2501, con 23.572.403.200 parámetros, 40 capas, hidden_size de 5120, 32 cabezas de consulta y 8 cabezas KV, y ventana de contexto de 131.072 tokens en el modelo base.

Su relevancia es acotada: se trata de un artefacto de investigación con 64 descargas y 0 likes, orientado a validar la viabilidad de cuantizaciones sub-3 bits en hardware de consumo mediante un runtime propio, no a un reemplazo listo para producción de Mistral Small 24B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MistralForCausalLM), 40 capas, hidden_size 5120, intermediate_size 32768, 32 cabezas Q, 8 cabezas KV, head_dim 128, rope_theta 100000000.0, sliding_window null |
| Parámetros totales | 23.572.403.200 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base; en los ejemplos de inferencia del autor se limita a 2048 con KV cache int8 |
| Tipos de cuantización | QMR-275 (2,75 bpp), QMR-225 (2,25 bpp), INT3 con Hadamard (3,25 bpp); mezcla de tensores INT3, INT2 y F32 |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores QMF-v1 (`.qmf`); no redistribuye safetensors BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-Small-24B-Instruct-2501, un transformer decoder-only de 24B parámetros con 40 capas, 32 cabezas de atención y 8 cabezas KV (GQA), embeddings y `lm_head` no atados de 131.072 × 5.120 (1,34B parámetros, 5,7% del total). El modelo base fue entrenado por Mistral AI; no se dispone en la información proporcionada de detalles sobre volumen de tokens, composición del dataset ni si hubo RLHF o DPO.

La contribución de esta ficha es la cuantización QMF-v1 producida con Quantum Morph Laboratory v0.8.0 (PROJECT TITAN). Los tres contenedores emplean asignación mixta de precisión: QMR-275 reparte 182 tensores en INT3, 100 en INT2 y 81 en F32; el contenedor INT3 usa transformada de Hadamard como línea base convencional. Los ficheros incluyen manifiestos, metadatos de tensor, escalas, mínimos y checksums CRC-32, y superan el antiguo límite de 8 GiB del formato QMF gracias a la ampliación a 64 GiB de PROJECT TITAN. No hay innovaciones de arquitectura ni de decodificación (no se menciona decodificación especulativa ni atención lineal).

## Capacidades

- Generación de texto conversacional en modo chat, con soporte de plantilla de chat mediante `--chat` en el runtime `qml`.
- Razonamiento y generación de código: los ejemplos del autor incluyen escribir una función `is_prime` en Python y explicar búsqueda binaria.
- Capacidades multilingües heredadas del modelo base: inglés, francés, alemán, español, italiano, portugués, chino, japonés, ruso y coreano.
- Inferencia con KV cache en int8 y límite de contexto configurable (2048 en los ejemplos medidos).
- Ejecución en GPU mediante backend WGPU (Vulkan), con modos Full-Resident y Split-Resident según la VRAM disponible.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización extrema sub-3 bits: el repositorio sirve para reproducir y comparar QMR-275, QMR-225 e INT3 sobre el mismo modelo base, midiendo el impacto de cada tasa de bits en precisión y velocidad.
- Evaluación de viabilidad en GPUs de consumo: QMR-225 cabe íntegramente en 7,76 GiB de VRAM (40/40 capas en GPU), lo que permite estudiar el límite práctico de residencia completa en hardware tipo RTX 4070 Laptop.
- Prototipado de asistentes conversacionales locales en entornos de desarrollo con un solo equipo: el modo `--chat` con contexto de 2048 tokens permite probar diálogos multi-turno sin infraestructura de servidor.
- Generación de código asistida en local para experimentación: los ejemplos del autor generan funciones Python y explicaciones algorítmicas con decodificación greedy (`temperature = 0`).
- Benchmarking de runtimes de inferencia: la suite `titan-suite-v1` de 12 casos y las métricas de TTFT, tokens por segundo y bucles de repetición sirven como referencia para comparar backends WGPU.
- Estudio de compresión de vocabulario grande: el modelo tiene embeddings y `lm_head` no atados de 131.072 × 5.120, y el autor documenta su impacto en el punto de equilibrio de VRAM por debajo de 2,25 bpp.
- Validación de formatos de contenedor: los checksums CRC-32 y la herramienta `qml inspect-qmf` permiten verificar integridad de artefactos en pipelines de investigación.

## Benchmarks y rendimiento

Evaluación medida por el autor en `titan-suite-v1` (12 casos, Windows 11, Intel Core i9-14900HX, 32 GB RAM, NVIDIA GeForce RTX 4070 Laptop GPU de 7,76 GiB, Vulkan, decodificación greedy con temperature 0,0, KV int8, contexto 2048, max_tokens 256):

| Artefacto | BPP | Tamaño | Residencia GPU/CPU | VRAM de pesos | Error Frob. rel. medio | Puntuación | Bucles | Decode (tok/s) | TTFT (ms) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `mistral-small-24b-int3.qmf` | 3,251 | 8,92 GiB | Split 28/40 (201/80) | 5,97 GiB | 0,1809 | 10/12 (83,3%) | 0 | 0,39 | 107.772,3 |
| `mistral-small-24b-qmr275.qmf` | 2,750 | 7,55 GiB | Split 34/40 (241/40) | 5,95 GiB | 0,2376 | 9/12 (75,0%) | 0 | 0,73 (1,86x) | 56.144,9 |
| `mistral-small-24b-qmr225.qmf` | 2,250 | 6,17 GiB | Full 40/40 (281/0) | 5,92 GiB | 0,3263 | 3/12 (25,0%) | 1 | 6,80 | 6.169,4 |

Conclusiones declaradas por el autor: QMR-275 reduce el contenedor en 1,37 GiB frente a INT3, aumenta la residencia en GPU de 28/40 a 34/40 capas y ofrece 1,86x más velocidad de decodificación y 1,92x mejor TTFT, con 9/12 de acierto y 0 bucles de repetición. QMR-225 logra residencia completa 40/40 a 6,80 tok/s, pero cae a 3/12 de acierto. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 5,92 GiB (QMR-225), 5,95 GiB (QMR-275) y 5,97 GiB (INT3), medidos en la evaluación del autor.
- VRAM total recomendada: 7,76 GiB permiten QMR-225 en modo Full-Resident y QMR-275 en Split-Resident 34/40; con 10-12 GiB o más, QMR-275 (7,55 GiB) cabe al 100% en GPU.
- GPU probada: NVIDIA GeForce RTX 4070 Laptop GPU (7,76 GiB, Vulkan). No se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo de 8 GB con los modos Split-Resident; no se documenta comportamiento en GPUs de 6 GB o menos.
- Despliegue: exclusivamente mediante Quantum Morph Laboratory (`qml` v0.8.0+) con backend `gpu` (WGPU Full-Resident o Split-Resident). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers estándar.
- Rendimiento medido en RTX 4070 Laptop: 0,39 tok/s (INT3), 0,73 tok/s (QMR-275) y 6,80 tok/s (QMR-225); TTFT de 107.772 ms, 56.145 ms y 6.169 ms respectivamente. Las cifras son muy bajas en términos absolutos, incluso para hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-24B-Instruct-2501-QMF (QMR-275) | 23,57B (2,75 bpp) | 131.072 en base; 2048 en ejemplos | QMF-v1 / `qml` v0.8.0+ | Apache-2.0 | Hugging Face, 64 descargas |
| Mistral-Small-24B-Instruct-2501 (original BF16) | 23,57B (16 bpp) | 131.072 | Safetensors / Transformers, vLLM, llama.cpp | Apache-2.0 | Hugging Face, oficial de Mistral AI |
| Cuantizaciones GGUF de Mistral Small 24B (p. ej. Q4_K_M) | 23,57B (~4-5 bpp) | 131.072 | GGUF / llama.cpp, Ollama | Apache-2.0 (heredada) | Amplia disponibilidad comunitaria |
| Contenedor INT3 QMF (línea base del mismo repo) | 23,57B (3,25 bpp) | 131.072 en base; 2048 en ejemplos | QMF-v1 / `qml` v0.8.0+ | Apache-2.0 | Incluido en el mismo repo |

No se dispone de comparativas de rendimiento frente a cuantizaciones GGUF o AWQ en la información proporcionada; las únicas métricas publicadas son las del propio autor dentro de `titan-suite-v1`.

## Limitaciones y advertencias

- Formato propietario y experimental: no funciona con Transformers, GGUF, vLLM, llama.cpp, Ollama ni TGI; requiere compilar o instalar `qml` v0.8.0+ desde el repositorio GitHub del autor.
- Repositorio con muy baja adopción (64 descargas, 0 likes) y creado en diciembre de 2026; no hay validación independiente de los resultados.
- El runtime es de un único autor y no se documenta soporte, hoja de ruta ni auditoría de seguridad.
- Precisión degradada: QMR-225 solo acierta 3/12 casos en la suite del autor; QMR-275 acierta 9/12 frente a 10/12 de INT3.
- Rendimiento muy bajo en hardware de consumo: 0,39 a 6,80 tok/s y TTFT de hasta 107 segundos en la RTX 4070 Laptop probada.
- La ventana de contexto efectiva en los ejemplos se limita a 2048 tokens con KV cache int8, muy por debajo de los 131.072 del modelo base.
- No se documentan capacidades de tool calling, agentes ni visión; no debe asumirse que el modelo las herede en este formato.
- Riesgo de alucinación y sesgos: no hay evaluación de sesgos ni de tasas de alucinación en la información disponible; la cuantización agresiva puede amplificar errores.
- Licencia Apache-2.0 heredada del modelo base, pero el uso comercial del formato QMF-v1 depende de la licencia del runtime `qml`, que no se detalla en la información proporcionada.
- No se redistribuyen los pesos BF16 originales; la trazabilidad depende de la revisión fijada `8f4e4ef338fcc155464a42e15580e27a3bc91dd9` del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/Mistral-Small-24B-Instruct-2501-QMF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Runtime Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
