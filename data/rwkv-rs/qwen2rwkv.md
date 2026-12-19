# rwkv-rs/qwen2rwkv

## Resumen

`rwkv-rs/qwen2rwkv` es una colección de checkpoints de Qwen3.5 convertidos a una arquitectura híbrida RWKV-7 con memoria constante O(1), desarrollada por el proyecto `rwkv-rs` mediante su herramienta `any2rwkv`. El repositorio incluye tres variantes derivadas de modelos Qwen3.5: la densa de 2B, la densa de 27B y la MoE de 35B-A3B. La conversión sustituye cada capa de atención completa O(n²) por una capa híbrida RWKV-7, manteniendo congelados el resto de componentes (capas Gated DeltaNet, bloques MLP/MoE, normalizaciones, embeddings y `lm_head`), sin adaptadores LoRA.

La propuesta resuelve un problema clásico de los transformers: el coste de memoria y cómputo cuadrático en la longitud de secuencia. Al combinar attention sink, ventana deslizante, caché de heavy-hitters y un estado recurrente RWKV-7 de tamaño fijo, la inferencia usa memoria estrictamente constante respecto a la longitud de contexto. Los benchmarks publicados con `lm-eval 0.4.13` sobre 28.557 preguntas muestran pérdidas relativas inferiores al 5% en las 18 combinaciones modelo-banco evaluadas, lo que convierte esta conversión en una alternativa práctica para despliegues de contexto largo con VRAM acotada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida RWKV-7: atención con ventana deslizante (W=1024), attention sink (4 tokens), caché de heavy-hitters (M variable) y estado recurrente dual RWKV-7; se conservan capas Gated DeltaNet, MLP/MoE y normalizaciones originales de Qwen3.5 |
| Parámetros totales | No disponible (el repo indica explícitamente que el recuento de parámetros no está verificado; no debe inferirse del tamaño de pesos) |
| Parámetros activos | No disponible (aplica a la variante MoE 35B-A3B, pero el dato no está verificado) |
| Longitud de contexto | No disponible de forma explícita; la memoria es O(1) respecto a la longitud de secuencia, con ventana local de 1024 tokens y estado recurrente de tamaño fijo |
| Tipos de cuantización | No disponible (el repo publica pesos en safetensors; la model card menciona `apply_mixed_precision` pero no detalla esquemas de cuantización) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Cada capa de atención convertida integra cuatro componentes: un attention sink que retiene los 4 primeros tokens para estabilizar la atención; una ventana deslizante de atención softmax exacta sobre los últimos W=1024 tokens; una caché de heavy-hitters que conserva dinámicamente hasta M tokens de alta atención por cabeza KV expulsados de la ventana (M=384 en 2B y 27B, M=1536 en 35B-A3B); y un estado recurrente dual RWKV-7 que escribe el resto de tokens expulsados en un estado recurrente de tamaño fijo más un estado de atención lineal con kernel positivo para recall de largo alcance. El total de entradas KV cacheadas por cabeza está acotado por 4+W+M, lo que garantiza memoria O(1) en inferencia.

La conversión no reentrena el modelo base: se mantienen congelados los bloques MLP/MoE, las capas Gated DeltaNet nativas, las normalizaciones, los embeddings y el `lm_head`. El repositorio incluye tres subcarpetas (`Qwen3.5-2B`, `Qwen3.5-27B`, `Qwen3.5-35B-A3B`) y un directorio `eval_reports/` con los informes JSON y Markdown de `lm-eval 0.4.13`. La conversión completa se ejecuta en menos de 30 minutos sobre 8× RTX PRO 6000 (aproximadamente 26-28 minutos por variante). El repositorio ocupa 317,3 GB en total.

## Capacidades

- Generación de texto en modo chat y modo thinking (la model card muestra `enable_thinking=False` en el ejemplo de uso, lo que indica soporte para ambas modalidades).
- Razonamiento matemático y de sentido común evaluado en MMLU, MMLU-Pro, GSM8K y MATH-500.
- Generación de código evaluada en HumanEval y MBPP.
- Inferencia con memoria constante O(1) respecto a la longitud de secuencia, gracias a la combinación de ventana deslizante, heavy-hitters y estado recurrente RWKV-7.
- Recall de largo alcance mediante el estado recurrente dual RWKV-7 (la ablación muestra reducciones de KL de hasta el 51,2% al activarlo).
- Compatibilidad con el ecosistema `transformers` mediante `Qwen35RWKVForCausalLM` y `apply_mixed_precision`.
- Capacidades heredadas de Qwen3.5 (tool calling, agentes, multilingüismo): no disponibles de forma explícita en la información proporcionada.

## Casos de uso

- Despliegue de contexto largo con VRAM acotada: la memoria O(1) permite procesar secuencias muy largas sin crecimiento del KV cache, algo útil en resúmenes de documentos extensos o análisis de logs donde el coste cuadrático de la atención completa es prohibitivo.
- Razonamiento matemático en producción: la variante 27B mantiene 87,72% en GSM8K y 74,40% en MATH-500 en modo thinking, suficiente para asistentes de resolución de problemas con presupuesto de generación de 16K tokens.
- Generación de código asistida: HumanEval de 96,34% en 27B y 93,90% en 35B-A3B, con soporte de chat template y modo no-thinking para respuestas rápidas en autocompletado o revisión de código.
- Evaluación comparativa de arquitecturas recurrentes: el repositorio incluye los informes de `lm-eval 0.4.13` y la ablación de KL, lo que facilita reproducir experimentos sobre el impacto de la conversión a RWKV-7.
- Investigación en atención lineal y estados recurrentes: la variante 2B, con 6 capas convertidas y 12 cabezas KV, es un banco de pruebas ligero para estudiar attention sink, ventana deslizante y heavy-hitters.
- Servicio de chat con presupuesto de memoria fijo: al no crecer el estado con la longitud de secuencia, el dimensionamiento de GPU se vuelve predecible independientemente de la longitud de las conversaciones.
- Fine-tuning o destilación sobre la arquitectura híbrida: al mantener congelados los bloques originales y exponer el modelo vía `transformers`, se puede adaptar con técnicas estándar sin tocar la parte recurrente.

## Benchmarks y rendimiento

Resultados de `lm-eval 0.4.13` sobre 28.557 preguntas, en ajustes zero-shot idénticos para modelo original y convertido. Las celdas muestran `original → convertido` con la pérdida relativa entre paréntesis (valores negativos indican mejora del convertido).

| Modelo | M | MMLU | MMLU-Pro | GSM8K (16K Think) | MATH-500 (Think) | HumanEval | MBPP | Macro Avg (Δ) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-2B | 384 | 59,36 → 59,25% (+0,19%) | 31,18 → 31,18% (0,00%) | 82,11 → 82,34% (-0,28%) | 62,40 → 63,00% (-0,96%) | 49,39 → 49,39% (0,00%) | 43,80 → 43,40% (+0,91%) | 54,71 → 54,76% (+0,05 pp) |
| Qwen3.5-27B | 384 | 84,43 → 84,47% (-0,04%) | 65,95 → 65,95% (0,00%) | 87,57 → 87,72% (-0,17%) | 78,20 → 74,40% (+4,86%) | 97,56 → 96,34% (+1,25%) | 83,20 → 83,60% (-0,48%) | 82,82 → 82,08% (-0,74 pp) |
| Qwen3.5-35B-A3B | 1536 | 82,82 → 82,73% (+0,11%) | 62,09 → 62,03% (+0,11%) | 87,79 → 87,72% (+0,09%) | 85,00 → 81,20% (+4,47%) | 95,12 → 93,90% (+1,28%) | 79,20 → 79,20% (0,00%) | 82,00 → 81,13% (-0,87 pp) |

Ablación de memoria recurrente (divergencia KL profesor-alumno sobre 32 secuencias retenidas de 8K tokens, secuencia completa / últimos 2K):

| Modelo | Estado recurrente desactivado | Estado recurrente activado | Cambio relativo KL |
|---|---:|---:|---:|
| Qwen3.5-2B | 0,08613 / 0,15908 | 0,05091 / 0,09133 | -40,9% / -42,6% |
| Qwen3.5-27B | 0,68729 / 1,20881 | 0,35207 / 0,59017 | -48,8% / -51,2% |
| Qwen3.5-35B-A3B | 0,17808 / 0,32414 | 0,12740 / 0,22599 | -28,5% / -30,3% |

Tiempos de conversión sobre 8× RTX PRO 6000: ~26 min (2B), ~28 min 40 s (27B), 27 min 33 s (35B-A3B).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 317,3 GB en total y el recuento de parámetros no está verificado, por lo que no se debe inferir el tamaño de pesos ni la VRAM a partir de esos datos.
- GPU recomendadas: la conversión se validó en 8× RTX PRO 6000; no hay datos publicados de despliegue en A100, H100 u otras GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` con `Qwen35RWKVForCausalLM` y `apply_mixed_precision` del repositorio `rwkv-rs/any2rwkv` (instalación con `uv sync`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rwkv-rs/qwen2rwkv` | Híbrida RWKV-7 + Gated DeltaNet, memoria O(1) | No disponible (ventana 1024 + estado fijo) | Apache 2.0 | Hugging Face, vía `transformers` |
| Qwen3.5-2B / 27B / 35B-A3B (originales) | Transformer estándar de Qwen | No disponible en esta ficha | No disponible | Hugging Face |
| Otras conversiones RWKV-7 de modelos abiertos | RWKV-7 | No disponible | No disponible | No disponible |

Los benchmarks de la tabla anterior permiten comparar directamente cada variante convertida con su original Qwen3.5 correspondiente: la pérdida macro es de +0,05 pp en 2B, -0,74 pp en 27B y -0,87 pp en 35B-A3B. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y el propio repositorio advierte de no inferir tamaño de pesos ni VRAM a partir de él.
- La pérdida de precisión más notable se concentra en MATH-500 en modo thinking (hasta -4,86% relativo en 27B y -4,47% en 35B-A3B) y en HumanEval (hasta -1,28% relativo en 35B-A3B).
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe sin verificación.
- No hay datos de sesgos, alucinación ni comportamiento fuera de distribución para las variantes convertidas.
- La inferencia requiere el código personalizado del repositorio `rwkv-rs/any2rwkv` (`examples.qwen3_5.modeling`), no una implementación estándar de `transformers`; esto implica dependencia de ese repositorio para producción.
- No se documentan integraciones con motores de serving habituales (vLLM, TGI, llama.cpp, Ollama), lo que limita el despliegue escalado.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los modelos base Qwen3.5 no se detallan en la información proporcionada.
- El tamaño del repositorio (317,3 GB) implica requisitos de almacenamiento considerables para descargar las tres variantes.
- La model card menciona etiquetas think en el contexto de modo thinking; en producción conviene gestionar explícitamente el presupuesto de generación (16K en GSM8K/MATH-500, 32K en 35B-A3B).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rwkv-rs/qwen2rwkv
- Herramienta de conversión `any2rwkv`: https://github.com/rwkv-rs/any2rwkv
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
