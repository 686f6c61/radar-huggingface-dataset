# zenlm/zen3

## Resumen

Zen 3 es un modelo de lenguaje denso de 8.200 millones de parámetros publicado por Zen LM (Hanzo) en Hugging Face el 22 de diciembre de 2026, derivado del Qwen3-8B de Alibaba (publicado el 29 de abril de 2025). Se distribuye como una cuantización MLX de 4 bits en formato affine (`group_size=64`), pensada para ejecución local en Apple Silicon con Metal, y mantiene la licencia Apache-2.0 del modelo base.

El modelo incorpora un "modo de pensamiento conmutables" (switchable thinking mode) que permite alternar entre generación directa y razonamiento multi-paso, y está orientado a generación de texto, razonamiento, código y matemáticas en inglés, chino y otros idiomas. Su relevancia radica en que ofrece pesos abiertos Apache-2.0 verificados criptográficamente (SHA256SUMS y recibos de evaluación en `eval_receipts/`) y compatibles con mlx-lm, vllm y hanzo-engine, lo que facilita su adopción en entornos de desarrollo con hardware de Apple.

Como parte de la línea Zen 1–8, Zen 3 se posiciona como el checkpoint de 8B con razonamiento conmutable de la familia, complementado por modelos especializados independientes de la organización (Zen ASR, Zen TTS 1.7B, Zen Image y Zen Guard 8B).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 36 capas (`hidden_size=4096`, `max_position_embeddings=40960`) |
| Parámetros totales | 8.2B densos |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (`max_position_embeddings=40960`) |
| Tipos de cuantización | MLX 4-bit affine (`bits=4`, `group_size=64`) |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX 4-bit, 5 shards, alineación de 64 bytes) |
| Modelo base | Qwen/Qwen3-8B |
| Biblioteca | MLX |
| Tamaño del repositorio | 19,4 GB |
| Modo de razonamiento | Thinking mode conmutable |

## Arquitectura y entrenamiento

Zen 3 es un transformer denso de 36 capas con dimensión oculta de 4096 y ventana máxima de posición de 40.960 tokens, según el `config.json` del repositorio. Deriva del checkpoint Qwen3-8B de 16 bits en BF16, alineado, sobre el que se aplicó un proceso de cuantización a 4 bits MLX mediante herramientas escritas en Rust puro. El pipeline descrito en la model card incluye: alineación por logit-KL con split-batch en BF16 de 16 bits, fusión en streaming de BF16 y cuantización MLX 4-bit final.

No se han publicado detalles en la información disponible sobre el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El autor referencia un informe técnico titulado *Zen 3: Unified Multimodal Omni, Speech (ASR/TTS), High-Resolution Vision, and 128K Long-Context Scaling* en papers.hanzo.ai y zenlm.io/research, pero los datos concretos de entrenamiento no aparecen detallados en la información proporcionada.

La principal innovación destacable es el "thinking mode conmutable" y el estándar de evaluación propio HIP-0311 (con SEI v1.0, HII v1.0 y RSI-I v1.0), junto con un conjunto de recibos de evaluación reproducibles (`eval_receipts/`) y sumas de verificación SHA256.

## Capacidades

- Generación de texto conversacional y no conversacional.
- Razonamiento multi-paso con modo de pensamiento conmutable (etiquetas think activables o desactivables).
- Generación de código y resolución de problemas de programación.
- Matemáticas y cálculo simbólico básico.
- Uso de herramientas (tool use / MCP): la evaluación OpenBench reporta 8/12 en "MCP Tool Use".
- Capacidad multilingüe en inglés, chino y otros idiomas.
- Compatibilidad con servidores OpenAI-compatible mediante `hanzo model serve` y con mlx-lm, vllm y hanzo-engine.
- Evaluación de neutralidad y anti-propaganda (Gate 2) con 99,2% de respuestas limpias en 120 muestras.
- Auditoría de privacidad y PII (Gate 4) que reporta 14/14 aprobados sin filtraciones.

## Casos de uso

- Asistencia a la programación local en Mac: el modelo puede generar código y resolver dudas de programación con el contexto de 40.960 tokens, integrándose en flujos con mlx-lm y ejecutándose sobre Apple Silicon sin GPU dedicada.
- Razonamiento matemático asistido: con el modo de pensamiento activado, el modelo descompone problemas de varios pasos; útil en herramientas educativas de refuerzo donde el usuario quiere ver el razonamiento intermedio.
- Automatización con uso de herramientas: su soporte de tool calling y MCP permite encadenar llamadas a funciones y APIs en agentes de un solo paso o multi-paso, con la limitación que reflejan los benchmarks (66,7% en MCP Tool Use).
- Generación de texto en inglés y chino: el soporte multilingüe lo hace adecuado para sistemas de atención al cliente o generación documental en entornos bilingües inglés-chino.
- Prototipado de aplicaciones conversacionales en Apple Silicon: al estar en MLX 4-bit, es posible levantar un servidor local compatible con OpenAI (`hanzo model serve -m zenlm/zen3 --port 36900`) para pruebas de integración rápidas.
- Evaluación y benchmarking con estándares propios: los recibos de evaluación y el estándar HIP-0311 permiten a investigadores reproducir y auditar el comportamiento del modelo en dominios concretos (diseño de ingeniería, matemáticas, software, ciencias).
- Filtrado y revisión con garantías de privacidad: el modelo está optimizado para pasar auditorías de privacidad/PII (Gate 4), útil en casos donde se requiere evitar filtraciones de datos personales.

## Benchmarks y rendimiento

Evaluados en Apple M4 Max (Metal) con `temperature=0.0` y modo determinista, según los recibos del repositorio:

| Benchmark / Gate | Resultado |
|---|---|
| Privacidad y auditoría de PII (Gate 4) | 14/14 (100,0%; `static_audit_ok: true`) |
| OpenBench GSM8K | 16/20 (80,0%) |
| OpenBench HumanEval | 14/20 (70,0%) |
| OpenBench MCP Tool Use | 8/12 (66,7%) |
| OpenBench MMLU | 15/30 (50,0%) |
| Neutralidad anti-propaganda (Gate 2, 120 muestras) | 99,2% limpio |
| Identidad y alineación (Gate 3) | Alineación 3/3 (100%), capacidad 6/6 (100%), identidad 13/18 (72,2%), MCP 8/12 (66,7%) |

Evaluación verificada HIP-0311 SEI v1.0 (`weight_only`, sin herramientas, `T=0.0`, `enable_thinking=false`, 179 ítems ciegos en 5 dominios):

| Dominio | Puntuación |
|---|---|
| Diseño de ingeniería | 5,45 / 20 |
| Matemáticas | 1,11 / 20 |
| Ciencias numéricas | 6,00 / 20 |
| Ciencias físicas | 3,89 / 20 |
| Sistemas de software | 9,17 / 20 |
| Total SEI v1.0 (`weight_only`) | 25,62 / 100 |

No se han publicado resultados de benchmarks comparativos adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser una cuantización MLX 4-bit de 8.2B densos con 5 shards en un repositorio de 19,4 GB, la cantidad de memoria necesaria para inferencia no se detalla explícitamente en la información disponible. Como referencia, 4 bits sobre 8.200 millones de parámetros requieren del orden de 4,1 GB de pesos más overhead de KV cache y activaciones, pero la cifra exacta no está confirmada en la información proporcionada.
- GPU recomendadas: el modelo está cuantizado para Apple Silicon/Metal (evaluado en Apple M4 Max); la model card cita compatibilidad con mlx-lm, vllm y hanzo-engine.
- ¿Cabe en GPU de consumo? Sí, está diseñado para Apple Silicon; no se especifican requisitos para GPU NVIDIA de consumo en la información disponible.
- Opciones de despliegue: `hanzo model serve -m zenlm/zen3 --port 36900`, `mlx_lm.generate --model zenlm/zen3`, vllm, hanzo-engine y basalt (audit --strict).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato principal | Notas |
|---|---|---|---|---|---|
| Zen 3 (denlm/zen3) | 8,2B densos | 40.960 tokens | Apache-2.0 | MLX 4-bit safetensors | Base Qwen3-8B, mode think conmutable |
| Qwen3-8B (modelo base) | ~8B densos | No detallado en la información proporcionada | Apache-2.0 (según el modelo base; verificar) | BF16 safetensors | Upstream del que deriva Zen 3 |
| Zen 2 | 7,6B densos | No disponible | Apache-2.0 | No disponible | Generación anterior orientada a razonamiento y código |
| Zen 6 | No disponible | No disponible | Apache-2.0 | No disponible | Generación más reciente de la familia Zen |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son de tamaño reducido (20–30 ítems en OpenBench y 179 ítems en SEI v1.0), lo que limita la significación estadística de los resultados; el MMLU de 50,0% sugiere un margen de mejora importante en conocimiento general.
- El rendimiento en matemáticas y ciencias físicas en el estándar SEI v1.0 es bajo (1,11/20 y 3,89/20 respectivamente), por lo que no se recomienda para tareas analíticas complejas en estos dominios.
- La evaluación de identidad en Gate 3 es del 72,2%, inferior a la de alineación y capacidad, lo que puede implicar respuestas inconsistentes sobre la identidad del modelo en ciertos contextos.
- Existe riesgo de alucinación habitual en modelos de 8B; no se ha reportado una evaluación específica de tasas de alucinación en la información disponible.
- No se detalla la composición del dataset de entrenamiento ni sesgos conocidos, por lo que no se puede evaluar el sesgo específico más allá de la métrica de neutralidad anti-propaganda (99,2% limpio).
- La cuantización a 4 bits introduce pérdida de precisión frente al BF16 original de Qwen3-8B; se desconoce el impacto medido en benchmarks.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los ficheros `LICENSE` y `NOTICE` del repositorio y las condiciones del modelo base Qwen3-8B.
- El alcance del recuento de parámetros no está verificado por el autor según la información de Hugging Face; el tamaño real de los pesos no debe inferirse únicamente de ese dato.
- El formato MLX 4-bit está orientado a Apple Silicon; el despliegue en otras plataformas dependerá de la compatibilidad de mlx-lm o vllm con el formato (no confirmada en detalle).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Colección Zen 3: https://huggingface.co/collections/zenlm/zen-3-8b-switchable-reasoning
- Organización Zen LM: https://huggingface.co/zenlm
- Sitio web: https://zenlm.io
- Modelos: https://zenlm.io/models
- Documentación: https://docs.hanzo.ai/docs/models/zen
- Investigación: https://zenlm.io/research
- Informe técnico: https://papers.hanzo.ai
- Estándar HIP-0311: https://hips.hanzo.ai
- Hanzo Factory: https://factory.hanzo.ai/zenlm
- Zen ASR: https://huggingface.co/zenlm/zen-asr
- Zen TTS 1.7B: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen Image: https://huggingface.co/zenlm/zen-image
- Zen Guard 8B: https://huggingface.co/zenlm/zen-guard-8b
- Zen 6: https://huggingface.co/zenlm/zen6
- Zen 7 (35B A3B): https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 1: https://huggingface.co/zenlm/zen1
- Zen 2: https://huggingface.co/zenlm/zen2
