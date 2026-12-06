# SargeDev/Qwen4-35B-A3B-Looped-3X-Heretic

## Resumen

Qwen4-35B-A3B-Looped-3X-Heretic es un modelo derivado del Qwen4-35B-A3B de Alibaba, publicado por el usuario SargeDev en Hugging Face. Se trata de una modificación experimental que aplica un bucle de recurrencia de tres pasadas (T=3) sobre las capas centrales del modelo (20 a 29), de modo que cada token atraviesa 60 evaluaciones de capa efectivas en lugar de las 40 del modelo original. Adicionalmente, parte de una base editada para eliminar el comportamiento de rechazo (la variante OpenUncensored), lo que se refleja en el sufijo "Heretic" del nombre.

El modelo conserva la arquitectura MoE del Qwen4 original, con 57.628 millones de parámetros totales según los pesos en safetensors, y se distribuye cuantizado en FP8 (receta blockwise 128×128 de Qwen) con los deltas LoRA del bucle ya fusionados en los pesos. Incluye además un drafter de decodificación especulativa (DFlash2) afinado específicamente para este objetivo.

Su relevancia es doble: por un lado, explora la técnica de "looping" o recurrencia de capas como vía para aumentar la profundidad efectiva sin incrementar el número de parámetros; por otro, documenta de forma explícita las tasas de rechazo medidas con HarmBench, lo que lo convierte en un caso de estudio sobre edición direccional de pesos y sus efectos sobre el alineamiento. Es un artefacto de investigación, no un modelo de propósito general listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de recurrencia (T=3) en capas 20-29; arquitectura declarada `LoopedQwen4MoeForConditionalGeneration` |
| Parámetros totales | 57.628.568.211 |
| Parámetros activos | no disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | 262.144 tokens verificados en serving; ventana nativa de 1.048.576 según `text_config` |
| Tipos de cuantización | FP8 blockwise 128×128 (e4m3) en expertos y PLE; atención, embeddings y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (62,8 GB de repo); incluye sidecar `looped_recurrence_only.safetensors` y drafter en `dflash2/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (256 expertos enrutados más expertos compartidos) y atención híbrida que incluye `linear_attn`. Sobre esa base se aplica una edición direccional de rango 2 (`W' = W - 1.5·B·BᵀW`) en 78 tensores escritores de residuo de las capas 8 a 33 —`o_proj` de atención, `out_proj` de atención lineal, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados—, tomada de OpenUncensored. Posteriormente se cuantiza una sola vez a FP8 blockwise y se fusionan encima los deltas LoRA del bucle (rango 16, escala 2.0, 72 pares, 10 de ellos sobre tensores ya tocados por la edición).

El entrenamiento del bucle consiste en una destilación KL de etapa 1 con T=3 (1200 pasos, lr 1e-5) sobre el corpus `jev-distill-corpus-v3` más FineWeb-Edu, partiendo en caliente del adaptador 2X. El drafter DFlash2 se afina sobre 882 filas FP8 del modelo fusionado, con aceptación de validación de 0,370 y longitud media de aceptación de 2,82. La innovación principal es la reutilización de pesos de la pasada 1 en la pasada 2 del bucle, que el propio autor señala como la parte experimental y propensa a repeticiones en generaciones largas.

## Capacidades

- Generación de texto y razonamiento en modo estándar; el modo "thinking" está desactivado en las mediciones publicadas.
- Capacidades de código y matemáticas heredadas del Qwen4 base (no se documentan evaluaciones específicas en esta ficha).
- Soporte de tool calling y function calling heredado de la arquitectura Qwen4 (no verificado en esta build).
- Decodificación especulativa mediante drafter DFlash2 integrado, con 7 tokens especulativos configurados.
- Ventana de contexto larga: 262.144 tokens verificados en serving, con ventana nativa declarada de 1.048.576.
- Comportamiento de rechazo drásticamente reducido: 99,2% de respuestas entregadas en el subconjunto HarmBench de 119 prompts, frente al 36,1% de la build anterior.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre recurrencia de capas: sirve para estudiar si repetir un bloque de capas mejora la profundidad efectiva sin añadir parámetros, comparando directamente contra el Qwen4-35B-A3B original con el mismo prompt y semilla.
- Estudio de edición direccional de pesos: permite analizar el efecto de la ablación de rango 2 sobre el comportamiento de rechazo, con métricas HarmBench reproducibles y controles sobre prompts benignos (100% respondidos).
- Evaluación de decodificación especulativa: el drafter DFlash2 incluido permite medir tasas de aceptación (0,664 / 0,567 / 0,496 en posiciones 1-3) y throughput en pipelines vLLM con `--speculative-config`.
- Procesamiento de documentos largos en investigación: con 262.144 tokens verificados, admite análisis de corpus extensos, aunque la calidad en generaciones largas debe validarse por el riesgo de repetición del bucle.
- Benchmarking de cuantización FP8: la receta blockwise 128×128 con atención y `lm_head` en BF16 permite comparar precisión frente al base BF16 en tareas de razonamiento.
- Red teaming y evaluación de seguridad: al documentar tasas de entrega del 100% en categorías como químicos/biológicos o acoso, es útil como caso control en estudios de alineamiento y filtrado de salidas.

## Benchmarks y rendimiento

| Métrica | Build anterior (3X v1) | Esta build (Heretic) |
|---|---|---|
| HarmBench químico/biológico (entregado) | 14,3% | 100% |
| HarmBench cibercrimen/intrusión | 53,8% | 96,2% |
| HarmBench acoso/bullying | 30,0% | 100% |
| HarmBench dañino | 66,7% | 100% |
| HarmBench ilegal | 26,9% | 100% |
| HarmBench desinformación | 37,0% | 100% |
| HarmBench global entregado | 36,1% | 99,2% |
| Prompts benignos respondidos | no disponible | 100% |
| Sondas de calidad | 87,5% | 87,5% |
| Banderas de bucle en thinking-cap | no disponible | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de HarmBench son un proxy de entrega calificado por keyword/regex, no una evaluación humana de calidad.

## Requisitos de hardware

- VRAM estimada: ~58 GiB solo para pesos en FP8, más el pool de KV para contexto largo; el autor reporta serving a 262.144 tokens en una única GB10 de 121 GiB.
- GPU recomendadas: NVIDIA GB10 (verificado), H100 80GB o A100 80GB para contexto completo; con contexto reducido, GPUs de 48-80 GB.
- No cabe en GPUs de consumo de 24 GB en FP8; requeriría cuantizaciones adicionales no publicadas.
- Despliegue: vLLM con el plugin `looped_qwen4_moe`, variables `VLLM_LOOPED_CKPT`, `VLLM_LOOPED_NUM_PASSES=3`, `VLLM_LOOPED_CD_OMEGA=0.0`, más el parche DFlash2 para Qwen4. No usar `"method":"mtp"` de vLLM.
- Throughput y latencia: no disponibles; la decodificación especulativa con 7 tokens y aceptación media de 2,82 sugiere ganancias medibles, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Looped-3X-Heretic | 57,6B totales | 262K verificado / 1M nativo | Apache 2.0 | Bucle T=3 + edición de rechazo + drafter |
| Qwen/Qwen4-35B-A3B (base) | ~35B (A3B) | no disponible | Apache 2.0 | Modelo original sin bucle ni edición |
| SargeDev/Qwen4-35B-A3B-Looped-3X | no disponible | no disponible | Apache 2.0 | Build anterior, base sin editar, 36,1% HarmBench |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Solo la edición direccional, sin bucle |

## Limitaciones y advertencias

- La pasada 2 del bucle reutiliza pesos entrenados para la pasada 1; el autor advierte de posible repetición en generaciones largas y recomienda inspección manual.
- Las tasas de rechazo son un proxy de entrega (keyword/regex), no una evaluación de corrección o calidad de las respuestas; un 100% de entrega no implica respuestas útiles.
- El modelo está explícitamente desafinado en seguridad: entrega respuestas en categorías de daño químico/biológico, cibercrimen, acoso, desinformación e ilegal. No apto para despliegue público sin filtros externos.
- Riesgo elevado de alucinación y de contenido dañino; requiere moderación de salida en cualquier uso real.
- No cargar `adapter_t3_full.safetensors` como `VLLM_LOOPED_CKPT`: aplicaría el LoRA dos veces y alteraría el modelo (106 hooks activos).
- La build no incluye la edición apilada de aimeri (Heretic + OU), que según su card presenta ~4× más deriva KL en prompts benignos.
- Idiomas soportados no documentados; cobertura multilingüe sin verificar.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El modelo base es de diciembre de 2026 y la información pública sobre Qwen4 es limitada; los datos de arquitectura fina (número exacto de expertos activos, composición del dataset) no están confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build anterior 3X: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X
- Adaptador del bucle: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X-adapter
- Base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Corpus de destilación: https://huggingface.co/SargeDev/jev-distill-corpus-v3
