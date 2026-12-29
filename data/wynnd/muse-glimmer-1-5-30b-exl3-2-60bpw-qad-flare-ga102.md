# WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102

## Resumen
Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102 es un paquete de inferencia cuantizado y firmado digitalmente (Ed25519) por el usuario WynnD, construido sobre el modelo denso `meta-models/Muse-Glimmer-1.5-30B` de Meta. Su objetivo es ejecutar el modelo de 30B parámetros con una ventana de contexto nativa de 1.048.576 tokens en una única GPU NVIDIA GA102 de 24 GiB (RTX 3090, RTX 3090 Ti o RTX A6000), algo imposible con los pesos originales en BF16.

La clave técnica es una cuantización EXL3 de 2,60 bits por peso (2,598 bpw) obtenida mediante QAD (Quantization-Aware Distillation) frente al profesor BF16, combinada con un borrador especulativo DFlash2 de tipo block-diffusion en INT4 (1,63 GiB) que acelera la decodificación a 115,1 tok/s en modo greedy con un solo flujo. El núcleo viene acompañado de kernels Triton específicos para SM8x, fusión GEMV para lotes pequeños y una caché KV en FP8 E4M3FN que permite almacenar hasta 1,97 millones de tokens residentes en VRAM.

Su relevancia reside en que demuestra que un modelo de 30B con contexto de un millón de tokens puede servirse íntegramente en una GPU de consumo de gama alta de la generación Ampere, sin offloading de pesos y con una degradación medida respecto al modelo original (KLD global de 0,10773 nats frente a 0,13234 del PTQ convencional).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, 52 capas: 39 con atención de ventana deslizante SWA-2048 con RoPE y 13 globales sin RoPE (NoPE); GQA con ratio 16:1 |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos; hasta 6.144 tokens en el anexo DFlash2 SWA-2048 del borrador (5 capas no causales) |
| Tipos de cuantizacion | EXL3 a 2,60 bpw (`mul1`); borrador DFlash2 en INT4; caché KV en FP8 E4M3FN; embeddings `embed_tokens` en BF16 sin pérdida en RAM del host |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (núcleo Flare runtime; ~12,6 GiB en disco, repo total 16,7 GiB) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 52 capas que alterna 39 capas con atención de ventana deslizante de 2.048 tokens y RoPE con 13 capas de atención global sin RoPE, usando Grouped-Query Attention con ratio 16:1. Sobre ese base, WynnD aplica una cuantización EXL3 de 2,60 bpw obtenida mediante QAD: destilación con conciencia de cuantización sobre un profesor BF16 con DDP en 2 GPU, seguido de una recuantización posterior de la atención. Los embeddings de entrada se mantienen en BF16 sin pérdida pero se mapean en RAM del host (2,50 GiB) para no consumir VRAM.

La innovación principal del paquete es la decodificación especulativa DFlash2: un borrador block-diffusion de 5 capas con ventana deslizante SWA-2048 no causal (el `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`, 1,63 GiB) que propone bloques de tokens verificados de forma exacta contra el modelo objetivo, con RNG Philox bit a bit reproducible. El paquete incluye además gráficas CUDA precompiladas (52), 370 kernels y 290 módulos, fusión GEMV EXL3 para lotes pequeños y un modo alternativo sin especulación (`--mtp-draft-tokens 0`) con 50,2 tok/s.

## Capacidades
- Generación de texto en inglés con razonamiento de cadena larga (el benchmark GPQA Diamond exige una media de 8.996 tokens por respuesta).
- Razonamiento matemático y de razonamiento complejo (153,9 tok/s en decodificación de tareas matemáticas).
- Generación de código (106,6 tok/s en código greedy, 113,5 tok/s a temperatura 0,7).
- Prosa técnica y análisis de documentos extensos, con contexto de hasta 1M tokens (verificado en Estonia a 133K de contexto y LAVD).
- Decodificación especulativa integrada con verificación sin pérdida (top-5 logprobs a 0,0029 de distancia del modo sin especulación).
- Concurrencia de hasta 4 peticiones simultáneas con 216,0 tok/s agregados (173,1 tok/s extremo a extremo en 4 peticiones de 384 tokens).
- Modo de "pensamiento" (etiquetas think) con métricas desglosadas de KLD para razonamiento, respuestas y herramientas.
- Compatible con tool calling y uso de herramientas (benchmark Tool-Use en el archivo de telemetría QAD).

## Casos de uso
- Atención al cliente automatizada: la ventana de 1M tokens permite cargar manuales de producto, historial de tickets e historial de conversaciones sin truncamiento; con 4 peticiones concurrentes a 216 tok/s se atiende a varios usuarios en una sola GPU.
- Análisis de repositorios y documentación extensa: el contexto de un millón de tokens permite ingerir un codebase completo o una colección de manuales y hacer preguntas sobre ellos en una sola pasada, con el recorte de prefill a bloques de 1.024 tokens.
- Generación de código en producción: el rendimiento de 106,6 tok/s en código y el soporte de tool calling permiten integrarlo en pipelines que generan parches o completan funciones con acceso a herramientas.
- Razonamiento matemático y evaluaciones de alto nivel: GPQA Diamond al 88,38% (175/198 exactas) y 153,9 tok/s en tareas matemáticas lo hacen viable para resolver problemas complejos en tiempo razonable.
- Agentes multi-paso con uso de herramientas: el uso de herramientas combinado con contexto largo permite agentes que recuerdan el estado de la tarea y consultan APIs en cada paso.
- Evaluación de documentos legales o periciales: el benchmark Estonia con 133K de contexto al 100% de acierto demuestra la capacidad de razonar sobre documentos masivos sin perder información intermedia.
- Despliegue en investigación con GPU única: cualquiera con una RTX 3090 puede reproducir el stack completo, comparar el efecto de la especulación y medir la fidelidad QAD frente al profesor en su propio dominio.
- Generación de resúmenes de larga duración: la caché KV FP8 en VRAM admite 1,97 millones de tokens residentes, lo que permite mantener varias sesiones de lectura prolongada sin recompilar el contexto.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 88,38% (175/198 exactas) | temp=1,0, top_p=0,95, seed=42+i, media 8.996 tokens, 4 truncadas a 65.536; 19 fallos |
| Estonia (133K contexto) | 30/30 (100%) | 0 distractores, 0 truncadas, media 2.328 tokens |
| LAVD | 10/10 (100%) | 0 fallos, media 12.408 tokens |
| KLD global vs profesor BF16 | 0,10773 nats | -18,6% frente al PTQ (0,13234); p99.9 4,691 frente a 7,152 (-34,4%) |
| KLD asistente | 0,01675 nats (Eq) / 0,01564 nats (Wtd) | -19,0% frente al PTQ; 95,89% Top-1; respuesta 0,01066 (98,32% Top-1); pensamiento 0,01796 (95,61% Top-1) |
| KLD tokens difíciles (H≥1,0) | 0,18552 nats global / 0,03704 asistente | -19,4% y -22,0% frente al PTQ; 87,46% Top-1 asistente |
| Por dominio (KLD asistente) | Código 0,01509 (-23,2%), Razonamiento 0,01542 (-20,8%), Herramientas 0,01974 (-13,8%) | Prosa global 0,12216 (-17,9%) |
| Velocidad C=1 greedy | 115,1 tok/s | 2,30x frente a modo sin especulación (50,2 tok/s); 153,9 tok/s en matemáticas, 106,6 en código, 84,9 en prosa técnica |
| Velocidad C=4 | 216,0 tok/s con width=8 | 10,24 tokens emitidos por ronda a 47,4 ms/ronda; 173,1 tok/s extremo a extremo |
| Aceptación especulativa | 72,6% a profundidad 1; 48,9% a profundidad 2 | 3,26 tokens emitidos por ronda a 30,3 ms/ronda |
| Arranque en frío | 14,2 s con DFlash2 | 13,6 s en modo sin especulación |

## Requisitos de hardware
- VRAM objetivo: 24 GiB de VRAM (pesos GPU 10,69 GiB con DFlash2, 10,48 GiB sin especulación) más 2,50 GiB de RAM del host para los embeddings BF16 y caché KV FP8 que llega a 1,97M tokens (2,01M en modo sin especulación).
- GPU recomendadas: GEForce RTX 3090, RTX 3090 Ti y RTX A6000 (GA102, `sm_86`). El paquete está compilado específicamente para Ampere `sm_86`; no se indica compatibilidad con Ada ni Hopper en la información disponible.
- Cabida en GPU de consumo: sí, en RTX 3090 de 24 GiB, que es el hardware de referencia verificado. En GPU con menos de 24 GiB no se ha probado según la información disponible.
- Opciones de despliegue: núcleo Flare runtime con receta `local-inference-lab/hyperflare-ampere-ada-recipes` (`muse-glimmer-1.5-30b-exl3`); modo por defecto DFlash2 y modo alternativo `--mtp-draft-tokens 0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 115,1 tok/s en C=1 greedy; 216,0 tok/s en C=4; 30,3 ms/ronda en especulación width=8; arranque de 14,2 s.
- Concurrencia máxima: 4 peticiones simultáneas con 52 gráficas CUDA precompiladas y bloques de prefill de 1.024 tokens (gráficas de 256, 512 y 1.024).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102 | 30B densos (nombre) | 1M | Safetensors EXL3 2,60 bpw + DFlash2 INT4 + KV FP8 | Apache-2.0 | Hugging Face, repo WynnD, firma Ed25519 |
| Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD (original) | 30B densos | no disponible | EXL3 2,60 bpw | no disponible | Hugging Face, repo WynnD; es la fuente de este paquete |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B densos | no disponible | Pesos originales (presumiblemente BF16) | no disponible | Hugging Face, Meta |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | borrador de 5 capas | SWA-2048 | INT4, 1,63 GiB | no disponible | Hugging Face, Meta; usado como especulador |

Otras alternativas comparables (Qwen, Llama, Mistral en rango 30B) no aparecen en la información disponible. El paquete se distingue por el respaldo de una ventana de 1M tokens, por incluir la especulación DFlash2 ya integrada y por venir firmado Ed25519. El coste de esa ventaja es su dependencia estricta de hardware GA102.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos conocidos en la información disponible; el modelo se distribuye en inglés únicamente, lo que limita su uso en castellano sin ajuste posterior.
- Riesgo de alucinación: los evaluadores midieron contextos desfavorables (alto KLD en tokens de baja confianza, con Top-1 del 87,46% en tokens difíciles), pero no se ofrecen métricas de alucinación específicas.
- Restricción de hardware: el bundle está compilado para GA102 `sm_86` (RTX 3090, RTX 3090 Ti, RTX A6000) con TP=1. Usarlo en otras arquitecturas (Ada, Hopper, AMD) requeriría recompilar kernels y no está verificado en la información disponible.
- Licencia: Apache-2.0 permitiría el uso comercial, pero se advierte de que el valor real de la licencia del modelo base y de los componentes Meta (DFlash2, base 30B) no está confirmado en la información disponible; conviene verificarlo antes de producción.
- Dependencia de 2,50 GiB de RAM del host para los embeddings BF16: en entornos con memoria del host limitada o sin memoria mapeada fijada, el rendimiento puede degradarse.
- La especulación DFlash2 añade una variación de distribución muy pequeña (top-5 logprobs a 0,0029 en la posición 3) frente al modo sin especulación; en tareas sensibles conviene validar el modo alternativo.
- Repo con 0 descargas y 1 like en el momento de la consulta; el modelo se publicó el 26 de diciembre de 2026, por lo que la comunidad y el soporte a largo plazo son incipientes.
- No se han documentado pruebas de seguridad, sesgo ni toxicidad; cualquier uso en producción debería incluir evaluaciones propias por dominio.
- El alcance del recuento de parámetros de 30B procede del nombre del identifier y no está verificado en el repo; las cifras de VRAM indicadas son las publicadas por el autor, no medidas de forma independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102
- Modelo base en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint EXL3 de origen: https://huggingface.co/WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD
- Borrador DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Recetas Hyperflare para Ampere y Ada: https://github.com/local-inference-lab/hyperflare-ampere-ada-recipes
- Archivo de telemetría QAD: https://qad.wynndrahorad.com/muse-glimmer/
- Licencia del paquete: `LICENSE` en el repositorio de Hugging Face (no se adjunta URL directa en la información disponible)
