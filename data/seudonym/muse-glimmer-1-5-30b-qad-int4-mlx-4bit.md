# seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit es una cuantización en 4 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario seudonym. El repositorio ofrece una versión "repack" del checkpoint oficial INT4 de Meta para su uso en Apple Silicon mediante las librerías mlx y mlx-vlm, manteniendo los códigos de cuantización originales obtenidos por destilación con conciencia de cuantización (QAD).

El problema que resuelve es la pérdida de calidad que introduce la re-cuantización post-entrenamiento (PTQ) al convertir checkpoints de Meta al formato nativo de MLX: según la model card, una conversión estándar introduciría entre un 3,1 % y un 3,7 % de degradación de perplejidad. Este repack preserva bit a bit los códigos uint4 de Meta y los redistribuye a sub-bloques de group_size=64 con escalas y sesgos en bfloat16, desbloqueando además los kernels Q4 de prefill del Neural Accelerator de Apple M5 (NAX) y la poda DraftVocabulary de DFlash-2 en oMLX 0.8.7+.

El modelo base es un modelo de 30 000 millones de parámetros con capacidades de visión y tool calling; el repositorio ocupa 17,4 GB e incluye resultados de benchmarks en LiveCodeBench v6, HumanEval+, MATH-500 y AIME 2026. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión); detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K (mencionado en la model card para el cálculo de KV cache) |
| Tipos de cuantizacion | INT4 / 4-bit, modo affine de MLX, group_size=64, uint32 empaquetado, escalas y sesgos en bfloat16; repack bit-exacto desde QAD de Meta (group_size=256) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4-bit affine, gs=64); repositorio de 17,4 GB |

## Arquitectura y entrenamiento

Se trata de un modelo multimodal de 30B parámetros orientado a image-text-to-text, con soporte de tool calling y visión, según las etiquetas y el pipeline del repositorio. La arquitectura interna (número de capas, cabezas, detalles del codificador visual) no está detallada en la información disponible. El checkpoint base de Meta fue entrenado mediante destilación con conciencia de cuantización (QAD), produciendo pesos empaquetados en formato `fractional_q4` con `group_size=256`: $w = (q + \text{offset}) \cdot \text{scale}$, con $q \in \{0, \dots, 15\}$.

El valor técnico de este repositorio reside en la conversión algebraica realizada por el script `convert_glimmer15_mlx.py`: los códigos uint4 de Meta se reinterpretan sin modificación desde su empaquetado `uint8` (nibbles little-endian) al empaquetado `uint32` de MLX, expandiendo cada bloque `gs=256` a cuatro sub-bloques `gs=64` mediante replicación de escalas y sesgos calculados en FP32 y convertidos a bfloat16. Según el autor, el error RMS relativo verificado es inferior al 1 %. La conversión desbloquea los kernels `gs=64` Q4 de prefill de Apple M5 NAX, la `quantized_matmul` nativa en bfloat16 y la decodificación especulativa con el drafter DFlash-2 emparejado (1,87 GB). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento matemático y generación de código (evaluados en MATH-500, AIME 2026, HumanEval+ y LiveCodeBench v6).
- Comprensión de imágenes (pipeline image-text-to-text), con soporte de visión y procesamiento multimodal mediante mlx-vlm.
- Tool calling / function calling, indicado explícitamente en las etiquetas del modelo.
- Conversación multiturno con contexto de hasta 128K tokens.
- Decodificación especulativa mediante el drafter DFlash-2 emparejado, con poda DraftVocabulary en oMLX 0.8.7+.
- Compatible con el runtime oMLX (mlx 0.32.5+) y optimizado para Apple Silicon, incluidos los kernels NAX de Apple M5.
- Idiomas soportados no especificados en la información disponible.

## Casos de uso

- Asistente de código en escritorio para desarrolladores en Mac: el modelo (HumanEval+ 92,68 % pass@1) puede integrarse en editores y terminales locales mediante mlx-vlm sin dependencia de la nube, con el drafter DFlash-2 reduciendo la latencia de generación.
- Resolución de problemas matemáticos paso a paso: con un 98,4 % en MATH-500 y 80 % en AIME 2026, resulta adecuado para tutores y asistentes de estudio que operen offline en portátiles Apple Silicon.
- Atención al cliente multimodal: la ventana de 128K tokens permite gestionar conversaciones multidocumento e incluir capturas de pantalla de los usuarios gracias a la capacidad image-text-to-text.
- Agentes con tool calling en flujos multi-paso: las etiquetas confirman soporte de function calling, lo que permite conectar el modelo a APIs externas (calendarios, bases de datos, búsqueda) en pipelines de automatización local.
- Análisis de documentos escaneados y formularios: la combinación de visión y contexto largo permite extraer y razonar sobre imágenes de facturas o informes en un mismo flujo.
- Evaluación e investigación en cuantización: el repositorio incluye el conversor reproducible, idóneo para estudiar el impacto de la re-cuantización PTQ frente a QAD sobre la perplejidad en entornos de investigación.
- Prototipado de agentes en Apple M5: el repack habilita explícitamente los kernels NAX de prefill y DFlash-2, útil para medir el rendimiento en hardware de consumidor de nueva generación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Resultado |
|---|---|---|
| HumanEval (EvalPlus v0.1.10, test) | Pass@1 | 98,17 % |
| HumanEval+ (EvalPlus v0.1.10, test) | Pass@1 | 92,68 % |
| LiveCodeBench v6 (175 problemas, release_v6) | Pass@1 | 66,86 % |
| MATH-500 (test) | Pass@1 | 98,4 % |
| AIME 2026 (MathArena) | Pass@1 | 80 % |

No se han publicado en la información disponible resultados comparativos frente a modelos similares.

## Requisitos de hardware

- VRAM/unificada estimada: 17,40 GB (16,21 GiB) de pesos; con el drafter DFlash-2 (1,87 GB / 1,74 GiB) el total combinado es de 19,28 GB (~17,95 GiB). La KV cache a 128K de contexto en BF16 completo requiere solo ~1,74 GB adicionales.
- Hardware objetivo: Apple Silicon, con soporte explícito de kernels Q4 gs=64 del Apple M5 Neural Accelerator (NAX) en oMLX 0.8.7+ / mlx 0.32.5+.
- GPU NVIDIA: no es la plataforma objetivo; el repositorio MLX no se ejecuta directamente en CUDA y no se proporcionan estimaciones para A100, H100 o RTX 4090.
- Encaje en consumer GPU: sí, en Mac equipados con Apple Silicon y memoria unificada suficiente para ~20 GiB de modelo más overhead del runtime.
- Opciones de despliegue: oMLX (0.8.7+), mlx-vlm, librería mlx (0.32.5+). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; se mencionan aceleraciones de prefill por NAX y la decodificación especulativa con DFlash-2 como mejoras, sin cifras concretas.
- Existe un dashboard de benchmarks interactivo en el Space `seudonym/apple-silicon-bench` con la frontera de Pareto y mediciones en Apple Silicon.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Las variantes directamente relacionadas del mismo modelo son:

| Modelo | Parametros | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit (este) | 30B | INT4 MLX gs=64, bf16 | Apache-2.0 | Repack bit-exacto para Apple Silicon; 17,4 GB |
| Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit | 30B | 6-bit + visión BF16 | Apache-2.0 | Casi sin pérdida; 27,17 GB |
| Muse-Glimmer-1.5-30B-INT4 (Meta) | 30B | INT4 fractional_q4 gs=256 | Apache-2.0 | Checkpoint original QAD de Meta |
| Muse-Glimmer-1.5-30B (Meta) | 30B | BF16 original | Apache-2.0 | Modelo base pre-cuantización |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; conviene evaluar sesgo y toxicidad antes de uso productivo.
- Alucinación: como cualquier modelo de lenguaje, puede generar contenido incorrecto; los benchmarks elevados en matemáticas y código no eliminan este riesgo en tareas abiertas.
- Idiomas: la lista de idiomas soportados no está disponible, por lo que el rendimiento fuera del inglés es incierto.
- Licencia: Apache-2.0 permite uso comercial, pero es obligatorio conservar avisos de licencia; verificar las obligaciones derivadas del modelo base de Meta.
- Validación de benchmarks: los resultados de la model card figuran como no verificados (`verified: false`).
- Recuento de parámetros: el tamaño de 30B proviene del nombre del modelo y no de un recuento verificado.
- Restricción de plataforma: el formato MLX limita el uso a Apple Silicon; para GPU NVIDIA será necesario otro formato de pesos.
- Integridad numérica: la conversión conserva los códigos uint4 exactamente, pero redondea escalas y sesgos a bfloat16, con un error RMS relativo declarado inferior al 1 %; puede haber diferencias menores frente al checkpoint original de Meta.
- Reproducibilidad y kernels: las optimizaciones NAX y DFlash-2 requieren versiones mínimas (oMLX 0.8.7+, mlx 0.32.5+); con versiones anteriores se perderán esas aceleraciones.

## Enlaces

- Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo base INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash-2 emparejado: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Hermano 6-bit con visión BF16: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Colección completa: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Dashboard de benchmarks (Space): https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Script de conversión: `convert_glimmer15_mlx.py` incluido en el repositorio
- Referencias arXiv citadas en las etiquetas: arxiv:2504.13181, arxiv:2609.19969
