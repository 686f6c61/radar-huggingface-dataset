# tablinum/Moon-Beam-2-8B-A1B-GGUF-Research-Preview

## Resumen

Moon-Beam 2 8B-A1B (Research Preview) es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por tablinum. Con 7.893.392.800 parámetros totales y aproximadamente 1.000 millones activos por token (de ahí la nomenclatura 8B-A1B), el modelo se presenta como un experimento de investigación en el que se entrenó un pequeño adaptador para que Moon-Beam 1 pudiera ejecutar sus capas intermedias dos veces, una técnica de "looping" de capas orientada a aumentar la profundidad efectiva sin incrementar el número de parámetros.

Esta ficha corresponde a la variante GGUF cuantizada del checkpoint de investigación (Research Preview), distribuida en 11 archivos que van desde 2,07 GB hasta 8,41 GB, todos con una ventana de contexto de 131.072 tokens. El modelo está pensado para ejecutarse en llama.cpp estándar y sirve para reproducir las mediciones del autor y explorar hasta qué punto se puede comprimir el modelo manteniendo su comportamiento.

Es relevante ahora porque el propio autor indica que la versión final (Finished Release) es la recomendada para uso real, con una ventana de 3,1 millones de tokens y un "session ledger" para recordar conversaciones largas; estos archivos de investigación existen para replicar mediciones y estudiar el límite de compresión, no como release de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capas intermedias ejecutadas dos veces (loop), tipo transformer |
| Parametros totales | 7.893.392.800 (según metadatos del Hub) |
| Parametros activos | ~1B (denominación 8B-A1B; el valor exacto no está disponible) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, MXFP4_MOE, IQ3_XXS, LB2-IQ2_M, LB2-IQ2_XXS, LB2.1-IQ2_XXS, LB2-IQ1_M, LB2.1-IQ1_S-Ultra |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (11 archivos, de 2,07 a 8,41 GB) |

## Arquitectura y entrenamiento

El modelo parte de Moon-Beam 1 y aplica un adaptador entrenado para que sus capas intermedias se ejecuten dos veces, de modo que cada capa se usa una vez pero las capas "looped" acumulan el doble de error cuando corren dos veces. Esta es la innovación técnica central del experimento: aumentar la profundidad efectiva mediante repetición de capas con un adaptador pequeño, en lugar de escalar parámetros. La arquitectura es MoE, con ~8B parámetros totales y ~1B activos.

El entrenamiento del adaptador y los detalles de dataset (número de tokens, composición, uso de RLHF/DPO) no están disponibles en la información proporcionada. Sí se documenta el proceso de cuantización: los archivos `LB2` (Lite-Beam v2) asignan más bits a las primeras y últimas capas y a las capas looped, cuyo error cuenta doble; los `LB2.1` añaden una matriz de importancia (imatrix) construida a partir de trazas de razonamiento ("thinking traces") y pasajes de biblioteca. Las comparaciones de fidelidad se hicieron frente a los pesos BF16 de investigación sobre 16 fragmentos de 2.048 tokens.

## Capacidades

- Generación de texto conversacional en inglés (`conversational`, `text-generation`).
- Razonamiento con "thinking mode" activado (el autor recomienda mantenerlo on y reservar al menos 32K tokens de salida para problemas difíciles).
- Razonamiento matemático y generación de código (el autor reporta métricas de fidelidad específicas sobre chat, código y matemáticas).
- Capacidad de recuperación tipo "EngramBench" con biblioteca abierta/cerrada (medida en la receta Lite-Beam v2 sobre Moon-Beam 1).
- No se documenta soporte de tool calling / function calling en la información disponible.
- No se documenta soporte de agentes multi-paso ni capacidades multimodales (visión, audio) en la información disponible.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Reproducción de mediciones de investigación: cargar los archivos GGUF en llama.cpp y comparar la fidelidad de cada cuantización frente a los pesos BF16 de investigación sobre chat, código y matemáticas, usando los datos de KL divergence y "same next token" publicados.
- Estudio de compresión extrema: evaluar hasta dónde se puede reducir el modelo (hasta 2,07 GB con LB2.1-IQ1_S-Ultra) manteniendo un comportamiento aceptable, útil para investigar técnicas de cuantización con imatrix y asignación no uniforme de bits.
- Despliegue en hardware muy limitado: ejecutar la variante Q4_K_M (4,96 GB) o IQ2_M (3,23 GB) en GPU de consumo o en CPU con llama.cpp para prototipos de generación de texto en inglés.
- Evaluación de razonamiento con ventana larga: aprovechar los 131.072 tokens de contexto para tareas de razonamiento extenso con thinking mode activado, respetando la recomendación de temperatura 1.0, top-p 0.95 y top-k 20.
- Comparación de recetas de cuantización: usar los archivos LB2 y LB2.1 para medir el impacto de la imatrix construida con trazas de razonamiento frente a cuantizaciones estándar del mismo tamaño.
- Base para experimentos de arquitectura MoE con capas looped: servir como punto de partida para investigar el efecto del "looping" de capas intermedias en modelos pequeños con ~1B parámetros activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a los pesos BF16 de investigación:

| Archivo | Tamano (GB) | KL div. chat/code/math | Same next token chat/code/math | KL div. WikiText | Same next token WikiText |
|---|---:|---:|---:|---:|---:|
| RP-Q8_0 | 8,41 | 0,0008 | 99,19% | 0,0018 | 98,00% |
| RP-Q6_K | 7,23 | 0,0012 | 98,98% | 0,0028 | 97,55% |
| RP-Q4_K_M | 4,96 | 0,0064 | 97,47% | 0,0158 | 94,47% |
| RP-IQ4_XS | 4,85 | 0,0060 | 97,62% | 0,0163 | 94,15% |
| RP-MXFP4_MOE | 4,38 | 0,0207 | 95,46% | 0,0487 | 90,10% |
| RP-IQ3_XXS | 3,70 | 0,0272 | 94,97% | 0,0741 | 88,20% |
| RP-LB2-IQ2_M | 3,23 | 0,0497 | 93,69% | 0,1249 | 85,17% |
| RP-LB2-IQ2_XXS | 2,84 | 0,0839 | 91,18% | 0,2073 | 80,77% |
| RP-LB2.1-IQ2_XXS | 2,84 | 0,0857 | 91,59% | 0,2074 | 80,79% |
| RP-LB2-IQ1_M | 2,37 | 0,1666 | 87,74% | 0,3724 | 73,98% |
| RP-LB2.1-IQ1_S-Ultra | 2,07 | 0,2855 | 83,57% | 0,5825 | 68,03% |

Además, el autor reporta una prueba de recuperación tipo EngramBench (24 a 50 preguntas por test, sobre Moon-Beam 1 con la receta Lite-Beam v2): con la biblioteca cerrada, Q4_K_M (4,94 GB) acierta un 8% e IQ2_M (3,23 GB) un 6%; con la biblioteca abierta, Q4_K_M alcanza un 82%, IQ2_M un 84%, IQ2_XXS un 82%, IQ1_M un 80% e IQ1_S un 44%. El propio autor advierte que estos datos deben leerse "como una dirección, no como una puntuación".

## Requisitos de hardware

- VRAM estimada: entre ~2,5 GB y ~9 GB según la cuantización elegida (de LB2.1-IQ1_S-Ultra de 2,07 GB a Q8_0 de 8,41 GB), más el overhead del contexto KV-cache; con 131.072 tokens de contexto el KV-cache puede ser significativo y no se detalla en la información disponible.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, las variantes Q4_K_M o inferiores caben en GPU de consumo tipo RTX 4090 (24 GB) con margen amplio, y las variantes más pequeñas (2-3 GB) pueden ejecutarse en GPUs de gama media.
- Cabe en GPU de consumo: sí, prácticamente todas las variantes por debajo de 8 GB caben en GPUs de 8-12 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `-ngl 99` y `-fa on`; el autor indica que los archivos funcionan en llama.cpp estándar. No se documentan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables explícitamente referenciados en la información proporcionada. El único punto de comparación directo son las variantes del propio modelo (Moon-Beam 2 Finished Release con ventana de 3,1M tokens y session ledger, y Moon-Beam 1 como base), así como las propias cuantizaciones entre sí en la tabla de fidelidad anterior. No se puede establecer una comparativa numérica fiable con alternativas de la misma categoría (MoE de ~8B con ~1B activos) sin inventar datos.

## Limitaciones y advertencias

- Es un checkpoint de investigación ("Research Preview"), no un release de producción: el autor recomienda usar la versión Finished Release para uso real.
- Solo inglés declarado; sin capacidades multilingües documentadas.
- No se documenta soporte de tool calling, function calling, agentes ni multimodalidad.
- Riesgo de bucles de repetición en razonamiento largo si se usa decodificación greedy o temperatura baja; el autor recomienda explícitamente temperatura 1.0, top-p 0.95 y top-k 20, con thinking on.
- Las cuantizaciones agresivas (IQ1, IQ2) degradan notablemente la fidelidad: LB2.1-IQ1_S-Ultra baja al 83,57% de coincidencia en chat/code/math y al 68,03% en WikiText, con KL divergence de 0,2855 y 0,5825 respectivamente.
- Los resultados de recuperación tipo EngramBench se midieron sobre Moon-Beam 1, no sobre este checkpoint, y con 24-50 preguntas por test; el autor pide leerlos como dirección, no como puntuación.
- Licencia MIT: permite uso comercial, pero no hay garantías de rendimiento ni de seguridad documentadas.
- Sesgos conocidos y riesgos de alucinación: no documentados en la información disponible.
- El tamaño total del repositorio (46,9 GB) agrupa las 11 cuantizaciones; descargar una sola variante es lo recomendado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research-Preview
- Modelo base (investigación): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Release final GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Checkpoint 1: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Archivos del repositorio: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research/tree/main
