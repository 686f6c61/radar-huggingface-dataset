# qmint-ai/Qwen4-35B-A3B-MLX-24GB

## Resumen

Qwen4-35B-A3B-MLX-24GB es una cuantización mixta en formato MLX nativo de Qwen/Qwen4-35B-A3B, publicada por qmint-ai. El modelo base es un VLM MoE multimodal con 35B de parámetros totales, aproximadamente 3B activos por token, 40 capas (30 de atención lineal y 10 de atención completa o dispersa), 256 expertos enrutados y un codificador de visión. La versión cuantizada está diseñada específicamente para funcionar en Macs Apple Silicon de 24 GB bajo el límite por defecto de Metal de 17,76 GiB en macOS 27, sin necesidad de sobrescribir `sysctl`.

El paquete ocupa 27,3 GB en disco (25,42 GiB binarios) en 7 shards universales de safetensors y emplea una estrategia de precisión mixta: 14,69 GiB de Metal activo y 10,73 GiB de tabla PLE (Per-Layer Embedding) de 160 millones de filas mapeada desde SSD en 4 bits, con 3,56 bits por peso activos medidos. Se carga sin código remoto (`trust_remote_code=False`, `strict=True`) tanto en oMLX como en mlx-vlm, lo que la convierte en una opción interesante para inferencia local de visión y lenguaje en hardware de consumo con 24 GB unificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (VLM) con 40 capas: 30 de atención lineal y 10 de atención completa/dispersa, 256 expertos enrutados, codificador de visión y tabla PLE de 160M filas |
| Parametros totales | 35B (según nombre del modelo y model card; cifra no verificada) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (la model card evalúa en ventanas de 4096 tokens) |
| Tipos de cuantizacion | MLX mixed-bit, 3 bits por peso activos medidos (3,56 bpw), 4 bits para la tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 27,3 GB), MLX nativo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal que combina 30 bloques de atención lineal con 10 bloques de atención completa o dispersa, lo que reduce el coste de atención en contextos largos. Incorpora 256 expertos enrutados con aproximadamente 3B de parámetros activos por token, un codificador de visión (lo que lo habilita para tareas image-text-to-text) y una tabla PLE de 160 millones de filas que actúa como embedding por capa. No se dispone de información sobre los datos de entrenamiento (número de tokens, composición del dataset) ni sobre el uso de RLHF, DPO u otras técnicas de alineación en la información proporcionada.

La contribución específica de qmint-ai es una cuantización mixta en MLX con un plan de bits optimizado y calibración, que reduce la KLD de tres dominios en un 63,4% respecto a un build público comparable de 2 bits (0,1270 frente a 0,3468) y mejora la precisión en MATH-500 en 8,8 puntos porcentuales. Según la model card, en una ablación con el mismo plan de bits pero cuantización RTN pura, la precisión en MATH-500 se mantiene (91,4% frente a 91,2%, p=1,000), mientras que el solver y la calibración reducen la KLD un 35,9% y las truncaciones por longitud 3,0 veces (p=0,0009). El diseño separa 14,69 GiB de pesos activos en Metal de 10,73 GiB de tabla PLE en 4 bits mapeada desde SSD, para encajar en el límite de 17,76 GiB de Metal de macOS 27 en Macs de 24 GB.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Razonamiento matemático: la model card reporta 90,0% en MATH-500 en M5 Pro nativo y 91,2% en CUDA bit-exact.
- Generación de código: 88,4% Pass@1 en HumanEval+.
- Soporte de tool calling: 99/100 en Toolcall-100 @512 según la model card.
- Capacidades de visión integradas mediante codificador de visión (VLM).
- Procesamiento de contextos largos: la model card reporta 19.970 tokens de contexto real de código Python sin repeticiones.
- Modo de esfuerzo de razonamiento configurable (`effort=off` aparece en la evaluación GSM8K-300).
- Multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistencia matemática y resolución de problemas: el modelo obtiene 90-91,2% en MATH-500 con ventanas de 4096 tokens, por lo que es adecuado para tutores o validadores de problemas de competición en local sin depender de API externa.
- Generación de código en Mac local: con 88,4% Pass@1 en HumanEval+ y soporte de tool calling, puede integrarse en flujos de autocompletado o revisión de código en un Mac de 24 GB mediante oMLX o mlx-vlm.
- Análisis de documentos con imágenes: al ser un VLM image-text-to-text, permite extraer información de capturas, diagramas o páginas escaneadas en un portátil Apple Silicon sin conexión.
- Agentes con tool calling: el 99/100 en Toolcall-100 @512 lo hace viable para agentes multi-paso que invocan funciones locales (calendario, ficheros, scripts) en un entorno de escritorio.
- Análisis de repositorios de código: la model card demuestra 19.970 tokens de contexto de código Python sin repeticiones, útil para resúmenes de repositorios o revisión de cambios en local.
- Evaluación y prototipado de cuantizaciones: el repositorio incluye auditoría de asignación de tensores (`tensor-allocation.txt`), lo que lo convierte en referencia para investigadores que comparan estrategias de cuantización mixta en MLX.
- Inferencia privada en Mac de 24 GB: al cargar sin `trust_remote_code` y con `strict=True`, encaja en flujos con requisitos de privacidad donde no se puede enviar datos a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| MATH-500 @4096 | CUDA bit-exact MLX | 91,2% |
| MATH-500 @4096 | Native M5 Pro oMLX | 90,0% (450/500, 16 truncaciones) |
| MMLU-Pro-500 (0-shot LL) | accuracy | 55,8% (BF16 de referencia: 55,0) |
| HumanEval+ | Pass@1 | 88,4% |
| GSM8K-300 | greedy, effort=off | 95,0% |

La model card también reporta 99/100 en Toolcall-100 @512 y 72,9 tokens/s sostenidos en M5 Pro sobre 369.256 tokens generados. Frente a `VisualInference/Qwen4-35B-A3B-MLX-2bit-24GB`, el autor declara mejoras de +8,8 pp en MATH-500 (91,2% vs 82,4%, p=3,85e-7), +8,2 pp en MMLU-Pro-500 (55,8% vs 47,6%) y +5,5 pp en HumanEval+ (88,4% vs 82,9%, p=0,0490), con una reducción del 63,4% en KLD de tres dominios. Frente a `unsloth/Qwen4-35B-A3B-MLX-4bit` (22,28 GiB de Metal activo), el autor reconoce que la versión 4 bits obtiene mejor KLD (0,0463 vs 0,1270) y 93,8% en MATH-500 frente a 91,2%.

## Requisitos de hardware

- VRAM/unified memory: 14,69 GiB de Metal activo más 10,73 GiB de tabla PLE en 4 bits mapeada desde SSD; 27,3 GB de espacio en disco.
- Hardware objetivo: Macs Apple Silicon de 24 GB (M5 Pro verificado en la model card) bajo macOS 27 con límite de Metal de 17,76 GiB sin sobrescribir `sysctl`.
- Macs de 32 GB o más: la model card recomienda `unsloth/Qwen4-35B-A3B-MLX-4bit` (22,28 GiB activos) por mejor calidad.
- Opciones de despliegue: oMLX (versión 0.8.10.dev1 con `--memory-guard-gb 18`) y mlx-vlm; el autor publica además una versión GGUF hermana (`qmint-ai/Qwen4-35B-A3B-GGUF`) para llama.cpp y CUDA.
- Rendimiento: 72,9 tokens/s sostenidos en M5 Pro con oMLX sobre 369.256 tokens generados; 19.970 tokens de contexto procesados en 22,8 s con 17,82 GiB de memoria cableada del sistema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qmint-ai/Qwen4-35B-A3B-MLX-24GB | 35B totales, ~3B activos | no disponible (evaluado a 4096) | MATH-500 91,2%; HumanEval+ 88,4%; KLD 0,1270 | Apache 2.0 | Hugging Face (MLX, 7 shards) |
| VisualInference/Qwen4-35B-A3B-MLX-2bit-24GB | 35B totales, ~3B activos | no disponible | MATH-500 82,4%; KLD 0,3468 (según el autor) | Apache 2.0 (base) | Hugging Face (MLX) |
| unsloth/Qwen4-35B-A3B-MLX-4bit | 35B totales, ~3B activos | no disponible | MATH-500 93,8%; KLD 0,0463 | Apache 2.0 (base) | Hugging Face (MLX) |
| qmint-ai/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | no disponible | no disponible | Apache 2.0 (base) | Hugging Face (GGUF, 17,27-19,95 GiB) |

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados en el model-index; conviene reproducirlos antes de usarlos en decisiones de producción.
- La model card reconoce que la versión 4 bits de unsloth obtiene mejor calidad (KLD 0,0463 frente a 0,1270 y MATH-500 93,8% frente a 91,2%); esta cuantización prioriza encajar en 24 GB, no maximizar precisión.
- El diseño depende de macOS 27 y del límite de Metal de 17,76 GiB; en macOS 15/26 la model card menciona una nota de inicio rápido, pero no se detalla el comportamiento.
- La tabla PLE se mapea desde SSD en 4 bits, por lo que el rendimiento puede degradarse si el almacenamiento es lento o si hay presión de memoria.
- En MATH-500 @4096 en M5 Pro se produjeron 16 truncaciones por longitud (`finish_reason=length`), lo que indica que en problemas largos el modelo puede agotar el presupuesto de tokens.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni datos de entrenamiento; no se puede evaluar el comportamiento multilingüe ni los sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos cuantizados deben verificarse contra la licencia original de Qwen/Qwen4-35B-A3B antes de distribuir derivados.
- La cuantización mixta a 3 bits puede degradar tareas distintas de las evaluadas (matemáticas, código, MMLU-Pro); no hay datos sobre visión ni tool calling más allá de Toolcall-100.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qmint-ai/Qwen4-35B-A3B-MLX-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión GGUF hermana: https://huggingface.co/qmint-ai/Qwen4-35B-A3B-GGUF
- Cuantización 4 bits recomendada para 32 GB+: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit
- Build 2 bits comparable en 24 GB: https://huggingface.co/VisualInference/Qwen4-35B-A3B-MLX-2bit-24GB
- Auditoría de asignación de tensores: ./tensor-allocation.txt (en el repositorio del modelo)
- Licencia: ./LICENSE (Apache 2.0, en el repositorio del modelo)
