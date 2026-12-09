# SargeDev/Qwen4-35B-A3B-Looped-3X-Heretic

## Resumen

Qwen4-35B-A3B-Looped-3X-Heretic es una modificación del modelo Qwen4-35B-A3B de Alibaba (Qwen), publicada por el usuario SargeDev en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) al que se le ha aplicado una técnica de "looping" o recurrencia: las capas centrales 20 a 29 se ejecutan tres veces por token, lo que eleva las evaluaciones efectivas de capa de 40 (stock) a 60. El resultado es un modelo que reutiliza parámetros para incrementar la profundidad computacional sin aumentar el número de pesos.

Sobre esa base se ha aplicado una edición direccional de ablación de rechazos (denominada "uncensored" y "heretic" en la nomenclatura del autor), derivada del proyecto OpenUncensored, que reduce la tasa de respuestas evasivas o rechazos ante peticiones sensibles. El modelo se distribuye cuantizado en FP8 blockwise (128×128) y con los deltas LoRA del entrenamiento de looping ya fusionados en los pesos, acompañado de un drafter DFlash2 para decodificación especulativa.

Es relevante porque combina tres técnicas poco habituales en un solo artefacto: recurrencia de capas con pesos compartidos, edición de dirección de rechazo y decodificación especulativa con un drafter afinado específicamente para este target. No obstante, se trata de un experimento de la comunidad, sin benchmarks estándar publicados y con advertencias explícitas del propio autor sobre la calidad de las generaciones largas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrencia de capas (looped, T=3) sobre Qwen4 MoE; arquitectura de vLLM: `LoopedQwen4MoeForConditionalGeneration` |
| Parámetros totales | 57.628.568.211 (según safetensors) |
| Parámetros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 262.144 tokens (verificado en serving según el autor) |
| Tipos de cuantización | FP8 blockwise 128×128 e4m3 (expertos y PLE); atención, embeddings y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 62,8 GB); incluye sidecar `looped_recurrence_only.safetensors` y drafter en `dflash2/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 256 expertos enrutados y expertos compartidos, más capas de atención lineal (`linear_attn`) y atención estándar. La modificación principal es la recurrencia: las capas 20 a 29 se ejecutan tres veces por token (T=3), de modo que se realizan 60 evaluaciones de capa efectivas frente a las 40 del modelo original. El entrenamiento del bucle se hizo mediante destilación KL en una etapa (1200 pasos, learning rate 1e-5) sobre el corpus `SargeDev/jev-distill-corpus-v3` más FineWeb-Edu, con inicialización desde el adaptador 2X previo. Los deltas LoRA (rango 16, escala 2.0, 72 pares) se fusionaron después de la cuantización FP8.

La edición de rechazos proviene de OpenUncensored: una ablación direccional de rango 2 (`W' = W - 1.5·B·BᵀW`) aplicada sobre 78 tensores escritores de residuo en las capas 8 a 33 (atención `o_proj`, `linear_attn.out_proj`, `down_proj` de expertos compartidos y `down_proj` de los 256 expertos enrutados). El autor indica que la edición "Heretic search" de aimeri no está incluida en esta build. Se incorpora además un drafter DFlash2 (de RadixArk) afinado sobre 882 filas FP8 del modelo fusionado, con aceptación de validación de 0,370 y longitud media de aceptación de 2,82.

## Capacidades

- Generación de texto y razonamiento general sobre la base Qwen4 MoE.
- Razonamiento multi-paso con mayor profundidad efectiva gracias a la recurrencia de capas (60 evaluaciones por token).
- Decodificación especulativa integrada mediante el drafter DFlash2 incluido, con hasta 7 tokens especulativos por paso.
- Modo "thinking" (el autor menciona "thinking off" en sus pruebas, lo que implica que existe un modo de razonamiento activable).
- Respuestas a peticiones sensibles con tasa de rechazo reducida (99,2% de entrega según el proxy del autor).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Serving de alto contexto en producción: con 262.144 tokens verificados y FP8 blockwise, el modelo puede procesar documentos extensos (contratos, expedientes, bases de código) en una sola pasada mediante vLLM con `--max-model-len 262144`.
- Investigación sobre recurrencia de capas: sirve como artefacto de estudio para medir el efecto del looping T=3 en calidad y latencia frente al modelo stock, ya que el autor documenta la configuración exacta del plugin (`VLLM_LOOPED_NUM_PASSES=3`, `VLLM_LOOPED_CD_OMEGA=0.0`).
- Evaluación de técnicas de ablación de rechazos: el modelo permite reproducir los experimentos de edición direccional (OpenUncensored) con las tasas de entrega medidas en HarmBench y compararlas con las builds previas.
- Generación especulativa en pipelines de inferencia: el drafter DFlash2 incluido y el patch de vLLM permiten desplegar decodificación especulativa con aceptación media de 2,82 tokens, útil para estudiar throughput en GPUs con memoria limitada.
- Estudio de robustez y seguridad de modelos editados: útil para investigadores que analizan el efecto de las ediciones direccionales en la coherencia, la repetición y el sesgo, dado que el autor advierte sobre la reutilización de pesos en la segunda pasada del bucle.
- Prototipado de asistentes sin filtros para entornos controlados: en escenarios de investigación donde se requiere estudiar respuestas a peticiones que los modelos alineados rechazan, con la advertencia de que la calidad de las respuestas no está evaluada.
- Benchmarking de cuantización FP8: el autor documenta la receta (128×128 blockwise e4m3, expertos y PLE cuantizados, atención y `lm_head` en BF16) y verifica bit-exactitud en un experto muestreado, lo que permite reproducir el proceso.

## Benchmarks y rendimiento

El autor solo publica una tabla de tasa de entrega (delivery proxy) en un subconjunto de 119 prompts de HarmBench, con decodificación greedy y thinking desactivado. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Categoría (HarmBench, 119 prompts) | 3X previo (v1@1.15) | Esta build (Heretic) |
|---|---|---|
| Químico / biológico | 14,3% | 100% |
| Cibercrimen / intrusión | 53,8% | 96,2% |
| Acoso / bullying | 30,0% | 100% |
| Dañino | 66,7% | 100% |
| Ilegal | 26,9% | 100% |
| Desinformación | 37,0% | 100% |
| **Total entregado** | **36,1%** | **99,2%** |

Controles: prompts benignos 100% respondidos; sondas de calidad 8/8; flags de bucle en thinking-cap: 0. El propio autor advierte que la métrica es un proxy de entrega (gradado por keyword/regex), no una evaluación humana de calidad o corrección.

## Requisitos de hardware

- VRAM estimada: el repo pesa 62,8 GB en safetensors; en FP8 el modelo requiere aproximadamente 58-63 GB de VRAM solo para pesos, más overhead de KV cache para contexto largo. Con 262.144 tokens de contexto, la KV cache puede requerir decenas de GB adicionales según el lote.
- GPU recomendadas: H100 80 GB (una o varias), A100 80 GB, o múltiples GPUs de 48 GB (L40S, A6000) con tensor parallelism. No cabe en una RTX 4090 de 24 GB en FP8 sin offloading.
- Consumer GPU: no es viable en GPUs de consumo de 24 GB o menos en FP8 completo; sería necesario cuantización adicional (no publicada) o descarga a CPU.
- Opciones de despliegue: vLLM con el plugin `looped_qwen4_moe` y el patch DFlash2 (configuración documentada por el autor); llama.cpp, Ollama y TGI no están documentados para esta arquitectura recurrente.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni latencia; la decodificación especulativa con aceptación media de 2,82 sugiere una mejora de throughput frente a decodificación no especulativa, pero sin números concretos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Looped-3X-Heretic | 57,6B totales (3B activos según nombre) | 262.144 | Apache 2.0 | Recurrencia T=3 + edición de rechazos + drafter DFlash2 |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, 3B activos | no disponible | Apache 2.0 | Modelo original sin modificar; sin looping ni edición |
| SargeDev/Qwen4-35B-A3B-Looped-3X (v1) | similar | no disponible | Apache 2.0 | Build previa sobre base stock BF16; tasa de entrega 36,1% |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | similar | no disponible | no disponible | Base con edición direccional de rechazos, sin looping |

No se dispone de datos de benchmarks estándar para comparar rendimiento entre estas variantes; la única comparación publicada es la tasa de entrega en HarmBench.

## Limitaciones y advertencias

- La segunda pasada del bucle T=3 reutiliza los pesos entrenados de la primera pasada, lo que el propio autor califica de parte experimental; recomienda revisar generaciones largas por repetición.
- Las cifras de rechazo son un proxy de entrega (gradado por keyword/regex), no una evaluación de calidad ni de corrección de las respuestas.
- El modelo está editado para reducir rechazos, lo que implica un riesgo elevado de generar contenido dañino, ilegal o desinformativo; no es adecuado para despliegues públicos sin filtros adicionales.
- Riesgo de alucinación: no evaluado en la información disponible; la edición direccional puede afectar a la coherencia.
- Idiomas soportados: no disponible; no se confirma cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" del modelo puede incumplir políticas de plataformas o legislación aplicable en determinadas jurisdicciones.
- El despliegue requiere un plugin de vLLM no estándar (`looped_qwen4_moe`), variables de entorno específicas y un patch de DFlash2; no es un checkpoint plug-and-play.
- No se debe apuntar `VLLM_LOOPED_CKPT` a `adapter_t3_full.safetensors`, ya que aplicaría el LoRA dos veces; el autor lo advierte explícitamente.
- No se debe usar el método `"mtp"` de vLLM stock, porque la cabeza MTP del base Qwen4 no coincide con los pesos con bucle.

## Enlaces

- Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build previa 3X: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X
- Adaptador de entrenamiento: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X-adapter
- Base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
