# qwegnai/GLM-5.3-Flash-QWP-Mixed

## Resumen

GLM-5.3-Flash-QWP-Mixed es un pack de pesos cuantizados del modelo base zai-org/GLM-5.3-Flash, publicado por el usuario qwegnai para su uso exclusivo en Qwegn, un motor de inferencia nativo en Swift y Metal 4 para Apple Silicon. El modelo original es un transformer híbrido MoE de 45 capas con 321,32 B de parámetros totales (unos 18 B activos), que combina 11 capas de MLA NoPE con 34 capas de atención lineal KDA, un router Sinkhorn-20 mHC de 4 flujos y una torre de visión de 24 bloques. El pack aplica cuantización vectorial esférica con transformada de Hadamard (SHVQ, arXiv:2611.09501) en precisión mixta, comprimiendo los 321,32 B a 100,63 GiB (2,69 bits por parámetro).

La relevancia de este pack es de ingeniería: demuestra que un modelo MoE de 321 B puede residir al 100 % en la memoria unificada de un Mac de 128 GB (Apple M5 Max) con contexto de hasta 1M de tokens, sin fallos de página en SSD ni swap del sistema operativo. El autor reporta 839,6 tok/s de prefill a 4,6K, 55,6 tok/s de decodificación especulativa exacta con NextN MTP y 291/291 en conformidad de API. Es un artefacto muy específico de plataforma: no es safetensors, GGUF ni MLX, sino un contenedor propietario QWP1 que solo carga en Qwegn v0.14.0 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 45 capas (3 densas + 42 MoE con 288 expertos, 8 enrutados + 1 compartido activos), 11 capas MLA NoPE (KV latente de 512-d + Key-Pool(4)) + 34 capas KDA de atención lineal, 4-stream Sinkhorn-20 mHC, NextN MTP (capa 45), torre de visión de 24 bloques |
| Parámetros totales | 321,32 B |
| Parámetros activos | ~18 B |
| Longitud de contexto | 202.752 tokens nativos; hasta 1M en memoria unificada (indexador disperso MLA Key-Pool(4) con k = 2048 y e-means-4096) |
| Tipos de cuantización | SHVQ2_G64 (2,25 bpw), SHVQ3_G64 (3,25 bpw), SHVQ4_G32 (4,50 bpw) y BF16 (16,00 bpw); media global de 2,69 bits por parámetro |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor propietario QWP1 (Qwegn); no compatible con safetensors, GGUF ni MLX |
| Tamaño del pack | 100,63 GiB (108.051.337.284 bytes) |
| Modelo base | zai-org/GLM-5.3-Flash (commit 46a050bec13002ad29ee795c16e61cf4fa3c4a9c) |
| Motor de inferencia | Qwegn v0.52.0+ recomendado (v0.14.0+ mínimo), Swift + Metal 4 para Apple Silicon |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que alterna dos mecanismos de atención: 11 capas de MLA NoPE con representación latente de KV de 512 dimensiones y un Key-Pool de 4 entradas que actúa como indexador disperso (k = 2048), y 34 capas de KDA (atención lineal) que reducen el coste cuadrático en secuencias largas. El bloque MoE tiene 288 expertos por capa, de los que se enrutan 8 más 1 compartido, con un router Sinkhorn-20 mHC de 4 flujos. La capa 45 implementa NextN MTP (multi-token prediction), que el motor aprovecha para decodificación especulativa exacta. El modelo incluye además una torre de visión de 24 bloques, lo que indica capacidades multimodales de entrada de imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; esos datos corresponden al modelo base y no aparecen en la información proporcionada. La innovación técnica destacable del pack es la cuantización SHVQ: cada grupo de pesos se rota mediante una transformada de Walsh-Hadamard ortonormal y se cuantiza vectorialmente en coordenadas esféricas de 4 dimensiones con codebooks e-means de capacidad equilibrada. La asignación de precisión es asimétrica: los expertos enrutados usan SHVQ2_G64 en gate_proj y up_proj (64,66 % de los parámetros, 2,25 bpw) y SHVQ3_G64 en down_proj (32,33 %, 3,25 bpw), mientras que las capas densas, MLA, KDA, expertos compartidos, MTP y lm_head usan SHVQ4_G32 (2,58 %, 4,50 bpw), y embeddings, torre de visión, routers y normas se mantienen en BF16 (0,43 %, 16,00 bpw). El pack reporta además staging de codebooks en SRAM de threadgroup (ShvqTgLut<2|3>) y decodificación KDA fusionada.

## Capacidades

- Generación de texto conversacional en pipeline text-generation.
- Razonamiento y matemáticas: el autor reporta 8/10 en Core-10 y 2/2 en AIME 2025.
- Generación de código: 78/100 en Code-100, con 44/50 (88 %) en HumanEval y 34/50 (68 %) en MBPP.
- Capacidades agénticas: 70/88 (79,5 %) en la suite agentic de llmprobe.
- Contexto largo: recuperación de 3 agujas (3/3) hasta 259K tokens y residencia completa a 1M.
- Visión: el modelo base incluye torre de visión de 24 bloques; no se detallan las tareas concretas soportadas.
- Decodificación especulativa exacta mediante NextN MTP-1 (1,98 tokens por paso).
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Inferencia local de un MoE de 321 B en un Mac de 128 GB: el pack permite cargar los 288/288 expertos por capa en memoria unificada con 103,01 GiB de RAM a 1M de contexto, sin accesos a SSD ni swap, lo que habilita ejecutar el modelo íntegro en un portátil o estación Apple Silicon sin servidor GPU.
- Procesado de documentos extensos y recuperación de información: con 202.752 tokens nativos y 3/3 de recall en la prueba de agujas a 259K, es adecuado para analizar contratos, informes o bases de código completas en una sola pasada.
- Asistentes de código en local: los 78/100 en Code-100 y 88 % en HumanEval lo sitúan como opción para autocompletado y generación de funciones en entornos con requisitos de privacidad, siempre que se use el motor Qwegn.
- Razonamiento matemático y análisis técnico: el 2/2 en AIME 2025 y el 8/10 en Core-10 permiten usarlo para resolución de problemas y verificación de cálculos en flujos de trabajo internos.
- Agentes multi-paso: el 79,5 % en la suite agentic y la decodificación especulativa de 55,6 tok/s facilitan bucles de planificación y ejecución con latencia interactiva.
- Servicio de inferencia con caché de prefijo: el motor reporta 9 ms de TTFT en caché caliente (1.348,6× de aceleración), útil para aplicaciones con system prompts largos y muchas peticiones repetidas.
- Evaluación e investigación de cuantización: el pack sirve como referencia reproducible para estudiar el impacto de SHVQ en precisión y throughput frente a HQ4+HQ3 (25,1 % menos de tamaño).

## Benchmarks y rendimiento

Los datos provienen de la model card del pack y se midieron en un Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU Apple10 NAX de 40 núcleos, 585 GB/s) con Qwegn v0.52.0+, `paired_perf --strict`, `llmprobe --full` y `--kv-mode q4 --temperature 0`.

| Métrica | Resultado |
|---|---|
| Prefill GPU a 4,6K / 18K / 65,7K | 839,6 / 824,8 / 796 tok/s |
| TTFT en frío / caché de prefijo caliente | 291 ms / 9 ms (1.348,6×, 9.655/9.655 en caché) |
| Decodificación CLI serial (d=0) | 41,68 tok/s (43,47 tok/s a 1M corto, 100 % SHA-256 exacto) |
| Decodificación especulativa NextN MTP-1 | 55,6 tok/s predecible (1,98 tok/paso); 49,2 tok/s en serve forzado a 192; 50,10 tok/s CLI a 18K; B=4 64,1 / B=8 78,0 tok/s decodeSum |
| Estabilidad térmica 21 minutos | +5,7 % sostenido (49,2 → 52,0 tok/s) |
| 3-needle a 15,9K / 63,3K / 259K | 799,1 / 37,62 · 739,5 / 36,84 · 660,6 / 36,81 tok/s (3/3 agujas a 259K) |
| Residencia UMA a 1M (3.696 B/token q4 MLA KV) | 100 % residente (100,47 GiB planificados / 103,01 GiB RAM, 0 fallos SSD) |
| Conformidad de API / capacidad / agentic | 291/291 (100 %) · 36/37 (97,3 %) · 70/88 (79,5 %) |
| Fidelidad del motor y QA Law 28 | 99,23 % (36 ítems, firstDivergence: null) · 9/9 PASS |
| Code-100 / Core-10 | 78/100 (44/50 HumanEval, 34/50 MBPP) · 8/10 (2/2 AIME 2025) |

## Requisitos de hardware

- VRAM/RAM estimada: 100,63 GiB de pack; 99,39 GiB de RAM base y 103,01 GiB con contexto de 1M en modo q4. El autor indica que cabe en 128 GB de memoria unificada con 0 fallos de SSD.
- GPU recomendadas: Apple M5 Max con 128 GB de memoria unificada (plataforma de referencia de las mediciones). No hay datos para GPUs NVIDIA o AMD.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos; el pack está diseñado para Apple Silicon de 128 GB.
- Opciones de despliegue: exclusivamente Qwegn v0.52.0+ (mínimo v0.14.0+), motor Swift + Metal 4. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: prefill de 839,6 tok/s a 4,6K, decodificación de 41,68 tok/s en serial y 55,6 tok/s con especulación exacta; TTFT de 291 ms en frío y 9 ms con caché caliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-QWP-Mixed (este pack) | 321,32 B totales / ~18 B activos | 202.752 nativos, 1M en UMA | QWP1 (solo Qwegn) | MIT | Hugging Face, 62 descargas |
| zai-org/GLM-5.3-Flash (base) | 321,32 B totales / ~18 B activos | 202.752 nativos | No disponible | No disponible | Hugging Face |
| Alternativas de precisión del mismo pack (HQ4_G32 + HQ3_G64) | 321,32 B | Igual | QWP1 | MIT | 134,37 GiB frente a 100,63 GiB |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El pack solo carga en el motor Qwegn (v0.14.0+ mínimo); no es utilizable con safetensors, GGUF, MLX, vLLM, llama.cpp ni Ollama.
- Está optimizado para Apple Silicon con Metal 4; no hay soporte documentado para GPUs NVIDIA, AMD u otras plataformas.
- Los benchmarks reportados proceden del autor del pack y de un único dispositivo (Apple M5 Max de 128 GB); no hay validación independiente.
- La cuantización a 2,69 bits por parámetro puede degradar la precisión frente al modelo base en BF16; el pack reporta 97,3 % de capacidad y 78/100 en Code-100, pero no se ofrecen comparativas directas con el modelo sin cuantizar.
- Los idiomas soportados no están disponibles en la información; no se puede confirmar el rendimiento multilingüe.
- No se documenta soporte de tool calling ni de function calling, pese a las capacidades agénticas reportadas.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia MIT del pack aplica al artefacto de cuantización; deben verificarse las condiciones del modelo base zai-org/GLM-5.3-Flash antes de uso comercial.
- El repositorio tiene 62 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/GLM-5.3-Flash-QWP-Mixed
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Motor Qwegn: https://github.com/qwegnai/qwegn
- Paper SHVQ: arXiv:2611.09501
