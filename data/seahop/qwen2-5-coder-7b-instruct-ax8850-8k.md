# Seahop/Qwen2.5-Coder-7B-Instruct-AX8850-8K

## Resumen

Este repositorio contiene una compilación del modelo Qwen2.5-Coder-7B-Instruct de Alibaba para ejecutarse sobre un acelerador NPU Axera AX8850 (también conocido como AX650N), típicamente conectado por M.2 a una Raspberry Pi 5 con 8 GB de RAM. No es un modelo nuevo entrenado desde cero, sino una exportación de los pesos originales a grafos `.axmodel` en INT4 (RTN con group_size=128) más un draft model de 0.5B cuantizado en INT4 que corre en la CPU Cortex-A76 del propio Pi 5. El objetivo es habilitar decodificación especulativa sobre hardware de muy bajo consumo y coste.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de despliegue de un LLM de 7B en un SBC con acelerador NPU, algo poco habitual; por otro, sirve de referencia para quienes quieran reproducir el pipeline de compilación con Axera Pulsar2 y el runtime C++ `littlebit.axcl`. El contexto máximo soportado es de 8.191 tokens, con verificación especulativa (k=5) sobre toda la ventana.

Conviene subrayar que los ficheros `.axmodel` no son ejecutables en CPU genérica: requieren el acelerador AX8850 y el runtime AXCL 3.6.4 o superior. Para uso en CPU estándar debe recurrirse a los pesos originales de Qwen en formato GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), 28 capas en el target de 7B, 24 capas en el draft de 0.5B |
| Parametros totales | 7B (target) + 0.5B (draft) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.191 tokens |
| Tipos de cuantizacion | INT4 RTN group_size=128 (target, pesos s4, hidden bf16, head s8); INT4 NEON block_size=32 estilo Q4_0 (draft CPU) |
| Idiomas soportados | Inglés (según model card); los pesos base de Qwen2.5-Coder soportan multilingüe, pero no se declara aquí |
| Licencia | Apache-2.0 |
| Formato de pesos | `.axmodel` (grafos compilados para AX650/AX8850) + embeddings BF16 + tokenizers; draft en INT4 para CPU |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 28 capas con atención causal estándar, entrenado por Alibaba sobre un corpus de código y texto. Este repositorio no reentrena ni hace fine-tuning: parte de los pesos oficiales y los convierte mediante cuantización groupwise round-to-nearest (RTN) a INT4 con group_size=128, compilándolos con Axera Pulsar2 para el NPU AX8850. Los estados ocultos se mantienen en BF16, los pesos en s4 y la cabeza de salida en s8, con `kv_cache_len=8191`, `prefill_len=6` y grupos de forma con alias de prefijo KV (`last_kv_cache_len` de 512, 2048, 4096 y 8128).

La innovación técnica principal es el esquema de decodificación especulativa en dos niveles: un draft model de 0.5B (Qwen2.5-Coder-0.5B-Instruct exportado a INT4 NEON) corre en la CPU del Pi 5 y propone k=5 tokens por ciclo, que el target de 7B verifica en el NPU. El consumo de memoria CMM del acelerador es de 5.066 MiB sobre 7.040 MiB disponibles (1.974 MiB libres). El runtime es C++ nativo (`littlebit.axcl`), sin dependencia de Python en inferencia. No se documenta en la información disponible el volumen de tokens de entrenamiento original ni si hubo RLHF/DPO, aunque se trata de la versión Instruct oficial de Qwen.

## Capacidades

- Generación de texto y código en inglés, heredadas de Qwen2.5-Coder-7B-Instruct.
- Razonamiento sobre código: explicación, refactorización y generación de fragmentos.
- Decodificación especulativa con draft de 0.5B en CPU y verificación en NPU (k=5).
- Ventana de contexto de 8.191 tokens, validada con prueba needle-in-a-haystack a 4.525 tokens.
- Ejecución determinista tras reset (reproducibilidad exacta verificada).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en esta compilación.
- Capacidades multilingües no declaradas para esta exportación (solo inglés en la model card).

## Casos de uso

- Asistente de código en el borde: desplegar un copiloto de programación local en una Raspberry Pi 5 con AX8850 para autocompletar y explicar fragmentos sin enviar código a la nube, aprovechando los 8K de contexto para incluir varios ficheros.
- Enseñanza y prototipado de NPUs: usar el repositorio como referencia reproducible para aprender el pipeline Pulsar2 → `.axmodel` → runtime AXCL, comparando precisión INT4 frente a los pesos originales.
- Investigación en decodificación especulativa: el esquema draft 0.5B + target 7B con aceptación medida del 82,9 % sirve como banco de pruebas para estudiar el equilibrio entre velocidad y fidelidad en hardware limitado.
- Automatización de tareas de refactorización por lotes en un dispositivo de bajo consumo: procesar repositorios pequeños durante la noche en un Pi 5, con throughput de ~9,9 tok/s en decodificación agregada.
- Demos educativas de IA local: mostrar en ferias o aulas un LLM de 7B funcionando íntegramente en un SBC con acelerador M.2, sin conexión a internet.
- Validación de needle-in-a-haystack en el borde: replicar la prueba de 4.525 tokens para verificar recuperación de información en contexto largo sobre NPU.
- Integración en pipelines CI ligeros: ejecutar revisiones de código automatizadas en un runner ARM con AX8850, siempre que el throughput (~19 tok/s en prefill) sea aceptable para el volumen.

## Benchmarks y rendimiento

Datos medidos por el autor en Raspberry Pi 5 8 GB + AX8850:

| Prueba | Resultado | Notas |
|---|---:|---|
| Equivalencia especulativa vs greedy b=1 | PASS | Coincidencia exacta de 17 tokens; 2,81× de aceleración frente a 3,518 tok/s greedy |
| Decodificación agregada (5 prompts, 227 tok entrada, 454 tok salida) | 9,886 tok/s | Aceptación de draft 82,921 % (369/445), 5,101 tok visibles/ciclo |
| Prefill agregado | 18,926 tok/s | 23,47 tok/s solo en NPU target |
| Reproducibilidad tras reset | PASS | Replay determinista exacto |
| Contexto 512 tokens (78 salida) | prefill 22,704 tok/s / decode 8,037 tok/s | Aceptación 85,333 % |
| Contexto 2.048 tokens (96 salida) | prefill 15,668 tok/s / decode 6,626 tok/s | Aceptación 100,000 % |
| Needle 4.525 tokens (cap 8128) | prefill 10,390 tok/s / decode 4,195 tok/s | NEEDLE_PASS=YES, respuesta `COBALT-FALCON-9472` |

Temperaturas medidas de 46–52 °C, sin throttling (`throttled=0x0`) con alimentación directa por USB-C, y 18 MiB de CMM ociosos tras salida limpia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador NPU Axera AX8850 / AX650N obligatorio (M.2), con runtime AXCL 3.6.4 o superior.
- Host: Raspberry Pi 5 con 8 GB de RAM (probado); se requiere alimentación USB-C directa para evitar throttling.
- Memoria del acelerador: 5.066 MiB de CMM en uso sobre 7.040 MiB disponibles.
- VRAM estimada en GPU convencional: no aplica; estos ficheros no ejecutan en GPU ni CPU sin el NPU.
- GPU recomendadas: no disponible (no es el target de esta compilación).
- ¿Cabe en GPU de consumo? No: los `.axmodel` son específicos del NPU Axera. Para RTX 4090 o similares debe usarse el modelo original de Qwen en GGUF o safetensors.
- Opciones de despliegue: runtime C++ `littlebit.axcl` (compilación con `g++ -O3 -march=armv8.2-a+fp16+dotprod`); para CPU/GPU alternativas, llama.cpp, Ollama, vLLM o TGI con los pesos originales.
- Throughput medido: 9,886 tok/s en decode agregado y 18,926 tok/s en prefill; en contexto 4.525 tokens baja a 4,195 tok/s decode y 10,390 tok/s prefill.
- Latencia: no disponible de forma desagregada (solo agregados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Seahop/Qwen2.5-Coder-7B-Instruct-AX8850-8K | 7B + 0.5B draft | 8.191 | INT4 RTN + INT4 NEON | Apache-2.0 | Solo NPU AX8850 + Pi 5 |
| Qwen/Qwen2.5-Coder-7B-Instruct (original) | 7B | 32.768 | BF16, GPTQ, AWQ, GGUF | Apache-2.0 | GPU, CPU, vLLM, llama.cpp |
| Qwen/Qwen2.5-Coder-0.5B-Instruct (original) | 0.5B | 32.768 | BF16, GGUF | Apache-2.0 | CPU, GPU, móvil |

La comparación directa con otros modelos de 7B en hardware de consumo no es posible en términos de throughput porque el target es un NPU embebido; los datos de MMLU/HumanEval del original de Qwen no se reproducen aquí porque la información proporcionada no los incluye.

## Limitaciones y advertencias

- Dependencia hardware estricta: sin AX8850 / AX650N y AXCL 3.6.4+ los ficheros no se ejecutan; no hay fallback a CPU ni GPU.
- Contexto limitado a 8.191 tokens, muy por debajo de los 32.768 del Qwen2.5-Coder original.
- Solo se declara inglés; el multilingüismo de los pesos base no está validado en esta exportación.
- Cuantización INT4 RTN groupwise sin corrección de precisión documentada: puede degradar tareas de código sensibles a sintaxis exacta frente al BF16 original.
- Riesgo de alucinación inherente a un modelo de 7B, agravado por la cuantización agresiva.
- Sesgos heredados del corpus de entrenamiento de Qwen2.5-Coder, no evaluados en esta compilación.
- Licencia Apache-2.0 permite uso comercial, pero el autor no incluye binarios propietarios del SDK Axera; el usuario debe obtener el runtime AXCL por su cuenta.
- Throughput bajo (≈10 tok/s agregado, ≈4 tok/s en 8K): no apto para aplicaciones interactivas de baja latencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.
- La fecha de creación indicada (2026-12-06) es futura respecto al momento habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Seahop/Qwen2.5-Coder-7B-Instruct-AX8850-8K
- Modelo base 7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base 0.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Runtime C++: https://github.com/stevef1uk/littlebit.axcl
- Paper de Qwen2.5-Coder: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
