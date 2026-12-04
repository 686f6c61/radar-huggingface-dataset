# sriharsha150/qwen4-vk

## Resumen

qwen4-vk es un motor de inferencia experimental escrito específicamente para GPUs AMD de la familia RDNA 4 (arquitectura gfx1201), que ejecuta el modelo Qwen4-35B-A3B sin emplear ROCm en ningún punto de la pila. Lo desarrolla el autor independiente sriharsha150 (repositorio principal en GitHub bajo el usuario harsha-gouru) y se distribuye como un repositorio de Hugging Face que no contiene pesos: únicamente aloja la documentación de arquitectura, el desglose de optimizaciones, los datos de benchmark y los gráficos del motor. El propio motor empaqueta en tiempo de ejecución los safetensors oficiales de Qwen/Qwen4-35B-A3B-FP8 y RadixArk/Qwen4-35B-A3B-Dflash2 directamente en la máquina del usuario.

El problema que aborda es la falta de una ruta de inferencia eficiente para modelos de 35B parámetros con contexto de 262.144 tokens en tarjetas de 32 GB de VRAM bajo Vulkan puro, sin dependencia de ROCm ni de bibliotecas propietarias. Para ello combina cuantización selectiva (expertos MoE en NVFP4, proyecciones densas en FP8 E4M3FN), decodificación especulativa con el modelo auxiliar DFlash2, y una serie de optimizaciones de shader específicas para las unidades de cómputo de RDNA 4.

La relevancia actual radica en que demuestra que es posible alcanzar 147,4 tok/s de decodificación en una única Radeon AI PRO R9700 de 32 GB con paridad greedy exacta (200/200) frente a la línea base, superando en un 74 % a llama.cpp Vulkan en el mismo hardware. La licencia es MIT y el modelo base subyacente es Qwen4-35B-A3B, un transformer MoE de 35B parámetros totales con aproximadamente 3B activos por token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con decodificación especulativa DFlash2; motor Vulkan 1.3 nativo |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | Aproximadamente 3B por token (MoE, 40 expertos × 256 según la model card) |
| Longitud de contexto | 262.144 tokens (KV cache FP16 sin pérdida) |
| Tipos de cuantización | NVFP4 (group_size=16, E2M1 + escalas E4M3) para expertos MoE enrutados; FP8 E4M3FN por fila para proyecciones densas y lm_head; BF16/F32 para normas, conv1d, routers, gdn_a/b, hc_inject e indexador QSA |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (empaquetado en tiempo de ejecución desde los repos oficiales) |

## Arquitectura y entrenamiento

El motor qwen4-vk no entrena ningún modelo: es un runtime de inferencia que carga los pesos de Qwen4-35B-A3B-FP8 y del modelo auxiliar DFlash2. Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos, con 40 expertos enrutados de dimensión 256. Incluye componentes poco habituales: una tabla Engram de n-gramas de nivel 1 de 20,5 GiB en FP8, un indexador QSA (atención dispersa) y proyecciones densas de gran tamaño. El modelo auxiliar DFlash2 aporta cinco capas causales tipo Qwen3 con convolución agrupada dinámica de 2 taps y GQA con ventana deslizante de 2.048 tokens, que actúan como cabezas de decodificación especulativa.

Las innovaciones del motor se centran en el empaquetado y la ejecución sobre Vulkan. Los expertos MoE se empaquetan en NVFP4 (16,88 GiB) y las proyecciones densas en FP8 por fila (2,21 GiB), reduciendo los pesos de 33,5 a 19,1 GiB. La tabla Engram y los embeddings se mantienen mapeados en memoria de CPU con MADV_RANDOM y recogida paralela OpenMP, transfiriendo solo las filas activas (menos de 16 KB por paso). Se usa una tabla de búsqueda E4M3 de 256 entradas en memoria compartida (LDS) con subgrupos Wave64 obligatorios, argmax puro en GPU con lectura de 4 bytes, barreras de cómputo separadas de las de transferencia, y un shader `moe_nvfp4_batch.comp` agrupado que compacta expertos activos. La decodificación especulativa DFlash2 con K=4 se implementa en 255,8 MiB de pesos FP8 y 10 MiB de KV FP16, con los códecs selector predecesor/sucesor mapeados en CPU.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B (generación autoregresiva con decodificación greedy y muestreo).
- Generación de código: el benchmark principal usa una tarea de código corto (`code_47`), con 147,4 tok/s de decodificación.
- Contexto largo: soporta 262.144 tokens con KV cache FP16 sin pérdida y atención dispersa QSA; recall exacto de aguja demostrado a 5,6k y 16k tokens.
- Decodificación especulativa: integra DFlash2 con K=4 y MTP K=3 como alternativas, con paridad greedy exacta 200/200 frente a la línea base K=0.
- Inferencia sin ROCm: funciona sobre Mesa RADV Vulkan 1.3 en GPUs AMD RDNA 4 (gfx1201).
- Gestión de memoria: tabla Engram y embeddings fuera de VRAM (0,00 GiB), con rollback O(1) de 8 ranuras para GDN/PLE.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de modelos de 35B en GPUs de consumo profesional AMD: permite ejecutar Qwen4-35B-A3B con contexto completo de 262.144 tokens en una única Radeon AI PRO R9700 de 32 GB, sin ROCm, usando solo Vulkan 1.3 y Mesa RADV. Adecuado para estaciones de trabajo con hardware AMD que no pueden usar la pila CUDA.
- Procesamiento de documentos largos: con 262.144 tokens de contexto sin pérdida y recall exacto de aguja verificado, el motor sirve para resumir o extraer información de contratos, informes o bases de código extensas en una sola pasada.
- Generación de código interactiva: los 147,4 tok/s de decodificación en tareas de código corto permiten autocompletado y generación en editor con latencia de 1,20 s de tiempo total de pared, adecuado para asistentes de programación locales.
- Sustitución de llama.cpp Vulkan en pipelines existentes: al ofrecer paridad greedy exacta (200/200) con menor VRAM (26,52 GiB frente a 30,97 GiB) y carga en frío 2,5 veces más rápida (2,71 s frente a 6,77 s), puede reemplazar la línea base en despliegues ya montados sobre Vulkan.
- Prototipado de decodificación especulativa: al implementar DFlash2 y MTP con rollback O(1) y verificación batched, sirve como banco de pruebas para investigar técnicas de speculative decoding sobre hardware AMD.
- Investigación en cuantización mixta: el empaquetado NVFP4 para MoE más FP8 denso con tablas LUT en LDS es un caso de estudio reproducible para quienes optimizan kernels de cuantización en RDNA 4.
- Despliegue con memoria de CPU como extensión: la tabla Engram de 20,5 GiB mapeada en CPU libera 21,5 GiB de VRAM a un coste inferior a 0,1 ms por token, útil en equipos con 62 GiB de RAM y GPU de 32 GB.

## Benchmarks y rendimiento

Datos medidos en Omarchy (Arch Linux, Mesa RADV Vulkan 1.3), AMD Radeon AI PRO R9700 de 31,86 GiB, i7-13700KF y 62 GiB de RAM, con contexto de 262.144 y temperatura 0,0, frente a llama.cpp Vulkan (commit 59b7165, Q4_K_M más mtp-Q4_K_M):

| Motor (ctx = 262.144) | VRAM | Carga en frío | Decode `code_47` (pared) | Prefill / decode 5,6k | Prefill / decode 16k |
|---|---:|---:|---:|---:|---:|
| qwen4-vk (NVFP4 MoE + FP8 denso + DFlash2 K=4) | 26,52 GiB | 2,71 s | 147,4 tok/s (1,20 s) | 1.460 / 94,5 tok/s | 1.469 / 96,4 tok/s |
| qwen4-vk (NVFP4 MoE + FP8 denso + MTP K=3) | 26,98 GiB | 5,19 s | 98,4 tok/s (1,79 s) | 1.405 / 90,8 tok/s | 1.475 / 88,7 tok/s |
| llama.cpp Vulkan (Q4_K_M + MTP K=3) | 30,97 GiB | 6,77 s | 84,7 tok/s (2,60 s) | 1.461 / 75,3 tok/s | 1.619 / 96,6 tok/s |
| llama.cpp Vulkan (Q4_K_M, sin MTP) | 29,33 GiB | 5,38 s | 85,4 tok/s (2,05 s) | 3.727 / 85,8 tok/s | 3.784 / 83,2 tok/s |

Resultados adicionales reportados: paridad greedy 200/200 sin divergencia frente a K=0, recall exacto de aguja al 100 % en contexto disperso QSA a 5,6k y 16k, y 101,7 tok/s en modo standalone B=1 (9,53 ms en GPU, 323 GB/s, 50,4 % del ancho de banda teórico de 640 GB/s GDDR6). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 26,52 GiB en régimen residente con contexto completo de 262.144 tokens y KV FP16, dejando 5,34 GiB libres en una tarjeta de 32 GB.
- GPU objetivo: AMD Radeon AI PRO R9700 de 32 GB (gfx1201, RDNA 4) con Mesa RADV Vulkan 1.3. Es el hardware sobre el que se midieron todos los benchmarks.
- Compatibilidad con GPU de consumo: no disponible; el motor está escrito para RDNA 4 y requiere subgrupos Wave64 y la ruta Vulkan descrita, por lo que no se documenta soporte en otras familias.
- Memoria de sistema: 62 GiB de RAM en el equipo de referencia, necesarios en parte por la tabla Engram de 20,5 GiB y los embeddings de 0,95 GiB mapeados en CPU.
- Almacenamiento: los pesos se empaquetan en aproximadamente 60 segundos en la máquina local a partir de los safetensors oficiales.
- Opciones de despliegue: motor propio sobre Vulkan 1.3 sin ROCm; la comparativa se establece frente a llama.cpp Vulkan con GGUF Q4_K_M. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp como backends del propio motor.
- Latencia y throughput: 147,4 tok/s de decodificación (1,20 s de pared) y 2,71 s de carga en frío con DFlash2 K=4; 98,4 tok/s con MTP K=3; prefill de aproximadamente 1.460 tok/s a 5,6k y 1.469 tok/s a 16k.

## Comparativa con modelos similares

| Motor / modelo | Parámetros | Contexto | Decode (tok/s) | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen4-vk + Qwen4-35B-A3B (DFlash2 K=4) | 35B totales, ~3B activos | 262.144 | 147,4 | 26,52 GiB | MIT | Repositorio de documentación; pesos empaquetados localmente |
| llama.cpp Vulkan + Qwen4-35B-A3B GGUF Q4_K_M (MTP K=3) | 35B totales, ~3B activos | 262.144 | 84,7 | 30,97 GiB | MIT (llama.cpp) | Público en ggml-org |
| llama.cpp Vulkan + Qwen4-35B-A3B GGUF Q4_K_M (sin MTP) | 35B totales, ~3B activos | 262.144 | 85,4 | 29,33 GiB | MIT (llama.cpp) | Público en ggml-org |

No se dispone de datos de otros motores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos: solo documentación, benchmarks y gráficos. Cualquier uso requiere descargar los safetensors oficiales de Qwen/Qwen4-35B-A3B-FP8 y RadixArk/Qwen4-35B-A3B-Dflash2 y empaquetarlos localmente.
- El motor está diseñado y medido exclusivamente para AMD RDNA 4 (gfx1201) con Mesa RADV Vulkan 1.3; no se documenta funcionamiento en otras arquitecturas ni en CUDA.
- Los benchmarks proceden de un único equipo de referencia (R9700 de 32 GB, i7-13700KF, 62 GiB de RAM); el rendimiento en configuraciones distintas no está verificado.
- La paridad greedy 200/200 y el recall de aguja se han validado en las condiciones descritas; no se documenta comportamiento con muestreo estocástico, temperaturas superiores a 0,0 ni con prompts fuera de las pruebas realizadas.
- Sesgos conocidos: no disponible. Al heredar el comportamiento del modelo base Qwen4-35B-A3B, los sesgos de este no se documentan en la información proporcionada.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de fidelidad factual del modelo base en este repositorio.
- Idiomas soportados: no disponible; la model card no detalla cobertura lingüística.
- Uso comercial: la licencia MIT del motor lo permite, pero el uso comercial del modelo base Qwen4-35B-A3B queda sujeto a la licencia de Qwen/Qwen4-35B-A3B-FP8, que no se detalla en la información proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La tabla Engram de 20,5 GiB y los embeddings de 0,95 GiB residen en RAM de CPU; equipos con menos de 62 GiB de RAM pueden no reproducir los resultados reportados.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/sriharsha150/qwen4-vk
- Repositorio del motor en GitHub: https://github.com/harsha-gouru/qwen4-vk
- Modelo base Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo auxiliar DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF de referencia para la comparativa: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
