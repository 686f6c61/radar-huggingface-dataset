# qwegnai/Qwen3.8-Flash-Next-hq8g32-hq4g64

## Resumen

Qwen3.8-Flash-Next-hq8g32-hq4g64 es un pack de pesos cuantizados del modelo Qwen3.8-Flash-Next, publicado por el usuario qwegnai y pensado exclusivamente para ejecutarse en el motor de inferencia Qwegn, un runtime nativo de Swift y Metal 4 para Apple Silicon. No es un checkpoint en safetensors, GGUF ni MLX: emplea los contenedores propietarios QWP1 y QNGRAM v3, por lo que solo carga en Qwegn v0.14.0 o superior (se recomienda v0.49.0+).

El modelo base es un transformer híbrido MoE de 48 capas y 128,80 mil millones de parámetros, con 12 capas de Query-Aware Sparse Attention (QSA) y 36 capas Gated-DeltaNet (GDN), 512 expertos (10 enrutados más 1 compartido activos), Hyper-Connections de 4 ramas, embeddings por capa basados en n-gramas de 4 elementos (PLE), cabeza MTP-3 y torre de visión. El pack combina cuantización Hadamard mixta (HQ8_G32 en el tronco denso y HQ4_G64 en los expertos MoE enrutados) con tablas PLE VQ2_G32 de 2 bits, logrando 98,42 GiB en disco y 4,75 bits por parámetro.

Su relevancia es doble: por un lado, demuestra que un modelo de 128,80 B con contexto nativo de 262.144 tokens (verificado hasta 1.048.576) puede residir completamente en la memoria unificada de un Mac de 128 GB; por otro, documenta métricas de rendimiento muy detalladas sobre Apple M5 Max, incluyendo decodificación especulativa, caché de prefijos y evaluación de razonamiento y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 48 capas (12 QSA + 36 GDN), 512 expertos (10 enrutados + 1 compartido activos), Hyper-Connections de 4 ramas, PLE de 4-gramas, cabeza MTP-3, torre de visión |
| Parametros totales | 128,80 B en el backbone `.qwp` + 320.001.536 × 160 filas N-gram PLE |
| Parametros activos | 10 expertos enrutados + 1 compartido por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens nativos; verificado hasta 1.048.576 (1M) con QSA/LSA nativo (`model.qlsa` incluido) |
| Tipos de cuantizacion | HQ8_G32 (3,36%), HQ4_G64 (95,74%), BF16 (0,90%); media de 4,75 bits/param; PLE en VQ2_G32 (2 bits, 90 bytes/fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores propietarios QWP1 (`model.qwp`) y QNGRAM v3 (`assets/ngram.bin`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un MoE híbrido de 48 capas que alterna 12 capas de Query-Aware Sparse Attention (QSA) con 36 capas Gated-DeltaNet (GDN), una combinación que busca equilibrar atención dispersa de largo alcance con mecanismos de estado recurrente más económicos. Cada capa enruta tokens hacia 10 expertos de un total de 512, más un experto compartido siempre activo. Sobre el tronco se añaden Hyper-Connections de 4 ramas, una cabeza de predicción multi-token (MTP-3) usada para decodificación especulativa y una torre de visión que permite entrada multimodal.

El pack incorpora además Per-Layer Embeddings basados en n-gramas de 4 elementos: una tabla de 320.001.536 filas × 160 dimensiones almacenada en el contenedor QNGRAM v3 con cuantización vectorial esférica `e-means` de 2 bits (VQ2_G32, 90 bytes por fila). Esta tabla ocupa 27,13 GiB, un 46,7% menos que la variante q8g32 de 50,86 GiB, y permite que resida íntegramente en la memoria de la GPU Metal de un Mac de 128 GB. El tronco se cuantiza con una mezcla de HQ8_G32 para las partes densas y HQ4_G64 para los expertos enrutados, con un 0,90% de pesos en BF16; el autor afirma que esta mezcla reduce la divergencia KL respecto a BF16 un factor de 2,62 frente a un HQ4_G32 uniforme. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de razonamiento (etiquetas think) y modo `--no-thinking` para respuestas directas.
- Razonamiento matemático y científico: evaluaciones internas de GPQA, SuperGPQA, AIME25 y COMPSEC con resultados del 100% en el conjunto Core-10.
- Generación de código: evaluación Code-10 al 100% y Code-100 con 83/100; EvalPlus HumanEval 93,9% base y MBPP 91,5% base.
- Soporte de tool calling y function calling, validado con suites de conformidad (291/291 y 292/292) y Promptfoo (8/8).
- Capacidades agénticas y de razonamiento multi-paso: 76/88 (86,4%) en la suite agentic de llmprobe.
- Contexto largo extremo con recuperación de información tipo needle: 3/3 (100%) en longitudes de 16K a 1M tokens.
- Capacidades multimodales a través de la torre de visión del modelo base (el pack permite `--no-load-vision` para ahorrar 28,48 GiB de RAM).
- Decodificación especulativa nativa mediante MTP-3 y DFlash 2, con hasta 7,68 tokens por paso en secuencias predecibles.
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistente de razonamiento local en Mac de 128 GB: el pack completo (98,42 GiB) cabe en memoria unificada, permitiendo ejecutar un modelo de 128,80 B sin GPU dedicada y con TTFT en caliente de 7 a 11 ms gracias a la caché de prefijos.
- Análisis de documentos extensos: con contexto verificado de hasta 1M tokens y recuperación needle del 100%, es adecuado para resumir o consultar códigos legales, expedientes completos o repositorios de documentación en una sola pasada.
- Generación de código en flujos de desarrollo: los resultados en EvalPlus HumanEval (93,9%) y Code-10 (100%) lo hacen viable para autocompletado, refactorización y revisión en un entorno local con tool calling.
- Agentes autónomos de múltiples pasos: la puntuación agentic del 86,4% y la conformidad de API del 100% permiten integrarlo en bucles de planificación con llamadas a herramientas y caché de contexto reutilizable.
- Procesamiento por lotes en servidor local: con 4 flujos concurrentes y 134,5 tok/s agregados, sirve para tareas de extracción, clasificación o resumen en un único equipo Apple Silicon.
- Evaluación de modelos y reproducibilidad: las métricas detalladas del autor (conformidad, fidelidad, caché, latencia) permiten usar el pack como banco de pruebas para comparar configuraciones de cuantización y decodificación especulativa.
- Razonamiento científico y matemático asistido: los resultados en AIME25 (19/25) y SuperGPQA (22/25) lo hacen útil para tutoría o verificación de problemas en un entorno sin conexión.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Apple M5 Max (128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s), con `--kv-mode q4` y temperatura 0. Son métricas del motor Qwegn, no comparables directamente con evaluaciones estándar de servidor.

| Metrica | Resultado |
|---|---|
| Prefill 4K / 8K (pico) | 2.947,3 / 3.034,8 tok/s |
| Prefill 32K / 65K / 256K / 1M | 2.724,7 / 2.385,1 / 1.839,7 / 1.887,6 tok/s |
| TTFT en frío / con caché de prefijo | 113–155 ms / 7–11 ms (63×–99×) |
| Decodificación estándar (serial) | 53,4–81,5 tok/s |
| Decodificación especulativa DFlash 2 (CLI razonamiento) | 111,91 tok/s (+15,83%, 1,95× vs serial) |
| Decodificación especulativa predecible | 177,2 tok/s (7,68 tok/paso) |
| Decodificación novel (MTP-3 + PLE VQ2) | 95,1–113,7 tok/s |
| 4 flujos concurrentes | 134,5 tok/s agregados |
| Decodificación a 1M tokens | 63,74 tok/s (+55,3% vs QSA nativo) |
| GPQA / SuperGPQA / AIME25 / COMPSEC (Core-10) | 10/10 (100%) |
| Core-92 (`--no-thinking`) | 75/92 (82%): AIME25 19/25, SuperGPQA 22/25, GPQA 17/24+1/1, COMPSEC 16/17 |
| Hard-50 | 44/50 (88%): MMLU-Pro 28/30, OlympiadBench 6/10, LiveBench 5/5, NIST Juliet 5/5 |
| EvalPlus HumanEval | 93,9% base / 92,1%+ (154/164) |
| EvalPlus MBPP | 91,5% base / 77,8%+ (346/378) |
| IFEval (n=30) | 87,8% |
| GSM8K 5-shot (n=30) | 93,3% |
| Code-100 | 83/100 (HumanEval 48/50, MBPP 35/50) |
| Conformidad llmprobe `--full` | 291/291 (100%) y 292/292 (100%) |
| Recuperación needle 16K–1M | 3/3 (100%) en cada longitud |

## Requisitos de hardware

- VRAM o memoria unificada: 98,42 GiB para el pack completo (71,29 GiB de backbone más 27,13 GiB de tabla PLE); requiere un Mac con 128 GB de memoria unificada para mantener todo residente en la GPU Metal.
- Alternativa de streaming: con `--stream-ngrams --no-load-vision` se puede transmitir desde NVMe ahorrando 28,48 GiB de RAM, a costa de latencia adicional.
- GPU recomendadas: Apple M5 Max (Mac17,6, GPU de 40 núcleos); no hay datos publicados para otras GPU Apple ni para GPU dedicadas, ya que el motor Qwegn es exclusivo de Apple Silicon con Metal 4.
- GPU de consumo: no aplica en el sentido habitual; el pack no se ejecuta en RTX 4090, A100 ni H100 porque el runtime no soporta CUDA.
- Opciones de despliegue: únicamente el motor Qwegn (v0.14.0+, recomendado v0.49.0+) con sus modos CLI, servidor y API; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT en caliente de 7 a 11 ms, prefill pico de 3.034,8 tok/s a 8K, decodificación de 53,4 a 177,2 tok/s según modo, y 134,5 tok/s agregados con 4 flujos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-hq8g32-hq4g64 (este pack) | 128,80 B | 262.144 nativo / 1M verificado | QWP1 + QNGRAM v3 (solo Qwegn) | Apache 2.0 | 32 descargas, 0 likes |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 128,80 B | 262.144 nativo | no disponible en la información | Apache 2.0 | Hugging Face |
| Variante PLE q8g32 del mismo autor | 128,80 B | 262.144 nativo | QWP1 + QNGRAM v3 | Apache 2.0 | 122,15 GiB en disco |
| Otros modelos de ~100-130 B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es interna al ecosistema Qwegn: frente a la variante q8g32, este pack reduce el almacenamiento un 23,73 GiB y permite mantener la tabla PLE residente en GPU. No se dispone de datos de benchmarks comparables con modelos de otros formatos.

## Limitaciones y advertencias

- Compatibilidad restringida: solo carga en el motor Qwegn; no funciona con safetensors, GGUF, MLX, vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso a Apple Silicon.
- Formato propietario: los contenedores QWP1 y QNGRAM v3 no son estándar y dependen de la versión del runtime (v0.14.0+, recomendado v0.49.0+); versiones anteriores pueden no cargar el pack.
- Requisito de memoria elevado: 98,42 GiB residentes exigen un Mac de 128 GB; en equipos menores solo es viable mediante streaming desde NVMe, con penalización de latencia.
- Idiomas soportados no documentados: la model card no especifica cobertura lingüística, por lo que el rendimiento multilingüe es incierto.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de calibración más allá de las suites internas del autor; los resultados de razonamiento provienen de conjuntos pequeños (Core-10, n=30 en algunos casos) y deben interpretarse con cautela.
- Sesgos: no disponible; la model card no documenta análisis de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero el pack hereda las condiciones del modelo base Qwen3.8-Flash-Next, que conviene verificar por separado.
- Métricas autopublicadas: todos los benchmarks y cifras de rendimiento provienen del autor del pack y de su propio motor, sin verificación independiente; no son directamente comparables con evaluaciones estándar.
- Madurez: 32 descargas y 0 likes indican adopción muy baja y poca validación por parte de la comunidad.

## Enlaces

- Hugging Face del pack: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-hq8g32-hq4g64
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
- Revisión del modelo base referenciada: `7ecef55a2e549814c62143fcf8b5be457695e3b9`
