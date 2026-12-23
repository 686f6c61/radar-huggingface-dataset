# xrath/Muse-Glimmer-1.5-30B-EXL3-3.5bpw-KoMix

## Resumen

Muse-Glimmer-1.5-30B-EXL3-3.5bpw-KoMix es una cuantización EXL3 de 3,5 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario xrath. Se trata de un modelo de imagen-texto a texto (pipeline image-text-to-text) con soporte conversacional y de 128K tokens de contexto, calibrado específicamente para coreano mediante un corpus mixto de calibración (cal_ko_mix) y escalado de salidas YAQA con Fisher bilateral. El resultado es una reducción del 50,2% en la divergencia KL en coreano respecto a una cuantización EXL3 estándar de 3,5 bpw, manteniendo el inglés sin degradación apreciable (top-1 del 100%).

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un modelo de 30B con visión y 128K de contexto en 16 GB de VRAM (11,29 GiB de pesos cargados) sin pérdida estadísticamente significativa frente a una cuantización NVFP4 QAT oficial en la evaluación KoBALT-700 (69,14% frente a 70,14%, McNemar z = -0,73). Incluye además un guard de 417 KB para suprimir intrusiones de chino simplificado y kana en salidas en coreano, y un drafter EXL3 de decodificación especulativa DFlash-2 que acelera la generación en más de 2x en un solo usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con Sliding Window Attention en 39 de 52 capas (window=2048) y 13 capas de atención completa; etiquetas think |
| Parametros totales | 30B (modelo base); 8.086.698.368 parámetros en los pesos del repositorio cuantizado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (KV Q8: ~0,86 GiB; KV FP16: ~1,63 GiB) |
| Tipos de cuantizacion | EXL3 3,5 bpw efectivo (3,4997 bpw), codebook mul1, head_bits=6, vision_bits=6, todos los tensores con K ≤ 6 |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parámetros con 52 capas, de las cuales 39 emplean Sliding Window Attention con ventana de 2048 tokens y solo 13 usan atención completa (2 cabezas KV, head_dim=128). Esta configuración híbrida permite escalar hasta 128K de contexto con un consumo de caché KV reducido (~0,86 GiB en Q8). El repositorio no documenta el número de tokens de entrenamiento ni la composición del dataset del modelo base, por lo que esos datos no están disponibles.

La innovación de esta cuantización reside en el proceso de calibración: un conjunto mixto de 320 filas x 2048 tokens (cal_ko_mix) con asignación de bits guiada por sensibilidad (sc_optimize, -ks 0,5, -22,3% de KLD predicha frente a asignación ends-first) y escalado de salidas YAQA con Fisher bilateral (--out_scales yaqa). El ajuste -hb 6 mantiene todos los tensores cuantizados con K ≤ 6 para alinearse con el kernel rápido int8_sq de Blackwell (RTX 50xx, GB10, RTX PRO 6000), que tiene un límite de K=6 y penaliza ~9% la decodificación con cabezas de 8 bits. El repositorio incluye opcionalmente un guard de 417 KB (ko_guard/) basado en Hidden-State Gated Rank-1 que suprime intrusiones de chino simplificado y kana en salidas coreanas sin latencia añadida.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Razonamiento con etiquetas think (modo de pensamiento, effort=high en las evaluaciones).
- Contexto largo de hasta 128K tokens con atención de ventana deslizante.
- Decodificación especulativa mediante el drafter EXL3 DFlash-2 (xrath/Muse-Glimmer-1.5-30B-assistant-EXL3), con aceleración de más de 2x en decodificación de un solo usuario.
- Guard opcional para evitar mezcla de chino simplificado y kana en coreano (ko_guard/), con 0 intrusiones en 56 prompts coreanos y 0% en coreano casual.
- Carga automática en TabbyAPI sin modificar el código fuente (sitecustomize.py vía PYTHONPATH).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en coreano en hardware de consumo: con 11,29 GiB de pesos cargados y ~0,86 GiB de KV Q8 a 128K, el modelo cabe en una GPU de 16 GB y mantiene un 69,14% en KoBALT-700, lo que lo hace adecuado para despliegues locales de atención al cliente en coreano sin depender de APIs externas.
- Procesamiento de documentos largos con imagen y texto: la ventana de 128K permite analizar informes, contratos o artículos con figuras incrustadas en una sola pasada, usando las 13 capas de atención completa para capturar dependencias de largo alcance.
- Generación de código y consultas técnicas en inglés: con top-1 del 100% en inglés y KL media de 0,0187 frente a BF16, el modelo es apto para asistencia de programación en inglés dentro de pipelines de CI/CD o editores integrados.
- Evaluación lingüística coreana y análisis morfológico: el modelo alcanza un 50,00% en morfología coreana (frente al 40,48% de EXL3 3,5 bpw estándar y al 45,24% de NVFP4 QAT), lo que lo hace útil para tareas de análisis gramatical, corrección y generación de texto en coreano.
- Despliegue en DGX Spark o estaciones con RTX 50xx/GB10: la alineación con K ≤ 6 evita la penalización del ~9% en decodificación de Blackwell y permite servir el modelo con TabbyAPI y el drafter DFlash-2 en un entorno de 16 GB.
- Traducción y generación bilingüe coreano-inglés: el guard opcional suprime intrusiones de chino simplificado y kana en salidas coreanas, lo que resulta útil en aplicaciones de traducción o redacción donde la mezcla de escrituras degrada la calidad percibida.
- Investigación sobre cuantización de modelos multimodales: el repositorio documenta metodología reproducible (cal_ko_mix, YAQA, sc_optimize) y métricas de KL por idioma, útil como referencia para calibrar cuantizaciones en idiomas distintos del inglés.

## Benchmarks y rendimiento

Divergencia KL frente a BF16 (meta-models/Muse-Glimmer-1.5-30B):

| Modelo | VRAM de pesos | KO mean_KL | KO med_KL | KO p95_KL | KO top1 | EN mean_KL | EN top1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| EXL3 2,5 bpw estándar | ~8,8 GiB | 0,1487 | 0,0807 | 0,5079 | 82,9% | 0,1007 | 89,2% |
| EXL3 3,0 bpw estándar | ~9,8 GiB | 0,0607 | 0,0465 | — | 87,8% | 0,0465 | 94,6% |
| EXL3 3,5 bpw estándar | ~11,6 GiB | 0,0323 | 0,0196 | — | 92,7% | 0,0198 | 100,0% |
| **Esta 3,5 bpw KoMix+YAQA (-hb 6)** | **11,29 GiB** | **0,0161 (-50,2%)** | **0,0115** | **0,0485** | **93,9%** | **0,0187** | **100,0%** |

KoBALT-700 (effort=high, T=1,0, top_p=0,95, top_k=64, max_tokens=65536):

| Modelo | Precisión (700 items) | vs BF16 | vs NVFP4 QAT | trunc / no_ans | Tokens medios | L1 / L2 / L3 | Fonética | Morfología |
|---|---:|---:|---:|:---:|---:|:---:|---:|---:|
| BF16 original (+ CJK Guard) | 505/700 = 72,14% | — | +2,00%p | 1 / 3 | 8.603 | 96,7 / 83,6 / 48,7 | 40,32% | 52,38% |
| NVFP4 QAT oficial (+ CJK Guard) | 491/700 = 70,14% | -2,00%p | — | 1 / 3 | 8.096 | 93,4 / 84,1 / 45,6 | 40,32% | 45,24% |
| **Esta 3,5 bpw KoMix+YAQA (+ CJK Guard)** | **484/700 = 69,14%** | **-3,00%p** | **-1,00%p (z=-0,73)** | **0 / 0** | **7.829** | **96,2 / 82,7 / 42,6** | **38,71%** | **50,00%** |
| EXL3 3,5 bpw estándar (sin guard) | 478/700 = 68,29% | -3,85%p | -1,85%p | 1 / — | 7.324 | — / — / 42,0 | 38,71% | 40,48% |
| EXL3 2,7 bpw KoMix+YAQA (+ CJK Guard) | 471/700 = 67,29% | -4,86%p | -2,86%p | 3 / 7 | 8.056 | 94,0 / 80,5 / 41,3 | 25,81% | 45,24% |

Auditoría de intrusiones CJK/Kana en coreano (56 prompts): 0/6 (0,0%) en coreano casual; con el guard activado, 0 intrusiones de chino simplificado o kana en los 56 prompts, y 4/56 con hanja tradicionales apropiados al dominio (medicina tradicional coreana e historia de Asia Oriental).

## Requisitos de hardware

- VRAM estimada para inferencia: ~11,29 GiB de pesos cargados; con KV Q8 a 128K (~0,86 GiB) el total ronda los 12,2 GiB; con KV FP16 (~1,63 GiB) sube a ~12,9 GiB. Añadiendo el drafter DFlash-2 EXL3 (1,35–2,06 GiB) el total queda en ~13,5–14,2 GiB.
- GPU recomendadas: RTX 50xx (Blackwell), GB10 (DGX Spark), RTX PRO 6000; también funciona en GPUs Ampere/Ada de 16 GB o más, aunque la alineación K ≤ 6 está optimizada para Blackwell.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB (por ejemplo RTX 4080/5080 de 16 GB) con KV Q8 y contexto moderado; para 128K completo conviene 24 GB o más.
- Opciones de despliegue: ExLlamaV3 (librería nativa), TabbyAPI (con carga automática vía sitecustomize.py sin modificar el código), y el drafter DFlash-2 para decodificación especulativa.
- Latencia y throughput estimados: no se publican cifras absolutas de tokens por segundo; se documenta una aceleración de más de 2x en decodificación de un solo usuario al emparejar con el drafter DFlash-2, y una penalización evitada del ~9% en decodificación Blackwell gracias a K ≤ 6.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KoBALT-700 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta EXL3 3,5 bpw KoMix+YAQA | 30B (11,29 GiB cargados) | 128K | 69,14% | Apache 2.0 | Hugging Face (94 descargas) |
| NVFP4 QAT oficial (base) | 30B | 128K | 70,14% | Apache 2.0 | Hugging Face |
| EXL3 3,5 bpw estándar | 30B (~11,6 GiB) | 128K | 68,29% | Apache 2.0 | Hugging Face |
| EXL3 2,7 bpw KoMix+YAQA | 30B | 128K | 67,29% | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye modelos de otros desarrolladores con los que contrastar. Frente a la NVFP4 QAT oficial, esta cuantización pierde 1,00 punto porcentual (sin significación estadística, z = -0,73) pero reduce los pesos cargados a 11,29 GiB, lo que permite ejecutarla en GPUs de 16 GB donde NVFP4 QAT no cabe con comodidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser una cuantización calibrada para coreano e inglés, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; como todo modelo generativo, existe riesgo en tareas de hechos y matemáticas.
- Limitaciones de contexto o idioma: el modelo está orientado a coreano e inglés; el guard de CJK/Kana solo actúa sobre salidas coreanas y no corrige mezclas de escrituras en otros idiomas. La atención de ventana deslizante (39 de 52 capas, window=2048) implica que la información más allá de 2048 tokens solo se propaga por 13 capas de atención completa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B, que no se detalla en la información proporcionada.
- Caveats para producción: la cuantización EXL3 requiere ExLlamaV3 o TabbyAPI; no es compatible con llama.cpp, vLLM ni Ollama en formato GGUF. El guard ko_guard/ es opcional y debe activarse explícitamente. La alineación K ≤ 6 está optimizada para Blackwell; en otras arquitecturas el beneficio puede ser menor. El repositorio tiene solo 94 descargas y 3 likes, por lo que la validación comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/xrath/Muse-Glimmer-1.5-30B-EXL3-3.5bpw-KoMix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/xrath/Muse-Glimmer-1.5-30B-assistant-EXL3
- Repositorio ExLlamaV3 (librería): no disponible en la información proporcionada
- TabbyAPI (servidor): no disponible en la información proporcionada
