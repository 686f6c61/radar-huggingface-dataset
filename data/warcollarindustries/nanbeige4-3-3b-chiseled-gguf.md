# WarCollarIndustries/Nanbeige4.3-3B-Chiseled-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-GGUF es una cuantización en formato GGUF del modelo Nanbeige4.3-3B, publicada por WarCollarIndustries bajo licencia Apache 2.0. El modelo base, desarrollado por Nanbeige, emplea una arquitectura Looped Transformer que pasa los estados ocultos por las mismas 22 capas físicas dos veces, logrando una profundidad efectiva de 44 capas sin duplicar el número de parámetros. Con 4.169.800.704 parámetros totales (aproximadamente 4,17B), el modelo base obtuvo una puntuación de 15 en el Artificial Analysis Intelligence Index, liderando los modelos open-weight de menos de 20B parámetros en el momento de su evaluación.

La variante Chiseled se centra en la eficiencia computacional: reduce el consumo de tokens asociado a razonamiento excesivo, bucles repetitivos y prosa innecesaria. Según los datos del autor, esto se traduce en un 33,4% menos de tokens por respuesta correcta y un aumento del 2,63% en precisión sobre 2.691 elementos de evaluación, con un 51,5% menos de fallos por límite de tokens. El repositorio ofrece múltiples cuantizaciones (desde Q3_K_M de 2,20 GB hasta F16 de 7,77 GB) con matriz de importancia (imatrix) de 512 chunks, orientadas a despliegue local en GPUs de consumo mediante llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas físicas, 44 capas efectivas), GQA con 8 KV heads |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536+ tokens (según memoria disponible; 32.768 recomendados en 8-12 GB) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K_XL, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (con imatrix de 512 chunks) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B utiliza una arquitectura Looped Transformer: los estados ocultos se pasan recursivamente por las mismas 22 capas físicas dos veces, alcanzando una profundidad efectiva de 44 capas sin incrementar el recuento de parámetros. Emplea Grouped Query Attention (GQA) con 8 KV heads. El modelo base está orientado a razonamiento, código y matemáticas, y el autor destaca que ya se sitúa en la frontera de Pareto para su tamaño.

La variante Chiseled aplica una optimización de eficiencia sobre el modelo base: reduce los tokens que conducen a sobre-razonamiento, bucles repetitivos y prosa innecesaria. Según la model card, esto mejora la precisión global mientras consume un 33,4% menos de tokens por respuesta correcta en una evaluación de cinco suites. Los detalles específicos sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think), con separación configurable en llama-server mediante `--reasoning-format deepseek`.
- Programación y matemáticas (etiquetas del repositorio: coding, math, reasoning).
- Soporte de API compatible con OpenAI a través de llama-server.
- Despliegue local con llama.cpp, llama-cli, llama-server y Ollama.
- Decodificación especulativa opcional mediante drafts DFlash2 (Q4_K_M o Q6_K) con `--spec-type draft-dflash2`.
- Gestión de contexto largo con KV cache cuantizada (`-ctk q8_0 -ctv q8_0`) y flash attention (`-fa on`).
- No se mencionan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Asistente de razonamiento local en equipos de gama media: con cuantizaciones Q4_K_M (2,60 GB) o IQ4_XS (2,35 GB) cabe en GPUs de 4-6 GB VRAM (GTX 1650, RTX 3050 Mobile, RTX 3060 Laptop), permitiendo un asistente de razonamiento con contexto de 8.192-32.768 tokens sin depender de la nube.
- Generación de código en entornos con restricciones de privacidad: al ejecutarse íntegramente en local vía llama.cpp u Ollama, el modelo permite autocompletado y generación de código en máquinas sin conexión o con requisitos de confidencialidad, con cuantizaciones Q6_K_XL (3,47 GB) para mayor fidelidad.
- Resolución de problemas matemáticos paso a paso: el modelo está etiquetado para matemáticas y razonamiento; la variante Chiseled reduce los bucles de razonamiento repetitivo, lo que disminuye la latencia en problemas de varios pasos (según el autor, 33,4% menos tokens por respuesta correcta).
- Atención al cliente multilingüe inglés-chino: el soporte de ambos idiomas y el contexto de hasta 32.768 tokens permiten gestionar conversaciones multi-turno con historial extenso en despliegues con 8 GB o más de VRAM.
- Integración en pipelines de CI/CD para revisión de código: mediante llama-server con API compatible con OpenAI, el modelo puede invocarse desde scripts de integración continua para tareas de análisis y generación de código en inglés o chino.
- Despliegue en Apple Silicon para desarrollo: las cuantizaciones Q8_0 (4,13 GB) y Q6_K_XL (3,47 GB) están recomendadas para equipos con 8-16 GB de memoria unificada, permitiendo un asistente de razonamiento local en Mac.
- Aceleración mediante decodificación especulativa: en escenarios de baja latencia, emparejar el GGUF principal con un draft DFlash2 (Q4_K_M o Q6_K) en builds de llama.cpp con soporte `draft-dflash2` reduce el tiempo de generación.

## Benchmarks y rendimiento

La model card proporciona datos de fidelidad de cuantización medidos sobre 4.096 tokens de WikiText-103 reservados, comparando cada build con el Chiseled FP16:

| Archivo | Tamano | BPW | KLD medio vs FP16 | Same Top-1 vs FP16 | RMS Δp | PPL WT-103 | Uso sugerido |
|---|---:|---:|---:|---:|---:|---:|---|
| F16 | 7,77 GB | 16,02 | 0,0000 (ref) | 100,00% | 0,00% | 24,169 | Archivado / requantización |
| Q8_0 | 4,13 GB | 8,51 | 0,0091 | 95,10 ± 0,48% | 2,11% | 24,054 | Casi sin pérdida en GPU 8GB+ |
| Q6_K_XL-imatrix | 3,47 GB | 7,15 | 0,0191 | 92,60 ± 0,58% | 3,08% | 24,322 | Alta precisión |
| Q6_K-imatrix | 3,19 GB | 6,57 | 0,0402 | 89,51 ± 0,68% | 4,17% | 24,651 | 6-bit estándar |
| Q5_K_M-imatrix | 2,85 GB | 5,86 | 0,0433 | 88,72 ± 0,70% | 5,23% | 24,432 | Equilibrado |
| Q4_K_M-imatrix | 2,60 GB | 5,36 | 0,0580 | 86,62 ± 0,75% | 5,18% | 23,964 | Compacto |
| Q4_K_S-imatrix | 2,45 GB | 5,06 | 0,0771 | 84,90 ± 0,79% | 6,24% | 24,399 | 4-bit pequeño |
| IQ4_XS-imatrix | 2,35 GB | 4,85 | 0,0853 | 84,07 ± 0,81% | 7,00% | 24,797 | Baja memoria |
| Q3_K_M-imatrix | 2,20 GB | 4,54 | 0,2180 | 75,64 ± 0,95% | 10,44% | 25,502 | Descarga mínima |

Resultados del modelo base: puntuación de 15 en el Artificial Analysis Intelligence Index, el más alto entre modelos open-weight de menos de 20B parámetros en el momento de la evaluación, con un promedio de 121.000 tokens de salida por tarea en dicho índice. El autor reporta que Chiseled mejora la precisión en 2,63 puntos porcentuales sobre 2.691 elementos, reduce los fallos por límite en un 51,5% y consume un 33,4% menos de tokens por respuesta correcta. En demos Q8_0: un ejemplo aritmético (respuesta 48,60) tardó 1,33 s frente a 1,94 s del base; un prompt de montaña generó 596 tokens en 5,92 s frente a 728 tokens en 7,19 s. No se publican resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM para inferencia según cuantización: IQ4_XS 2,35 GB, Q4_K_M 2,60 GB, Q5_K_M 2,85 GB, Q6_K_XL 3,47 GB, Q8_0 4,13 GB, F16 7,77 GB (más overhead de KV cache).
- GPU recomendadas por memoria: 4 GB VRAM (GTX 1650, RTX 3050 Mobile) con IQ4_XS o Q4_K_M y contexto 8.192-16.384; 6 GB (RTX 3060 Laptop, RTX 2060) con Q4_K_M o Q5_K_M y contexto 16.384-32.768; 8 GB (RTX 3070, RTX 4060, Mac 8 GB) con Q6_K_XL y contexto 32.768; 12 GB+ o Apple Silicon 16 GB+ con Q6_K_XL o Q8_0 y contexto 32.768-65.536+.
- Cabe en GPU de consumo: sí, desde GPUs de 4 GB VRAM con cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, builds con soporte `draft-dflash2` para decodificación especulativa.
- Flags recomendados: `-ctk q8_0 -ctv q8_0 -fa on` para KV cache cuantizada y flash attention; `--jinja --reasoning-format deepseek` para separación de etiquetas think; parámetros de muestreo sugeridos `--temp 0.6 --top-p 0.95 --top-k 20 --repeat-penalty 1.0`.
- Latencia y throughput: en demos Q8_0, 1,33 s para un cálculo aritmético y 5,92 s para 596 tokens (aproximadamente 100 tokens/s en el hardware del autor, no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled (este) | 4,17B | 32.768-65.536+ | 15 en Artificial Analysis Intelligence Index (base); +2,63 pp y -33,4% tokens vs base | Apache 2.0 | GGUF (F16 a Q3_K_M) |
| Nanbeige4.3-3B (base) | 4,17B | no disponible | 15 en Artificial Analysis Intelligence Index; 121.000 tokens de salida por tarea | Apache 2.0 | safetensors / GGUF |
| Alternativas de <20B open-weight | no disponible | no disponible | El autor afirma que el base lideraba los open-weight <20B en el momento de la evaluación | no disponible | no disponible |

No se dispone de datos concretos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente en inglés y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la variante Chiseled reduce bucles de razonamiento, pero no elimina la posibilidad de respuestas incorrectas.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; el contexto máximo práctico depende de la VRAM disponible (8.192-16.384 tokens en 4 GB, hasta 65.536+ en 12 GB+).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: las cuantizaciones Q3_K_M (75,64% de acuerdo top-1 con FP16) y Q4_K_S/IQ4_XS (84-85%) introducen degradación medible; para producción se recomienda Q6_K_XL o superior. Los benchmarks de eficiencia de Chiseled proceden del modelo FP16, no de los GGUF cuantizados. El repositorio ocupa 33,3 GB en total por incluir todos los builds. La fecha de creación del repositorio (2026-12-17) y el número reducido de descargas (1.332) y likes (5) sugieren un proyecto reciente con validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Drafts DFlash2: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled-DFlash2-GGUF
- Artículo de Artificial Analysis sobre Nanbeige4.3-3B: https://artificialanalysis.ai/articles/nanbeige4-3-3b-is-the-highest-scoring-open-weights-model-under-20b-total-parameters
