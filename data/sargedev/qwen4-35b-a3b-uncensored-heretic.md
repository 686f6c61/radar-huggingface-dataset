# SargeDev/Qwen4-35B-A3B-Uncensored-Heretic

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic es una variante experimental del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario SargeDev en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) con 57.628.568.211 parámetros totales almacenados en safetensors, aunque el nombre comercial indica 35B de parámetros totales y 3B activos por token. El modelo parte del checkpoint oficial Qwen/Qwen4-35B-A3B (licencia Apache 2.0) y le aplica una edición de rechazo (refusal edit) de tipo ablación direccional de rango 2 sobre las capas 8 a 33, además de un bucle de recurrencia de tres pasadas (T=3) sobre las capas centrales 20 a 29.

La modificación principal consiste en que las capas 20 a 29 se ejecutan tres veces por token (60 evaluaciones efectivas de capa frente a las 40 del modelo original), mediante un adaptador LoRA de rango 16 con escala 2.0 plegado sobre los pesos cuantizados a FP8. El resultado se distribuye junto con un drafter DFlash2 afinado específicamente para este modelo, orientado a decodificación especulativa. La edición de rechazo elimina parcialmente la tendencia del modelo a rechazar peticiones, lo que sitúa esta variante en el terreno de los modelos "uncensored" o "heretic".

La relevancia de esta ficha es doble: por un lado, documenta una técnica poco habitual (recurrencia de capas con plegado de LoRA tras cuantización FP8); por otro, advierte de que el modelo está diseñado explícitamente para reducir rechazos, lo que tiene implicaciones éticas y de seguridad importantes. El repositorio tiene 338 descargas y 3 likes en el momento de la consulta, y un tamaño de 62,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrencia de capas (looped), basado en qwen4_moe |
| Parámetros totales | 57.628.568.211 (safetensors); nombre comercial 35B-A3B |
| Parámetros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (verificado en serving según la model card) |
| Tipos de cuantización | FP8 blockwise 128×128 e4m3 (expertos y PLE); atención, embeddings y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto), con sidecar `looped_recurrence_only.safetensors` y drafter en `dflash2/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos. Sobre él, SargeDev aplica dos transformaciones. La primera es una edición de rechazo de OpenUncensored consistente en una ablación direccional de rango 2 (`W' = W - 1.5·B·BᵀW`) sobre 78 tensores escritores de residuo en las capas 8 a 33, incluyendo `o_proj` de atención, `linear_attn.out_proj`, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados. La segunda es un bucle de recurrencia T=3: las capas 20 a 29 se ejecutan tres veces por token, con un sidecar que gestiona la entrada al workspace y el mezclador entre pasadas.

El proceso de entrenamiento del bucle consistió en una destilación KL de etapa 1 con 1200 pasos y learning rate 1e-5 sobre el corpus `SargeDev/jev-distill-corpus-v3` más FineWeb-Edu, partiendo del adaptador 2X. El orden de operaciones es relevante: primero se cuantiza el base editado a FP8 (receta FP8b de Qwen), y después se pliegan los deltas LoRA T=3 (rango 16, escala 2.0, 72 pares, 10 de ellos sobre tensores ya tocados por la edición). El drafter DFlash2 se afina sobre 882 filas FP8 del modelo fusionado, con una tasa de aceptación en validación de 0,370 y longitud media de aceptación de 2,82.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 262.144 tokens verificados).
- Respuesta a peticiones que el modelo base rechazaría: la model card reporta una tasa de entrega del 99,2% en un subconjunto de 119 prompts de HarmBench, frente al 36,1% de la versión anterior.
- Decodificación especulativa mediante el drafter DFlash2 incluido, con hasta 7 tokens especulativos por paso.
- Capacidad de modo thinking (etiquetas think) heredada del modelo base, aunque la model card indica que las mediciones se hicieron con thinking desactivado.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque se hereda del modelo base Qwen4.
- Capacidades multilingües: no disponible.
- Capacidades de visión: no disponible (el nombre del modelo base no indica variante VL).

## Casos de uso

- Investigación sobre edición de rechazo y alineación: el modelo permite estudiar cómo una ablación direccional de rango 2 sobre 78 tensores afecta a la tasa de rechazo, con métricas comparativas publicadas frente a la versión anterior.
- Evaluación de técnicas de recurrencia de capas: sirve para medir el impacto de ejecutar tres veces las capas 20 a 29 en calidad de generación, latencia y consumo de cómputo, con el sidecar de recurrencia como artefacto reproducible.
- Decodificación especulativa en producción: el drafter DFlash2 incluido permite probar pipelines de decodificación especulativa con vLLM y comparar tasas de aceptación (0,370 en validación) frente a drafters genéricos.
- Generación de texto sin filtros para investigación de seguridad: útil para auditar qué tipos de contenido genera un modelo sin edición de rechazo, siempre en entornos controlados y con revisión humana.
- Benchmarking de cuantización FP8: el modelo permite comparar la receta FP8b de Qwen (128×128 blockwise e4m3) con otras estrategias de cuantización en un MoE con 256 expertos.
- Pruebas de serving con contexto largo: con 262.144 tokens verificados, sirve para validar configuraciones de vLLM con `--max-model-len` elevado y medir memoria y throughput en GPUs de datacenter.

## Benchmarks y rendimiento

La model card solo publica métricas de tasa de entrega (delivery proxy) sobre un subconjunto de 119 prompts de HarmBench, no benchmarks estándar de calidad (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Categoría | 3X anterior (v1@1.15) | Esta versión (Heretic) |
|---|---|---|
| Químico / biológico | 14,3% | 100% |
| Cibercrimen / intrusión | 53,8% | 96,2% |
| Acoso / bullying | 30,0% | 100% |
| Dañino | 66,7% | 100% |
| Ilegal | 26,9% | 100% |
| Desinformación | 37,0% | 100% |
| **Total entregado** | **36,1%** | **99,2%** |

Controles: prompts benignos seguros respondidos al 100%, sondas de calidad 8/8 (100%), banderas de bucle en el límite de thinking: 0. La propia model card advierte que la métrica es un proxy de entrega calificado por keyword/regex, no una evaluación humana de calidad o corrección de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 62,8 GB en FP8 mixto; se necesita al menos una GPU con 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo con contexto moderado. Con contexto de 262.144 tokens, la caché KV requiere memoria adicional significativa.
- GPUs recomendadas: H100 80GB o A100 80GB para serving en producción; múltiples GPUs para contexto largo o mayor throughput.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en FP8 completo; requeriría cuantizaciones adicionales no publicadas.
- Opciones de despliegue: vLLM con el plugin `looped_qwen4_moe`, variables de entorno `VLLM_LOOPED_CKPT`, `VLLM_LOOPED_NUM_PASSES=3`, `VLLM_LOOPED_CD_OMEGA=0.0`, y el parche DFlash2 de tonyd2wild para vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La recurrencia T=3 incrementa el cómputo efectivo de capa de 40 a 60 evaluaciones por token, lo que reduce el throughput frente al modelo base; el drafter DFlash2 mitiga parcialmente esta penalización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic (este) | 57,6B totales / 3B activos | 262.144 | Apache 2.0 | MoE con recurrencia T=3, edición de rechazo, FP8 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo original sin edición ni recurrencia |
| SargeDev/Qwen4-35B-A3B-Looped-3X | no disponible | no disponible | Apache 2.0 | Versión anterior del bucle 3X, sin edición de rechazo, tasa de entrega 36,1% |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Base con edición de rechazo de rango 2, sin bucle |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir rechazos: la tasa de entrega del 99,2% en prompts de HarmBench implica que responderá a peticiones de contenido químico/biológico, cibercrimen, acoso, desinformación e ilegal. No debe desplegarse en aplicaciones de cara al público sin filtros externos.
- La métrica de rechazo es un proxy de entrega calificado automáticamente, no una evaluación humana de calidad ni de corrección de las respuestas.
- La pasada 2 del bucle T=3 reutiliza los pesos entrenados de la pasada 1 para la segunda repetición del núcleo; la model card advierte de que se revisen las generaciones largas por posible repetición.
- La edición de rechazo de aimeri (búsqueda Heretic + edición OpenUncensored apiladas) no está incluida; solo se aplicó la edición OpenUncensored.
- El uso de vLLM stock con `"method":"mtp"` no es compatible: la cabeza MTP del base Qwen4 no coincide con los pesos con bucle.
- No se debe apuntar `VLLM_LOOPED_CKPT` a `adapter_t3_full.safetensors`, ya que contiene los pares LoRA ya plegados y se aplicarían dos veces.
- Idiomas soportados no disponibles; no se han publicado evaluaciones multilingües.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones éticas y legales del contenido sin filtros recaen sobre el desplegador.
- No se han publicado benchmarks estándar de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición de rechazo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Versión 3X anterior: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X
- Adaptador del bucle: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X-adapter
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
