# tablinum/Moon-Beam-2-8B-A1B-GGUF-Research

## Resumen

Moon-Beam 2 · 8B-A1B · GGUF (Research Preview) es la versión cuantizada en GGUF del checkpoint de investigación Moon-Beam-2-8B-A1B-Research, publicado por el usuario tablinum en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) con 7.893.392.800 parámetros totales y aproximadamente 1B de parámetros activos por token, orientado a generación de texto y razonamiento. El interés del proyecto es experimental: investiga si ejecutar las capas 12 a 19 una segunda vez, reutilizando los mismos pesos, mejora el razonamiento sin aumentar el número de parámetros.

La model card lo presenta como una "Research Preview" con contexto declarado de 131K tokens y cuantización MXFP4, distribuida como GGUF para ejecutarse en llama.cpp estándar en una sola pasada. El modelo base completo y el código del bucle experimental se publican por separado. La relevancia actual reside en el estudio del "loop" de capas como técnica de escalado en inferencia: según los datos del autor, la segunda pasada produce paridad estadística con la ejecución de una sola pasada en los 11 conjuntos de matemáticas, ciencia y HLE evaluados, lo que sugiere que el bucle no aporta ganancia significativa en esta etapa.

La ficha se basa exclusivamente en la información de la model card y de la ficha de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; el checkpoint de investigación admite un segundo paso opcional sobre las capas 12–19 con routers dedicados de segunda pasada |
| Parámetros totales | 7.893.392.800 (≈8B) |
| Parámetros activos | ≈1B por token (A1B) |
| Longitud de contexto | 131K tokens (Research Preview GGUF) |
| Tipos de cuantización | MXFP4 (etiqueta `mxfp4`), GGUF; el repo ocupa 46,9 GB |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Moon-Beam 2 es un transformer de mezcla de expertos con 8B parámetros totales y aproximadamente 1B activos por token. La innovación central del checkpoint de investigación es el "loop": las capas 12 a 19 se ejecutan una segunda vez reutilizando los mismos pesos, con routers específicos para la segunda pasada, para comprobar si la profundidad efectiva adicional mejora el razonamiento. La model card indica que el adaptador de la ronda 2 se entrenó sobre 14M tokens y que el checkpoint completo posterior ("Preview Checkpoint 1") se sirvió en BF16 sobre SGLang para las evaluaciones; el GGUF de este repositorio se ejecuta en una sola pasada en llama.cpp estándar.

Los detalles sobre el número total de tokens de preentrenamiento, la composición del dataset y el uso de RLHF o DPO no se especifican en la información disponible. Sí se menciona una etapa de entrenamiento de contexto largo (384K / 3M) posterior a las mediciones de referencia de la etapa 1, y que la versión "Current Moon-Beam 2 release" tiene contexto de 3M tokens, distinta de esta Research Preview de 131K. La model card incluye verificaciones de equivalencia numérica del bucle (64/64 tokens greedy idénticos a la referencia en PyTorch) y comparaciones pareadas con McNemar exacto.

## Capacidades

- Generación de texto y razonamiento matemático y científico: los benchmarks incluyen GSM8K, MATH-500, AIME, HMMT, GPQA Diamond, IMO-AnswerBench y Humanity's Last Exam.
- Modo de razonamiento ("thinking") activable; las evaluaciones se realizaron con thinking on y 32K tokens máximos.
- Razonamiento multi-paso y matemáticas de competición (AIME, HMMT, IMO-AnswerBench).
- Capacidad conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`) y uso con llama.cpp.
- Soporte de tool calling: la model card menciona prompts de tool-use entre las verificaciones del bucle, aunque no se detalla el formato.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Evaluación de investigación sobre "looping" de capas: el modelo sirve para reproducir el experimento de segunda pasada sobre las capas 12–19 y comprobar la paridad estadística con la ejecución de una sola pasada en tareas de matemáticas y ciencia.
- Razonamiento matemático de competición: adecuado para generar soluciones en problemas tipo AIME o HMMT, con resultados documentados de 60,00%–77,08% en AIME según el año (avg@8).
- Razonamiento científico de nivel avanzado: útil para preguntas de GPQA Diamond, donde el checkpoint alcanza 61,99% (loop off).
- Despliegue local en llama.cpp: al distribuirse como GGUF MXFP4 con 46,9 GB de repo, permite probar un MoE de 8B en hardware de una sola máquina sin infraestructura de servicio compleja.
- Experimentos de contexto largo: con 131K tokens declarados, sirve para probar tareas de recuperación y razonamiento multi-documento, aunque los resultados BABILong de la etapa 1 son moderados (30,5%–31,9% global).
- Referencia comparativa en investigación de MoE: útil como línea base frente a modelos como Ling-3.0-tiny o Moon-Beam 1 en suites de razonamiento.
- Generación de texto conversacional en inglés para prototipos y demos, dada la licencia MIT y la disponibilidad del GGUF.

## Benchmarks y rendimiento

Los datos corresponden al "Preview Checkpoint 1" (modelo completo, BF16 en SGLang), no directamente al GGUF de este repositorio; la model card remite a las mediciones de la ronda 2 para los GGUF.

| Benchmark | Ling-3.0-tiny | Moon-Beam 1 | Preview Ckpt 1 (loop off) | Preview Ckpt 1 (loop on) |
|---|---:|---:|---:|---:|
| GSM8K (n=1.319) | 94,92% | 95,53% | 95,45% | 95,38% |
| GSM8K-Platinum (n=1.209) | 97,77% | 98,10% | 97,77% | 97,77% |
| MATH-500 (n=500) | 84,40% | 86,00% | 87,20% | 87,40% |
| GPQA Diamond (198 × 4, avg@4) | 50,51% | 54,17% | 61,99% | 60,86% |
| AIME 2026 (30 × 8, avg@8) | 51,67% | 60,83% | 65,83% | 64,17% |
| AIME 2025 (30 × 8, avg@8) | 53,33% | 55,00% | 60,00% | 60,00% |
| AIME 2024 (30 × 8, avg@8) | 65,00% | 72,08% | 77,08% | 75,42% |
| HMMT Feb 2026 (33 × 8, avg@8) | 28,03% | 31,82% | 35,23% | 34,09% |
| HMMT Feb 2025 (30 × 8, avg@8) | 42,92% | 52,92% | 42,50% | 43,75% |
| IMO-AnswerBench (n=400) | 15,25% | 18,75% | 31,50% | 32,00% |
| Humanity's Last Exam (text-only, n=2.158, judged) | 4,08% (88) | 5,89% (127) | 7,46% (161) | 6,81% (147) |

Resultados adicionales de la etapa 1 en BABILong (qa1–qa5, thinking off, n=2.000): Ling-3.0-tiny 34,7% global, Moon-Beam 1 34,8%, Preview Checkpoint 1 loop off 30,5% y loop on 31,9%. La model card señala que el bucle produce paridad estadística con la ejecución de una sola pasada (HLE p = 0,39; IMO-AnswerBench p = 0,90; MATH-500 p = 1,0; GSM8K p = 1,0) y que Moon-Beam 1 conserva la ventaja en HMMT Feb 2025 (52,92%). Los resultados de AA-LCR aparecen truncados en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 46,9 GB en GGUF MXFP4; la VRAM necesaria para inferencia será del orden del tamaño de los pesos más la caché KV del contexto utilizado (no se publica una cifra exacta).
- Con contexto de 131K tokens, la caché KV puede ser un factor limitante importante; se recomienda reducir la longitud de contexto en función de la VRAM disponible.
- GPU profesionales: el autor reporta mediciones en una A2000 (ronda 2, NF4) y evaluaciones BF16 en SGLang; no se publican requisitos de VRAM por GPU.
- GPU de consumo: el tamaño del repo (46,9 GB) sugiere que no cabe en GPUs de consumo de 24 GB en una sola unidad con esta cuantización; no hay datos confirmados de despliegue en RTX 4090.
- Opciones de despliegue: llama.cpp (soporte de una sola pasada, indicado en la model card), SGLang (usado en las evaluaciones), y compatibilidad con endpoints; Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|
| Moon-Beam 2 8B-A1B (este) | 8B totales, ≈1B activos | 131K (Research Preview) | MIT | GGUF en Hugging Face | GPQA 61,99%, AIME 2026 65,83%, HLE 7,46% (loop off) |
| Moon-Beam 1 | no disponible | no disponible | no disponible | referenciado en la model card | GPQA 54,17%, AIME 2026 60,83%, HLE 5,89%; lidera HMMT Feb 2025 (52,92%) |
| Ling-3.0-tiny | no disponible | no disponible | no disponible | usado como línea base | GPQA 50,51%, AIME 2026 51,67%, HLE 4,08% |

La información disponible no permite comparar con otros modelos de la misma categoría (MoE de 8B con ≈1B activos) más allá de las líneas base citadas.

## Limitaciones y advertencias

- Es una "Research Preview": el propio autor indica que la segunda pasada no produjo ganancias de precisión estadísticamente significativas; no debe tratarse como una mejora consolidada.
- Los benchmarks reportados corresponden al modelo completo en BF16 sobre SGLang, no al GGUF de este repositorio; el rendimiento del GGUF puede diferir.
- El contexto declarado es de 131K tokens en esta versión, frente a 3M en la release actual, y los resultados BABILong de la etapa 1 son inferiores a los de Moon-Beam 1 y Ling-3.0-tiny.
- Solo soporta inglés según la etiqueta de idioma; no se documentan capacidades multilingües.
- Riesgo de alucinación inherente a los modelos generativos; en HLE el mejor resultado es 7,46%, lo que indica limitaciones claras en conocimiento de nivel experto.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Licencia MIT: permite uso comercial, pero al ser un checkpoint de investigación conviene validar el comportamiento antes de usarlo en producción.
- No se publican requisitos de VRAM, latencia ni throughput, lo que complica la planificación de despliegue.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Modelo base de investigación: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Release actual Moon-Beam 2 (GGUF): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Pesos completos y código del bucle: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Descarga directa de los GGUF de investigación: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research/tree/main
