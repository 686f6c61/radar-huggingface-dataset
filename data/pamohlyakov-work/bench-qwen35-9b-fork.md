# pamohlyakov-work/bench-qwen35-9b-fork

## Resumen

Qwen3.5-9B es un modelo fundacional multimodal desarrollado por el equipo Qwen de Alibaba, distribuido originalmente bajo licencia Apache 2.0. La ficha que nos ocupa, `pamohlyakov-work/bench-qwen35-9b-fork`, es un fork de evaluación del checkpoint base `Qwen/Qwen3.5-9B-Base`, publicado sin model card propia ni métricas adicionales. El modelo combina un encoder de visión con un modelo de lenguaje causal de aproximadamente 9.650 millones de parámetros, orientado a tareas de razonamiento, código, agentes y comprensión visual.

La arquitectura es híbrida: alterna capas de atención lineal basadas en Gated DeltaNet con capas de atención completa con puertas (gated attention), lo que reduce el coste computacional en contextos largos. Soporta de forma nativa 262.144 tokens de contexto, extensible hasta 1.010.000, y se entrenó con un objetivo de multi-token prediction (MTP) para acelerar la decodificación.

Su relevancia actual radica en que unifica visión y lenguaje en un único modelo de 9B con paridad declarada frente a Qwen3 en benchmarks de razonamiento y superando a Qwen3-VL en tareas visuales, con cobertura declarada de 201 idiomas. El fork concreto no aporta información adicional verificable más allá de los pesos y la configuración heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Gated DeltaNet + gated attention) con encoder de visión |
| Parametros totales | 9.653.104.368 (9B nominales) |
| Parametros activos | No disponible (no se declara configuración MoE en la información del fork; la model card menciona MoE a nivel de familia, sin detalle para el 9B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | No disponible (el repo solo distribuye safetensors en precisión original) |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal con encoder de visión y fusión temprana de tokens multimodales. El layout de capas es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), es decir, 32 capas en total. La dimensión oculta es 4096, el FFN tiene dimensión intermedia 12288 y el embedding de tokens es de 248.320 entradas (con padding). Las capas Gated DeltaNet usan 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; las capas de gated attention usan 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones.

El entrenamiento combina pre-entrenamiento y post-entrenamiento, con RL escalado sobre entornos multiagente y entrenamiento con multi-token prediction (MTP) en varios pasos. La model card declara una eficiencia de entrenamiento multimodal cercana al 100 % respecto a entrenamiento solo texto. No se especifica el número exacto de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso, con paridad declarada frente a Qwen3 en benchmarks de conocimiento y STEM.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con fusión temprana de tokens visuales.
- Generación de código y matemáticas, con resultados competitivos en MMLU-Pro y MMLU-Redux.
- Capacidades de agente y orquestación multi-paso, entrenadas mediante RL sobre entornos multiagente.
- Cobertura multilingüe amplia: 201 idiomas y dialectos según la model card.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Modo thinking: la model card menciona variantes Thinking en la familia, pero no se confirma para este checkpoint concreto.
- Decodificación multi-token (MTP) entrenada, que puede acelerar la inferencia especulativa.

## Casos de uso

- Asistencia técnica multimodal: el modelo puede recibir capturas de pantalla o diagramas junto a texto y responder con contexto de hasta 262.144 tokens, útil para diagnóstico de errores en documentación o interfaces.
- Análisis de documentos largos con imágenes: informes con gráficos, tablas escaneadas y texto extenso pueden procesarse en una sola ventana, evitando troceado y pérdida de contexto.
- Generación de código asistida: con 9B parámetros y licencia Apache 2.0, puede desplegarse en pipelines de CI/CD para revisión de código, generación de tests o explicación de diffs, siempre que se valide el soporte real de tool calling.
- Agentes autónomos de navegación y automatización: el entrenamiento con RL multiagente y el contexto largo lo hacen adecuado para tareas de planificación con historial extenso de acciones y observaciones.
- Atención al cliente multilingüe: la cobertura de 201 idiomas permite atender conversaciones multi-turno en mercados diversos con un único modelo.
- Extracción de información de documentos visuales: facturas, formularios o capturas pueden procesarse directamente gracias al encoder de visión y al contexto largo.
- Evaluación comparativa de modelos: al ser un fork de benchmark, sirve para reproducir evaluaciones del checkpoint base en entornos controlados.

## Benchmarks y rendimiento

Resultados declarados en la model card del modelo base (Qwen3.5-9B), comparados con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | No disponible en el extracto | No disponible en el extracto |

El extracto de la model card se interrumpe durante la fila de MMLU-Redux, por lo que no se dispone del resto de resultados (HumanEval, GSM8K, benchmarks visuales, etc.). No se han publicado resultados de benchmarks específicos del fork en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 24 GB o más para contexto moderado.
- Cuantización: el repo no distribuye GGUF ni AWQ/GPTQ; sería necesario generarlas a partir de los safetensors. En 8 bits se estiman unos 10 GB de pesos; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto limitado o en cuantización 8/4 bits con contexto amplio.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con cuantización, y en GPUs de 16 GB solo con cuantización agresiva y contexto reducido.
- Opciones de despliegue: la model card cita compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers. llama.cpp/Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (este fork) | 9,65B | 262.144 (ext. 1.010.000) | Apache 2.0 | Sí (imagen-texto) | Hugging Face |
| Qwen3.5-4B | 4B (nominal) | No disponible | Apache 2.0 | Sí | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE, 3B activos) | No disponible | No disponible | No | Hugging Face |
| GPT-OSS-20B | 20B (nominal) | No disponible | No disponible | No | No disponible |

En MMLU-Pro, Qwen3.5-9B (82,5) supera a GPT-OSS-120B (80,8) y GPT-OSS-20B (74,8), y queda ligeramente por debajo de Qwen3-Next-80B-A3B-Thinking (82,7) pese a tener una fracción de los parámetros.

## Limitaciones y advertencias

- El fork no incluye model card propia ni resultados de evaluación específicos; los benchmarks mostrados corresponden al modelo base Qwen3.5-9B.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad para este checkpoint.
- El extracto de benchmarks está incompleto; no deben extrapolarse los resultados a tareas no cubiertas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el archivo LICENSE enlazado en el repo del modelo base.
- El soporte de tool calling y modo thinking no está confirmado para este checkpoint concreto.
- El repo ocupa 19,3 GB y no incluye cuantizaciones; el despliegue en hardware limitado requiere conversión manual.
- Al ser un fork de benchmark con 0 descargas y 0 likes, no hay validación comunitaria ni garantías de mantenimiento.

## Enlaces

- Hugging Face (fork): https://huggingface.co/pamohlyakov-work/bench-qwen35-9b-fork
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
