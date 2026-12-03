# tablinum/Moon-Beam-2-8B-A1B-GGUF

## Resumen

Moon-beam 2 · 8B-A1B · GGUF es la compilación cuantizada en formato GGUF del modelo Moon-beam 2, un Mixture-of-Experts "looped" desarrollado por el equipo tablinum. El modelo totaliza 7.895.760.800 parámetros (~7,9B) con aproximadamente 1B activos por token, y se construye sobre inclusionAI/Ling-3.0-tiny. Su rasgo arquitectónico distintivo es que las capas centrales (12–19) se ejecutan dos veces por token, combinando atención MLA en 6 de las 24 capas con Kimi Delta Attention (KDA) de estado fijo en las 18 restantes.

La relevancia de esta release reside en su ventana de contexto: 3.145.728 posiciones (3M) obtenidas mediante escalado YaRN con factor 24 sobre un contexto nativo de 131.072. Es la etapa de contexto largo sobre el Checkpoint 1 del mismo autor, entrenada con ventanas de 393.216 tokens en 4× NVIDIA L40S durante 318 pasos y ~125M tokens. El autor publica pesos, código de bucle, telemetría de enrutamiento y resultados negativos de forma abierta.

El repositorio ofrece múltiples cuantizaciones (BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS y escalones Lite-Beam v2.1 de bajo bit hasta 2,07 GB), además de variantes `-LOOP` de dos pasadas que requieren un runtime específico (`mbloop-b2`) y variantes de una sola pasada compatibles con `llama.cpp` estándar. La licencia es MIT y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bucle (capas 12–19 ejecutadas dos veces); 6 capas MLA + 18 capas Kimi Delta Attention (KDA) |
| Parametros totales | 7.895.760.800 (~7,9B) |
| Parametros activos | ~1B por token (8B-A1B) |
| Longitud de contexto | 3.145.728 tokens (YaRN factor 24 sobre 131.072 nativos) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS, Lite-Beam v2.1 (hasta 2,07 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Moon-beam 2 es un transformer Mixture-of-Experts con una innovación estructural: el tramo central de la red (capas 12–19) se ejecuta dos veces por token, lo que el autor denomina modelo "looped". La atención es híbrida: solo 6 de las 24 capas emplean MLA con caché creciente, mientras que las 18 restantes usan Kimi Delta Attention (KDA) con estado de tamaño fijo. Esta proporción es la que hace plausible un contexto de 3M en un modelo de 8B, ya que la mayor parte de la memoria de contexto no crece linealmente. El modelo base es inclusionAI/Ling-3.0-tiny y continúa el linaje Moon-Beam-8B-A1B.

El entrenamiento se desarrolló en tres etapas publicadas. La Research Preview aplicó un retrofit de bucle con LoRA (0,29% de los parámetros) más un adaptador de reentrada y routers de banda, sobre 14M tokens y contexto de 131K. El Checkpoint 1 realizó entrenamiento continuado de pleno peso de los 8B parámetros con el bucle activo: 2.278 pasos y ~300M tokens a 131K. La etapa de contexto largo (esta release) partió del Checkpoint 1, aplicó YaRN ×24 (β_fast 32, β_slow 1, factor de atención 1.318) y entrenó 318 pasos con ventanas de 393.216 tokens, ~125M tokens y 20 horas en 4× L40S con paralelismo de contexto 4-way. En esta etapa se congelaron los expertos enrutados y se entrenaron el resto de pesos, los parámetros del bucle y los routers de ambas pasadas. Los datos incluyeron libros PG-19, artículos de arXiv, recuperación multi-clave sintética, sesiones multi-turno largas con hechos a recordar y un 20% de replay de contexto corto.

## Capacidades

- Generación de texto conversacional y continuaciones de documentos largos.
- Razonamiento con modo "thinking" (las evaluaciones se ejecutan con thinking on y 32K de salida).
- Procesamiento de contextos extremadamente largos: hasta 3.145.728 posiciones por archivo.
- Recuperación de información en documentos largos (con limitaciones, ver más abajo).
- Razonamiento multi-paso sobre sesiones conversacionales extensas cuando se sirve con terrabeam.
- Capacidad matemática (evaluada sobre FineMath) y trazas de razonamiento (OpenR1).
- Capacidad de código limitada (ver benchmarks: el rendimiento en código empeora con la etapa de contexto largo).
- Multilingüe residual (de/fr/es/zh) pese a declarar solo inglés; el modelo no fue entrenado específicamente en esos idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de visión o audio: no disponible.

## Casos de uso

- Análisis de libros y documentos extensos: el modelo puede ingerir hasta 3M tokens en una sola pasada, lo que permite procesar novelas completas, tesis o expedientes sin troceado. Es adecuado por su ventana nativa y su mezcla de atención KDA de estado fijo, que evita el crecimiento cuadrático de la caché en la mayoría de capas.
- Sesiones conversacionales de larga duración con memoria: sirviéndolo a través de terrabeam, cuyo "session ledger" indexa cada turno y reinyecta los pasajes relevantes en el último turno del usuario, se puede construir un asistente que recuerde hechos de miles de turnos anteriores.
- Investigación académica sobre arquitecturas looped y MoE: el autor publica código de bucle, routers y resultados negativos, lo que lo convierte en una base para experimentar con reutilización de capas y atención híbrida.
- Procesamiento de corpus de arXiv: dado su entrenamiento con artículos científicos y su ventana de 3M, es adecuado para resumir o extraer relaciones entre papers completos en una sola inferencia.
- Evaluación de recuperación en contexto largo (BABILong y similares): el modelo y sus variantes sirven como banco de pruebas para medir hasta dónde llega la recuperación real frente a la ventana nominal.
- Despliegue en hardware de consumo: las cuantizaciones Lite-Beam v2.1 (desde 2,07 GB) y Q4_K_M permiten ejecutar el modelo en GPU consumer y en CPU mediante `llama.cpp`, útil para prototipado local de aplicaciones de contexto largo.
- Fine-tuning o destilación sobre dominio: al ser MIT y con pesos abiertos, se puede adaptar a dominios verticales (legal, médico, técnico) sin restricciones de licencia comercial.

## Benchmarks y rendimiento

El autor publica NLL de desarrollo (menor es mejor) a través de la etapa de contexto largo, comparando inicio (Checkpoint 1 con YaRN ×24 sin entrenamiento) y fin (este checkpoint), con bucle activado y desactivado:

| Conjunto de dev | Inicio (on / off) | Fin (on / off) |
|---|---|---|
| Chat (smoltalk test) | 0,734 / 0,735 | 0,681 / 0,683 |
| Web general (FineWeb-Edu) | 2,333 / 2,337 | 2,289 / 2,293 |
| Matemáticas (FineMath) | 1,395 / 1,398 | 1,336 / 1,339 |
| Trazas de razonamiento (OpenR1) | 0,425 / 0,425 | 0,341 / 0,342 |
| Chat humano (no_robots, no entrenamiento) | 1,949 / 1,949 | 1,895 / 1,897 |
| Multilingüe de/fr/es/zh (no entrenamiento) | 2,954 / 2,953 | 2,892 / 2,889 |
| Código (MBPP, no entrenamiento) | 1,307 / 1,291 | 1,333 / 1,302 |

El propio autor señala que el entrenamiento recuperó el coste del cambio de RoPE en todos los conjuntos excepto en código, que empeoró (+0,026 nats con bucle activado; con bucle desactivado es 0,031 mejor que con bucle activado). La diferencia bucle on/off en el resto de conjuntos está entre 0,001 y 0,003 nats.

Resultados de benchmarks estándar (MMLU, HumanEval, GSM8K): no disponible en la información proporcionada. El autor indica que las evaluaciones finales a través de terrabeam están en curso y que las tablas de recall y razonamiento multi-hecho se degradan más allá de 128K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia por tamaño de archivo: Lite-Beam v2.1 desde 2,07 GB, Q4_K_M e IQ4_XS en el rango intermedio, Q6_K y Q8_0 mayores, BF16 en el extremo superior. El repo completo ocupa 90,1 GB.
- GPU recomendadas: el entrenamiento se realizó en 4× NVIDIA L40S; para inferencia no se especifican GPU concretas.
- GPU consumer: sí es viable con las cuantizaciones de bajo bit (Lite-Beam v2.1 y Q4_K_M), aunque el autor no publica cifras de velocidad ni memoria en consumer.
- Opciones de despliegue: `llama.cpp` estándar para los archivos sin `-LOOP` (modo de una sola pasada, bucle desactivado); para los archivos `-LOOP` se requiere el runtime `mbloop-b2` (binarios para Linux x64 con CUDA 12.8 o CPU, Linux arm64 y macOS arm64, o compilar la rama `moonbeam-loop`). El escalado YaRN ×24 está almacenado en los metadatos GGUF y se aplica automáticamente en ambos casos. El autor menciona también el paquete terrabeam (rama `feat/long-memory`) para el servicio con memoria de contexto largo.
- Latencia y throughput: el autor indica explícitamente que la memoria y velocidad en contexto largo en GPU consumer "se medirán y reportarán aquí, no se estimarán"; no hay cifras publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-beam 2 · 8B-A1B | ~7,9B totales / ~1B activos (MoE looped) | 3.145.728 | MIT | GGUF y safetensors en HF |
| Moon-Beam-8B-A1B (predecesor) | 8B totales / ~1B activos | no disponible | no disponible | HF |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | HF |
| Checkpoint 1 de Moon-beam 2 | ~7,9B totales / ~1B activos | 131.072 | MIT | GGUF en HF |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría (MoE de ~8B con contexto largo) en la información proporcionada, por lo que la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El modelo lee 3M tokens pero, según el propio autor, "todavía no los usa bien": el recall y el razonamiento multi-hecho se degradan más allá de 128K. Los resultados finales se miden sirviéndolo con terrabeam, no en crudo.
- El rendimiento en código empeora con la etapa de contexto largo (+0,026 nats con bucle activado); el bucle además perjudica al código frente al modo sin bucle.
- Idioma declarado únicamente inglés; el multilingüe (de/fr/es/zh) es residual y no fue objetivo de entrenamiento.
- Las variantes `-LOOP` requieren un runtime no estándar (`mbloop-b2`), lo que limita la portabilidad frente a `llama.cpp` estándar.
- Riesgo de alucinación: no cuantificado en la información disponible, pero relevante en tareas de recuperación de hechos en contexto largo, donde el modelo puede fallar en localizar pasajes.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base (Ling-3.0-tiny) por si impone condiciones adicionales.
- Estado "release" con evaluaciones finales en curso: algunas filas de benchmark están marcadas como "running" y pueden cambiar.
- El tamaño del repo (90,1 GB) implica un coste de almacenamiento y descarga considerable si se quieren todas las cuantizaciones.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Predecesor: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Checkpoint 1 (GGUF): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Research Preview (GGUF): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Research Preview (adaptador): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Runtime de bucle `mbloop-b2`: https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
- terrabeam (servicio con memoria de contexto largo): https://github.com/chadstthomas-svg/terrabeam
