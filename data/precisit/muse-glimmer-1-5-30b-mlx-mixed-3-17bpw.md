# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw, publicado por precisit bajo el alias `precisit/glimmer-air`, es una cuantización mixta en formato MLX del modelo multimodal denso `meta-models/Muse-Glimmer-1.5-30B` (29,78B parámetros en BF16, ventana de contexto de 1M tokens y codificador visual ViT-G/14 de 50 capas). El objetivo declarado es caber en Macs de 16 GB de memoria unificada —MacBook Air y Mac mini— manteniendo capacidades de razonamiento, tool calling y visión.

La cuantización emplea la receta SegKGB v2.5, que combina escalado de canales AWQ absorbido sin sobrecoste en tiempo de ejecución, calibración Winsorized-VJP en cuatro ejes (inglés, código/herramientas, matemáticas y multilingüe) y precisión mixta guiada por sensibilidad con capas afines y MXFP4. El resultado ocupa 11,00 GiB en disco con una media efectiva de 3,17 bits por peso (3,08 bpw en el modelo de lenguaje).

Es relevante porque demuestra que un modelo multimodal de casi 30B con contexto de 1M puede ejecutarse en hardware de consumo Apple Silicon con picos de RAM de 12,81 GiB (1K) a 15,47 GiB (16K con KV en Q8), y con decodificación especulativa DFlash-2 opcional a 13,53–14,17 GiB. La licencia es Apache 2.0 y funciona con `mlx-vlm` estándar sin kernels personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (LLM + codificador visual ViT-G/14 de 50 capas); modelo base `muse_glimmer` |
| Parametros totales | 29,78B (modelo base en BF16); recuento de parámetros de la cuantización no verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens en el modelo base; la configuración de ejemplo del servidor limita a 131.072 tokens de contexto y 16.384 de salida |
| Tipos de cuantizacion | MLX mixed-precision: afín híbrido + MXFP4, AWQ absorbido, 4-bit, media de 3,17 bpw (3,08 bpw en LM) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 11,00 GiB en disco; repo de 11,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 29,78B parámetros con un codificador visual ViT-G/14 de 50 capas, orientado a tareas image-text-to-text. La cuantización de precisit no modifica la arquitectura: aplica escalado de canales AWQ absorbido en `CenteredRMSNorm` (`input_layernorm`, `pre_feedforward_layernorm`) y en el SwiGLU (`mlp.up_proj -> down_proj`) en FP32→BF16 antes de la calibración, de modo que las escalas de activación por canal (`s_j = act_j^0.25`) quedan plegadas en los pesos sin parámetros extra ni coste en inferencia.

La calibración SegKGB v2.5 usa Winsorized-VJP en cuatro ejes (inglés, código/herramientas, matemáticas y multilingüe) y asigna precisión mixta según sensibilidad, combinando capas afines y MXFP4. Según la model card, esto reduce la KL de 16k tokens frente al profesor BF16 de 0,39555 (versión sin escalar de 11,00 GiB) a 0,22180, un 43,9% menos, con +6,16 puntos porcentuales de acuerdo Top-1. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1M tokens en el modelo base.
- Razonamiento y modo de esfuerzo de razonamiento configurable (`reasoning_effort="low"` en las pruebas publicadas).
- Generación de código y resolución de problemas matemáticos (evaluado en HumanEval y GSM8K).
- Comprensión de imágenes: pipeline image-text-to-text con codificador ViT-G/14.
- Tool calling / function calling, según las etiquetas del repositorio.
- Soporte para agentes y razonamiento multi-paso (etiquetas `reasoning`, `tool-calling`).
- Capacidades multilingües además del inglés.
- Decodificación especulativa con un drafter DFlash-2 companion (`precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit`, 1,59 GiB) para acelerar la generación.
- Compatibilidad con servidor OpenAI-compatible de `mlx-vlm` para integrarse en clientes como OpenCode.

## Casos de uso

- Asistente de programación local en MacBook Air de 16 GB: el modelo se sirve con `mlx-vlm.server` en el puerto 18080 y se conecta como proveedor OpenAI-compatible en OpenCode, con 131.072 tokens de contexto y 16.384 de salida, lo que permite sesiones de edición de código sin salir del equipo.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno con capturas o documentos adjuntos y contexto largo, aprovechando la ventana de 1M tokens del modelo base.
- Análisis de documentos e imágenes en local: clasificación y extracción de información de capturas, diagramas o páginas escaneadas mediante el codificador ViT-G/14, sin enviar datos a la nube.
- Agentes autónomos de varios pasos: las etiquetas de tool calling y razonamiento permiten bucles agénticos; la model card recomienda omitir el drafter en bucles largos en un Air sin ventilador para ahorrar 1,6 GiB de RAM y reducir calor.
- Prototipado e investigación en Apple Silicon: útil para evaluar modelos multimodales de ~30B en un solo equipo de consumo, con cuantizaciones alternativas de la misma familia (4,67 bpw para 24 GB y 6,35 bpw para 32 GB+) según el hardware disponible.
- Razonamiento matemático y generación de código en entornos sin GPU dedicada: con 49/50 en GSM8K-50 y 46/48 en HumanEval-48 en las pruebas publicadas, sirve para tareas de cálculo y código de complejidad media en local.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (greedy, `reasoning_effort="low"`):

| Benchmark | Este modelo (3,17 bpw) | BF16 (referencia) | 3,61 bpw (build anterior) |
|---|---|---|---|
| GSM8K-50 | 49/50 (98,0%) | 98,0% (100) | 96,0% |
| HumanEval-48 | 46/48 (95,8%) | 95,3% (64) | 91,7% |
| Sondas de visión ViT-G/14 | 4/4 | no disponible | no disponible |
| KL 16k vs BF16 | 0,22180 | 0,00000 | 0,39555 (sin escalar) |

Rendimiento de generación declarado:

| Hardware | Velocidad | Con DFlash-2 |
|---|---|---|
| Apple M5 MacBook Air (10 núcleos, en frío) | 16,5–18,3 tok/s | 1,44–1,56× (bs=8) |
| Apple M6 Mac mini (12 núcleos), 1K | 21,0 tok/s | 1,60× |
| Apple M6 Mac mini (12 núcleos), 8K | 18,1 tok/s | 1,39× |

Consumo de memoria declarado: 12,81 GiB de pico en 1K y 15,47 GiB en 16K con KV en Q8; con el drafter DFlash-2, 13,53 GiB en 1K y 14,17 GiB en 8K.

## Requisitos de hardware

- Memoria: pensado para 16 GB de memoria unificada en Apple Silicon; pico de 12,81 GiB (1K) a 15,47 GiB (16K, KV Q8). Con drafter DFlash-2: 13,53 GiB (1K) y 14,17 GiB (8K).
- GPU recomendadas: Apple M5 (MacBook Air de 10 núcleos) y M6 (Mac mini de 12 núcleos) según las mediciones; no hay datos para GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en GPU de consumo: sí, en Macs de 16 GB (MacBook Air, Mac mini); la familia incluye variantes para 24 GB (4,67 bpw) y 32 GB+ (6,35 bpw).
- Despliegue: `mlx-vlm` >= 0.8.5 con soporte `muse_glimmer` (PR #3022), servidor OpenAI-compatible `mlx_vlm.server`, `mlx>=0.33.0`, Python 3.12 en venv aislado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,5–18,3 tok/s en M5 Air y 21,0 tok/s (1K) / 18,1 tok/s (8K) en M6 mini; con DFlash-2 `bs=8` se logra 1,44–1,56× en Air y `bs=16` es más rápido en chips M6 o M4/M5 Pro/Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Disco | KL 16k vs BF16 | GSM8K | HumanEval | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Este modelo (3,17 bpw) | 29,78B (base) | 1M | 11,00 GiB | 0,22180 | 98,0% (50) | 95,8% (48) | Apache 2.0 |
| Muse-Glimmer 3,61 bpw (anterior) | 29,78B (base) | 1M | 12,50 GiB | 0,39555 | 96,0% (50) | 91,7% (48) | Apache 2.0 |
| Muse-Glimmer 4,67 bpw | 29,78B (base) | 1M | 16,20 GiB | 0,03109 | no disponible | no disponible | Apache 2.0 |
| Muse-Glimmer 6,35 bpw | 29,78B (base) | 1M | 22,00 GiB | 0,00312 | 97,0% (100, v2.0) | 96,9% (64, v2.0) | Apache 2.0 |
| Muse-Glimmer BF16 | 29,78B | 1M | 55,46 GiB | 0,00000 | 98,0% (100) | 95,3% (64) | Apache 2.0 |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon con MLX; no hay pesos GGUF ni soporte documentado para CUDA, vLLM o llama.cpp.
- La cuantización a 3,17 bpw introduce pérdida frente a BF16 (KL 0,22180 en 16k tokens); para tareas sensibles a precisión conviene usar las variantes de 4,67 o 6,35 bpw si hay memoria.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El contexto real en la configuración de ejemplo se limita a 131.072 tokens, muy por debajo del 1M del modelo base; el contexto de 1M no está validado en esta cuantización según la información disponible.
- En un MacBook Air sin ventilador, los bucles agénticos largos pueden provocar calentamiento; la model card sugiere omitir el drafter DFlash-2 para ahorrar 1,6 GiB y reducir calor.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad, sesgos ni tasas de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se incluye un `USAGE_POLICY.md` del autor cuyo contenido no se detalla; conviene revisarlo antes de producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 6,35 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Variante 4,67 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Visualización de asignación de bits: https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- PR de soporte en mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3022
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Configuración de OpenCode: https://opencode.ai/config.json
- Paper arXiv 2504.13181: https://arxiv.org/abs/2504.13181
- Paper arXiv 2609.19969: https://arxiv.org/abs/2609.19969
